---
name: ui-design-studio
description: "Unified UI/UX design, component craft, design-intelligence, and anti-slop polish skill. Merges hallmark (new-build quality floor & sloplint), unslop (9-pass redesign & polish of AI-looking UIs), ui-ux-pro-max (searchable styles, palettes, font pairings, UX guidelines), interface-kit (accessibility, motion, spatial craft), ui-styling (shadcn/ui & Tailwind), and frontend-design. Use when building new web/app UIs, landing pages, dashboards, or polishing/redesigning existing screens."
---

# UI Design Studio

Unified skill combining six specialized UI/UX skills into two clear workflows: **Build New UI** and **Redesign / Polish Existing UI**.

## Choose Your Mode

### Mode A: Build New UI (`hallmark` + `ui-ux-pro-max` + `interface-kit` + `ui-styling` + `frontend-design`)
1. **Pick Direction & Tokens first:** Search curated styles, palettes, font pairings, and UX rules in `modules/ui-ux-pro-max/` (`data/` & `scripts/`) and establish CSS variables at `:root` (no hardcoded magic colors/fonts).
2. **Apply Hallmark's Non-Negotiable Floor** (full gates in `modules/hallmark/references/gates.md`):
   - All colors and fonts go through `:root` tokens; no purple-to-blue gradients, card-inside-card, emoji-as-icon, or decorative status dots.
   - Never `transition: all`; never animate `width`, `height`, `top`, or `left`.
   - `overflow-x: clip` on `html` and `body` (never `100vw`).
   - `minmax(0, 1fr)` on image-bearing grid tracks; `overflow-wrap: break-word; min-width: 0` on display heads.
   - `:focus-visible` on every interactive element; `prefers-reduced-motion: reduce` fallback on animations.
   - Hero headline, one sentence, and primary CTA visible at `1280×800` without scrolling; no invented metrics or fake testimonials.
3. **Component, Stack & Accessibility Craft:** Check `references/frontend-ecosystem-stack.md` (project `package.json` first, `shadcn/ui` umbrella rules, and live `llms.txt`/docs links for Motion, Magic UI, Recharts, dnd kit, etc.), and follow `modules/interface-kit/SKILL.md` and `modules/ui-styling/SKILL.md` (shadcn/ui + Tailwind v4 patterns, semantic contrast, keyboard navigation).
4. **Lint before handoff:** If Node is available, run `node modules/hallmark/scripts/sloplint.mjs <output> --render` and fix every `FAIL`.

### Mode B: Redesign / Polish Existing UI (`unslop`)
Use when cleaning up vibecoded or AI-looking UIs (glows, gradient text, emoji badges, `"New ✨"` pills, uppercase tracked labels, uneven spacing).
1. **Capture & Inspect:** Render the current screen (or capture live HTML via `node modules/unslop/scripts/snapshot.mjs <url> unslop/original.html`).
2. **Audit:** Check against `modules/unslop/references/signs.md` (plus `rtl.md` / `cjk.md` if applicable) and decide between *Light Polish* vs *Full Redesign*.
3. **Fix in 9 Passes (in order):**
   `Spacing -> Copy -> Typography -> Color -> Layout -> Icons -> Details -> Visuals -> Motion`
   Keep chrome quiet (tinted neutrals + one accent) and concentrate visual richness into one memorable focal element.

## Bundled Modules & References
- `references/frontend-ecosystem-stack.md` — Selection matrix, `shadcn/ui` umbrella rules, project-first lookup, Web Animation / 2D Canvas / 3D engines (`Anime.js`, `Lottie`, `Konva`, `Two.js`, `Proton`, `Three.js`, `Babylon.js`, `LUME`, `gifenc`), and live `llms.txt`/docs endpoints
- `modules/hallmark/` — New-page quality floor, `references/gates.md`, `scripts/sloplint.mjs`
- `modules/unslop/` — 9-pass redesign workflow, `references/signs.md`, `references/visuals.md`, `scripts/snapshot.mjs`
- `modules/ui-ux-pro-max/` — Searchable database of styles, palettes, font pairings, UX guidelines (`data/`, `scripts/`)
- `modules/interface-kit/` — Accessibility, motion, spatial design, component craft (`references/`)
- `modules/ui-styling/` — shadcn/ui, Tailwind CSS, canvas styling (`references/`, `scripts/`)
- `modules/frontend-design/` — High-craft distinctive aesthetic direction

## Field-Tested Mobile & Live-State UI Patterns
- **Keyboard-Open Mobile Budget (`390×500`):** Never rely solely on `390×844` tall mobile viewports when forms or sticky bottom docks exist. Verify `submitTop >= stageBottom` at `390×500`, place transient alerts in `position: fixed` toasts clearing `.site-header` (`top >= headerBottom`), and order secondary in-flow notices *below* the sticky dock so nothing clips behind it.
- **Zero-Scroll Multi-Actor Overview:** When tracking 4–8 active participants/turns on mobile, use a compact adaptive grid (`cols-2`/`cols-3`/`cols-4`) instead of a horizontal scroll strip.
- **Multi-Channel State Separation:** Give active turn, waiting, urgent (`<=5s`), paused/review, eliminated, and victory distinct non-ambiguous color tokens across the focal stage, input dock, list badges, result cards, `<title>`, and optional muteable audio/haptic cues. Replace unusable inputs for eliminated/read-only actors with a clear status banner rather than a greyed-out "waiting" input.
- **CSS Render Safeguards:** Start re-mount swap `@keyframes` at `opacity >= 0.85` (never `opacity: 0`) to prevent blank flashes during rapid state flips, and enable `flex-wrap: wrap` with wrapping badges (`white-space: normal`) inside narrow `390px` card headers so Thai headings never stack awkwardly.
- **Concept-First Redesigns:** For major mobile/layout overhauls, present 2–3 distinct visual/interactive HTML concepts before committing full codebase changes.
