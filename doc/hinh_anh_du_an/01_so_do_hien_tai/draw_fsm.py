#!/usr/bin/env python3
"""Tạo sơ đồ FSM từ rtl/control_fsm.v theo bố cục draw.io.

Chạy: python3 doc/hinh_anh_du_an/01_so_do_hien_tai/draw_fsm.py
Xuất PNG, SVG và XML draw.io cạnh source Python trong thư mục này.
"""

from __future__ import annotations

from pathlib import Path
import re
from xml.etree import ElementTree as ET

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
W, H = 1800, 945

# Mã trạng thái và chuyển tiếp lấy từ rtl/control_fsm.v.
STATES = [
    ("normal", "NORMAL_MODE", 0, "Xem giờ; count_en = 1", 82, 284),
    ("time_h", "SET_TIME_HOUR", 1, "UP: tăng giờ", 425, 284),
    ("time_m", "SET_TIME_MINUTE", 2, "UP: tăng phút", 425, 460),
    ("alarm_h", "SET_ALARM_HOUR", 3, "UP: tăng giờ báo thức", 768, 284),
    ("alarm_m", "SET_ALARM_MINUTE", 4, "UP: tăng phút báo thức", 768, 460),
    ("timer_m", "SET_TIMER_MINUTE", 5, "UP: tăng phút", 1111, 284),
    ("timer_s", "SET_TIMER_SECOND", 6, "UP: tăng giây", 1111, 422),
    ("timer_h", "SET_TIMER_HOUR", 8, "UP: tăng giờ", 1111, 560),
    ("sw", "STOPWATCH_MODE", 7, "Xem bấm giờ; count_en = 1", 1454, 284),
]
MODE_ARCS = [
    ("normal", "time_h"), ("time_h", "alarm_h"),
    ("time_m", "alarm_h"), ("alarm_h", "timer_m"),
    ("alarm_m", "timer_m"), ("timer_m", "sw"),
    ("timer_s", "sw"), ("timer_h", "sw"), ("sw", "normal"),
]
NEXT_ARCS = [
    ("time_h", "time_m"), ("time_m", "time_h"),
    ("alarm_h", "alarm_m"), ("alarm_m", "alarm_h"),
    ("timer_m", "timer_s"), ("timer_s", "timer_h"),
    ("timer_h", "timer_m"),
]
GROUPS = [
    ("Giờ hiện tại", 55, "normal", None),
    ("Chỉnh giờ", 398, "time_h", "time_m"),
    ("Báo thức", 741, "alarm_h", "alarm_m"),
    ("Đếm ngược", 1084, "timer_m", "timer_h"),
    ("Bấm giờ", 1427, "sw", None),
]
SW, SH = 230, 82
COLOR = {
    "ink": "#000000", "muted": "#000000", "mode": "#000000",
    "next": "#000000", "reset": "#000000", "line": "#777777",
    "group": "#ffffff", "node": "#ffffff", "normal": "#ffffff",
    "sw": "#ffffff", "white": "#ffffff",
}


def state_map():
    return {item[0]: item for item in STATES}


def validate_rtl():
    """Ngăn xuất sơ đồ cũ khi mã trạng thái/chuyển tiếp RTL đã đổi."""
    rtl = (ROOT / "rtl" / "control_fsm.v").read_text(encoding="utf-8")
    names = {item[1]: item[0] for item in STATES}
    declared = {
        name: int(code) for name, code in re.findall(
            r"localparam\s+(\w+)\s*=\s*4'd(\d+);", rtl)
    }
    expected = {item[1]: item[2] for item in STATES}
    if declared != expected:
        raise RuntimeError(f"Mã trạng thái RTL đã đổi: {declared}")
    cases = re.findall(r"case\s*\(state\)(.*?)endcase", rtl, re.S)
    if len(cases) < 2:
        raise RuntimeError("Không tìm thấy hai bảng chuyển trạng thái trong RTL")
    actual = []
    for block in cases[:2]:
        moves = re.findall(r"(\w+)\s*:\s*state\s*<=\s*(\w+);", block)
        actual.append({(names[a], names[b]) for a, b in moves if a in names and b in names})
    if actual[0] != set(MODE_ARCS) or actual[1] != set(NEXT_ARCS):
        raise RuntimeError("Các cung MODE/NEXT trong RTL đã đổi; cần cập nhật sơ đồ")


def box(ax, x, y, w, h, fill, edge, radius=18, lw=2, z=2):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fill, edgecolor=edge, linewidth=lw, zorder=z))


def path(ax, points, color, lw=2.6, dash=False, z=3):
    for a, b in zip(points[:-2], points[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw,
                linestyle="--" if dash else "-", zorder=z)
    ax.add_patch(FancyArrowPatch(
        points[-2], points[-1], arrowstyle="-|>", mutation_scale=17,
        linewidth=lw, color=color, shrinkA=0, shrinkB=0,
        linestyle="--" if dash else "-", zorder=z))


def label(ax, x, y, text, color, size=12):
    ax.text(x, y, text, ha="center", va="center", fontsize=size,
            color=color, fontweight="bold", zorder=5,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.8))


def make_image():
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(18, 9.45), dpi=160)
    fig.patch.set_facecolor("white")
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    ax.text(900, 47, "SƠ ĐỒ TRẠNG THÁI FSM ĐIỀU KHIỂN", ha="center",
            va="center", fontsize=23, fontweight="bold", color=COLOR["ink"])
    ax.text(900, 84, "Theo control_fsm.v  •  9 trạng thái  •  MODE đổi nhóm  •  NEXT chọn trường",
            ha="center", va="center", fontsize=13, color=COLOR["muted"])

    for title, gx, _, _ in GROUPS:
        box(ax, gx, 190, 284, 520, COLOR["group"], COLOR["line"], 20, 1.6, 1)
        ax.text(gx + 142, 218, title.upper(), ha="center", va="center",
                fontsize=14, fontweight="bold", color=COLOR["ink"], zorder=4)

    for name, title, number, detail, x, y in STATES:
        fill = COLOR["normal"] if name == "normal" else COLOR["sw"] if name == "sw" else COLOR["node"]
        box(ax, x, y, SW, SH, fill, COLOR["mode"], 15, 2.2, 4)
        ax.text(x + SW/2, y + 26, f"{title}  ({number})", ha="center", va="center",
                fontsize=8.9, fontweight="bold", color=COLOR["ink"], zorder=5)
        ax.text(x + SW/2, y + 59, detail, ha="center", va="center",
                fontsize=9.4, color=COLOR["muted"], zorder=5)

    # MODE: trạng thái bất kỳ trong nhóm hiện tại đi tới trạng thái đầu nhóm kế.
    for a, b in (("normal", "time_h"), ("time_h", "alarm_h"),
                 ("alarm_h", "timer_m"), ("timer_m", "sw")):
        sx = state_map()[a][4] + SW
        tx = state_map()[b][4]
        path(ax, [(sx, 325), (tx, 325)], COLOR["mode"])
        label(ax, (sx + tx)/2, 304, "MODE", COLOR["mode"], 10.5)
    path(ax, [(1684, 325), (1750, 325), (1750, 770),
              (41, 770), (41, 325), (82, 325)], COLOR["mode"], 2.6)
    label(ax, 900, 770, "MODE: Bấm giờ → Xem giờ", COLOR["mode"], 11.5)

    # NEXT: hai cặp đảo chiều và chu kỳ ba trường của bộ đếm ngược.
    for x in (425, 768):
        path(ax, [(x + 68, 366), (x + 68, 460)], COLOR["next"])
        path(ax, [(x + 169, 460), (x + 169, 366)], COLOR["next"])
        label(ax, x + 55, 407, "NEXT", COLOR["next"], 9.5)
        label(ax, x + 183, 407, "NEXT", COLOR["next"], 9.5)
    x = 1111
    path(ax, [(x + 70, 366), (x + 70, 422)], COLOR["next"])
    path(ax, [(x + 70, 504), (x + 70, 560)], COLOR["next"])
    path(ax, [(x + 208, 560), (x + 251, 560),
              (x + 251, 366), (x + 208, 366)], COLOR["next"])
    label(ax, x + 65, 392, "NEXT", COLOR["next"], 9)
    label(ax, x + 65, 530, "NEXT", COLOR["next"], 9)
    label(ax, x + 254, 530, "NEXT", COLOR["next"], 9)

    ax.add_patch(Circle((170, 143), radius=12, color=COLOR["reset"], zorder=4))
    path(ax, [(170, 155), (170, 284)], COLOR["reset"])
    label(ax, 274, 142, "reset_n = 0", COLOR["reset"], 10.5)

    ax.text(900, 817,
            "MODE từ mọi trạng thái của nhóm hiện tại đi đến trạng thái đầu của nhóm kế tiếp.",
            ha="center", va="center", fontsize=12.2, color=COLOR["ink"])
    ax.text(900, 852,
            "UP tạo xung tăng ở trạng thái cài đặt; STOP, ALARM và reset bấm giờ ở ngoài FSM. MODE được ưu tiên hơn NEXT.",
            ha="center", va="center", fontsize=11.2, color=COLOR["muted"])
    ax.text(900, 890,
            "Nguồn: rtl/control_fsm.v  •  reset về NORMAL_MODE  •  không có xung điều hướng thì giữ trạng thái",
            ha="center", va="center", fontsize=10.8, color=COLOR["muted"])
    return fig


def add_cell(root, id_, value, style, x, y, w, h):
    cell = ET.SubElement(root, "mxCell", id=id_, value=value, style=style,
                         vertex="1", parent="1")
    ET.SubElement(cell, "mxGeometry", x=str(x), y=str(y), width=str(w),
                  height=str(h), **{"as": "geometry"})


def add_edge(root, id_, source, target, value, color, points=()):
    style = ("edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;"
             f"strokeColor={color};strokeWidth=2.5;endArrow=block;"
             "endFill=1;fontSize=13;fontStyle=1;labelBackgroundColor=#FFFFFF;")
    edge = ET.SubElement(root, "mxCell", id=id_, value=value, style=style,
                         edge="1", parent="1", source=source, target=target)
    geo = ET.SubElement(edge, "mxGeometry", relative="1", **{"as": "geometry"})
    if points:
        arr = ET.SubElement(geo, "Array", **{"as": "points"})
        for px, py in points:
            ET.SubElement(arr, "mxPoint", x=str(px), y=str(py))


def make_drawio(path_out):
    mxfile = ET.Element("mxfile", host="app.diagrams.net", agent="draw_fsm.py",
                        version="24.7.17", type="device", compressed="false")
    diagram = ET.SubElement(mxfile, "diagram", id="clock-fsm", name="FSM điều khiển")
    model = ET.SubElement(diagram, "mxGraphModel", dx="1800", dy="945",
                          grid="1", gridSize="10", guides="1", page="1",
                          pageWidth=str(W), pageHeight=str(H), shadow="0")
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")
    text_style = "text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;"
    add_cell(root, "title", "<b>SƠ ĐỒ TRẠNG THÁI FSM ĐIỀU KHIỂN</b>",
             text_style + "fontSize=25;fontColor=#000000;", 250, 20, 1300, 55)
    add_cell(root, "subtitle", "Theo control_fsm.v  •  9 trạng thái  •  MODE đổi nhóm  •  NEXT chọn trường",
             text_style + "fontSize=14;fontColor=#000000;", 250, 75, 1300, 38)
    for index, (title, gx, _, _) in enumerate(GROUPS):
        add_cell(root, f"group_{index}", f"<b>{title.upper()}</b>",
                 "rounded=1;whiteSpace=wrap;html=1;verticalAlign=top;spacingTop=14;"
                 "fillColor=#FFFFFF;strokeColor=#777777;strokeWidth=1.5;"
                 "fontSize=16;fontColor=#000000;", gx, 190, 284, 520)
    for name, title, number, detail, x, y in STATES:
        fill = COLOR["normal"] if name == "normal" else COLOR["sw"] if name == "sw" else COLOR["node"]
        add_cell(root, name, f"<b>{title} ({number})</b><br>{detail}",
                 "rounded=1;whiteSpace=wrap;html=1;align=center;verticalAlign=middle;"
                 f"fillColor={fill};strokeColor=#000000;strokeWidth=2;"
                 "fontSize=13;fontColor=#000000;spacing=6;", x, y, SW, SH)
    add_cell(root, "start", "", "ellipse;fillColor=#000000;strokeColor=#000000;",
             158, 131, 24, 24)
    add_edge(root, "reset", "start", "normal", "reset_n = 0", COLOR["reset"])
    # Bốn cung ngang biểu diễn quy tắc MODE của cả nhóm, xem chú thích.
    # Danh sách đầy đủ 9 cung được ghi ở MODE_ARCS bên dưới để đối chiếu RTL.
    mode_arcs = [("normal", "time_h"), ("time_h", "alarm_h"),
                 ("alarm_h", "timer_m"), ("timer_m", "sw"), ("sw", "normal")]
    for index, (source, target) in enumerate(mode_arcs):
        via = [(1740, 765), (45, 765)] if source == "sw" else ()
        add_edge(root, f"mode_{index}", source, target, "MODE",
                 COLOR["mode"], via)
    for index, (source, target) in enumerate(NEXT_ARCS):
        add_edge(root, f"next_{index}", source, target, "NEXT", COLOR["next"])
    add_cell(root, "note1",
             "MODE từ mọi trạng thái trong nhóm hiện tại đi đến trạng thái đầu của nhóm kế tiếp.",
             text_style + "fontSize=14;fontColor=#000000;", 170, 800, 1460, 38)
    add_cell(root, "note2",
             "UP tạo xung tăng ở trạng thái cài đặt; STOP, ALARM và reset bấm giờ ở ngoài FSM. MODE ưu tiên hơn NEXT.",
             text_style + "fontSize=13;fontColor=#000000;", 170, 840, 1460, 38)
    add_cell(root, "note3", "Nguồn: rtl/control_fsm.v  •  reset về NORMAL_MODE  •  không điều hướng thì giữ trạng thái",
             text_style + "fontSize=12;fontColor=#000000;", 170, 880, 1460, 32)
    ET.indent(mxfile, space="  ")
    ET.ElementTree(mxfile).write(path_out, encoding="utf-8", xml_declaration=True)


def main():
    validate_rtl()
    OUT.mkdir(parents=True, exist_ok=True)
    fig = make_image()
    png = OUT / "fsm_control.png"
    svg = OUT / "fsm_control.svg"
    xml = OUT / "fsm_control.drawio.xml"
    fig.savefig(png, dpi=180, bbox_inches="tight", pad_inches=0.12)
    fig.savefig(svg, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    make_drawio(xml)
    for item in (png, svg, xml):
        print(item)


if __name__ == "__main__":
    main()
