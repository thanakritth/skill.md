---
name: report-en
description: "Create or revise English academic, project and technical reports from files, results and rubrics. Use for English report requests, including Thai-language requests for an English deliverable, and follow-up corrections to report voice, evidence, screenshots, links or Word/PDF layout."
---

# English reports

Produce an English report in the actual author's voice, supported by traceable evidence and checked in its final format. Conversation with the user may remain in Thai. For a Thai report, use `report-th`; for bilingual output, preserve one fact base and render each language deliberately.

This skill combines report structure, document authoring, PDF verification, citation practice and prose editing. The core requirements below stand alone. Read [evidence and delivery](references/evidence-and-delivery.md) when gathering results, screenshots, links or producing files. Read [sources and adaptations](references/sources-and-adaptations.md) only when maintaining the skill or checking its provenance.

## Establish the submission

- Inspect the relevant project files, rubric, supplied template and repository instructions before drafting. Find the actual release and executed results; an old scaffold README is not the current project status.
- Infer the intended reader, language, group or individual authorship and output format from the request and files. Ask only for information that materially changes the report. Continue independent work while awaiting it.
- Map assessable requirements to sections and evidence. Apply page limits, reference style and appendices as specified; do not carry the earlier course's page count or technology choices into unrelated reports.
- If names or IDs are missing, ask once. When the user elects to fill them later, reserve those fields and continue. Do not infer identities or completed individual contributions from assigned roles.

## Hold the author's viewpoint

- For a group project, default to **we / our** for the authors' actions and decisions. For individual work, use **I / my** when appropriate. Follow an explicit institutional requirement for impersonal prose instead.
- Distinguish the authors, the assessor and the application's end user. A sentence about an operator or participant can legitimately use a third-person noun; do not replace every occurrence of “user,” “they” or “their” mechanically.
- Remove an assistant or outside-reviewer viewpoint: “the project owner requested,” “the group should complete,” “the user asked me,” “retrieved for report preparation,” or chat instructions inside a submitted report. Rewrite supported facts in the author's voice. Keep unresolved facts honest rather than converting them into completed work.
- Author voice does not establish personal authorship of every implementation step. Preserve real collaborators, source attribution and required AI-assistance disclosures. Never claim work was entirely manual, certify a member's competence without evidence, or promise an AI-detector outcome.
- Put editing notes, missing-field reminders and the assistant's tool limitations in the handoff message or working notes. When a missing result affects the conclusions or rubric, explain the actual limitation within the report in the authors' voice.

## Write analysis rather than a checklist

Build the structure around the assignment: problem and purpose; data or source materials; method; measured results and fair comparisons; interpretation; implementation or application where relevant; limitations; conclusion and references. Include contribution, prompt and extended-test records when required.

Each important finding needs a source, units, relevant sample or period, comparison and practical implication. Keep measured results separate from proposed improvements. Explain an observed pattern without turning association into causation. For ML reports, distinguish validation from test data, disclose a previously inspected test set, and do not call R-squared a percentage accuracy.

Use direct academic English and established technical vocabulary. Explain a term once, then use it consistently. Edit conspicuous puffery, unsupported superlatives, stock contrasts, vague authorities and repetitive cadence. Preserve meaningful qualifications and the user's useful wording. Do not add slang, typos or false experience to imitate a person.

## Audit and deliver

1. Read the whole report, including cover, captions, tables, appendices and metadata. Check both author viewpoint and evidence; a clean word scan alone is insufficient.
2. Optionally run `scripts/audit_report.py REPORT --language en --author group`. It flags review candidates; it neither proves factual accuracy nor predicts AI detection. Review legitimate quotations, references, forms and disclosure sections in context.
3. For substantial style edits, use the available `deslopify` skill. For DOCX use `documents` (reusing its `template-distill.md`/`template-create.md`, `heading_audit.py`, `section_audit.py`, `style_lint.py`, `a11y_audit.py`, `privacy_scrub.py`, `render_and_diff.py`, and `google_docs_title_sanitize.py` utilities; outside a Codex container, skip Codex-only preflight such as `mark_artifact_operation_started.mjs` and `/mnt/data/`). For PDF use `pdf`; for native Google Docs use the relevant Google Drive skill and its current import workflow.
4. Re-render after changes and inspect every final page. Check captions, table continuation, hyperlinks, equations and page limits. Report an unresolved rendering limitation explicitly; do not claim visual verification that did not occur.
5. Deliver the requested files with concise links and the material remaining limitations. Include captured screenshots inline when requested. Keep the original version recoverable during revisions. File creation does not authorize external publication or submission.
