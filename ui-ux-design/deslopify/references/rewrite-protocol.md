# Rewrite Protocol

Use this protocol in order for every deslopify run.

## 1. Protect No-Touch Spans

Identify and preserve exactly:
- Fenced code blocks and inline code
- Raw URLs
- Markdown links (`[text](url)`) including link text and destination
- Block quotes
- Numeric values, units, dates, citations, and footnotes

## 2. First Rewrite Pass

Rewrite for natural flow and specificity while preserving meaning.

- Remove formulaic openers and pivots
- Replace puffed-up claims with concrete statements
- Vary sentence rhythm naturally
- Prefer direct verbs and plain constructions (`is`, `are`, `has`)

## 3. Pattern Audit Pass

Scan the draft against the full pattern catalog and remove residual signals.

- Prioritize `high` severity first
- Then remove `medium` severity patterns
- Clean `style` artifacts where they improve readability

## 4. Voice-Forward Pass

Add controlled personality where appropriate.

- Keep tone matched to source context
- Apply the named preset when one is requested (`technical`, `marketing`, `essay`, `team-update`)
- Allow mild opinionated cadence only when the source supports it
- Avoid sterile corporate paraphrase

## 5. Integrity Pass

Before returning output, verify:
- Protected spans are unchanged
- Facts and numbers are unchanged
- Section structure is unchanged
- No assistant artifacts remain unless explicitly requested

## 6. Return Format

Return final revised text only by default.
If requested, include diagnostics separately.
