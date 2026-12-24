#!/usr/bin/env python3
"""
word_equation.py — แทรกสมการ LaTeX เป็น Word Equation (OMML) ใน docx

วิธีใช้:
  1. LaTeX → MathML (ด้วย latex2mathml)
  2. MathML → OMML (ด้วย converter ของเราเอง)
  3. แทรก OMML เข้า docx paragraph
"""

import re
from lxml import etree
import latex2mathml.converter
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

# Namespace
OMML = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
MATHML = "http://www.w3.org/1998/Math/MathML"


def _mtag(local):
    return f"{{{MATHML}}}{local}"


def _omml(local):
    return qn(f"m:{local}")


def _make_run(text, italic=False, bold=False):
    """สร้าง OMML run element"""
    r = etree.Element(_omml("r"))
    # run properties
    rpr = etree.SubElement(r, _omml("rPr"))
    sty = etree.SubElement(rpr, _omml("sty"))
    if italic and bold:
        sty.set(_omml("val"), "bi")
    elif italic:
        sty.set(_omml("val"), "i")
    elif bold:
        sty.set(_omml("val"), "b")
    else:
        sty.set(_omml("val"), "p")
    t = etree.SubElement(r, _omml("t"))
    t.text = text or ""
    t.set(qn("xml:space"), "preserve")
    return r


def _convert_node(node):
    """แปลง MathML node เป็น list ของ OMML elements (recursive)"""
    tag = etree.QName(node.tag).localname if isinstance(node.tag, str) else ""
    results = []

    if tag == "math":
        for child in node:
            results.extend(_convert_node(child))

    elif tag == "mrow":
        for child in node:
            results.extend(_convert_node(child))

    elif tag == "mi":
        # identifier — usually italic
        text = (node.text or "").strip()
        # Greek letters and single latin letters: italic; multi-char: normal
        italic = len(text) == 1 and text.isalpha()
        results.append(_make_run(text, italic=italic))

    elif tag == "mn":
        text = (node.text or "").strip()
        results.append(_make_run(text))

    elif tag == "mo":
        text = (node.text or "").strip()
        results.append(_make_run(text))

    elif tag == "mtext":
        text = (node.text or "").strip()
        results.append(_make_run(text))

    elif tag == "mfrac":
        children = list(node)
        if len(children) >= 2:
            f = etree.Element(_omml("f"))
            fpr = etree.SubElement(f, _omml("fPr"))
            num = etree.SubElement(f, _omml("num"))
            den = etree.SubElement(f, _omml("den"))
            for el in _convert_node(children[0]):
                num.append(el)
            for el in _convert_node(children[1]):
                den.append(el)
            results.append(f)

    elif tag == "msub":
        children = list(node)
        if len(children) >= 2:
            ssub = etree.Element(_omml("sSub"))
            e = etree.SubElement(ssub, _omml("e"))
            sub = etree.SubElement(ssub, _omml("sub"))
            for el in _convert_node(children[0]):
                e.append(el)
            for el in _convert_node(children[1]):
                sub.append(el)
            results.append(ssub)

    elif tag == "msup":
        children = list(node)
        if len(children) >= 2:
            ssup = etree.Element(_omml("sSup"))
            e = etree.SubElement(ssup, _omml("e"))
            sup = etree.SubElement(ssup, _omml("sup"))
            for el in _convert_node(children[0]):
                e.append(el)
            for el in _convert_node(children[1]):
                sup.append(el)
            results.append(ssup)

    elif tag == "msubsup":
        children = list(node)
        if len(children) >= 3:
            ssubsup = etree.Element(_omml("sSubSup"))
            e = etree.SubElement(ssubsup, _omml("e"))
            sub = etree.SubElement(ssubsup, _omml("sub"))
            sup = etree.SubElement(ssubsup, _omml("sup"))
            for el in _convert_node(children[0]):
                e.append(el)
            for el in _convert_node(children[1]):
                sub.append(el)
            for el in _convert_node(children[2]):
                sup.append(el)
            results.append(ssubsup)

    elif tag == "msqrt":
        rad = etree.Element(_omml("rad"))
        radPr = etree.SubElement(rad, _omml("radPr"))
        degHide = etree.SubElement(radPr, _omml("degHide"))
        degHide.set(_omml("val"), "1")
        deg = etree.SubElement(rad, _omml("deg"))
        e = etree.SubElement(rad, _omml("e"))
        for child in node:
            for el in _convert_node(child):
                e.append(el)
        results.append(rad)

    elif tag == "mroot":
        children = list(node)
        rad = etree.Element(_omml("rad"))
        radPr = etree.SubElement(rad, _omml("radPr"))
        deg = etree.SubElement(rad, _omml("deg"))
        e = etree.SubElement(rad, _omml("e"))
        if len(children) >= 1:
            for el in _convert_node(children[0]):
                e.append(el)
        if len(children) >= 2:
            for el in _convert_node(children[1]):
                deg.append(el)
        results.append(rad)

    elif tag == "mover":
        children = list(node)
        if len(children) >= 2:
            # Check if it's an accent (hat, bar, etc.)
            acc = etree.Element(_omml("acc"))
            accPr = etree.SubElement(acc, _omml("accPr"))
            # Get accent character
            accent_node = children[1]
            accent_text = (accent_node.text or "").strip() if accent_node.text else "\u0302"
            chr_el = etree.SubElement(accPr, _omml("chr"))
            chr_el.set(_omml("val"), accent_text)
            e = etree.SubElement(acc, _omml("e"))
            for el in _convert_node(children[0]):
                e.append(el)
            results.append(acc)

    elif tag == "munder":
        children = list(node)
        if len(children) >= 2:
            # Treat as groupChr (underbrace etc.) or limLow
            limLow = etree.Element(_omml("limLow"))
            e = etree.SubElement(limLow, _omml("e"))
            lim = etree.SubElement(limLow, _omml("lim"))
            for el in _convert_node(children[0]):
                e.append(el)
            for el in _convert_node(children[1]):
                lim.append(el)
            results.append(limLow)

    elif tag == "munderover":
        children = list(node)
        if len(children) >= 3:
            # nary-like (sum, integral with limits)
            base_text = ""
            if children[0].text:
                base_text = children[0].text.strip()
            
            # Check if it's a big operator
            if base_text in ("∑", "∫", "∏", "⋃", "⋂"):
                nary = etree.Element(_omml("nary"))
                naryPr = etree.SubElement(nary, _omml("naryPr"))
                chr_el = etree.SubElement(naryPr, _omml("chr"))
                chr_el.set(_omml("val"), base_text)
                sub = etree.SubElement(nary, _omml("sub"))
                sup = etree.SubElement(nary, _omml("sup"))
                e = etree.SubElement(nary, _omml("e"))
                for el in _convert_node(children[1]):
                    sub.append(el)
                for el in _convert_node(children[2]):
                    sup.append(el)
                results.append(nary)
            else:
                # Generic limUpp/limLow combo — simplify
                for child in node:
                    results.extend(_convert_node(child))

    elif tag == "mtable":
        # Matrix/table → m:m (matrix)
        m = etree.Element(_omml("m"))
        mPr = etree.SubElement(m, _omml("mPr"))
        for row_node in node:
            if etree.QName(row_node.tag).localname == "mtr":
                mr = etree.SubElement(m, _omml("mr"))
                for cell_node in row_node:
                    if etree.QName(cell_node.tag).localname == "mtd":
                        e = etree.SubElement(mr, _omml("e"))
                        for child in cell_node:
                            for el in _convert_node(child):
                                e.append(el)
        results.append(m)

    elif tag == "mfenced" or (
        node.get("stretchy") == "true" and node.get("fence") == "true"
    ):
        # Delimiters
        open_char = node.get("open", "(")
        close_char = node.get("close", ")")
        d = etree.Element(_omml("d"))
        dPr = etree.SubElement(d, _omml("dPr"))
        if open_char != "(":
            begChr = etree.SubElement(dPr, _omml("begChr"))
            begChr.set(_omml("val"), open_char)
        if close_char != ")":
            endChr = etree.SubElement(dPr, _omml("endChr"))
            endChr.set(_omml("val"), close_char)
        e = etree.SubElement(d, _omml("e"))
        for child in node:
            for el in _convert_node(child):
                e.append(el)
        results.append(d)

    else:
        # Fallback: process children or text
        if node.text and node.text.strip():
            results.append(_make_run(node.text.strip()))
        for child in node:
            results.extend(_convert_node(child))
        if node.tail and node.tail.strip():
            results.append(_make_run(node.tail.strip()))

    return results


def _handle_delimiters(mathml_tree):
    """
    latex2mathml ใช้ <mo stretchy="true" fence="true"> แทน <mfenced>
    ฟังก์ชันนี้จัดกลุ่ม delimiter pairs ให้เป็น OMML <m:d>
    """
    # This is handled in _convert_node via fence detection
    pass


def latex_to_omml(latex_str: str) -> etree._Element:
    """แปลง LaTeX string เป็น OMML element พร้อมแทรกใน docx"""
    # Clean up LaTeX
    latex_str = latex_str.strip()
    if latex_str.startswith("$"):
        latex_str = latex_str.strip("$")

    # LaTeX → MathML
    mathml_str = latex2mathml.converter.convert(latex_str)
    mathml_tree = etree.fromstring(mathml_str.encode())

    # MathML → OMML
    omath_para = etree.Element(_omml("oMathPara"))
    omath = etree.SubElement(omath_para, _omml("oMath"))

    elements = _convert_node(mathml_tree)
    for el in elements:
        omath.append(el)

    return omath_para


def add_equation_to_doc(doc, latex_str: str, font_name: str = "Cambria Math"):
    """เพิ่มสมการ LaTeX เป็น Word Equation ใน document"""
    omath_para = latex_to_omml(latex_str)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p._element.append(omath_para)
    return p


def create_equation_docx(
    content: list[dict],
    output_path: str,
    font_name: str = "TH Sarabun New",
    font_size: int = 14,
    page_size: str = "A4",
    margins: dict = None,
    line_spacing: float = 1.5,
):
    """
    สร้าง Word document ที่มีสมการ

    content: list ของ dict แต่ละตัวมี:
        - text: ข้อความหรือ LaTeX
        - type: "body" | "heading1" | "heading2" | "heading3" | "indent" | "equation"
    """
    doc = Document()

    # Default font
    style = doc.styles["Normal"]
    style.font.name = font_name
    style.font.size = Pt(font_size)

    # Heading styles
    for level, size in [(1, 18), (2, 16), (3, 15)]:
        hstyle = doc.styles[f"Heading {level}"]
        hstyle.font.name = font_name
        hstyle.font.size = Pt(size)
        hstyle.font.bold = True

    # Page setup
    section = doc.sections[0]
    if page_size == "A4":
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)

    m = margins or {}
    section.top_margin = Cm(m.get("top", 2.54))
    section.bottom_margin = Cm(m.get("bottom", 2.54))
    section.left_margin = Cm(m.get("left", 2.54))
    section.right_margin = Cm(m.get("right", 2.54))

    # Content
    for item in content:
        text = item["text"]
        ptype = item.get("type", "body")

        if ptype == "equation":
            add_equation_to_doc(doc, text, font_name="Cambria Math")

        elif ptype == "body":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = line_spacing
            p.paragraph_format.space_after = Pt(6)
            run = p.add_run(text)
            run.font.name = font_name
            run.font.size = Pt(font_size)

        elif ptype == "indent":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = line_spacing
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.first_line_indent = Cm(1.27)
            run = p.add_run(text)
            run.font.name = font_name
            run.font.size = Pt(font_size)

        elif ptype.startswith("heading"):
            level = int(ptype.replace("heading", "") or "1")
            level = min(max(level, 1), 3)
            p = doc.add_heading(text, level=level)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = font_name

    doc.save(output_path)
    return output_path


if __name__ == "__main__":
    import sys
    # Quick test
    doc = Document()
    latex = r"\frac{\Delta P}{L} = \frac{150\mu V_s (1-\varepsilon)^2}{d_p^2 \varepsilon^3} + \frac{1.75\rho V_s^2 (1-\varepsilon)}{d_p \varepsilon^3}"
    add_equation_to_doc(doc, latex)
    out = sys.argv[1] if len(sys.argv) > 1 else "test_eq.docx"
    doc.save(out)
    print(f"✅ Created {out}")
