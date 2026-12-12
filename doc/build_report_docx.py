"""Create a Word draft from 02_bao_cao_tong_ket.md using the school's main styles.

Run with: python3 -m pip install python-docx mistune
          python3 doc/build_report_docx.py

The Markdown file remains the source of technical content. Figure slots are
kept as placeholders so the author can insert images from the matching run.
"""

from __future__ import annotations

import re
from pathlib import Path

import mistune
from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


SOURCE = Path(__file__).with_name("02_bao_cao_tong_ket.md")
OUTPUT = Path(__file__).with_name("bao_cao_tong_ket_theo_form.docx")
FONT = "Times New Roman"


def set_font(style, size: float, *, bold=False, italic=False):
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for name in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn(f"w:{name}"), FONT)


def set_page(section):
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.header_distance = Cm(1.27)
    section.footer_distance = Cm(1.27)


def page_number_format(section, fmt: str):
    sectpr = section._sectPr
    node = sectpr.find(qn("w:pgNumType"))
    if node is None:
        node = OxmlElement("w:pgNumType")
        sectpr.append(node)
    node.set(qn("w:fmt"), fmt)
    node.set(qn("w:start"), "1")


def add_field(paragraph, instruction: str, placeholder: str = ""):
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = f" {instruction} "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    paragraph.add_run()._r.append(begin)
    paragraph.add_run()._r.append(instr)
    paragraph.add_run()._r.append(separate)
    if placeholder:
        paragraph.add_run(placeholder)
    paragraph.add_run()._r.append(end)


def plain(nodes) -> str:
    result = []
    for node in nodes or []:
        kind = node["type"]
        if kind in ("text", "codespan"):
            result.append(node.get("raw", ""))
        elif kind in ("softbreak", "linebreak"):
            result.append(" ")
        elif "children" in node:
            result.append(plain(node["children"]))
    return "".join(result).strip()


def add_inline(paragraph, nodes, bold=False, italic=False):
    for node in nodes or []:
        kind = node["type"]
        if kind in ("text", "codespan"):
            run = paragraph.add_run(node.get("raw", ""))
            run.bold = bold
            run.italic = italic
        elif kind in ("softbreak", "linebreak"):
            paragraph.add_run(" ")
        elif kind == "strong":
            add_inline(paragraph, node.get("children"), True, italic)
        elif kind == "emphasis":
            add_inline(paragraph, node.get("children"), bold, True)
        elif "children" in node:
            add_inline(paragraph, node["children"], bold, italic)


def add_body_paragraph(doc, nodes):
    paragraph = doc.add_paragraph(style="Normal")
    add_inline(paragraph, nodes)
    return paragraph


def add_list(doc, node, depth=0):
    style = "List Number" if node.get("attrs", {}).get("ordered") else "List Bullet"
    for item in node["children"]:
        for child in item.get("children", []):
            if child["type"] in ("block_text", "paragraph"):
                paragraph = doc.add_paragraph(style=style)
                paragraph.paragraph_format.left_indent = Cm(0.7 + depth * 0.5)
                add_inline(paragraph, child.get("children"))
            elif child["type"] == "list":
                add_list(doc, child, depth + 1)


def add_table(doc, node, chapter: int | None, index: int, title: str):
    head = node["children"][0]["children"]
    rows = node["children"][1]["children"]
    if chapter is not None:
        header = [plain(cell.get("children")) for cell in head]
        caption_title = title
        if header[0] == "Công cụ":
            caption_title = "Công cụ kiểm chứng"
        elif header[0] == "Tham số":
            caption_title = "Tham số mô phỏng" if chapter == 5 else "Tham số cấu hình"
        elif header[0] == "TC":
            caption_title = "Kết quả các trường hợp kiểm thử"
        caption = doc.add_paragraph(style="Table Caption")
        caption.add_run(f"Bảng {chapter}.{index}: {caption_title}")
        caption.paragraph_format.keep_with_next = True
    table = doc.add_table(rows=1, cols=len(head))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    all_rows = [head] + [row["children"] for row in rows]
    for r, cells in enumerate(all_rows):
        word_row = table.rows[0] if r == 0 else table.add_row()
        for c, cell_node in enumerate(cells):
            word_cell = word_row.cells[c]
            word_cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = word_cell.paragraphs[0]
            p.style = "Table Body"
            add_inline(p, cell_node.get("children"), bold=(r == 0))
        trpr = word_row._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        if r == 0:
            trpr.append(OxmlElement("w:tblHeader"))
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_figure_slot(doc, node):
    flattened = plain(node.get("children"))
    match = re.search(r"VỊ TRÍ CHÈN HÌNH (\d+\.\d+)", flattened)
    if not match:
        paragraph = doc.add_paragraph(style="Editor Note")
        paragraph.add_run("Ghi chú biên tập: ")
        paragraph.add_run(flattened)
        return
    number = match.group(1)
    caption_text = ""
    source_text = ""
    for child in node.get("children", []):
        if child["type"] != "list":
            continue
        for item in child["children"]:
            line = plain(item.get("children"))
            if "Chú thích đề xuất:" in line:
                caption_text = line.split("Chú thích đề xuất:", 1)[1].strip()
            elif "Tệp nguồn:" in line or "Nguồn ảnh cần chụp:" in line or "Nguồn dựng hình:" in line:
                source_text = line
    caption_text = re.sub(rf"^Hình {re.escape(number)}\.\s*", f"Hình {number}: ", caption_text)
    if not caption_text.startswith("Hình "):
        caption_text = f"Hình {number}: {caption_text or 'Bổ sung tên hình'}"
    placeholder = doc.add_paragraph(style="Figure Slot")
    placeholder.add_run(f"[Anh chèn Hình {number} tại đây]")
    placeholder.paragraph_format.keep_with_next = True
    caption = doc.add_paragraph(style="Figure Caption")
    caption.add_run(caption_text)
    if source_text:
        note = doc.add_paragraph(style="Editor Note")
        note.add_run(f"Ghi chú chèn hình: {source_text}")


def configure_styles(doc):
    styles = doc.styles
    normal = styles["Normal"]
    set_font(normal, 13)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(0)
    for name, size, bold, italic, alignment in (
        ("Heading 1", 16, True, False, WD_ALIGN_PARAGRAPH.CENTER),
        ("Heading 2", 13, True, False, WD_ALIGN_PARAGRAPH.LEFT),
        ("Heading 3", 13, True, True, WD_ALIGN_PARAGRAPH.LEFT),
    ):
        style = styles[name]
        set_font(style, size, bold=bold, italic=italic)
        style.paragraph_format.alignment = alignment
        style.paragraph_format.space_before = Pt(12 if name == "Heading 1" else 6)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.line_spacing = 1.15 if name == "Heading 1" else 1.3
        style.paragraph_format.keep_with_next = True
    for name in ("List Bullet", "List Number"):
        style = styles[name]
        set_font(style, 13)
        style.paragraph_format.line_spacing = 1.5
        style.paragraph_format.space_after = Pt(0)
    for name, size, italic, alignment in (
        ("Figure Caption", 12, True, WD_ALIGN_PARAGRAPH.CENTER),
        ("Table Caption", 12, True, WD_ALIGN_PARAGRAPH.CENTER),
        ("Table Body", 11, False, WD_ALIGN_PARAGRAPH.LEFT),
        ("Figure Slot", 11, True, WD_ALIGN_PARAGRAPH.CENTER),
        ("Editor Note", 10, True, WD_ALIGN_PARAGRAPH.LEFT),
    ):
        style = styles.add_style(name, 1)
        set_font(style, size, italic=italic)
        style.paragraph_format.alignment = alignment
        style.paragraph_format.space_after = Pt(6 if "Caption" in name else 0)
        style.paragraph_format.line_spacing = 1.15


def create_cover(doc):
    section = doc.sections[0]
    set_page(section)
    for value in ("[TÊN TRƯỜNG]", "[TÊN KHOA]", "BÁO CÁO ĐỒ ÁN THIẾT KẾ 1"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(10)
        r = p.add_run(value)
        r.bold = True
        r.font.size = Pt(16)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(60)
    r = p.add_run("ĐỀ TÀI:\nTHIẾT KẾ RTL VÀ TRIỂN KHAI ASIC CORE\nĐỒNG HỒ SỐ ĐA CHỨC NĂNG")
    r.bold = True
    r.font.size = Pt(16)
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(70)
    for label, value in (
        ("Sinh viên:", "[Điền họ và tên]"),
        ("Mã sinh viên:", "[Điền mã sinh viên]"),
        ("Lớp:", "[Điền lớp]"),
        ("Giảng viên hướng dẫn:", "[Điền tên giảng viên]"),
    ):
        p.add_run(label + " ").bold = True
        p.add_run(value + "\n")
    p = doc.add_paragraph("[Địa điểm], tháng [..] năm [....]")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(70)


def configure_footer(section, *, header=False, roman=False):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    if header:
        p = section.header.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run("ĐỒNG HỒ SỐ ĐA CHỨC NĂNG")
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_field(p, "PAGE")
    page_number_format(section, "lowerRoman" if roman else "decimal")


def heading_text(node):
    return plain(node.get("children"))


def main():
    parser = mistune.create_markdown(renderer="ast", plugins=["table"])
    nodes = parser(SOURCE.read_text(encoding="utf-8"))
    doc = Document()
    configure_styles(doc)
    create_cover(doc)
    front_section = doc.add_section(WD_SECTION_START.NEW_PAGE)
    set_page(front_section)
    configure_footer(front_section, roman=True)
    chapter = None
    table_number = 0
    last_heading = ""
    in_body = False
    start = next(i for i, n in enumerate(nodes) if n["type"] == "heading" and heading_text(n) == "Lời cam đoan")
    for node in nodes[start:]:
        kind = node["type"]
        if kind == "blank_line" or kind == "thematic_break":
            continue
        if kind == "heading":
            level = node["attrs"]["level"]
            title = heading_text(node)
            match = re.match(r"Chương (\d+)\.\s*(.*)", title, re.I)
            if match:
                chapter = int(match.group(1))
                table_number = 0
                title = f"CHƯƠNG {chapter}: {match.group(2).upper()}"
            elif level == 1:
                title = title.upper()
                if title == "MỞ ĐẦU" and not in_body:
                    body_section = doc.add_section(WD_SECTION_START.NEW_PAGE)
                    set_page(body_section)
                    configure_footer(body_section, header=True)
                    in_body = True
                if title.startswith("TÀI LIỆU THAM KHẢO") or title.startswith("PHỤ LỤC"):
                    chapter = None
            last_heading = re.sub(r"^\d+(?:\.\d+)*\.\s*", "", heading_text(node))
            p = doc.add_paragraph(style=f"Heading {min(level, 3)}")
            if level == 1 and title not in ("LỜI CAM ĐOAN", "MỞ ĐẦU"):
                p.paragraph_format.page_break_before = True
            p.add_run(title)
            if title == "MỤC LỤC":
                add_field(doc.add_paragraph(), 'TOC \\o "1-3" \\h \\z \\u', "[Nhấn Ctrl+A, F9 trong Word để cập nhật mục lục]")
            elif title == "DANH MỤC HÌNH VÀ BẢNG":
                add_field(doc.add_paragraph(), 'TOC \\h \\z \\t "Figure Caption,1"', "[Cập nhật danh mục hình trong Word]")
                add_field(doc.add_paragraph(), 'TOC \\h \\z \\t "Table Caption,1"', "[Cập nhật danh mục bảng trong Word]")
        elif kind == "paragraph":
            text = plain(node.get("children"))
            if not text.startswith("THAO TÁC KHI ĐỊNH DẠNG WORD"):
                add_body_paragraph(doc, node.get("children"))
        elif kind == "list":
            add_list(doc, node)
        elif kind == "table":
            table_number += 1
            add_table(doc, node, chapter, table_number, last_heading)
        elif kind == "block_quote":
            raw = plain(node.get("children"))
            if "THAO TÁC KHI ĐỊNH DẠNG WORD" not in raw:
                add_figure_slot(doc, node)
        elif kind == "block_code":
            p = doc.add_paragraph(style="Table Body")
            p.add_run(node.get("raw", "").rstrip())
    settings = doc.settings.element
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    settings.append(update)
    doc.core_properties.title = "Báo cáo đồ án thiết kế 1: Đồng hồ số đa chức năng"
    doc.core_properties.subject = "Bản thảo theo định dạng chính của mẫu trường"
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
