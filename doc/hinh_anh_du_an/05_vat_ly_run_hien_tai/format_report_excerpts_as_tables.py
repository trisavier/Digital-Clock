#!/usr/bin/env python3
"""Giữ Hình 5.1–5.10 và thay bốn ảnh report bằng bảng Word sửa được.

Đầu vào là bản DOCX có 10 hình Chương 5, trong đó Hình 5.1, 5.6, 5.7,
5.8 là ảnh chụp/trích report. Mỗi ảnh được thay bằng hộp hai hàng có viền:
tiêu đề nguồn ở hàng trên, các dòng báo cáo gốc ở hàng dưới.
"""

from pathlib import Path
from tempfile import NamedTemporaryFile

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shape import InlineShape
from docx.shared import Cm, Pt


ROOT = Path(__file__).resolve().parents[3]
DOCUMENT = ROOT / "Bao_cao_DATK1_cap_nhat.docx"
RUN = ROOT / "openlane/runs/RUN_2026.12.12_aux_hours_07"


def read(relative: str) -> list[str]:
    return (RUN / relative).read_text(errors="replace").splitlines()


def pick(relative: str, wanted: list[str]) -> list[str]:
    lines = read(relative)
    for line in wanted:
        if line not in lines:
            raise ValueError(f"Thiếu dòng gốc tại {relative}: {line!r}")
    return wanted


def body_lines() -> dict[int, tuple[str, list[str]]]:
    yosys = "reports/synthesis/1-synthesis.AREA_0.stat.rpt"
    result = {
        1: (
            f"Yosys synthesis  |  {yosys}",
            pick(yosys, [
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
            ]),
        ),
    }

    sta = [
        "reports/signoff/24-mca/rcx_min_sta.summary.rpt",
        "reports/signoff/26-mca/rcx_max_sta.summary.rpt",
        "reports/signoff/28-mca/rcx_nom_sta.summary.rpt",
        "reports/signoff/29-rcx_sta.summary.rpt",
    ]
    timing = []
    for relative in sta:
        lines = read(relative)
        selected = [line for line in lines if line.startswith("tns ") or
                    line.startswith("report_worst_slack") or
                    line.startswith("worst slack")]
        if len(selected) != 5:
            raise ValueError(f"Cấu trúc STA thay đổi: {relative}")
        if timing:
            timing.append("")
        timing.append(relative)
        timing.extend(selected)
    result[6] = ("STA  |  reports/signoff/", timing)

    drt = "logs/routing/21-detailed.log"
    magic = "reports/signoff/drc.rpt"
    klayout = "reports/signoff/drc.klayout.xml"
    result[7] = (
        "DRC  |  TritonRoute, Magic, KLayout",
        [drt, *pick(drt, ["[INFO DRT-0199]   Number of violations = 0."]),
         "", magic, *pick(magic, ["digital_clock_asic_top", "[INFO]: COUNT: 0"]),
         "", klayout, *pick(klayout, ["    <categories/>", "    <items/>"])],
    )

    manufacturability = "reports/manufacturability.rpt"
    lvs = "reports/signoff/37-digital_clock_asic_top.lvs.rpt"
    result[8] = (
        "LVS  |  reports/manufacturability.rpt và signoff LVS",
        [manufacturability,
         *pick(manufacturability, [
             "Number of nets: 1742                       |Number of nets: 1742                       ",
             "Design is LVS clean.",
         ]),
         "", lvs,
         *pick(lvs, [
             "LVS reports no net, device, pin, or property mismatches.",
             "Total errors = 0",
         ])],
    )
    return result


def set_cell_text(cell, text: str, *, heading: bool) -> None:
    cell.text = text
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0
    paragraph.paragraph_format.keep_with_next = True
    for run in paragraph.runs:
        run.font.name = "Times New Roman" if heading else "Consolas"
        run.font.size = Pt(10 if heading else 8.5)
        run.font.bold = heading


def make_box(document, caption, heading: str, lines: list[str]) -> str:
    image_paragraph = caption._element.getprevious()
    blips = image_paragraph.xpath(".//a:blip")
    if len(blips) != 1:
        raise ValueError(f"Ảnh trước {caption.text} không đúng cấu trúc")
    rid = blips[0].get(qn("r:embed"))

    table = document.add_table(rows=2, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Cm(15.5)
    for row in table.rows:
        row.cells[0].width = Cm(15.5)
        trpr = row._tr.get_or_add_trPr()
        cant_split = OxmlElement("w:cantSplit")
        trpr.append(cant_split)
    set_cell_text(table.cell(0, 0), heading, heading=True)
    set_cell_text(table.cell(1, 0), "\n".join(lines), heading=False)
    image_paragraph.addprevious(table._tbl)
    image_paragraph.getparent().remove(image_paragraph)
    return rid


def split_images_from_captions(document) -> None:
    # Nếu ảnh và caption dùng chung đoạn, Word đưa cả ảnh vào Danh mục hình.
    for paragraph in list(document.paragraphs):
        if paragraph.style.name != "Figure Caption" or not paragraph.text.startswith("Hình"):
            continue
        drawing_runs = [run for run in paragraph.runs
                        if run._element.xpath(".//w:drawing")]
        if not drawing_runs:
            continue
        picture_paragraph = paragraph.insert_paragraph_before(style="Normal")
        picture_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        picture_paragraph.paragraph_format.keep_with_next = True
        for run in drawing_runs:
            picture_paragraph._element.append(run._element)

    for paragraph in document.paragraphs:
        if paragraph.style.name == "Figure Caption" and not paragraph.text.strip():
            paragraph.style = document.styles["Normal"]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.keep_with_next = True


def main() -> None:
    document = Document(DOCUMENT)
    if len(document.inline_shapes) != 30:
        raise ValueError("Cần bản Word gốc có 30 ảnh")
    excerpts = body_lines()
    removed = []
    for number, (heading, lines) in excerpts.items():
        captions = [p for p in document.paragraphs
                    if p.style.name == "Figure Caption" and
                    p.text.startswith(f"Hình 5.{number}:")]
        if len(captions) != 1:
            raise ValueError(f"Hình 5.{number}: không tìm thấy đúng một caption")
        removed.append(make_box(document, captions[0], heading, lines))

    split_images_from_captions(document)

    # Hai sơ đồ Chương 2 rộng hơn 16 cm, tức vùng nội dung A4 của báo cáo.
    for number in ("2.1", "2.2"):
        caption = next(p for p in document.paragraphs
                       if p.style.name == "Figure Caption" and
                       p.text.startswith(f"Hình {number}:"))
        inline = caption._element.getprevious().xpath(".//wp:inline")
        if len(inline) != 1:
            raise ValueError(f"Không thấy Hình {number}")
        shape = InlineShape(inline[0])
        old_width, old_height = shape.width, shape.height
        shape.width = Cm(15.8)
        shape.height = int(old_height * shape.width / old_width)

    for paragraph in document.paragraphs:
        if paragraph.text.startswith("Các tệp kết quả cuối của lần chạy"):
            paragraph.text = (
                "Các tệp kết quả cuối và hình minh họa triển khai vật lý của lần chạy "
                "được chọn đã được đưa vào báo cáo."
            )
    product_tables = [t for t in document.tables
                      if len(t.rows) > 6 and len(t.columns) == 2 and
                      t.cell(0, 0).text == "Nhóm" and
                      t.cell(0, 1).text == "Sản phẩm"]
    if len(product_tables) != 1:
        raise ValueError("Không tìm thấy bảng sản phẩm phụ lục")
    product_tables[0].cell(6, 1).text = (
        "Report synthesis, physical và sign-off của run đã chọn; "
        "ảnh layout từ OpenROAD và KLayout"
    )

    settings = document.settings.element
    update = settings.find(qn("w:updateFields"))
    if update is None:
        update = OxmlElement("w:updateFields")
        settings.append(update)
    update.set(qn("w:val"), "true")

    referenced = {node.get(qn("r:embed")) for node in document.element.xpath(".//a:blip")}
    for rid in removed:
        if rid not in referenced:
            del document.part.rels[rid]
    if len(document.inline_shapes) != 26:
        raise ValueError("Sau khi thay bốn screenshot phải còn 26 ảnh")

    with NamedTemporaryFile(prefix="clock_report_boxes_", suffix=".docx",
                            dir=DOCUMENT.parent, delete=False) as temp:
        output = Path(temp.name)
    try:
        document.save(output)
        check = Document(output)
        if len(check.inline_shapes) != 26 or len(check.tables) != 25:
            raise ValueError("DOCX sau khi lưu không đúng số ảnh/bảng")
        output.chmod(0o644)
        output.replace(DOCUMENT)
    finally:
        output.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
