---
name: word-equation
description: |
  สร้างสมการ Word Equation (OMML) ใน docx จาก LaTeX ใช้ skill นี้ทุกครั้งที่เอกสาร Word ต้องมีสมการ สูตร หรือนิพจน์ทางคณิตศาสตร์ ไม่ว่าจะง่ายหรือซับซ้อน
  Trigger เมื่อ: ผู้ใช้ต้องการสมการใน Word, "ใส่สมการ", "สูตร", "equation", "LaTeX ใน Word", "เศษส่วน", "ตัวยก ตัวห้อย", "superscript subscript ใน docx", สร้างเอกสารวิชาการที่มีสมการ, เอกสารวิศวกรรม/วิทยาศาสตร์ที่มีสูตรคำนวณ
  ไม่ต้องใช้ skill นี้ถ้าเอกสารไม่มีสมการเลย — ใช้ thai-docx หรือ docx ปกติแทน
---

# Word Equation — สมการ LaTeX ใน Word document

## Problem

python-docx ไม่มี API สร้าง Word Equation โดยตรง ทำให้สมการในเอกสารแสดงเป็นข้อความธรรมดา ไม่มีเศษส่วน ตัวยก/ตัวห้อย หรือรากที่สอง

## Solution

แปลง LaTeX → MathML (ด้วย latex2mathml) → OMML XML แล้วแทรกเข้า docx เป็น Word Equation object จริงที่ดับเบิลคลิกแก้ไขได้

## Setup

```bash
pip install latex2mathml python-docx --break-system-packages
```

## Usage

### `add_equation_to_doc(doc, latex_str)` — แทรกสมการเดียว

```python
from word_equation import add_equation_to_doc
from docx import Document

doc = Document()
add_equation_to_doc(doc, r"\frac{\Delta P}{L} = \frac{150\mu V_s}{d_p^2}")
doc.save("output.docx")
```

### `create_equation_docx(content, output_path, ...)` — สร้างเอกสารที่มีสมการ

```python
from word_equation import create_equation_docx

content = [
    {"text": "บทที่ 3 สมการพื้นฐาน", "type": "heading1"},
    {"text": "สมการ Ergun แสดงความสัมพันธ์...", "type": "indent"},
    {"text": r"\frac{\Delta P}{L} = \frac{150\mu V_s (1-\varepsilon)^2}{d_p^2 \varepsilon^3}", "type": "equation"},
    {"text": "โดยที่ ΔP คือ การตกแรงดัน...", "type": "body"},
]

create_equation_docx(content, "output.docx")
```

Paragraph types: `body`, `indent`, `heading1`, `heading2`, `heading3`, `equation`

## LaTeX ที่รองรับ

| ประเภท | LaTeX | ผลลัพธ์ |
|--------|-------|---------|
| เศษส่วน | `\frac{a}{b}` | a/b |
| ตัวห้อย | `V_s` หรือ `V_{sub}` | V subscript s |
| ตัวยก | `x^2` หรือ `x^{n+1}` | x superscript 2 |
| รากที่สอง | `\sqrt{x}` | √x |
| อักษรกรีก | `\alpha \beta \mu \varepsilon \Delta` | α β μ ε Δ |
| วงเล็บ | `\left[ ... \right]` | [...] |
| เมทริกซ์ | `\begin{matrix} a & b \\ c & d \end{matrix}` | matrix |
| หมวก/บาร์ | `\hat{x}` `\bar{x}` | x̂ x̄ |
| ซิกมา | `\sum_{i=1}^{n} x_i` | Σ |
| อินทิกรัล | `\int_{0}^{\infty} f(x) dx` | ∫ |

## Critical rules

- ข้อความ `type: "equation"` ต้องเป็น **LaTeX syntax** เสมอ
- สมการจะแสดงเป็น Word Equation object จริง — ดับเบิลคลิกแก้ไขได้ใน Word
- ใช้ร่วมกับ thai-docx ได้: ข้อความไทยใช้ thai-docx, เอกสารที่มีสมการใช้ word-equation
- ฟอนต์สมการเป็น Cambria Math (มาตรฐาน Word) ส่วนข้อความใช้ TH Sarabun New
