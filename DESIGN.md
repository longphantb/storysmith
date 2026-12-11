---
version: alpha
name: Storysmith Console — "ledger"
description: A flat, square, information-dense review workspace for stories, decisions, tasks and their trace, in the spirit of IBM Carbon's design language.
colors:
  primary: "#2a5bd7"
  on-primary: "#ffffff"
  neutral: "#5b636d"
  surface: "#ffffff"
  layer: "#f3f4f6"
  layer-2: "#e7e9ec"
  rule: "#dde0e4"
  rule-strong: "#b9bec5"
  on-surface: "#15181c"
  on-surface-2: "#3a4048"
  success: "#1b7a37"
  warning: "#8a5a00"
  error: "#c4202b"
  command-bar: "#15181c"
  primary-dark: "#7fa2ff"
  surface-dark: "#15181c"
  layer-dark: "#1f2328"
  layer-2-dark: "#2a2f35"
  rule-dark: "#30363d"
  rule-strong-dark: "#4a525c"
  on-surface-dark: "#f2f4f6"
  neutral-dark: "#9aa2ac"
  success-dark: "#4cc06b"
  warning-dark: "#e8b13c"
  error-dark: "#ff6b6b"
typography:
  figure:
    fontFamily: IBM Plex Sans
    fontSize: 36px
    fontWeight: 300
    lineHeight: 1.1
  page-title:
    fontFamily: IBM Plex Sans
    fontSize: 28px
    fontWeight: 400
    lineHeight: 1.25
  section:
    fontFamily: IBM Plex Sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.43
    fontFeature: '"tnum"'
  label:
    fontFamily: IBM Plex Sans
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
  id:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
rounded:
  none: 0px
  sm: 2px
  md: 2px
  tile: 4px
spacing:
  hair: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  2xl: 32px
  3xl: 48px
components:
  command-bar:
    backgroundColor: "{colors.command-bar}"
    textColor: "{colors.on-surface-dark}"
    height: 48px
  rail:
    backgroundColor: "{colors.layer}"
    textColor: "{colors.on-surface}"
    width: 256px
  rail-item:
    height: 32px
    padding: 16px
  details-panel:
    backgroundColor: "{colors.layer}"
    width: 416px
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    height: 32px
    padding: 16px
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.sm}"
    height: 32px
    padding: 16px
  tile:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: 16px
  tag:
    rounded: "{rounded.sm}"
    height: 20px
    padding: 8px
  field:
    backgroundColor: "{colors.layer}"
    rounded: "{rounded.none}"
    height: 40px
    padding: 16px
---

## Overview

The console is where a BA, a product owner and a developer review what the agents produced: which
decisions wait on a person, where each feature stands, and the trace from criterion to task to
evidence. People come back to it many times a day and scan it, so it reads like a ledger: flat,
square, ruled, and dense enough to show a whole group of features without scrolling. One cobalt
colour means "you can act here"; everything else is greyscale, so status colours and the cobalt
edge are the only things that pull the eye.

The workspace has three fixed columns: a 256px **rail** on the left, the **page** in the middle and a
416px **details panel** that docks on the right on screens 1280px and wider. Above them sits a 48px
**command bar** that is dark in both themes, so the workspace beneath reads as the document.

## Colors

- **Cobalt `#2a5bd7`** is the single interactive colour: primary buttons, links, the 3px
  current-item edge, the focus ring, badges and selection. Eight accents can replace it (teal,
  green, magenta, violet, orange, red, slate); each keeps at least 5:1 against white.
- **Neutrals** build the layers: page `#ffffff`, layer `#f3f4f6`, layer-2 `#e7e9ec` (table and
  column headers), rule `#dde0e4`, strong rule `#b9bec5`. Ink `#15181c`, secondary `#3a4048`,
  muted `#5b636d` (6.1:1 on white, 5.5:1 on the layer).
- **Status** is `#1b7a37` ok, `#8a5a00` warning, `#c4202b` error. Every status also has a shape
  and a word: a filled dot for done, a half-filled square for building, a rotated square for
  waiting, a dashed outline for empty or a gap.
- **Dark theme** uses graphite `#15181c` for the page, `#1f2328` and `#2a2f35` for the layers
  (lighter layers sit higher, with no shadows), ink `#f2f4f6`, muted `#9aa2ac` (6.1:1 or better).
  The accent is mixed 62% with white (cobalt becomes about `#7fa2ff`) and its text turns dark.
- Six project colours (`--pc-0`…`--pc-5`) mark a project only with a 3px bar beside its key.
  They are never used for fills or status.

## Typography

IBM Plex Sans for everything and IBM Plex Mono for identifiers (`REF:FEAT-004`), counts in the
rail and file paths. Both are bundled as woff2 under the SIL Open Font License; the IBM Plex name
is an IBM trademark, so Storysmith credits the fonts and never presents itself as an IBM product.

Sizes come in fixed steps: 12 / 13 / 14 / 16 / 18 / 20 / 28 / 36px. Page titles are 28px at weight
400, so they are large but light. Section headings are 16px at weight 600. Body text is 14px with a
line height of 1.43. Figures in the number strip are 36px at weight 300. All numbers use tabular
figures. Nothing is tracked uppercase.

## Layout

- The grid is built on 8px steps with a 2px hairline step. Rows are 32px (compact is the default) and
  controls are 32px tall; filter-bar fields are 40px.
- The page column grows to 100rem with a 24px gutter (16px below 1024px).
- Lists are one unit: a flush toolbar (search, then a filter for each 1px-ruled cell) sits on a
  grid of joined tiles separated by 1px rules, with a pager attached underneath.
- **1280px and wider:** rail, page and docked details side by side. **900–1279px:** the details
  panel becomes a right drawer with a scrim. **Under 900px:** the rail becomes a left drawer,
  the pages move to a bottom bar with a 3px cobalt top edge on the current page, and the
  breadcrumb in the command bar is hidden. Touch targets grow to 44px.

## Elevation & Depth

Surfaces separate by tone and a 1px rule, never by shadow. A layer is one step darker than the
surface it sits on (one step lighter in dark mode). Only things that float above the workspace (a
drawer below 1280px, a modal, the search palette, a popover, a toast) get a short 2–8px shadow.
Emphasis is a 3px inner edge in cobalt (or red when blocked), on the start side of a row or tile,
or on top of a step.

## Shapes

Corners are 2px on controls, tags and inputs, and 0 on tiles, panels, the rail and the bars. The
logo tile alone uses 4px. Only status dots and agent presence dots are round. Icons are 16px, on a
1.5px stroke with square caps.

## Components

- **Command bar:** product mark, then the breadcrumb (`Place / Page`), the search field with
  `⌘K`, the live-run status and the appearance menu. It is 48px tall with full-height cells
  separated by vertical rules.
- **Rail:** the pages (Home, Decisions with its count badge, Work, Features, Records, Trace)
  above the place (program, projects and groups as an indented tree), then agents, shortcuts and
  a footer in monospace. The current item gets a darker layer and a 3px cobalt start edge.
- **Buttons:** primary is a solid cobalt fill; secondary is the surface colour with a strong
  rule; ghost has no border. Labels sit to the start, with 12px start and 16px end padding. Hover
  is one layer step darker; there is no lift or scale.
- **Tags (pills):** 20px tall, 2px corners, a tinted fill and a status shape before the word.
- **Fields:** layer fill, no box, a 1px bottom rule in the field colour, 40px tall.
- **Details panel:** a layer-2 header with the kind and project, then the title at 20px/400, then
  key-value rows split by rules.
- **Dialogs:** a 3px cobalt top edge. The footer buttons fill the full width, side by side.
- **Toast:** dark ink, top-right under the command bar, with a 3px green edge; it fades in over
  110ms.
- **Motion:** 110ms `cubic-bezier(0.2, 0, 0.38, 0.9)`, used only for drawers, toasts and chevrons.
  All of it is switched off under `prefers-reduced-motion`.
- **States:** loading uses skeleton blocks in the final layout. Empty and filtered-empty use a
  dashed outline with a left-aligned message and one action. Errors use a red edge, the reason and
  a Reload button. Disabled items are shown at 40% opacity and cannot be clicked. Focus is a 2px
  inset ring in the accent colour.

## Do's and Don'ts

- Do: use cobalt only where a person can act; keep everything else greyscale.
- Do: give every status a shape and a word as well as a colour.
- Do: separate surfaces by layer tone and 1px rules, and mark the current or blocked item with a 3px edge.
- Do: put identifiers, paths and counts in IBM Plex Mono and keep prose in IBM Plex Sans.
- Don't: use purple-to-blue gradients, gradient text or glowing blobs.
- Don't: use `rounded-2xl` plus a large shadow on cards, or glass and backdrop blur on bars.
- Don't: lift or scale cards on hover, or fade up every section on load.
- Don't: show a row of KPI cards with invented green up-arrows, or sparklines on every tile.
- Don't: use decorative donut charts or "01 / 02 / 03" numbering.
- Don't: build sidebars of identical icon-and-label rows with no hierarchy (pages and places are separate groups).
- Don't: use pill-shaped buttons with a trailing arrow, or icons inside rounded-square tiles.
- Don't: use tracked all-caps eyebrows over sections, or monospace used only as decoration.
- Don't: use a dot-grid or noise background.
- Don't: use emoji as icons or a sparkle as a stand-in for "AI".
- Don't: declare a font in CSS that isn't loaded.
- Don't: rely on colour alone for status, or let muted text fall below 4.5:1.

Reference status: stored Carbon principles, unverified against the live official site; the official-site fetch was blocked on 2026-12-11. The palette above is Storysmith-specific, not a copy of Carbon tokens.
