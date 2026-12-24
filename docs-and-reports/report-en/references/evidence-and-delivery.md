# Evidence and delivery

Use this reference when the report requires results, live application evidence, source links or an exported document. It supplements the author-voice rules in SKILL.md.

## Establish what the evidence supports

Build a small working ledger before writing substantive results:

| Requirement or claim | Owning source | Version and date | Observed result | Report location or gap |
| --- | --- | --- | --- | --- |

The ledger is working material, not a mandatory report appendix. Inspect actual data, executed outputs, saved metrics and release records. Separate current artifacts from scaffolds, earlier experiments and proposed work. Where useful, reconcile dataset fingerprints, model hashes, split sizes and model settings. Do not retrain merely to fill a report if the task does not authorize it or project instructions require another environment.

Report comparisons on the same evaluation population. Preserve units, sample sizes, timing and the distinction between held-out, validation, repeated-test and live-operation evidence. Application tests verify software behaviour; prediction logs without true outcomes do not establish accuracy. Do not assign a test pass to a case whose actual result was never observed.

If a required result is unavailable, continue with supported sections and state the actual gap. Do not manufacture completed contributions, prompt history, monitoring observations, participant names or student IDs. Approved blank identity fields are acceptable; avoid scattering unnecessary editing instructions through the body.

## Links and references

- Include the destinations required by this assignment: source repository, current notebook or training route, deployed application, data source or approved distribution route, and relevant evidence. GitHub, Colab and Streamlit are examples, not requirements for every report.
- Link the notebook that reproduces the deployed model. Label historical notebooks and scores clearly. Record a revision or release when mutable links could make results ambiguous.
- Prefer canonical usable URLs without tracking parameters. Do not remove signed-access parameters needed for a resource to work. Separate access needed for reading from access needed to execute or edit.
- Check links using the available connector or browser when access matters. Finding a URL in a file is not evidence that it works. A public repository does not imply that its dataset or private Drive folder is available to an assessor.
- Cite the page or artifact that supports the associated claim. Preserve verified author, title, date and publication details; never invent a DOI or fill bibliographic gaps by guessing. Apply the requested style consistently to in-text citations and the reference list. Use citation-formatter-th for APA/MLA/Chicago work when it is available and appropriate, including for English references.

## Actual screenshots and monitoring

1. Use an existing authorized browser tab or the appropriate connector. Read the actual controls and current page before acting. A loading page is not a successful deployment check.
2. Run a representative case using non-sensitive inputs. Wait for the displayed result to settle; do not photograph an old prediction after changing inputs but before the new calculation completes.
3. Capture the real interface with enough context to identify the application, inputs and output. Keep an unaltered original. When an iframe or internal scroll region prevents a complete capture, use labelled upper and lower views of the same case. Do not fabricate or reconstruct a successful screenshot.
4. If tests are required, include relevant boundary or invalid cases and observed outcomes. Compare a saved-model reference only when the matching model and input values are known, accounting for display rounding.
5. Record case ID, observation time and timezone, application URL, available release reference, exact inputs, expected behaviour, actual result, units, status and screenshot filename. Leave true outcomes empty when unknown. A manual log can demonstrate basic monitoring; do not describe it as automatic persistent logging.
6. Explain one meaningful review trigger based on the system and available outcomes. Label proposed thresholds as proposed; do not present them as established requirements or exercised controls.

If the application is unavailable, make a bounded appropriate retry and report the observed state. Do not redeploy, change sharing permissions, purchase services or repair unrelated production systems solely to improve report evidence without authorization. Once working access is supplied, replace stale availability statements with the new verified observation.

## Prompts and AI assistance

Follow the rubric's disclosure requirements and the actual assistance used. Place required prompt records in an appropriate appendix rather than inserting assistant boilerplate into the report body. For each supported record, provide the stage, actual prompt or clearly labelled faithful summary, use of the output, verification and corrections, and an evidence pointer. A missing original prompt must not become an invented quotation. Identity and role assignment do not establish who authored or understood the code.

Removing stock wording and correcting pronouns is an editing task. It does not justify concealing required disclosure or claiming entirely unaided authorship. No language scan can certify that a report is human-written or will pass a detector.

## Produce and verify the files

- Preserve an existing template and the requested structure. For a new document, select a design through the current documents skill workflow when available. Use the rubric or supplied template for paper size, fonts, margins, reference style and page budget; do not impose the old project's layout.
- Use the runtime and authoring tools required by the active artifact skills. Read their current operation-marker, renderer and import instructions rather than guessing a command or installing a system-wide dependency unnecessarily.
- Use clear title and heading styles, readable prose, captions with units and sources, and tables only where they support comparisons or structured records. Avoid decorative rules inherited under a title. Preserve legible type rather than shrinking text to force a page count.
- Scientific charts should come from the actual data or saved experiment output using ordinary plotting tools. Inspect equations as rendered; use a reliable editable math or rendered equation path as appropriate. Do not substitute an illustrative graphic for measured evidence.
- For Thai, confirm the chosen font covers Thai glyphs and inspect vowels, tone marks, line wrapping and PDF text selection. For English, inspect word wrapping, abbreviations and technical identifiers. Check that translations preserve numbers, units, conditions and uncertainty.
- Render the actual final DOCX/PDF and inspect all pages. Check clipping, overlaps, captions, page breaks, repeating table headers, page numbering and working hyperlinks. Re-render after edits. Text extraction supports content checks but does not replace visual inspection.
- For requested native Google Docs, follow the current documents and Google Drive workflow, including local document verification and import where required. Do not silently substitute a local file for a native document.
- Preserve the previous revision. Deliver only requested final files and useful supporting evidence, with material pending items described separately. Do not expose private working paths, credentials or account data in the report. Do not publish or submit externally unless the user has authorized that action.

### Windows Word COM & DOCX Worksheet QA Safeguards

When LibreOffice is unavailable on Windows and Microsoft Word COM is used to export `.docx` to `.pdf`:
1. Copy the `.docx` to a non-hidden temp file inside `tmp/` before calling `$wordApp.Documents.Open($tmpCopy, $false, $true)` (ReadOnly), update fields and `Repaginate()` before `ExportAsFixedFormat(..., 17)`.
2. Record `$initialDocs = $wordApp.Documents.Count` before opening and only call `$wordApp.Quit(0)` when `$initialDocs -eq 0`, releasing COM objects in `try/finally` via `[Runtime.InteropServices.Marshal]::FinalReleaseComObject(...)` (clean only headless zombie `WINWORD` with `MainWindowHandle -eq 0`).
3. Keep figures and captions paired (`keep_with_next = True` on image paragraph, `keep_together = True` on caption) instead of hard-coded page breaks, and validate edited `.docx` packages with `zipfile.ZipFile.testzip() is None`.
4. When updating red-answer lab worksheets in place, assert that non-red prompt/table text remains identical (`non_red_text(source) == non_red_text(output)`) and that no unintended Thai characters or fabricated phrases enter English answers.
