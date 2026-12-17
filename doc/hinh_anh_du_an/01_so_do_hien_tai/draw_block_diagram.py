#!/usr/bin/env python3
"""Vẽ sơ đồ khối đồng hồ số và xuất XML chỉnh sửa được bằng draw.io.

Chạy: python3 doc/hinh_anh_du_an/01_so_do_hien_tai/draw_block_diagram.py
Kết quả nằm cạnh source Python trong thư mục này.
"""

from __future__ import annotations

from pathlib import Path
from xml.etree import ElementTree as ET

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
W, H = 1900, 1050
INK, GRAY, LIGHT = "#111111", "#737373", "#D0D0D0"

# Bố cục theo rtl/digital_clock_top.v. Mỗi nhãn chỉ giữ phần cần để giải thích luồng.
GROUPS = [
    ("input", "ĐẦU VÀO", 35, 175, 235, 650),
    ("prep", "TẠO XUNG VÀ XỬ LÝ NÚT", 305, 175, 245, 650),
    ("control", "ĐIỀU KHIỂN", 590, 175, 280, 650),
    ("data", "DỮ LIỆU", 910, 175, 325, 650),
    ("display", "HIỂN THỊ", 1275, 175, 255, 650),
    ("output", "ĐẦU RA", 1570, 175, 295, 650),
]
NODES = [
    ("clock", "Clock và reset", "clk, reset_n", 65, 280, 175, 80),
    ("buttons", "Năm nút nhấn", "MODE, NEXT, UP\nSTOP, ALARM", 65, 555, 175, 100),
    ("tick", "tick_generator", "tick_1hz, scan_tick", 335, 280, 185, 80),
    ("button", "Xử lý nút", "button_conditioner ×5", 335, 555, 185, 100),
    ("fsm", "control_fsm", "Chọn chế độ và trường", 620, 275, 220, 100),
    ("stop", "Điều khiển STOP", "Start, pause, xác nhận", 620, 455, 220, 90),
    ("alarmctrl", "Báo thức", "alarm_controller", 620, 635, 220, 95),
    ("time", "time_counter", "Giờ hiện tại HH:MM:SS", 945, 230, 255, 95),
    ("alarmreg", "alarm_register", "Giờ báo thức HH:MM", 945, 360, 255, 95),
    ("timer", "countdown_timer", "Đếm ngược HH:MM:SS", 945, 490, 255, 95),
    ("watch", "stopwatch", "Bấm giờ HH:MM:SS", 945, 620, 255, 95),
    ("mux", "Chọn dữ liệu", "Theo chế độ hiện tại", 1305, 330, 195, 110),
    ("driver", "display_driver", "Quét sáu chữ số", 1305, 555, 195, 100),
    ("led", "LED 7 đoạn", "seg[6:0], an[5:0], dp", 1600, 330, 235, 110),
    ("alarmout", "Cảnh báo", "alarm_out, LED báo thức", 1600, 635, 235, 95),
]

# Các đường đi được đặt tay để tránh cắt qua các khối; tọa độ theo góc trên trái.
ROUTES = [
    ("clock_tick", [(240, 320), (335, 320)], ""),
    ("buttons_condition", [(240, 605), (335, 605)], ""),
    ("tick_rail", [(520, 320), (565, 320), (565, 140), (1410, 140)], "xung thời gian"),
    ("tick_control", [(730, 140), (730, 175)], ""),
    ("tick_data", [(1070, 140), (1070, 175)], ""),
    ("tick_display", [(1410, 140), (1410, 175)], ""),
    ("pulse_fsm", [(520, 605), (570, 605), (570, 325), (620, 325)], ""),
    ("pulse_stop", [(520, 605), (570, 605), (570, 500), (620, 500)], ""),
    ("pulse_alarm", [(520, 605), (570, 605), (570, 680), (620, 680)], ""),
    ("control_data", [(870, 440), (910, 440)], "điều khiển"),
    ("data_display", [(1235, 435), (1275, 435)], "thời gian"),
    ("feedback", [(910, 690), (840, 690)], "giờ, báo thức"),
    ("display_driver", [(1402, 440), (1402, 555)], "6 số BCD"),
    ("driver_led", [(1500, 605), (1550, 605), (1550, 385), (1600, 385)], ""),
    ("alarm_feed", [(730, 730), (730, 865), (1718, 865), (1718, 730)], ""),
    ("timer_feed", [(1200, 538), (1250, 538), (1250, 865)], ""),
]


def draw_box(ax, x, y, w, h, label, body=None, group=False):
    edge = LIGHT if group else INK
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=15",
        linewidth=1.65 if group else 2, edgecolor=edge,
        facecolor="white", zorder=1 if group else 4))
    if group:
        ax.text(x + w/2, y + 32, label, ha="center", va="center",
                fontsize=9.2, fontweight="bold", color=INK, zorder=5)
    else:
        ax.text(x + w/2, y + h/2 - 14, label, ha="center", va="center",
                fontsize=9.4, fontweight="bold", color=INK, zorder=5)
        ax.text(x + w/2, y + h/2 + 18, body, ha="center", va="center",
                fontsize=8.4, linespacing=1.3, color=INK, zorder=5)


def draw_route(ax, pts):
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=INK, lw=1.85, zorder=2)
    ax.add_patch(FancyArrowPatch(
        pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=15,
        linewidth=1.85, color=INK, shrinkA=0, shrinkB=0, zorder=3))


def make_image():
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(19, 10.5), dpi=160)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    ax.text(W/2, 52, "SƠ ĐỒ KHỐI ĐỒNG HỒ SỐ", ha="center", va="center",
            fontsize=24, fontweight="bold", color=INK)
    ax.text(W/2, 94, "Thiết kế RTL  •  đồng hồ 24 giờ  •  báo thức  •  đếm ngược  •  bấm giờ",
            ha="center", va="center", fontsize=12, color=INK)
    for _, title, x, y, w, h in GROUPS:
        draw_box(ax, x, y, w, h, title, group=True)
    for _, title, body, x, y, w, h in NODES:
        draw_box(ax, x, y, w, h, title, body)
    for _, pts, _ in ROUTES:
        draw_route(ax, pts)
    # Chú thích chỉ ở khoảng trắng, tránh lặp nhãn trên từng đoạn dây.
    for x, y, value in [
        (925, 127, "xung thời gian"),
        (894, 417, "điều khiển"),
        (1255, 412, "thời gian"),
        (1455, 846, "alarm_out = báo thức hoặc hết giờ"),
    ]:
        ax.text(x, y, value, ha="center", va="center", fontsize=9.5,
                color=INK, bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=6)
    ax.text(W/2, 935,
            "Điều khiển chọn hoạt động; dữ liệu lưu giá trị; khối hiển thị chọn và quét sáu chữ số.",
            ha="center", va="center", fontsize=11, color=INK)
    ax.text(W/2, 980, "Nguồn: rtl/digital_clock_top.v", ha="center", va="center",
            fontsize=10, color=INK)
    return fig


def vertex(root, id_, value, x, y, w, h, group=False):
    if group:
        style = ("rounded=1;whiteSpace=wrap;html=1;verticalAlign=top;spacingTop=12;"
                 "fillColor=#FFFFFF;strokeColor=#D0D0D0;strokeWidth=1.5;"
                 "fontColor=#111111;fontSize=14;fontStyle=1;")
    else:
        style = ("rounded=1;whiteSpace=wrap;html=1;align=center;verticalAlign=middle;"
                 "fillColor=#FFFFFF;strokeColor=#111111;strokeWidth=2;"
                 "fontColor=#111111;fontSize=13;spacing=8;")
    cell = ET.SubElement(root, "mxCell", id=id_, value=value, style=style,
                         vertex="1", parent="1")
    ET.SubElement(cell, "mxGeometry", x=str(x), y=str(y), width=str(w),
                  height=str(h), **{"as": "geometry"})


def text_cell(root, id_, value, x, y, w, h, size=12, bold=False):
    style = ("text;html=1;strokeColor=none;fillColor=none;align=center;"
             f"verticalAlign=middle;fontColor=#111111;fontSize={size};"
             f"fontStyle={1 if bold else 0};")
    vertex(root, id_, value, x, y, w, h)
    cell = root[-1]
    cell.set("style", style)


def edge(root, id_, pts):
    cell = ET.SubElement(root, "mxCell", id=id_,
                         style="edgeStyle=none;html=1;strokeColor=#111111;strokeWidth=2;endArrow=block;endFill=1;",
                         edge="1", parent="1")
    geo = ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
    ET.SubElement(geo, "mxPoint", x=str(pts[0][0]), y=str(pts[0][1]), **{"as": "sourcePoint"})
    ET.SubElement(geo, "mxPoint", x=str(pts[-1][0]), y=str(pts[-1][1]), **{"as": "targetPoint"})
    if len(pts) > 2:
        arr = ET.SubElement(geo, "Array", **{"as": "points"})
        for x, y in pts[1:-1]:
            ET.SubElement(arr, "mxPoint", x=str(x), y=str(y))


def make_drawio(path):
    mxfile = ET.Element("mxfile", host="app.diagrams.net", agent="draw_block_diagram.py",
                        version="24.7.17", type="device", compressed="false")
    diagram = ET.SubElement(mxfile, "diagram", id="block-white", name="Sơ đồ khối")
    model = ET.SubElement(diagram, "mxGraphModel", dx=str(W), dy=str(H),
                          grid="1", gridSize="10", guides="1", page="1",
                          pageWidth=str(W), pageHeight=str(H), shadow="0")
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")
    text_cell(root, "title", "SƠ ĐỒ KHỐI ĐỒNG HỒ SỐ", 300, 24, 1300, 52, 26, True)
    text_cell(root, "subtitle", "Thiết kế RTL  •  đồng hồ 24 giờ  •  báo thức  •  đếm ngược  •  bấm giờ",
              300, 75, 1300, 36, 13)
    for id_, title, x, y, w, h in GROUPS:
        vertex(root, f"group_{id_}", title, x, y, w, h, group=True)
    for id_, title, body, x, y, w, h in NODES:
        vertex(root, id_, f"<b>{title}</b><br>{body.replace(chr(10), '<br>')}", x, y, w, h)
    for id_, pts, _ in ROUTES:
        edge(root, id_, pts)
    for id_, x, y, value in [
        ("tick_label", 785, 105, "xung thời gian"),
        ("control_label", 849, 395, "điều khiển"),
        ("data_label", 1208, 390, "thời gian"),
        ("alarm_label", 1265, 831, "alarm_out = báo thức hoặc hết giờ"),
    ]:
        text_cell(root, id_, value, x, y, 280, 28, 11)
    text_cell(root, "caption",
              "Điều khiển chọn hoạt động; dữ liệu lưu giá trị; khối hiển thị chọn và quét sáu chữ số.",
              250, 910, 1400, 40, 12)
    text_cell(root, "source", "Nguồn: rtl/digital_clock_top.v", 570, 960, 760, 30, 11)
    ET.indent(mxfile, space="  ")
    ET.ElementTree(mxfile).write(path, encoding="utf-8", xml_declaration=True)


def main():
    for module in ("digital_clock_top", "control_fsm", "time_counter", "alarm_register",
                   "countdown_timer", "stopwatch", "alarm_controller", "display_driver",
                   "button_conditioner", "tick_generator"):
        if not (ROOT / "rtl" / f"{module}.v").exists():
            raise FileNotFoundError(f"Thiếu mô-đun RTL: {module}")
    OUT.mkdir(parents=True, exist_ok=True)
    fig = make_image()
    png = OUT / "block_diagram_white.png"
    svg = OUT / "block_diagram_white.svg"
    xml = OUT / "block_diagram_white.drawio.xml"
    fig.savefig(png, dpi=180, bbox_inches="tight", pad_inches=0.12)
    fig.savefig(svg, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    make_drawio(xml)
    for file in (png, svg, xml):
        print(file)


if __name__ == "__main__":
    main()
