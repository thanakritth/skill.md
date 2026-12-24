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

### Thai distributed justification and word-boundary wrapping (DOCX / Google Docs)

When generating `.docx` reports (which also import cleanly into Google Docs) with full Thai justification, `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` (`thaiDistribute`) alone causes Word to stretch individual characters wide apart (e.g. `ล ะ ล า ย`) whenever a long unspaced Thai clause or long underscore filename wraps to the next line, and narrow table cells can still break mid-word. Use all four rules together:

1. **Alignment separation**: Set `WD_ALIGN_PARAGRAPH.THAI_JUSTIFY` on `Normal`, body paragraphs, and bullet lists (`first_line_indent = Pt(0)`). Keep Titles, Headings, captions, and narrow table cells `LEFT` (or `CENTER`/`RIGHT` for numeric IDs/counts).
2. **Font & Thai language tags**: Set `w:rFonts` (`w:ascii`, `w:hAnsi`, `w:eastAsia`, `w:cs`) to a complete Thai font (e.g., `Sarabun`) AND set `<w:lang w:val="th-TH" w:eastAsia="th-TH" w:bidi="th-TH"/>` on both `Normal` style and runs.
3. **Word-boundary hints (`U+200B`) on Thai runs only**: Tokenize contiguous Thai blocks (`[\u0E01-\u0E5B]+`) with PyThaiNLP `newmm` + domain dictionary and join with `\u200b`. Never insert `\u200b` inside English identifiers, filenames, URLs, or numbers:

```python
import re
from pythainlp.corpus.common import thai_words
from pythainlp.tokenize import Tokenizer
from pythainlp.util import dict_trie

_THAI_TOKENIZER = Tokenizer(dict_trie(set(thai_words()) | {"ผู้จัดทำ", "ร้านอาหาร"}), engine="newmm")
_THAI_RUN_RE = re.compile(r"[\u0E01-\u0E5B]+")

def insert_thai_zwsp(text: str) -> str:
    return _THAI_RUN_RE.sub(
        lambda m: m.group(0) if len(m.group(0)) <= 3 else "\u200b".join(t for t in _THAI_TOKENIZER.word_tokenize(m.group(0)) if t),
        text,
    )
```

4. **Table spacing & long tokens**: Put spaces around slashes (` / `) in slashed phrases inside narrow table cells, and keep long unbreakable filenames/URLs (`very_long_file_name.csv`) inside metadata tables, table captions, or appendices rather than mid-sentence justified Thai prose. Visually inspect every rendered page PNG after building to confirm zero stretched lines or mid-word wraps.
