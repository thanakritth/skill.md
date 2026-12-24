# skill.md

คลังรวม **Agent Skills (`SKILL.md`)** สำหรับใช้งานกับ AI Coding Agent และโปรเจกต์บน Remote / Cloud ผ่าน GitHub โดยจัดหมวดหมู่เป็น 4 โฟลเดอร์หลักเพื่อให้เลือกคัดลอกหรือดึงไปใช้กับแต่ละโปรเจกต์ได้ทันที

---

## โครงสร้างโฟลเดอร์

```text
skill.md/
├── docs-and-reports/     # งานรายงาน เอกสารวิชาการ Word/สมการ และงานเขียนไทย-อังกฤษ (16 สกิล)
├── ui-ux-design/         # ออกแบบ UI/UX พัฒนา Frontend, Supabase และ Engineering workflow (9 ชุด)
├── video-editor-pack/    # ตัดต่อวิดีโอด้วย FFmpeg/Python พร้อมสกิลซักถามและกลั่นกรองแผน (3 สกิล)
└── slides-and-canva/     # สร้าง/แก้ไขงานออกแบบและสไลด์ผ่าน Canva และ Google Slides (17 สกิล)
```

---

## รายละเอียดแต่ละหมวดหมู่

### 1. [`docs-and-reports/`](./docs-and-reports/) — รายงาน เอกสาร และงานเขียน (16 สกิล)

รวมสกิลสำหรับการเขียนรายงานวิชาการ/โครงงาน การจัดรูปแบบเอกสาร Word ภาษาไทยให้ตัดบรรทัดถูกต้อง การใส่สมการคณิตศาสตร์ และการขัดเกลาภาษาให้เป็นธรรมชาติ

| สกิล | รายละเอียด |
| :--- | :--- |
| `academic-paper-writer` | ร่างและปรับปรุงบทความวิจัย เปเปอร์ หรือ literature review สำหรับตีพิมพ์ในวารสารหรือการประชุมวิชาการระดับนานาชาติ |
| `business-case-th` | เขียน Business Case ภาษาไทยแบบโน้มน้าวใจเพื่อขออนุมัติงบประมาณหรือโครงการ |
| `citation-formatter-th` | จัดรูปแบบรายการอ้างอิงและ citation เช่น APA, MLA, Chicago |
| `humanizer` | ปรับข้อความภาษาอังกฤษที่ดูเป็น AI ให้เป็นธรรมชาติเหมือนคนเขียนจริง |
| `kien-thai` | เขียนและรีไรต์งานเขียนภาษาไทย (บทความ เอกสารเทคนิค README อีเมล) ให้อ่านลื่น ไม่แข็งหรือแปลตรงตัว |
| `meeting-minutes-th` | สรุปรายงานการประชุมภาษาไทย พร้อมระบุ action items, ผู้รับผิดชอบ (owner) และกำหนดส่ง (deadline) |
| `paper-summary-th` | สรุปงานวิจัย/เปเปอร์เป็นภาษาไทย แยกส่วน abstract, วิธีวิจัย, ผลการทดลอง และข้อจำกัด |
| `project-management-th` | วางแผน ติดตาม และตรวจสอบงานโปรเจกต์ภาษาไทย/สองภาษา (Capstone, โครงงาน, แข่งขัน) รวมถึง Tracker, Risk, Decision Log และ Retrospective |
| `report-en` | สร้างหรือแก้ไขรายงานภาษาอังกฤษเชิงวิชาการ/โครงงาน/เทคนิค จากไฟล์ ผลลัพธ์ และ rubric พร้อมจัด layout Word/PDF |
| `report-th` | สร้างหรือแก้ไขรายงานภาษาไทยจากไฟล์ ผลการทำงาน และ rubric รวมถึงหลักฐาน ภาพหน้าจอ ลิงก์ และ layout Word/PDF |
| `report-writer-th` | เขียนรายงานภาษาไทยที่มีโครงสร้างตามมาตรฐานสำหรับงานนักศึกษาและงานทั่วไป |
| `teaching-doc-formatter-RMUTL` | สร้างเอกสารประกอบการสอน/เอกสารคำสอน (`.docx`) ตามโครงสร้างมาตรฐานของ มทร.ล้านนา |
| `thai-docx` | สร้างไฟล์ Word (`.docx`) ที่ภาษาไทยเขียนเต็มบรรทัดและตัดบรรทัดได้ถูกต้องทั้งไทยล้วนและไทย-อังกฤษผสม |
| `thai-humanizer` | ลบร่องรอยการเขียนแบบ AI ออกจากข้อความภาษาไทย เช่น คำฟุ่มเฟือย คำเชื่อมเกินจำเป็น และโครงสร้างประโยคซ้ำ |
| `thai-prose-craft` | ชุดคู่มือและสคริปต์ควบคุมคุณภาพงานเขียนภาษาไทย (กฎไวยากรณ์ คำต้องห้าม และระดับภาษา) |
| `word-equation` | สร้างสมการ Word Equation (OMML) ในไฟล์ `.docx` จากไวยากรณ์ LaTeX |

---

### 2. [`ui-ux-design/`](./ui-ux-design/) — UI/UX Design, Frontend, Backend และ Engineering (9 ชุด)

รวมสกิลสำหรับออกแบบส่วนติดต่อผู้ใช้ สร้างเว็บแอป/คอมโพเนนต์ จัดการฐานข้อมูล Supabase รวมถึงแนวทาง Engineering และการระดมสมองก่อนลงมือทำ

| สกิล / ชุดสกิล | รายละเอียด |
| :--- | :--- |
| `ui-design-studio` | ชุดออกแบบ UI/UX แบบครบวงจร รวม 6 โมดูลย่อย (`hallmark`, `unslop`, `ui-ux-pro-max`, `interface-kit`, `ui-styling`, `frontend-design`) พร้อมฐานข้อมูลสไตล์ พาเลตต์สี ฟอนต์ และ UX guidelines |
| `frontend-design` | แนวทางออกแบบ visual identity, typography และ layout ที่โดดเด่น ไม่ดูเป็นเทมเพลตสำเร็จรูป |
| `frontend-app-builder` | เครื่องมือสร้าง HTML artifacts แบบหลายคอมโพเนนต์ด้วย React, Tailwind CSS และ shadcn/ui |
| `deslopify` | ปรับข้อความและ copy ที่อ่านดูเป็น AI ให้กระชับและเป็นธรรมชาติ โดยคงโครงสร้าง Markdown, ลิงก์, โค้ด และตัวเลขไว้ครบ |
| `brainstorming` | สกิลระดมสมองและตีโจทย์ให้ชัดก่อนเริ่มออกแบบหรือสร้างฟีเจอร์ใหม่ |
| `sync-develop` | ซิงก์ branch ปัจจุบันเข้ากับ `origin/develop` อย่างปลอดภัยโดยไม่ทำให้งานที่ยังไม่ commit สูญหาย |
| `supabase` | คู่มือทำงานกับ Supabase ทั้ง Database, Auth, Edge Functions, Realtime, Storage, RLS และ CLI/MCP |
| `supabase-postgres-best-practices` | แนวทางปฏิบัติที่ดีสำหรับ Postgres (schema, migration, RLS, index, query optimization และ troubleshooting) |
| `9arm-skills/` | รวมสกิลด้านวิศวกรรมและ productivity จาก [thananon/9arm-skills](https://github.com/thananon/9arm-skills) (`engineering/`, `productivity/`, `misc/`) |

---

### 3. [`video-editor-pack/`](./video-editor-pack/) — ตัดต่อวิดีโอและกลั่นกรองแผน (3 สกิล)

รวมสกิลตัดต่อวิดีโอบนเครื่องทั้งชุดพร้อมสกิลสำหรับซักถามและตรวจสอบแผนก่อนลงมือทำจริง

| สกิล | รายละเอียด |
| :--- | :--- |
| `video-editor` | ตัด ทริม รวมคลิป ปรับสัดส่วน (16:9 เป็น 9:16 สำหรับ Shorts/TikTok) ลบช่วงเงียบ (dead air) แยกเสียง และฝังซับไตเติลด้วย FFmpeg, `auto-editor` และ Python (ครบทั้ง `SKILL.md`, `references/`, `scripts/`) |
| `grill-me` | สัมภาษณ์และตั้งคำถามเจาะลึกแบบไม่ปรานีเพื่อขัดเกลาแผนหรือดีไซน์ให้รัดกุม (จาก [mattpocock/skills](https://github.com/mattpocock/skills)) |
| `grilling` | เครื่องยนต์หลักสำหรับซักถามและ stress-test แผน การตัดสินใจ หรือไอเดีย (dependency ของ `grill-me`) |

---

### 4. [`slides-and-canva/`](./slides-and-canva/) — สไลด์ งานออกแบบ Canva และ Copywriting (17 สกิล)

รวมสกิลสำหรับจัดการงานออกแบบและพรีเซนเทชันบน Canva, Google Slides และสกิลขัดเกลาข้อความสำหรับใส่ในสไลด์

| สกิล | รายละเอียด |
| :--- | :--- |
| `canva-agent-guide` | คู่มือเริ่มต้นสำหรับงาน Canva และช่วยเลือกเครื่องมือ/สกิลที่เหมาะกับงาน |
| `canva-autofill` | กรอกข้อมูลจากโครงสร้างตารางหรือ JSON ลงใน Canva Brand Template อัตโนมัติ |
| `canva-brand-check` | ตรวจสอบงานออกแบบใน Canva เทียบกับ Brand Kit (สี ฟอนต์ โลโก้ และน้ำเสียง) |
| `canva-bulk-create` | สร้างงานออกแบบหลายชิ้นพร้อมกันจากไฟล์ CSV/ตาราง โดยสร้าง 1 ดีไซน์ต่อ 1 แถว |
| `canva-cli` | ใช้งาน Canva CLI (`canva api`) สำหรับทำงานกับไฟล์ในเครื่อง สคริปต์ และ REST API |
| `canva-create-flyer` | สร้างใบปลิว/โปสเตอร์หน้าเดียวใน Canva พร้อมตรวจทานวันที่ ราคา และช่องทางติดต่อ |
| `canva-design-feedback` | รีวิวงานออกแบบใน Canva (hierarchy, copy, layout, contrast และ accessibility) |
| `canva-edit-design` | แก้ไขข้อความ รูปภาพ วิดีโอ ฟอร์แมต และจัดตำแหน่งองค์ประกอบในดีไซน์ที่มีอยู่ |
| `canva-implement-feedback` | อ่านคอมเมนต์จากผู้รีวิวบน Canva แล้วนำมาปรับแก้ลงในดีไซน์โดยตรง |
| `canva-instagram-post` | สร้างโพสต์ Instagram, Story หรือ Carousel ใน Canva |
| `canva-product-ad` | สร้างโฆษณาสินค้าใน Canva จากภาพสินค้าจริงและข้อมูลสินค้า |
| `canva-resize-for-social-media` | ปรับขนาดงานออกแบบสำหรับ TikTok, Instagram, LinkedIn, Facebook, YouTube, Pinterest และ X |
| `canva-social-media-campaign` | สร้างชุดสื่อแคมเปญโซเชียลที่สอดคล้องกันหลายรูปแบบใน Canva |
| `canva-template-autofill-setup` | ตั้งค่าดีไซน์ใน Canva ให้เป็นเทมเพลตพร้อมแท็กฟิลด์สำหรับ autofill ซ้ำได้ |
| `canva-thumbnail-maker` | สร้างภาพปก YouTube (thumbnail) แบบแก้ไขได้ใน Canva จากวิดีโอหรือภาพนิ่ง |
| `gslides` | อ่าน สร้าง และแก้ไขงานนำเสนอใน Google Slides |
| `deslopify` | ขัดเกลาข้อความและหัวข้อบนสไลด์ให้กระชับ อ่านเป็นธรรมชาติ และไม่ดูเป็นข้อความจาก AI |

---

## วิธีนำไปใช้งาน

### ใช้งานแบบ Clone ทั้งคลัง
```bash
git clone https://github.com/thanakritth/skill.md.git
```

### คัดลอกเฉพาะหมวดหมู่ที่ต้องการเข้าโปรเจกต์
คัดลอกโฟลเดอร์สกิลจากหมวดที่ต้องการไปวางในไดเรกทอรีสกิลของเครื่องมือที่คุณใช้ เช่น:
- **Project-level:** `.agents/skills/` หรือ `.claude/skills/`
- **Global (Antigravity / Gemini):** `~/.gemini/config/skills/`

ตัวอย่างบน Linux / macOS:
```bash
cp -r skill.md/video-editor-pack/* .agents/skills/
```

ตัวอย่างบน Windows (PowerShell):
```powershell
Copy-Item -Path ".\skill.md\docs-and-reports\*" -Destination ".\.agents\skills\" -Recurse -Force
```

> **หมายเหตุ:** สกิลใน `slides-and-canva/` และ `ui-ux-design/supabase*` ต้องเชื่อมต่อ MCP server หรือ Plugin ของบริการนั้น ๆ ใน environment ที่ใช้งานเพื่อให้เรียก API ได้ครบถ้วน ส่วน `video-editor` ต้องมี `ffmpeg` (และ `auto-editor` หากใช้ฟังก์ชันตัดช่วงเงียบ) ติดตั้งในเครื่อง

---

## การอัปเดตสกิลขึ้น GitHub

```bash
git add .
git commit -m "Update skills"
git push
```
