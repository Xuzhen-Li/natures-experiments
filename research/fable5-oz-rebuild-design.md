---
title: "EVO OneZoom L4 rebuild — 时间轴视图决策"
tags: [evolution-novel, onezoom, design]
created: 2026-08-21
updated: 2026-08-21
status: budding
audience: team
source_quality: A
---

# OneZoom L4 — time-axis view

> **English Summary:** Two ways to get a time-axis tree. A = add a vis inside OneZoom (~layout + pre_calc + midnode). B = sister canvas on `completetree`. Recommendation: **B-lite proto now** (flagship dots, `?view=time`), keep spiral default. Do not swap the default view without a human OK.
>
> **中文摘要：** A = 在 OneZoom 里加一套布局；B = 自研画布读 completetree。现在做 **B-lite 旗舰点原型**，默认仍是螺旋。

Product lock: [`fable5-science-first-shell.md`](fable5-science-first-shell.md). Seams: [`fable5-oz-earth-seams.md`](fable5-oz-earth-seams.md).

## A — vis inside OneZoom

Existing vis / layout entries (`src/tree_settings.js` + `src/projection/`):

| vis | pre_calc | layout folder |
|-----|----------|---------------|
| spiral (default) | `pre_calc/spiral_pre_calc.js` | `layout/life/` |
| fern | `pre_calc/fern_pre_calc.js` | `layout/life/` |
| balanced | `pre_calc/balanced_pre_calc.js` | `layout/life/` |
| natural | `pre_calc/natural_pre_calc.js` | `layout/life/` |
| polytomy | `pre_calc/polytomy_pre_calc.js` | `layout/polytomy/` |
| AT / otop | AT / otop midnode | `layout/AT/`, `layout/otop/` |

Adding `vis: time` (x = Ma, y = clade order) would need:

- `pre_calc/time_pre_calc.js` — place every developed midnode on a time x
- `layout/time/{branch,node,leaf,signpost}_layout.js` — draw those coords
- `tree_settings.js` option + `local.html` switch
- Rebuild (`OZ_SKIP_COMPRESS=1 NODE_OPTIONS=--openssl-legacy-provider npm run compile_js`)

Estimate: 400–800 lines plus a week of collision / horizon / fly-to bugs. L3 prune already lives in `shape_manager.js`; a new vis must re-implement growth or reuse `time_prune.js`. Conflict risk: high (OZ upgrades rewrite projection).

## B — sister canvas on completetree

Data: `vendor/OZtree/static/FinalOutputs/data/completetree_29194525.js` (~2.2M nodes, parsed by `api_manager.js`). Plus `/API/node_details` for names.

A full sister renderer that reads that file is a second engine. Parse cost is acceptable once; drawing 2.2M nodes is not (must LOD like OZ).

**B-lite (this proto):** do **not** parse completetree. Plot Wave A / ready intros as dots on a time axis. Click → existing `EvoTree.flyTo`. Scrub hides unborn dots (`cursorMa > originMa`). Default view stays the spiral.

Files: `explore.html` `#paneTime`, `explore-resolve.js` `timeViewPoints` / `timeViewVisible`, `explore-shell.js` toggle, `?view=time`.

## Decision

| | A | B full | B-lite |
|--|---|--------|--------|
| Dev | weeks | months | hours |
| Maintain | fights OZ upgrades | own renderer | explore shell only |
| L3 growth | must re-hook | own | filter by `period_hint` |
| Risk | high | high | low |

**Recommend B-lite now.** Revisit A only if readers live in the time view and need the full topology on that axis. Do not change the default view without a human OK.

## Milestones

1. `?view=time` proto (this commit) — flagship dots, fly, scrub.
2. Grow dots as Wave B intros land (`label_zh` + `period_hint`).
3. If needed: A vis, behind the same flag, after a dedicated compile week.
