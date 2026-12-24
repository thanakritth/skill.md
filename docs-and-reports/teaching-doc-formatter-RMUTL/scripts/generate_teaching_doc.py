#!/usr/bin/env python3
"""
Generate a teaching document (.docx) following RMUTL standards.
เอกสารประกอบการสอน/เอกสารคำสอน ตามรูปแบบมาตรฐาน มทร.ล้านนา
"""

import json
import argparse
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Cm, Inches, RGBColor, Emu
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.section import WD_ORIENT
    from docx.oxml.ns import qn, nsdecls
    from docx.oxml import parse_xml
except ImportError:
    print("Installing python-docx...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "--break-system-packages", "-q"])
    from docx import Document
    from docx.shared import Pt, Cm, Inches, RGBColor, Emu
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.section import WD_ORIENT
    from docx.oxml.ns import qn, nsdecls
    from docx.oxml import parse_xml

try:
    from pythainlp import word_tokenize
except ImportError:
    print("Installing pythainlp...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pythainlp", "--break-system-packages", "-q"])
    from pythainlp import word_tokenize


# ─── Thai ZWS ───────────────────────────────────────────────────────────────

ZWS = "\u200b"
_THAI_RE = re.compile(r"[\u0e00-\u0e7f]+")

def insert_zwsp(text: str) -> str:
    """Insert Zero-Width Space between Thai words for proper line breaking."""
    def _process_thai(match):
        segment = match.group(0)
        tokens = word_tokenize(segment, engine="newmm")
        return ZWS.join(tokens)
    return _THAI_RE.sub(_process_thai, text)


# ─── Helpers ────────────────────────────────────────────────────────────────

FONT_NAME = "TH SarabunPSK"
FALLBACK_FONT = "TH Sarabun New"

def set_font(run, size_pt, bold=False, font_name=FONT_NAME):
    """Set font properties on a run."""
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.font.name = font_name
    run.font.color.rgb = RGBColor(0, 0, 0)
    # Set East Asian / complex script font
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:cs="{font_name}" w:ascii="{font_name}" w:hAnsi="{font_name}"/>')
        rPr.insert(0, rFonts)
    else:
        rFonts.set(qn('w:cs'), font_name)
        rFonts.set(qn('w:ascii'), font_name)
        rFonts.set(qn('w:hAnsi'), font_name)
    # Set complex script size
    szCs = rPr.find(qn('w:szCs'))
    if szCs is None:
        szCs = parse_xml(f'<w:szCs {nsdecls("w")} w:val="{size_pt * 2}"/>')
        rPr.append(szCs)
    else:
        szCs.set(qn('w:val'), str(size_pt * 2))
    # Set bold for complex script
    if bold:
        bCs = rPr.find(qn('w:bCs'))
        if bCs is None:
            bCs = parse_xml(f'<w:bCs {nsdecls("w")} w:val="1"/>')
            rPr.append(bCs)


def add_paragraph(doc, text, size_pt=16, bold=False, alignment=WD_ALIGN_PARAGRAPH.LEFT, 
                  space_before=0, space_after=0, first_line_indent=None):
    """Add a paragraph with Thai ZWS and proper formatting."""
    p = doc.add_paragraph()
    p.alignment = alignment
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.0
    if first_line_indent:
        p.paragraph_format.first_line_indent = Cm(first_line_indent)
    
    processed = insert_zwsp(text) if text else ""
    run = p.add_run(processed)
    set_font(run, size_pt, bold)
    return p


def add_section_title(doc, title, size_pt=22):
    """Add a centered bold section title."""
    return add_paragraph(doc, title, size_pt=size_pt, bold=True, 
                         alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)


def add_page_break(doc):
    """Add a page break."""
    doc.add_page_break()


def set_table_borders(table):
    """Set borders on all cells of a table."""
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}/>')
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        '</w:tblBorders>'
    )
    existing = tblPr.find(qn('w:tblBorders'))
    if existing is not None:
        tblPr.remove(existing)
    tblPr.append(borders)


def set_cell_text(cell, text, size_pt=16, bold=False, alignment=WD_ALIGN_PARAGRAPH.LEFT):
    """Set text in a table cell with proper formatting."""
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = alignment
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    processed = insert_zwsp(text) if text else ""
    run = p.add_run(processed)
    set_font(run, size_pt, bold)


def add_empty_lines(doc, count=1, size_pt=16):
    """Add empty lines."""
    for _ in range(count):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run("")
        set_font(run, size_pt)


def placeholder(text=""):
    """Return placeholder dots."""
    return text if text else "............................................................................................................."


# ─── Document Sections ──────────────────────────────────────────────────────

def create_cover_page(doc, cfg):
    """Create cover page."""
    doc_type = cfg.get("doc_type", "เอกสารประกอบการสอน")
    
    # Logo placeholder
    add_empty_lines(doc, 3)
    
    # Logo image if provided
    logo_path = cfg.get("logo_path")
    if logo_path and Path(logo_path).exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(logo_path, height=Cm(8.5))
    else:
        add_paragraph(doc, "(ตราสัญลักษณ์มหาวิทยาลัย)", size_pt=16,
                       alignment=WD_ALIGN_PARAGRAPH.CENTER)
        add_empty_lines(doc, 3)
    
    add_empty_lines(doc, 2)
    
    # Title
    add_paragraph(doc, doc_type, size_pt=24, bold=True,
                   alignment=WD_ALIGN_PARAGRAPH.CENTER)
    
    # Course info
    course_code = cfg.get("course_code", "-----รหัสวิชา---")
    course_th = cfg.get("course_name_th", "ชื่อวิชา (ภาษาไทย)")
    course_en = cfg.get("course_name_en", "ชื่อวิชา (ภาษาอังกฤษ)")
    
    add_paragraph(doc, f"รายวิชา     {course_code}  {course_th}", 
                   size_pt=24, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, f"({course_en})", 
                   size_pt=24, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_empty_lines(doc, 3)
    
    # Author
    add_paragraph(doc, cfg.get("author_name", "ชื่อ – สกุล"), 
                   size_pt=24, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    
    add_empty_lines(doc, 3)
    
    # Department info
    dept = cfg.get("department", "สาขา......")
    faculty = cfg.get("faculty", "คณะวิทยาศาสตร์และเทคโนโลยีการเกษตร")
    add_paragraph(doc, f"สาขา{dept}  {faculty}", 
                   size_pt=24, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    
    uni = cfg.get("university", "มหาวิทยาลัยเทคโนโลยีราชมงคลล้านนา")
    add_paragraph(doc, uni, size_pt=24, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    
    year = cfg.get("year", "...............")
    add_paragraph(doc, f"ปี {year}", size_pt=24, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)


def create_preface(doc, cfg):
    """Create preface (คำนำ) page."""
    add_page_break(doc)
    add_section_title(doc, "คำนำ")
    add_empty_lines(doc, 1)
    
    preface = cfg.get("preface_text", "")
    if preface:
        add_paragraph(doc, preface, size_pt=16, first_line_indent=1.27)
    else:
        add_paragraph(doc, placeholder(), size_pt=16, first_line_indent=1.27)
        for _ in range(8):
            add_paragraph(doc, placeholder(), size_pt=16)
    
    add_empty_lines(doc, 2)
    
    # Signature
    add_paragraph(doc, f"({cfg.get('author_name', '........................................')})", 
                   size_pt=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph(doc, "วัน เดือน ปี", size_pt=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)


def create_toc(doc, cfg):
    """Create table of contents pages."""
    # สารบัญ
    add_page_break(doc)
    add_section_title(doc, "สารบัญ")
    add_paragraph(doc, "หน้า", size_pt=16, bold=True, alignment=WD_ALIGN_PARAGRAPH.RIGHT)
    add_empty_lines(doc, 1)
    
    toc_items = [
        "ข้อมูลทั่วไป",
        "จุดมุ่งหมายรายวิชา ลักษณะ และการดำเนินการ",
        "การพัฒนาผลการเรียนรู้ของนักศึกษา",
        "การแบ่งหน่วยเรียน/บทเรียน/หัวข้อ และจุดประสงค์การสอน",
        "กำหนดการสอน และการประเมินผลการเรียนรู้",
        "ทรัพยากรประกอบการเรียนการสอน",
        "ใบเตรียมการสอน",
    ]
    for item in toc_items:
        add_paragraph(doc, item, size_pt=16)
    
    # Add weekly items
    for w in range(1, 19):
        suffix = ""
        if w == 9:
            suffix = " (สอบกลางภาค)"
        elif w == 17:
            suffix = " (ทบทวนบทเรียน)"
        elif w == 18:
            suffix = " (สอบปลายภาค)"
        add_paragraph(doc, f"\tสัปดาห์ที่ {w}{suffix}", size_pt=16)
    
    add_paragraph(doc, "ภาคผนวก", size_pt=16)
    
    # สารบัญตาราง
    add_page_break(doc)
    add_section_title(doc, "สารบัญตาราง")
    add_paragraph(doc, "หน้า", size_pt=16, bold=True, alignment=WD_ALIGN_PARAGRAPH.RIGHT)
    add_empty_lines(doc, 1)
    
    units = cfg.get("units", [])
    for u in units:
        un = u.get("unit_number", 1)
        for j in range(1, 4):
            add_paragraph(doc, f"ตารางที่ {un}.{j} ………………………………………………………………………………………………..", size_pt=16)
    
    if not units:
        for i in range(1, 10):
            ui = (i - 1) // 3 + 1
            si = (i - 1) % 3 + 1
            add_paragraph(doc, f"ตารางที่ {ui}.{si} ………………………………………………………………………………………………..", size_pt=16)
    
    # สารบัญรูป
    add_page_break(doc)
    add_section_title(doc, "สารบัญรูป")
    add_paragraph(doc, "หน้า", size_pt=16, bold=True, alignment=WD_ALIGN_PARAGRAPH.RIGHT)
    add_empty_lines(doc, 1)
    
    for u in units:
        un = u.get("unit_number", 1)
        for j in range(1, 4):
            add_paragraph(doc, f"รูปที่ {un}.{j} ………………………………………………………………………………………………..", size_pt=16)
    
    if not units:
        for i in range(1, 10):
            ui = (i - 1) // 3 + 1
            si = (i - 1) % 3 + 1
            add_paragraph(doc, f"รูปที่ {ui}.{si} ………………………………………………………………………………………………..", size_pt=16)


def create_general_info(doc, cfg):
    """Create ข้อมูลทั่วไป section."""
    add_page_break(doc)
    
    # Page number header (manual)
    add_paragraph(doc, "1", size_pt=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_section_title(doc, "ข้อมูลทั่วไป")
    
    items = [
        ("1.", "รหัสและชื่อรายวิชา", [
            f"รหัสรายวิชา {cfg.get('course_code', placeholder())}",
            f"ชื่อรายวิชาภาษาไทย {cfg.get('course_name_th', placeholder())}",
            f"ชื่อรายวิชาภาษาอังกฤษ {cfg.get('course_name_en', placeholder())}",
        ]),
        ("2.", "จำนวนหน่วยกิต", [cfg.get("credits", placeholder())]),
        ("3.", "หลักสูตร และประเภทของรายวิชา", [
            f"3.1 หลักสูตร {placeholder(cfg.get('curriculum', ''))}",
            f"3.2 ประเภทกลุ่มวิชา {placeholder(cfg.get('course_type', ''))}",
        ]),
        ("4.", "อาจารย์ผู้รับผิดชอบรายวิชา", [cfg.get("author_name", placeholder())]),
        ("5.", "ภาคการศึกษา ชั้นปีที่เรียน", [placeholder(cfg.get("semester_year", ""))]),
        ("6.", "รายวิชาที่ต้องเรียนมาก่อน (Pre-requisites)", [placeholder(cfg.get("prerequisites", ""))]),
        ("7.", "รายวิชาที่ต้องเรียนพร้อมกัน (Co-requisites)", [placeholder(cfg.get("corequisites", ""))]),
        ("8.", "สถานที่เรียน", [placeholder(cfg.get("location", ""))]),
        ("9.", "วันที่จัดทำหรือปรับปรุงรายละเอียดของรายวิชา ครั้งล่าสุด", [placeholder(cfg.get("last_updated", ""))]),
    ]
    
    for num, title, details in items:
        add_paragraph(doc, f"{num}\t{title}", size_pt=16, bold=True, space_before=6)
        for d in details:
            add_paragraph(doc, f"\t{d}", size_pt=16)


def create_objectives(doc, cfg):
    """Create จุดมุ่งหมายรายวิชา section."""
    add_page_break(doc)
    add_section_title(doc, "จุดมุ่งหมายรายวิชา ลักษณะ และการดำเนินการ")
    
    add_paragraph(doc, "1. จุดมุ่งหมายรายวิชา", size_pt=16, bold=True)
    objectives = cfg.get("objectives", [])
    if objectives:
        for i, obj in enumerate(objectives, 1):
            add_paragraph(doc, f"  {i}.{i} {obj}", size_pt=16)
    else:
        for i in range(1, 6):
            add_paragraph(doc, f"  1.{i} {placeholder()}", size_pt=16)
    
    add_paragraph(doc, "2. ลักษณะรายวิชา", size_pt=16, bold=True)
    course_desc = cfg.get("course_description", "")
    add_paragraph(doc, placeholder(course_desc), size_pt=16, first_line_indent=1.27)
    
    add_paragraph(doc, "3. การดำเนินการ", size_pt=16, bold=True)
    add_paragraph(doc, placeholder(cfg.get("operation", "")), size_pt=16, first_line_indent=1.27)


def create_learning_outcomes(doc, cfg):
    """Create การพัฒนาผลการเรียนรู้ของนักศึกษา section."""
    add_page_break(doc)
    add_section_title(doc, "การพัฒนาผลการเรียนรู้ของนักศึกษา")
    
    add_paragraph(doc, "การพัฒนาผลการเรียนรู้ในมาตรฐานผลการเรียนรู้แต่ละด้านที่มุ่งหวัง ซึ่งต้องสอดคล้องกับที่ระบุไว้ในแผนที่แสดงการกระจายความรับผิดชอบต่อมาตรฐานผลการเรียนรู้จากหลักสูตรสู่รายวิชา (Curriculum Mapping) ตามที่กำหนดในรายละเอียดของหลักสูตร",
                   size_pt=16, first_line_indent=1.27)
    
    domains = [
        "1. คุณธรรม จริยธรรม",
        "2. ด้านความรู้",
        "3. ทักษะทางปัญญา",
        "4. ทักษะความสัมพันธ์ระหว่างบุคคลและความรับผิดชอบ",
        "5. ทักษะการวิเคราะห์เชิงตัวเลข การสื่อสาร และการใช้เทคโนโลยีสารสนเทศ",
        "6. ทักษะพิสัย",
    ]
    
    for domain in domains:
        add_paragraph(doc, domain, size_pt=16, bold=True, space_before=12)
        
        table = doc.add_table(rows=3, cols=4)
        set_table_borders(table)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        headers = ["ระดับความ\nรับผิดชอบ", "ผลการเรียนรู้", "วิธีการประเมิน", "สัดส่วนที่ประเมิน"]
        for i, h in enumerate(headers):
            set_cell_text(table.rows[0].cells[i], h, size_pt=16, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        
        for r in range(1, 3):
            for c in range(4):
                set_cell_text(table.rows[r].cells[c], "", size_pt=16)


def create_unit_breakdown(doc, cfg):
    """Create การแบ่งหน่วยเรียน/บทเรียน/หัวข้อ section."""
    add_page_break(doc)
    add_section_title(doc, "การแบ่งหน่วยเรียน/บทเรียน/หัวข้อ")
    
    units = cfg.get("units", [])
    
    # Calculate rows needed
    rows_data = []
    for u in units:
        un = u.get("unit_number", 1)
        rows_data.append({"text": f"{un}\n{u.get('unit_name', placeholder())}", "is_unit": True})
        for lesson in u.get("lessons", []):
            ln = lesson.get("lesson_name", "")
            rows_data.append({"text": f"  {ln}", "is_unit": False, 
                              "ht": lesson.get("hours_theory", ""), 
                              "hp": lesson.get("hours_practice", "")})
            for topic in lesson.get("topics", []):
                rows_data.append({"text": f"    {topic}", "is_unit": False, "ht": "", "hp": ""})
    
    if not rows_data:
        rows_data = [{"text": "1\n(ชื่อหน่วยเรียน)...........", "is_unit": True}]
    
    table = doc.add_table(rows=1 + len(rows_data), cols=4)
    set_table_borders(table)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Header
    set_cell_text(table.rows[0].cells[0], "หน่วยที่", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[1], "รายการ", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[2], "(เวลา)ชั่วโมง\nทฤษฎี", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[3], "(เวลา)ชั่วโมง\nปฏิบัติ", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    
    for i, rd in enumerate(rows_data):
        row = table.rows[i + 1]
        set_cell_text(row.cells[1], rd["text"], 16)
        if not rd.get("is_unit"):
            ht = rd.get("ht", "")
            hp = rd.get("hp", "")
            set_cell_text(row.cells[2], str(ht) if ht else "", 16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
            set_cell_text(row.cells[3], str(hp) if hp else "", 16, alignment=WD_ALIGN_PARAGRAPH.CENTER)


def create_teaching_objectives(doc, cfg):
    """Create จุดประสงค์การสอน section."""
    add_page_break(doc)
    add_section_title(doc, "จุดประสงค์การสอน")
    
    units = cfg.get("units", [])
    rows_data = []
    
    for u in units:
        un = u.get("unit_number", 1)
        u_name = u.get("unit_name", "")
        rows_data.append({"col0": str(un), "text": f"(ชื่อหน่วยเรียน) {u_name}", "bold": False})
        for li, lesson in enumerate(u.get("lessons", []), 1):
            gen_obj = lesson.get("general_objective", "")
            rows_data.append({"col0": "", "text": f"  {un}.{li} (จุดประสงค์ทั่วไป) {gen_obj}", "bold": False})
            for si, sobj in enumerate(lesson.get("specific_objectives", []), 1):
                rows_data.append({"col0": "", "text": f"    {un}.{li}.{si} (จุดประสงค์เฉพาะ) {sobj}", "bold": False})
    
    if not rows_data:
        rows_data.append({"col0": "1", "text": "(ชื่อหน่วยเรียน)...........", "bold": False})
    
    table = doc.add_table(rows=1 + len(rows_data), cols=4)
    set_table_borders(table)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    set_cell_text(table.rows[0].cells[0], "หน่วยที่", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[1], "รายการ", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[2], "จำนวนคาบ\nทฤษฎี", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[3], "จำนวนคาบ\nปฏิบัติ", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    
    for i, rd in enumerate(rows_data):
        row = table.rows[i + 1]
        set_cell_text(row.cells[0], rd.get("col0", ""), 16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        set_cell_text(row.cells[1], rd["text"], 16, rd.get("bold", False))


def create_teaching_schedule(doc, cfg):
    """Create กำหนดการสอน section."""
    add_page_break(doc)
    add_section_title(doc, "กำหนดการสอน และการประเมินผลการเรียนรู้")
    add_paragraph(doc, "1. กำหนดการสอน", size_pt=16, bold=True)
    
    table = doc.add_table(rows=20, cols=5)
    set_table_borders(table)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Header
    set_cell_text(table.rows[0].cells[0], "สัปดาห์ที่", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[1], "บทเรียน", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[2], "จำนวน\nชั่วโมง\nท", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[3], "\n\nป", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    set_cell_text(table.rows[0].cells[4], "กิจกรรมการเรียนการสอน\nและสื่อที่ใช้", 16, True, WD_ALIGN_PARAGRAPH.CENTER)
    
    schedule = cfg.get("weekly_schedule", [])
    schedule_dict = {s["week"]: s for s in schedule}
    
    for w in range(1, 19):
        row = table.rows[w]
        set_cell_text(row.cells[0], str(w), 16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        
        if w in schedule_dict:
            s = schedule_dict[w]
            set_cell_text(row.cells[1], s.get("lesson", ""), 16)
            ht = s.get("hours_t", "")
            hp = s.get("hours_p", "")
            set_cell_text(row.cells[2], str(ht) if ht else "", 16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
            set_cell_text(row.cells[3], str(hp) if hp else "", 16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
            set_cell_text(row.cells[4], s.get("activities", ""), 16)
        else:
            if w == 9:
                set_cell_text(row.cells[1], "สอบกลางภาค", 16, True)
            elif w == 17:
                set_cell_text(row.cells[1], "ทบทวนบทเรียน", 16)
            elif w == 18:
                set_cell_text(row.cells[1], "สอบปลายภาค", 16)
    
    # Total row
    row = table.rows[19]
    set_cell_text(row.cells[0], "", 16)
    set_cell_text(row.cells[1], "รวม", 16, True, WD_ALIGN_PARAGRAPH.CENTER)


def create_evaluation(doc, cfg):
    """Create การประเมินผลการเรียนรู้ section."""
    add_page_break(doc)
    add_paragraph(doc, "2. การประเมินผลการเรียนรู้", size_pt=16, bold=True)
    add_paragraph(doc, "2.1 การประเมินผลรายวิชา", size_pt=16, bold=True)
    
    eval_cfg = cfg.get("evaluation", {})
    
    add_paragraph(doc, f"2.1.1 วิธีการ {placeholder(eval_cfg.get('method', ''))}", size_pt=16)
    add_paragraph(doc, "  (1) คุณธรรม จริยธรรม", size_pt=16)
    add_paragraph(doc, "  (2) ด้านความรู้", size_pt=16)
    add_paragraph(doc, "  (3) ทักษะทางปัญญา", size_pt=16)
    add_paragraph(doc, "  (4) ทักษะความสัมพันธ์ระหว่างบุคคลและความรับผิดชอบ", size_pt=16)
    add_paragraph(doc, "  (5) ทักษะในการวิเคราะห์เชิงตัวเลข การสื่อสาร และการใช้เทคโนโลยีสารสนเทศ", size_pt=16)
    add_paragraph(doc, "  (6) ทักษะการจัดการการเรียนรู้", size_pt=16)
    
    add_paragraph(doc, f"2.1.2 เกณฑ์ผ่าน {placeholder(eval_cfg.get('pass_criteria', ''))}", size_pt=16)
    add_paragraph(doc, f"2.1.3 เกณฑ์ระดับคะแนน {placeholder(eval_cfg.get('grading', ''))}", size_pt=16)


def create_score_weight_table(doc, cfg):
    """Create ตารางกำหนดน้ำหนักคะแนน."""
    add_page_break(doc)
    add_section_title(doc, "ตารางกำหนดน้ำหนักคะแนน")
    
    table = doc.add_table(rows=6, cols=7)
    set_table_borders(table)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    headers_r0 = ["เลขที่หน่วย", "ชื่อหน่วย", "คะแนนรายหน่วย", "", "", "", "น้ำหนักคะแนน"]
    headers_r1 = ["", "", "พุทธพิสัย", "", "", "ทักษะพิสัย", ""]
    headers_r2 = ["", "", "ความรู้", "ความเข้าใจ", "การนำไปใช้/\nสูงกว่า", "", ""]
    
    for i, h in enumerate(headers_r0):
        set_cell_text(table.rows[0].cells[i], h, 14, True, WD_ALIGN_PARAGRAPH.CENTER)
    for i, h in enumerate(headers_r1):
        set_cell_text(table.rows[1].cells[i], h, 14, True, WD_ALIGN_PARAGRAPH.CENTER)
    for i, h in enumerate(headers_r2):
        set_cell_text(table.rows[2].cells[i], h, 14, True, WD_ALIGN_PARAGRAPH.CENTER)
    
    footer_items = ["ก. คะแนนภาควิชาการ", "ข. คะแนนภาคผลงาน", "ค. คะแนนจิตพิสัย"]
    for i, fi in enumerate(footer_items):
        set_cell_text(table.rows[3 + i].cells[0], fi, 14, bold=True)


def create_resources(doc, cfg):
    """Create ทรัพยากรประกอบการเรียนการสอน section."""
    add_page_break(doc)
    add_section_title(doc, "ทรัพยากรประกอบการเรียนการสอน")
    
    add_paragraph(doc, "ตำราและหนังสืออ้างอิง", size_pt=16, bold=True)
    resources = cfg.get("resources", [])
    if resources:
        for i, r in enumerate(resources, 1):
            add_paragraph(doc, f"{i}. {r}", size_pt=16)
    else:
        for i in range(1, 4):
            add_paragraph(doc, f"{i}. {placeholder()}", size_pt=16)


def create_weekly_prep(doc, cfg):
    """Create ใบเตรียมการสอน for each week."""
    units = cfg.get("units", [])
    schedule = cfg.get("weekly_schedule", [])
    
    for w in range(1, 17):
        add_page_break(doc)
        add_section_title(doc, f"สัปดาห์ที่ {w}")
        
        # Find matching schedule
        sched = next((s for s in schedule if s.get("week") == w), None)
        lesson_name = sched.get("lesson", "") if sched else ""
        
        add_paragraph(doc, f"………………{lesson_name if lesson_name else 'ชื่อหน่วยเรียน/บทเรียน'}..............", 
                       size_pt=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        
        add_paragraph(doc, "ชื่อหน่วยเรียน/บทเรียน", size_pt=16, bold=True)
        add_paragraph(doc, placeholder(), size_pt=16)
        
        add_paragraph(doc, "จุดประสงค์การสอน", size_pt=16, bold=True)
        add_paragraph(doc, placeholder(), size_pt=16)


def create_unit_content(doc, cfg):
    """Create content pages for each unit."""
    units = cfg.get("units", [])
    
    if not units:
        # Create placeholder unit
        add_page_break(doc)
        add_section_title(doc, "หน่วยที่ 1")
        add_paragraph(doc, "---------ชื่อหน่วยเรียน/บทเรียน--------", 
                       size_pt=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        add_paragraph(doc, "บทนำ", size_pt=16, bold=True, space_before=12)
        add_paragraph(doc, placeholder(), size_pt=16, first_line_indent=1.27)
        add_paragraph(doc, "(เนื้อหา)", size_pt=16, bold=True, space_before=12)
        add_paragraph(doc, placeholder(), size_pt=16, first_line_indent=1.27)
        return
    
    for u in units:
        add_page_break(doc)
        un = u.get("unit_number", 1)
        u_name = u.get("unit_name", "ชื่อหน่วยเรียน/บทเรียน")
        
        add_section_title(doc, f"หน่วยที่ {un}")
        add_paragraph(doc, f"---------{u_name}--------", 
                       size_pt=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        
        add_paragraph(doc, "บทนำ", size_pt=16, bold=True, space_before=12)
        intro = u.get("introduction", "")
        add_paragraph(doc, placeholder(intro), size_pt=16, first_line_indent=1.27)
        
        # Content for each lesson
        for lesson in u.get("lessons", []):
            content = lesson.get("content", "")
            add_paragraph(doc, f"\n{lesson.get('lesson_name', '')}", size_pt=16, bold=True, space_before=6)
            if content:
                # Split content into paragraphs
                for para in content.split("\n"):
                    if para.strip():
                        add_paragraph(doc, para.strip(), size_pt=16, first_line_indent=1.27)
            else:
                add_paragraph(doc, placeholder(), size_pt=16, first_line_indent=1.27)


def create_teaching_record(doc, cfg):
    """Create ใบบันทึกการสอน."""
    add_page_break(doc)
    add_section_title(doc, "ใบบันทึกการสอน")
    
    items = [
        "วิธีสอนและกิจกรรม",
        "สื่อการสอน",
        "บรรณานุกรม",
        "เอกสารใช้ประกอบ (เช่น ใบเนื้อหา ใบงาน แผนที่ ฯลฯ)",
        "โสตทัศนูปกรณ์/สื่อ (เช่น คอมพิวเตอร์ เครื่องฉาย LCD ฯลฯ)",
        "งานที่มอบหมาย",
        "การวัดผล",
        "บันทึกการสอน :",
    ]
    for item in items:
        add_paragraph(doc, item, size_pt=16, bold=True, space_before=6)
        add_paragraph(doc, placeholder(), size_pt=16)
    
    add_empty_lines(doc, 1)
    doc_type = cfg.get("doc_type", "เอกสารประกอบการสอน")
    add_paragraph(doc, "หมายเหตุ", size_pt=16, bold=True)
    add_paragraph(doc, "ใบบันทึกการสอนนี้ จะปรากฏท้ายใบเตรียมการสอนของแต่ละสัปดาห์", size_pt=16)
    if "คำสอน" in doc_type:
        add_paragraph(doc, "สำหรับเอกสารคำสอน ควรมีสื่อการสอน แบบทดสอบ/แบบฝึกหัด อื่น ๆ ประกอบด้วย", size_pt=16)
    else:
        add_paragraph(doc, "สำหรับเอกสารประกอบการสอน ควรมีสื่อการสอนประกอบด้วย", size_pt=16)


def create_appendix(doc, cfg):
    """Create ภาคผนวก."""
    add_page_break(doc)
    add_section_title(doc, "ภาคผนวก")
    
    doc_type = cfg.get("doc_type", "เอกสารประกอบการสอน")
    add_paragraph(doc, "หมายเหตุ", size_pt=16, bold=True)
    if "คำสอน" in doc_type:
        add_paragraph(doc, "สำหรับเอกสารคำสอน ควรมีสื่อการสอน แบบทดสอบ/แบบฝึกหัด อื่น ๆ ประกอบด้วย", size_pt=16)
    else:
        add_paragraph(doc, "สำหรับเอกสารประกอบการสอน ควรมีสื่อการสอนประกอบด้วย (หมายเหตุ: จะมีหรือไม่มีก็ได้)", size_pt=16)


def create_bibliography(doc, cfg):
    """Create บรรณานุกรม."""
    add_page_break(doc)
    add_section_title(doc, "บรรณานุกรม")
    
    add_paragraph(doc, "การเรียงบรรณานุกรมใช้หลักการเรียงตามลำดับตั้งแต่ ก-ฮ ให้เรียงรายการบรรณานุกรมภาษาไทยทั้งหมดก่อนแล้วตามด้วยภาษาอังกฤษ A-Z",
                   size_pt=16, first_line_indent=1.27)
    add_empty_lines(doc, 1)
    
    bib = cfg.get("bibliography", [])
    if bib:
        # Separate Thai and English
        thai_bib = [b for b in bib if any('\u0e00' <= c <= '\u0e7f' for c in b)]
        eng_bib = [b for b in bib if not any('\u0e00' <= c <= '\u0e7f' for c in b)]
        
        for b in sorted(thai_bib):
            add_paragraph(doc, b, size_pt=16)
        for b in sorted(eng_bib):
            add_paragraph(doc, b, size_pt=16)
    else:
        add_paragraph(doc, "ชื่อสกุลผู้แต่ง. (ปีที่พิมพ์). ชื่อหนังสือ. ชื่อเมืองที่พิมพ์: ผู้รับผิดชอบในการพิมพ์.", size_pt=16)


# ─── Main ───────────────────────────────────────────────────────────────────

def generate_document(cfg, output_path):
    """Generate the complete teaching document."""
    doc = Document()
    
    # Set default page setup
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(2.54)
    section.right_margin = Cm(2.54)
    
    # Set default font for the document
    style = doc.styles['Normal']
    font = style.font
    font.name = FONT_NAME
    font.size = Pt(16)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:cs="{FONT_NAME}" w:ascii="{FONT_NAME}" w:hAnsi="{FONT_NAME}"/>')
        rPr.insert(0, rFonts)
    else:
        rFonts.set(qn('w:cs'), FONT_NAME)
    
    # Set paragraph format
    pf = style.paragraph_format
    pf.line_spacing = 1.0
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    
    # Build document sections
    print("สร้างหน้าปก...")
    create_cover_page(doc, cfg)
    
    print("สร้างคำนำ...")
    create_preface(doc, cfg)
    
    print("สร้างสารบัญ...")
    create_toc(doc, cfg)
    
    print("สร้างข้อมูลทั่วไป...")
    create_general_info(doc, cfg)
    
    print("สร้างจุดมุ่งหมายรายวิชา...")
    create_objectives(doc, cfg)
    
    print("สร้างการพัฒนาผลการเรียนรู้...")
    create_learning_outcomes(doc, cfg)
    
    print("สร้างการแบ่งหน่วยเรียน...")
    create_unit_breakdown(doc, cfg)
    
    print("สร้างจุดประสงค์การสอน...")
    create_teaching_objectives(doc, cfg)
    
    print("สร้างกำหนดการสอน...")
    create_teaching_schedule(doc, cfg)
    
    print("สร้างการประเมินผล...")
    create_evaluation(doc, cfg)
    
    print("สร้างตารางน้ำหนักคะแนน...")
    create_score_weight_table(doc, cfg)
    
    print("สร้างทรัพยากรประกอบการเรียนการสอน...")
    create_resources(doc, cfg)
    
    print("สร้างใบเตรียมการสอน...")
    create_weekly_prep(doc, cfg)
    
    print("สร้างเนื้อหารายหน่วย...")
    create_unit_content(doc, cfg)
    
    print("สร้างใบบันทึกการสอน...")
    create_teaching_record(doc, cfg)
    
    print("สร้างภาคผนวก...")
    create_appendix(doc, cfg)
    
    print("สร้างบรรณานุกรม...")
    create_bibliography(doc, cfg)
    
    # Save
    doc.save(output_path)
    print(f"\n✅ สร้างเอกสารสำเร็จ: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate RMUTL teaching document")
    parser.add_argument("--config", required=True, help="Path to config JSON file")
    parser.add_argument("--output", required=True, help="Output .docx path")
    args = parser.parse_args()
    
    with open(args.config, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    
    generate_document(cfg, args.output)


if __name__ == "__main__":
    main()
