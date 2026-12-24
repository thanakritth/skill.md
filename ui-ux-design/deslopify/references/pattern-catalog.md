# Pattern Catalog

Use this catalog to detect and remove AI-like writing signals. Severity levels:
- `high`: strongest AI markers; remove first
- `medium`: common synthetic patterns; remove next
- `style`: formatting/tone artifacts; remove when helpful

## Content Inflation Patterns

### 1. Significance inflation (`high`)
Signal: claims that events are “pivotal,” “testament,” or “major shift” without evidence.
Rewrite: replace abstract significance claims with specific factual function.

### 2. Notability name-dropping (`high`)
Signal: long media/source lists without relevance.
Rewrite: cite one concrete source-context fact or remove list.

### 3. Superficial participle stacking (`high`)
Signal: chains of `-ing` phrases that imply depth without substance.
Rewrite: split into direct factual sentences.

### 4. Promotional framing (`high`)
Signal: ad-like adjectives (“vibrant,” “breathtaking,” “groundbreaking”).
Rewrite: neutral, concrete descriptors.

### 5. Vague authority attribution (`high`)
Signal: “experts say,” “observers note,” “industry reports” without specifics.
Rewrite: name source, date, and claim; otherwise remove.

### 6. Formulaic challenge/future sections (`medium`)
Signal: “despite challenges... future looks bright” templates.
Rewrite: replace with specific constraints and actual next steps.

## Language and Grammar Patterns

### 7. AI-leaning vocabulary cluster (`medium`)
Signal: repeated words like “additionally,” “crucial,” “landscape,” “underscores.”
Rewrite: plain alternatives and fewer abstract nouns.

### 8. Copula avoidance (`medium`)
Signal: “serves as,” “stands as,” “boasts,” when `is/has` is clearer.
Rewrite: prefer direct copula constructions.

### 9. Negative contrast templates (`medium`)
Signal: “not X, but Y,” “not only... but also...” overuse.
Rewrite: state the point directly.

### 10. Forced triads (`medium`)
Signal: repeated three-item lists for rhythm rather than meaning.
Rewrite: keep the natural number of items.

### 11. Synonym churn (`medium`)
Signal: rotating synonyms for same entity just to avoid repetition.
Rewrite: use the clearest term consistently.

### 12. False range constructions (`medium`)
Signal: “from X to Y” pairs that are not a real scale.
Rewrite: list items directly.

## Structure and Formatting Patterns

### 13. Em-dash saturation (`style`)
Signal: frequent em dashes used for dramatic cadence.
Rewrite: use commas or periods unless dash is semantically needed.

### 14. Mechanical bold emphasis (`style`)
Signal: frequent bolding of ordinary terms.
Rewrite: remove non-essential bold formatting.

### 15. Inline header-list artifacts (`style`)
Signal: bullet items formatted as `**Label:** sentence` with repetitive cadence.
Rewrite: simplify label use or convert to cleaner bullets.

### 16. Title-case heading drift (`style`)
Signal: title case used inconsistently in prose-like docs.
Rewrite: align heading case with document style.

### 17. Emoji signaling (`style`)
Signal: decorative emojis in formal/neutral content.
Rewrite: remove emojis unless audience/brand requires them.

### 18. Quote-style inconsistency (`style`)
Signal: mixed smart/straight quote style without intent.
Rewrite: normalize to document convention.

## Assistant Artifact Patterns

### 19. Assistant-conversational artifacts (`high`)
Signal: “Great question,” “I hope this helps,” “let me know if...”
Rewrite: remove entirely unless requested.

### 20. Cutoff/knowledge hedges (`high`)
Signal: “details may be limited,” “based on available information...”
Rewrite: either provide evidence or remove hedge.

### 21. Sycophantic alignment language (`medium`)
Signal: exaggerated agreement or validation.
Rewrite: respond directly and neutrally.

## Filler and Hedging Patterns

### 22. Filler phrase padding (`medium`)
Signal: “in order to,” “due to the fact that,” “it is important to.”
Rewrite: compress to plain phrasing.

### 23. Over-hedging modal stacks (`medium`)
Signal: “could potentially possibly,” stacked uncertainty words.
Rewrite: keep only necessary uncertainty.

### 24. Generic optimistic conclusions (`medium`)
Signal: vague upbeat closers without concrete outcome.
Rewrite: end with specific next action or measurable detail.
