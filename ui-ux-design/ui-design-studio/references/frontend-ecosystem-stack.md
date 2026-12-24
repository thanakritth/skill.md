# Frontend Ecosystem Stack & Live Reference Lookup

Curated guide for selecting, pairing, and looking up current documentation for standard React/Web UI libraries without installing redundant packages or guessing outdated APIs.

## 1. Project-First Lookup Rule

Before picking or importing any library below:
1. Read the project's `package.json` (and lockfile / `node_modules/<pkg>/package.json` if installed) to see what is **already installed** and at which major version.
2. Prefer extending what the repo already uses rather than mixing competing UI stacks (e.g., do not add raw `framer-motion` imports if `motion` v12+ is installed, or duplicate Radix primitives if `shadcn/ui` components already exist in `components/ui/`).
3. When you need exact API signatures, props, or CLI commands for a library, fetch its `llms.txt` (where available) or official docs/GitHub README before coding.

---

## 2. Stack Consolidation Rule (`shadcn/ui` Umbrella)

Do not treat every UI primitive as an independent choice when building React/Tailwind apps:
- **`shadcn/ui`** (`https://github.com/shadcn-ui/ui`) is built on **`Radix UI`** (which internally uses **`Floating UI`**), **`Tailwind CSS`**, and **`Lucide`** (`lucide-react`), and provides pre-styled wrappers for **`cmdk`** (`Command`), **`Sonner`** (`Sonner`), and **`Embla Carousel`** (`Carousel`).
- If `shadcn/ui` is used, install its component wrappers via CLI instead of hand-wiring raw `Floating UI`, `cmdk`, or `Embla` unless custom headless behavior is genuinely required.

---

## 3. Tool Matrix & Live Reference Sources

| Role | Tool / Repo | Package(s) | Live Reference (`llms.txt` / Docs) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Design System Intelligence** | UI UX Pro Max | Local module | Bundled in `modules/ui-ux-pro-max/` (`data/`, `scripts/`) | Use local searchable palettes, font pairings, and UX rules first. |
| **Wireframes & Prototypes** | [Penpot](https://github.com/penpot/penpot) | Web / Self-hosted app | `https://help.penpot.app/` | Open-source Figma alternative; exports SVG/CSS/design tokens. |
| **Copy-Paste UI Components** | [shadcn/ui](https://github.com/shadcn-ui/ui) | CLI (`npx shadcn@latest`) | `https://ui.shadcn.com/llms.txt` | Composable components owned in repo (`components/ui/`). |
| **Headless Accessible Primitives** | [Radix UI](https://github.com/radix-ui/primitives) | `@radix-ui/react-*` or `radix-ui` | `https://www.radix-ui.com/primitives/docs/overview/introduction` | Unstyled accessible Dialog, Popover, Select, Tabs, Tooltip. |
| **Utility CSS Framework** | [Tailwind CSS](https://github.com/tailwindlabs/tailwindcss) | `tailwindcss`, `@tailwindcss/vite` | `https://tailwindcss.com/docs` | Check v3 (`tailwind.config.*`) vs v4 (`@import "tailwindcss";`, `@theme`) in `package.json`. |
| **Vector Icons** | [Lucide](https://github.com/lucide-icons/lucide) | `lucide-react` | `https://lucide.dev/llms.txt` | Consistent SVG icons; verify icon names against installed version. |
| **Interactive Animations** | [Motion](https://github.com/motiondivision/motion) | `motion` (`motion/react`) | `https://motion.dev/llms.txt` | Formerly Framer Motion; respect `prefers-reduced-motion`. |
| **Hero / Visual Effects** | [Magic UI](https://github.com/magicuidesign/magicui) | Copy-paste / CLI | `https://magicui.design/llms.txt` | Built on Tailwind + Motion; use sparingly for 1 focal hero moment, not every card. |
| **Popovers & Positioning** | [Floating UI](https://github.com/floating-ui/floating-ui) | `@floating-ui/react` / `@floating-ui/dom` | `https://floating-ui.com/docs/getting-started` | Use directly only for custom non-Radix tooltips, popovers, or virtual anchors. |
| **Command Palette (`Cmd+K`)** | [cmdk](https://github.com/dip/cmdk) | `cmdk` | `https://github.com/dip/cmdk` | Fast unstyled command menu; wrapped by `shadcn/ui` `Command`. |
| **Toast Notifications** | [Sonner](https://github.com/emilkowalski/sonner) | `sonner` | `https://sonner.emilkowal.ski/` | Lightweight stacked toasts (`<Toaster />` + `toast()`). |
| **Swipeable Carousels** | [Embla Carousel](https://github.com/davidjerleke/embla-carousel) | `embla-carousel-react` | `https://www.embla-carousel.com/get-started/react/` | Fluid touch/mouse carousel; wrapped by `shadcn/ui` `Carousel`. |
| **Drag & Drop** | [dnd kit](https://github.com/clauderic/dnd-kit) | `@dnd-kit/core`, `@dnd-kit/sortable` | `https://docs.dndkit.com/` | Accessible sortable lists, Kanban boards, and drag sensors (pointer + keyboard). |
| **Data Visualization** | [Recharts](https://github.com/recharts/recharts) | `recharts` | `https://recharts.org/en-US/guide` | Declarative React charts built on D3; check v2 vs v3 API if already installed. |

---

## 4. Web Animation, 2D Canvas & 3D Graphics Engines

When a project needs custom choreography, 2D interactive canvases, particle FX, or WebGL 3D scenes beyond standard UI transitions:

| Role | Tool / Repo | Package(s) | Live Reference / Docs | When to Pick |
| :--- | :--- | :--- | :--- | :--- |
| **JS / SVG / DOM Timeline** | [Anime.js](https://github.com/juliangarnier/anime) | `animejs` | `https://animejs.com/documentation/` | Staggered timelines, SVG path/morphing, non-React or vanilla DOM choreography. |
| **After Effects Vector** | [Lottie](https://github.com/airbnb/lottie-web) | `lottie-web`, `lottie-react` | `https://airbnb.io/lottie/` | Lightweight JSON vector animations exported from After Effects (loaders, icons, game state FX). |
| **Smooth Numeric Lerp** | [ola](https://github.com/franciscop/ola) | `ola` | `https://github.com/franciscop/ola` | Tiny physics-like smooth interpolation for cursor coords, counters, and scroll values. |
| **Ultra-Fast Tweening** | [shifty](https://github.com/jeremyckahn/shifty) | `shifty` | `https://github.com/jeremyckahn/shifty` | Minimal, high-throughput TypeScript tween engine with zero DOM coupling. |
| **2D Canvas Scene Graph** | [Konva](https://github.com/konvajs/konva) | `konva`, `react-konva` | `https://konvajs.org/docs/` | Interactive 2D canvas editors, whiteboards, drag/resize/rotate shapes, and image export. |
| **Renderer-Agnostic 2D** | [Two.js](https://github.com/jonobr1/two.js) | `two.js` | `https://two.js.org/` | Clean 2D vector drawing API targeting SVG, Canvas, or WebGL interchangeably. |
| **Particle Effects** | [Proton](https://github.com/drawcall/Proton) | `proton-engine` | `https://github.com/drawcall/Proton` | Fireworks, smoke, snow, sparks, and emitter particle FX for Canvas/WebGL. |
| **WebGL 3D Standard** | [Three.js](https://github.com/mrdoob/three.js) | `three` | `https://threejs.org/docs/` | General-purpose 3D scenes, shaders, particles, and camera choreography. |
| **Full 3D / Game Engine** | [Babylon.js](https://github.com/BabylonJS/Babylon.js) | `@babylonjs/core` | `https://doc.babylonjs.com/` | Batteries-included WebGL/WebGPU engine with built-in physics, lighting, and scene tooling. |
| **3D HTML Elements** | [LUME](https://github.com/lume/lume) | `lume` | `https://docs.lume.io/` | Declarative `<lume-box>` custom HTML elements mixing DOM layout with 3D WebGL. |
| **Fast GIF Export** | [gifenc](https://github.com/mattdesl/gifenc) | `gifenc` | `https://github.com/mattdesl/gifenc` | Fast, tiny JS GIF encoder for exporting canvas/frame buffers directly in browser or Node. |
