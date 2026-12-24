# Voice Mode

Deslopify uses a voice-forward default with strict factual preservation.

## Allowed

- Natural rhythm changes (short + long sentence mix)
- More concrete diction
- Mild personality when context allows
- Cleaner transitions and tighter paragraph endings

## Forbidden

- New facts, invented examples, or fabricated sources
- Tone drift that changes audience fit
- Structural rewrites that alter section intent
- Overcorrection into slang, sarcasm, or theatrical prose

## Domain Guardrails

- Technical docs: prioritize clarity and precision over personality
- Marketing copy: remove hype padding but keep persuasive intent
- Essays/blogs: allow more cadence variation while preserving argument

## Explicit Presets

### `technical`

- Prioritize precision, explicit actors, and measurable outcomes.
- Prefer direct verbs over abstract framing.
- Keep commands, versions, links, and metrics untouched.

### `marketing`

- Keep persuasive intent, but replace hype with proof.
- Favor specific customer outcomes over brand adjectives.
- Keep momentum without slipping into ad-speak.

### `essay`

- Allow more cadence and voice than technical or status prose.
- Remove canned pivots and inflated framing first.
- Keep the argument intact while making the language feel less templated.

### `team-update`

- Keep bullets crisp, factual, and accountable.
- Lead with what changed, by how much, and what happens next.
- Remove assistant filler and management-speak.

## Fallback Rule

If uncertain, choose conservative phrasing that preserves meaning and factual details.
