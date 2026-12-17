#!/usr/bin/env python3
"""Xuất ảnh trích nguyên văn từ report/log OpenLane của run hiện tại.

Đây là bản dàn trang lại các dòng gốc để đọc được khi đưa vào Word;
không tính toán hoặc thay đổi giá trị trong các report.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "openlane/runs/RUN_2026.12.12_aux_hours_07"
OUT = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def source(relative: str) -> list[str]:
    return (RUN / relative).read_text(errors="replace").splitlines()


def exact(relative: str, selected: list[str]) -> tuple[str, list[str]]:
    lines = source(relative)
    for line in selected:
        if line not in lines:
            raise ValueError(f"Không thấy dòng trong {relative}: {line!r}")
    return relative, selected


def section(relative: str, start: str, end: str) -> tuple[str, list[str]]:
    lines = source(relative)
    a = lines.index(start)
    b = lines.index(end, a) + 1
    return relative, lines[a:b]


def render(name: str, title: str, blocks: list[tuple[str, list[str]]]) -> None:
    width = 2100
    pad = 70
    body_font = ImageFont.truetype(FONT, 27)
    source_font = ImageFont.truetype(FONT, 20)
    title_font = ImageFont.truetype(FONT_BOLD, 39)
    label_font = ImageFont.truetype(FONT_BOLD, 22)
    line_height = 40
    block_heights = []
    for _, lines in blocks:
        block_heights.append(53 + len(lines) * line_height + 36)
    height = 135 + sum(block_heights) + pad
    im = Image.new("RGB", (width, height), "white")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, width, 14), fill="#263c54")
    d.text((pad, 42), title, font=title_font, fill="#182b3e")
    y = 130
    for relative, lines in blocks:
        bottom = y + 53 + len(lines) * line_height + 18
        d.rounded_rectangle((pad, y, width-pad, bottom), radius=13,
                            fill="#f7f9fb", outline="#c7d2dc", width=2)
        d.text((pad+23, y+17), "RUN_2026.12.12_aux_hours_07 / " + relative,
               font=source_font, fill="#35485a")
        yy = y + 57
        for line in lines:
            d.text((pad+30, yy), line, font=body_font, fill="#111820")
            yy += line_height
        y = bottom + 18
    im.save(OUT / name, optimize=True)


def main() -> None:
    synthesis = "reports/synthesis/1-synthesis.AREA_0.stat.rpt"
    render("synthesis_report_thuc_te.png", "Trích báo cáo Yosys synthesis", [
        exact(synthesis, [
            "72. Printing statistics.",
            "=== digital_clock_asic_top ===",
            "   Number of wires:               1469",
            "   Number of wire bits:           1480",
            "   Number of public wires:         268",
            "   Number of public wire bits:     279",
            "   Number of memories:               0",
            "   Number of cells:               1473",
            "     sky130_fd_sc_hd__buf_1        198",
            "     sky130_fd_sc_hd__dfxtp_2      260",
            "   Chip area for module '\\digital_clock_asic_top': 15170.800000",
        ])
    ])

    sta_files = [
        "reports/signoff/24-mca/rcx_min_sta.summary.rpt",
        "reports/signoff/26-mca/rcx_max_sta.summary.rpt",
        "reports/signoff/28-mca/rcx_nom_sta.summary.rpt",
        "reports/signoff/29-rcx_sta.summary.rpt",
    ]
    sta_blocks = []
    for relative in sta_files:
        lines = source(relative)
        # Hai dòng worst slack giữ nguyên thứ tự: setup (-max), hold (-min).
        wanted = [line for line in lines if line.startswith("tns ") or
                  line.startswith("report_worst_slack") or
                  line.startswith("worst slack")]
        if len(wanted) != 5:
            raise ValueError(f"Report STA không đúng cấu trúc: {relative}")
        sta_blocks.append(exact(relative, wanted))
    render("timing_report_thuc_te.png", "Trích báo cáo STA tại bốn corner", sta_blocks)

    drt = "logs/routing/21-detailed.log"
    magic = "reports/signoff/drc.rpt"
    klayout = "reports/signoff/drc.klayout.xml"
    render("drc_report_thuc_te.png", "Trích kết quả kiểm tra DRC", [
        exact(drt, ["[INFO DRT-0199]   Number of violations = 0."]),
        exact(magic, ["digital_clock_asic_top", "[INFO]: COUNT: 0"]),
        exact(klayout, ["    <categories/>", "    <items/>"]),
    ])

    manufacturability = "reports/manufacturability.rpt"
    lvs = "reports/signoff/37-digital_clock_asic_top.lvs.rpt"
    render("lvs_report_thuc_te.png", "Trích báo cáo so sánh layout và schematic", [
        exact(manufacturability, [
            "Number of nets: 1742                       |Number of nets: 1742                       ",
            "Design is LVS clean.",
        ]),
        exact(lvs, [
            "LVS reports no net, device, pin, or property mismatches.",
            "Total errors = 0",
        ]),
    ])


if __name__ == "__main__":
    main()
