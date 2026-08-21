# Design System — EVO Science Explorer

> **English Summary:** Visual lock for the live page [`evo-novel/graph/web/explore.html`](evo-novel/graph/web/explore.html). Tree is the world. Time is a camera. Earth is a compass. Words appear on demand. Supersedes the 2026-08 “Spacetime Book” spec (ICS left column, lava/teal, Cinzel).
>
> Product architecture stays in [`research/fable5-science-first-shell.md`](research/fable5-science-first-shell.md). This file is tokens, type, chrome. Globe mesh stays. OneZoom rebuild follows the L1–L4 ladder (canvas may go dark from L1).

## Product context

- **What this is:** One page. Vendored OneZoom fills the stage. A 27-period camera recolors the tree and swaps the globe. Essays and novel asides open in a sheet.
- **Who it's for:** Readers who want deep time in their hands, not a dual portal and not a 1000-chapter map.
- **Space:** Tree-of-life explorers (OneZoom, Lifemap) × Earth-history viewers (EarthViewer, ICS chart).
- **Project type:** App UI on a map stage. Chrome is thin. The specimen is the product.
- **Memorable thing:** Time is a camera, not a column.

## Aesthetic

- **Direction:** Deep-time cartography. Night lab HUD on a daylight specimen.
- **Decoration:** Intentional. Texture lives in the tree and the globe, not in chrome.
- **Mood:** Quiet, phylogenetic, official-color honest. Not museum gift-shop serif. Not SaaS dashboard.
- **Material seam:** Canvas joins the dark HUD from L1 on (2026-08-21 unlock). Do not make the HUD cream paper.
- **Anti-references:** Purple gradients. 3-column icon grids. Dual-portal `#home`. PoE 883. Cinzel as display. Permanent 360px essay strip. ICS column pinned left. Search box in the bar.

## Color

Approach: restrained. One metal accent. ICS colors appear only on the time strip and period swatches.

| Token | Hex | Role |
|-------|-----|------|
| `--bg` | `#0b0d12` | Page void behind iframes |
| `--panel` | `#14161f` | Top bar, sheet, hook |
| `--ink` | `#e8e4d9` | Primary text |
| `--ink-hi` | `#f3ead2` | Period name, sheet h3 |
| `--muted` | `#9aa3b0` | English line, secondary |
| `--gold` | `#c9a04a` | Accent / focus / Ma |
| `--line` | `#2a2e3a` | Hairline |
| `--event` | `#c0392b` | Extinction diamond (not a second accent) |

Dead tokens (do not reintroduce on explore): `--lava`, `--teal`, `--hub`. Period ecology uses ICS / `band_color` from `earth_state.json`, not a second brand palette.

Dark surfaces stay as authored. Text is off-white, not `#fff`. Gold does not gradient.

## Typography

| Role | Face | Where |
|------|------|--------|
| Display | **Fraunces** 700 | Brand wordmark `EVO` only |
| UI / body | **Source Sans 3** + **Noto Sans SC** | Bar, sheet, hook, legend |
| Mono | ui-monospace | OTT ids, Ma figures if tabular |
| Forbidden on explore | Cinzel, Inter, system-ui as the only face | Retired `app.css` / `poe.css` may keep them |

Scale (8px base):

| Step | Size | Use |
|------|------|-----|
| label | 12px | Badges, ticks, src, English |
| ui | 14px | Buttons, bar controls |
| body | 16px | Sheet paragraphs |
| title | 18px | Sheet h3 |
| wordmark | 15px | `EVO` — small on purpose |

Line-height: body 1.5; titles 1.2. No letter-spacing on lowercase except the wordmark (`0.08em`).

Load: Bunny or Google `Fraunces`, `Source Sans 3`, `Noto Sans SC`. `font-display: swap`.

## Layout

- **Approach:** Hybrid. Stage is full-bleed. Chrome is a 56px top bar + floating orb + on-demand sheet.
- **Do not:** ICS column on the left. That is geology-site grammar. It fights the camera.
- **Stage:** `#paneTree` 100%. Embed iframe background `#0b0d12` from L1.
- **Earth:** 280px circle, top-right. Expand to `min(46vw, 560px)` rounded 16px. When the sheet opens, orb shifts left by `--sheet-w`.
- **Sheet:** 480px (`--sheet-w`), slides from the right. Tabs: 导读 / 本纪 / 此类群 / 旁白 / 来源. 导读 is the text navigator.
- **Hook:** Bottom-left toast on period change. Period copy opens 地质纪. If this era has places, **去往** chips fly on the tree.
- **Legend:** Collapsed `<details>` top-left. One job: decode live / past / future / extinction.

## Time camera (the risk we take)

The scrub is not a native volume slider.

- Track is a **horizontal ICS color strip** (27 period `band_color`s).
- Thumb is a thin gold caret.
- Five extinctions are 9px diamonds on the strip (`--event`), not extra chrome.
- ◀ ▶ 今 stay. Labels: 上一纪 / 下一纪 / 现今 — do not ship mystery glyphs without `title` + visible text or aria-label.
- Clicking the period name opens 本纪. The bar’s 读 opens 导读. Names in the prose are the navigator.

## Components

- **Wordmark:** Fraunces, `--gold`, no tagline in the bar.
- **Buttons:** `#1e2230` fill, `#3a4152` border, 6px radius. Hover/on: `--gold` border. No gradient CTAs.
- **导读:** Long linked prose for all 27 periods (thick blurb + essay + ecology + taxon intros + neighbor lines). Period names scrub time; taxon names fly. No search field.
- **本纪:** Same assembly for the current period, then inlined asides.
- **Aside items:** One border, title + scientific name + two actions (飞到树上 / 读旁白).
- **来源:** One site caveat, then this period / this taxon sources. Do not repeat extant-tree boilerplate.
- **去往 chips:** Only on the hook, as a short jump. The sheet navigates by words.

## Motion

Approach: minimal-functional.

- Sheet / orb / hook: 200–280ms ease-out.
- Earth period flash: screen-blend, <400ms.
- Extinction flash: 1.3s, once.
- Fly-to: owned by OneZoom. Do not wrap it in extra choreography.
- `prefers-reduced-motion: reduce` kills transitions. Already required.

## Accessibility

- Body text ≥16px in the sheet.
- Touch targets ≥44px on bar buttons.
- Do not set `maximum-scale=1` on the viewport meta.
- `focus-visible` ring in `--gold`. Never `outline: none` without a replacement.
- Extinction callout: text + color, not a skull glyph as the only signal.

## We change / we do not

**We change:** `explore.css`, bar markup, sheet type, time-strip drawing, text navigator, `DESIGN.md`.

**We do not rewrite:** `completetree` topology file, globe sphere geometry, 27 `detail_*` essays for taste.

**OneZoom rebuild:** follows the L1–L4 ladder; projection changes allowed from L3, layout from L4, each behind its own acceptance gate.

## Live vs this spec (honest)

Chrome shipped 2026-08-20: ICS strip, gold caret, 16px sheet. Navigation is the **导读** column: assemble existing essays/intros/asides, linkify names. No search box. The range stays an `<input type="range">` for keyboard/AT. Wave A flagship intros thickened the same day from OpenStax / UE / EOL pages (`taxon_intros.json` v1.2.0). QA flags any explore chrome that ignores this file.

## Decisions log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2026-08 | Spacetime Book tokens (ICS column, lava/teal, Fraunces everywhere) | First atlas sketch. Not the shipped product. |
| 2026-08-18 | Science-first shell lock | Tree × camera × compass. Novel is aside. |
| 2026-08-20 | This file rewritten to the live lock | Old spec described a dead page. Camera ≠ left column. Fraunces only on EVO. ICS color lives on the scrub. |
| 2026-08-20 | Explore chrome polish | ICS strip under the existing range; gold caret; 16px sheet. Search-fly still deferred. |
| 2026-08-20 | Search-fly | **Superseded the same day.** Quiet search was retrieval; replaced by 去往 + 导读. |
| 2026-08-20 | 去往, not 搜 | Search box is retrieval. Destinations belong to the current period. |
| 2026-08-20 | 文字导读 | Text is the nav. Volume comes from assembling thick blurbs + essays + intros + asides, not a query box. |
| 2026-08-20 | Wave A intros | Ground `index.json` scientific names (plus plant/fungus/archaea signposts) to chapter URLs. Do not pad the remaining ~80 keys from memory. |
| 2026-08-20 | Explore audit | `audit_explore.py` is the gate. 导读 only linkifies intros that pass length + page-URL. |
| 2026-08-21 | OZ rebuild L1–L4 | 壳只包皮不算重构；四档分级解锁（净化 → 中文标签 → 时间生长 → 布局） |
