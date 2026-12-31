---
title: "EVO Science-First Shell — 科学优先阅读壳"
tags: [evolution-novel, design, deeptime, onezoom, product]
created: 2026-08-18
updated: 2026-08-21
status: budding
audience: team
source_quality: A
---

# EVO Science-First Shell

> **English Summary:** Live product is a **science explorer**: vendored OneZoom × small Earth, one page ([`explore.html`](../evo-novel/graph/web/explore.html)). Seams stay (`EvoTree` / `EvoEarth`). OneZoom rebuild is the L1–L4 ladder in §3. Novel chapters are on-demand asides. Open only via `python3 serve_evo.py`.
>
> **中文摘要：** 现网产品是科学探索页。接口保留。OneZoom 按 L1–L4 重构。小说是旁白。只用 `serve_evo.py` 打开。

**Status:** current product lock (2026-08-18). Supersedes dual-portal unify as the *shipped* surface. [`00-open-world-strategy.md`](../archive/novel-era/00-open-world-strategy.md) is an **inventory layer**, not the live nav.

## 1. One sentence

**树是世界。时间是相机。地球是活罗盘。字按需出现。**

## 2. Identity

| Is | Is not |
|----|--------|
| OneZoom local tree × period globe | Dual portal 「读故事 / 探索」 |
| Thin time bar + on-demand sheet | Permanent 360px essay strip |
| Story nodes as aside (`index.json`) | `#story` as a first-class mode |
| Ownable seams on vendor engines | Unlocked rewrite of Three.js mesh |
| `serve_evo.py :8790` | `python3 -m http.server` or `:8799` as the app |

## 3. Seams (own these)

```
explore-shell
  ├─ EvoTree   (iframe vendor/OZtree/local.html)
  │    flyTo({ott|pinpoint|name})
  │    setTimeCursor(ma)
  │    onNodeTap({sci, ott, ma, isLeaf})
  │    setOzPanel(false)
  └─ EvoEarth  (iframe vendor/ancient-earth/earth-globe.html)
       gotoIndex(i)
       setChrome({timebar, panel})
       onReady(cb)
```

**We change:** `geo_time_theme.js`, `taxon_intros.json`, `local.html` callbacks, globe `transitionTo`, parent sheet.

**We do not rewrite:** `completetree` topology file, Three.js sphere geometry.

**OneZoom L1–L4 ladder** (each gate before the next):

| Level | What | Gate |
|-------|------|------|
| L1 | Embed purge, dark canvas, no onezoom.org leftovers | audit + zero HUD in iframe |
| L2 | Chinese labels via `/API` vernacular inject | flagship clades show `label_zh` |
| L3a | Soft-collapse: no fly/tap into future clades | Cambrian cannot open mammals |
| L3b | Hard-prune: future subtrees not drawn | scrub grows the tree |
| L4 | Layout brief then `?view=time` prototype | [`fable5-oz-rebuild-design.md`](fable5-oz-rebuild-design.md); B-lite shipped, default stays spiral |

Detail: [`fable5-oz-earth-seams.md`](fable5-oz-earth-seams.md). L4 brief: [`fable5-oz-rebuild-design.md`](fable5-oz-rebuild-design.md) (written in the L4 step).

## 4. Information scope (finite)

Fill only what the product can use:

- 23 `index.json` nodes: `scientific_name` + `ott` or honest `unresolved`
- Flagship taxon intros (~80–120), not 2.2M leaves
- Period ecology gaps only — do not rewrite 27 essays
- 27 globe textures must 200

Workflow: [`workflows/taxon-intro-fill.md`](../workflows/taxon-intro-fill.md). Wave A intros: [`fable5-explorer-text-data.md`](fable5-explorer-text-data.md). Sources: [`references/oa-library.md`](../references/oa-library.md), [`references/biology-sites.md`](../references/biology-sites.md). Mark `[待确认]`.

## 5. Kill / keep

**Off the product surface:** `#home` dual gates, `#story` nav, PoE/ICS as current product.

**Retired 2026-08-21** → [`evo-novel/graph/web/attic/`](../evo-novel/graph/web/attic/): `app.html`, `timeline.html`, `product-plan.html`, `fractal.html`, `onezoom.html`, `promo-scroll-world/`.

**On disk, not loaded:** `js/poe-*.js`, `earth-viewer.js`, `network-pack.json`, `spacetime-3d.html`.

## 6. How to open

```bash
cd evolution-novel
python3 serve_evo.py --port 8790 --offline
# http://127.0.0.1:8790/evo-novel/graph/web/explore.html
```

Do not use bare `http.server` for the explorer (no `/API` → no tree pictures).

Gate: `python3 evo-novel/graph/web/data/audit_explore.py` — [`../workflows/explore-audit.md`](../workflows/explore-audit.md).

## 7. Legacy hashes

`#home` `#story` `#deeptime` `#tree` `#earth` `#overview` → `explore.html` (optional `?period=`).
