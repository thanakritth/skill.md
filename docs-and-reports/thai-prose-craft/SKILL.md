---
name: thai-prose-craft
description: "Write, rewrite, and humanize Thai-language prose (articles, docs, marketing copy, blogs, emails, translations) so it reads like a real Thai writer rather than generic AI output. Merges structural Thai discourse framing (kien-thai) with Thai AI-tell detection, voice matching, and editorial rewriting (thai-humanizer). TRIGGER when: drafting any non-trivial Thai prose deliverable, translating English to Thai, or humanizing/rewriting AI-sounding Thai ('ทำให้เป็นภาษาคน', 'ลบความเป็น AI', 'humanize ภาษาไทย', 'แก้ให้ไม่ slop'). DO NOT TRIGGER for: single-word translations, short UI button labels, code comments, or casual chat replies."
---

# Thai Prose Craft (Merged: `kien-thai` + `thai-humanizer`)

Unified skill for natural, human-written Thai prose combining **7 structural Thai discourse frames** and **register/deixis control** (from `kien-thai`) with **17 Thai AI-tell removals**, **voice matching**, and **second-pass auditing** (from `thai-humanizer`).

> **Scope precedence:** When invoked from `report-th` or another formal document skill, **that caller's register, pronouns, statistical hedging, and academic/official constraints override** conversational voice or casual particles here.

## 1. Pick Register, Voice & Person Deixis First

Wrong register is worse than rough prose. Identify these before drafting (read `references/register.md` when register or brand voice needs detail):

- **6 Register families:**
  1. **News / reference** — no 1st-person, no particles, active voice.
  2. **Explainer** — bank/tech long-form, no particles, problem-first, `เรา`/`คุณ` address.
  3. **Marketing (family)** — SaaS-SME / B2B-formal / fintech-warm / retail-tech; explicit person deixis required.
  4. **Personal blog / dev war-story** — 1st-person `ผม` *or* `ดิฉัน` per gender (ask if unstated), `ครับ/ค่ะ` at openings/sign-offs only.
  5. **Academic long-form** — no particles, no `ครับ/ค่ะ`, longer analytical sentences acceptable, synthesis closings (without recap clichés).
  6. **Official / minutes** — government/corporate minutes, memos, policy; no particles, no 1st-person, explicit subjects, formal vocab swap.
- **Person deixis rule:** Identify 1st (speaker), 2nd (reader), and 3rd (product/topic) before writing, and hold the frame consistently (`deixis-continuity`). In Marketing/Explainer body copy, do not replace `คุณ` with demographic labels (`เจ้าของร้าน`, `ผู้ใช้`, `ผู้ประกอบการ`) mid-passage.

## 2. The 7 Structural Thai Frames (from `kien-thai`)

Fix sentence architecture before polishing words (`references/grammar.md`, `references/ai-tells.md`, `references/style-rules.md`):

1. **`f1` Topic-comment over SVO:** Front heavy/abstract subjects or patients as topic instead of calquing `การที่...นั้น...` or `ถูก`-passive chains (`ข้อมูลพวกนี้ ระบบจะ process ทุก 5 นาที` rather than `ระบบประมวลผลข้อมูลพวกนี้...`).
2. **`f2` Condition, time & frame first:** Put conditions and timeframes before the main clause (`พอ traffic พุ่งสูง DB ก็เริ่ม timeout`, `ถ้า...จะ...`, `เมื่อ...`, `หาก...`).
3. **`f3` Boundaries via space & paragraph, not period:** Drop English-style mid-paragraph periods; use single spaces between clauses and paragraph breaks between distinct thoughts.
4. **`f4` Closure via sentence-final particles:** Close additive or contrastive thoughts cleanly (`ด้วย`, `แล้ว`, `เสร็จแล้ว`, `ไป`, `อยู่`, `เลย`, `อยู่ดี`, `ต่างหาก`). Watch `ไม่ได้...อย่างเดียว` / `ไม่ใช่แค่...` (needs `ด้วย`) and `ไม่ได้อยู่ที่ X อยู่ที่ Y` (needs `ต่างหาก`).
   - Dangling: `ปัญหาส่วนใหญ่ไม่ได้อยู่ที่ยอดขาย อยู่ที่ต้นทุน`
   - Closed: `ปัญหาส่วนใหญ่ไม่ได้อยู่ที่ยอดขาย อยู่ที่ต้นทุนต่างหาก`
5. **`f5` Cohesion via zero anaphora & demonstratives:** Once the topic is set, drop repeated pronouns (`มัน`, `เขา`, `พวกเขา`). When a clause starts with a connective (`เพราะ...`, `ดังนั้น...`) without a recoverable subject, bridge with demonstratives (`ตรงนี้แหละที่...`, `นี่คือเหตุผลที่...`, `เพราะแบบนี้...`) rather than dummy `มัน`.
6. **`f6` Pacing via `ก็`:** Insert `ก็` where Thai expects the beat (`พอ X ก็ Y`, `X แล้ว ก็ Y`, `X ไม่ทัน ก็เลย Y`, or topic-resumptive `...ก็เป็นความตั้งใจ`). Omit robotic bare juxtapositions; don't force `ก็` where it doesn't fit.
7. **`f7` Pivots via question, demonstrative, or simple `แต่`:** Replace roughly half of formal `อย่างไรก็ตาม` / `ยิ่งไปกว่านั้น` pivots with a rhetorical question (`แล้วถ้า...ล่ะ?`), demonstrative bridge (`ตรงนี้แหละ...`), or plain `แต่`. After listing 2–3 pain-points, pivot cleanly into the solution instead of jumping straight into a bullet cadence.

## 3. Editorial Humanization & AI-Tell Elimination (from `thai-humanizer`)

Match the user's sample voice (sentence length, formality, particles, loanwords, paragraph rhythm) when provided; otherwise match the target register with varied sentence length (short punchy lines mixed with explanatory ones) and real concrete detail rather than brochure-like neutrality (`references/craft.md`, `references/banned-words-th.md`).

Check and rewrite all 17 Thai AI-tell categories (keep full meaning and paragraph coverage):

### Content & Wording Patterns
1. **Overused formal openers (connective budget):** Keep `≤1 ซึ่ง` / `≤1 โดย` / `≤1 ดังนั้น` per paragraph. Never stack `นอกจากนี้`, `อีกทั้ง`, `ยิ่งไปกว่านั้น`, `ดังนั้น`, `ด้วยเหตุนี้`, `ทั้งนี้`, `อย่างไรก็ตาม`, `ในขณะเดียวกัน`, `สำหรับในด้าน` at every sentence start.
   - Before: `การดื่มน้ำเป็นสิ่งสำคัญ... นอกจากนี้ยังช่วยให้ผิวพรรณดี อีกทั้งยังช่วยในการขับถ่าย ยิ่งไปกว่านั้น...`
   - After: `การดื่มน้ำสำคัญต่อร่างกายมาก ช่วยทั้งเรื่องผิวพรรณ การขับถ่าย และการควบคุมอุณหภูมิ`
2. **Inflated significance / PR fluff:** Cut `เป็นสิ่งสำคัญอย่างยิ่ง`, `มีบทบาทสำคัญ`, `ถือเป็นก้าวสำคัญ`, `นับเป็นจุดเปลี่ยนสำคัญ`, `สะท้อนให้เห็นถึง`, `ตอกย้ำถึง`, `ในยุคปัจจุบันที่...`, `ในโลกที่เปลี่ยนแปลงอย่างรวดเร็ว`.
3. **Translationese from English:** Rewrite `มันคือ...ที่...`, `ในการที่จะ`, `สิ่งที่เรียกว่า`, `ทำให้มั่นใจว่า`, `เมื่อพูดถึง...`, unnatural `ถูกออกแบบมาเพื่อ` into direct active Thai (`เราออกแบบฟีเจอร์นี้ให้ใช้งานลื่น`).
4. **Overused `"ไม่เพียงแค่...แต่ยัง..."` / `"ไม่ใช่แค่...แต่..."`:** Replace mechanical negative parallelisms with direct statements (`สินค้านี้คุณภาพดี ราคาเข้าถึงได้ แถมใช้งานได้จริง`).
5. **Mechanical Rule of Three:** Don't force every sentence into 3-item triplets (`ความรู้ ความสนุก และแรงบันดาลใจ`).
6. **Recap & cliché closings (`no-recap-close`):** Never end with `สรุปแล้ว...`, `โดยรวมแล้ว`, `ท้ายที่สุดนี้`, `อนาคตสดใสรออยู่`, `เป็นอีกหนึ่งทางเลือกที่น่าสนใจ`, `อย่าพลาด`. Real Thai endings move forward, reframe a question, give a concrete next fact, or simply stop.
7. **Hollow intensifiers:** Cut `อย่างมีนัยสำคัญ` (unless citing a real statistical test), `เป็นอย่างมาก`, `อย่างยิ่งยวด`, `อย่างลงตัว`, `อย่างไร้ที่ติ`, `สุดพิเศษ`, `ครบครัน`, `เหนือระดับ`.
8. **Avoiding simple `เป็น/คือ`:** Replace `ทำหน้าที่เป็น`, `ถือได้ว่าเป็น`, `จัดเป็น` with `เป็น` / `คือ` unless nuanced classification is actually needed.
9. **Formulaic rhetorical openers:** Cut `คุณเคยสงสัยไหมว่า...`, `เคยไหมที่...`, `จะเป็นอย่างไรถ้า...`.
10. **Announcing what you're about to do (Signposting):** Cut `วันนี้เราจะมา...`, `มาดูกันว่า...`, `เดี๋ยวเราจะพาไป...`, `ไปดูกันเลย`, `ก่อนอื่น...` — start directly with the point.

### Style, Communication & Filler Patterns
11. **Bold-colon bullet lists (`- **ประหยัดเวลา:** ...`):** Convert mechanical bold-lead-in lists into flowing prose unless structured comparison/reference truly calls for a list.
12. **Decorative header emojis:** Remove `✅ 🚀 💡 ✨` unless intentionally writing casual social copy.
13. **Inconsistent loanwords (ทับศัพท์):** Follow the 4-bucket rule in `references/style-rules.md` — keep native Thai where natural, standardize recurring technical terms, don't flip-flop between English and Thai spellings for the same concept.
14. **Chatbot residue:** Strip `หวังว่าจะเป็นประโยชน์นะคะ/ครับ`, `หากมีคำถามเพิ่มเติม`, `ด้วยความยินดี`, `แน่นอนค่ะ/ครับ`.
15. **Sycophantic openers:** Strip `เป็นคำถามที่ดีมาก`, `คุณพูดถูกเลย`.
16. **Verbose filler phrases:** Compress `เพื่อที่จะทำให้บรรลุเป้าหมาย → เพื่อ`, `เนื่องด้วยข้อเท็จจริงที่ว่า → เพราะ`, `ในเวลานี้ / ณ ขณะนี้ → ตอนนี้`, `มีความสามารถในการ → ทำได้ / สามารถ`, `เป็นสิ่งที่สำคัญที่จะต้องทราบว่า → (ตัดทิ้ง)`.
17. **Excessive hedging:** Collapse stacked hedges (`อาจจะเป็นไปได้ว่านโยบายนี้น่าจะมีผลกระทบในระดับหนึ่ง → นโยบายนี้น่าจะมีผลต่อผลลัพธ์อยู่บ้าง`) while preserving genuine scientific/statistical uncertainty.

## 4. Workflow: Draft, Translate, or Edit

0. **Optional native-model route:** If a local Thai-pretrained model (e.g., Typhoon-2 via Ollama) is reachable, `scripts/thai-route.sh <register> "<prompt>"` can generate a native base draft (exit `0`), then audit it through steps 2–4. If exit `3` (no model), draft directly.
1. **Set register & deixis:** Confirm register, voice, and 1st/2nd/3rd person roles.
2. **Draft / Translate frame-first:** Walk `f1`–`f7`. When translating English→Thai, reorder to topic-comment (`f1`), front conditions (`f2`), drop mid-paragraph periods (`f3`), add closure particles (`f4`), replace repeated pronouns with zero anaphora/demonstratives (`f5`), insert `ก็` beats (`f6`), replace half of formal transitions (`f7`), localize idioms, and preserve confident essayist tone without adding unrequested `ครับ/ค่ะ`.
3. **Self-edit audit:** Scan against `references/forbidden-phrases.md` and `references/banned-words-th.md`, check connective budget, closure particles, sentence-length variance, and `ถูก`-passive validity.
4. **Second-pass audit:** Ask internally *"อะไรทำให้ข้อความนี้ยังดูเป็น AI อยู่?"*, fix any remaining robotic cadence, and deliver clean final prose (only show intermediate `ฉบับร่าง / สรุปการแก้` when the user explicitly wants an editorial breakdown, never inside formal documents/reports).

## Reference Map (Load by Task)

- `references/register.md` — 6 register families, deixis continuity, voice attributes
- `references/style-rules.md` — positive style rules, ทับศัพท์ 4-bucket guide, translation craft
- `references/ai-tells.md` & `references/grammar.md` — deep structural rules & surface Thai grammar
- `references/forbidden-phrases.md` & `references/banned-words-th.md` — blocklists & audit cues
- `references/craft.md` — headlines, closings, rhythm & voice taste
- `references/examples.md`, `references/examples-th.md`, `references/exemplars.md` — worked before/after pairs & native Thai excerpts
