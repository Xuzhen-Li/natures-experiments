---
title: "EVO Web Atlas — 本地打开说明"
tags: [evolution-novel, web-atlas, app]
created: 2026-07-17
updated: 2026-07-20
status: budding
---

# Web Atlas README

> **English Summary:** Backend-free static shell. **Only product entry:** [`app.html`](app.html) — tabs: 纵览 / 生命树 / 地球史.

## Open locally

```bash
cd evo-novel
python3 -m http.server 8765
open http://127.0.0.1:8765/graph/web/app.html
```

| Hash | View |
|------|------|
| `#overview` | Tree + Earth side-by-side |
| `#tree` | Full PoE-style Tree of Life (883 nodes) |
| `#earth` | Full ICS / EarthViewer-style timeline |

`index.html` redirects here.

## Modules

| Asset | Path |
|-------|------|
| Pack | `data/network-pack.{json,js}` — `python3 data/build_network_pack.py` |
| Pixel art | `python3 -m art.cli` (`data/art/`) → 22 periods + events + 883 emblems · workflow [`../../../workflows/art-pipeline.md`](../../../workflows/art-pipeline.md) |
| Media notes | `data/taxon-media.py` (examples only; thumbs prefer local emblems) |
| App | `app.html` · `js/app-shell.js` · `css/app.css` |
| Tree | `js/poe-{layout,render,main}.js` · `css/poe.css` |
| Earth | `js/earth-viewer.js` |
| Story graph | `../index.json` + `data/graph-pack.js` |

## Rebuild pack + art

```bash
cd evo-novel/graph/web/data
python3 -m art.cli                # periods / events / emblems + patch pack
python3 build_network_pack.py     # layout rebuild (keeps local thumbs if present)
python3 -m unittest discover -s . -p 'test_art*.py'
python3 -m unittest test_gen_pixel_art.py
node ../js/poe-layout.test.js
```

## Attach chapters

1. Update `evo-novel/graph/index.json` (`id`, `path`, `t_ga`, `clade`, optional `taxon_id`).
2. Rebuild / refresh `data/graph-pack.js` if needed.
3. Open `app.html#tree` — node inspector shows chapter link when present.
