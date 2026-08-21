---
title: "EVO Web Explorer — 本地打开说明"
tags: [evolution-novel, web-atlas, app]
created: 2026-07-17
updated: 2026-08-20
status: budding
---

# Web Explorer README

> **English Summary:** Live entry is [`explore.html`](explore.html). Open with `serve_evo.py` from the **repo root** (static + `/API`). Dual-portal `app.html` and `timeline.html` redirect here.

## Open

```bash
# from evolution-novel/ (repo root)
python3 serve_evo.py --port 8790 --offline
# http://127.0.0.1:8790/evo-novel/graph/web/explore.html
# optional: ?period=cambrian
```

Do **not** use `python3 -m http.server` for this page (OneZoom thumbnails need `/API`).

| URL | Role |
|-----|------|
| `explore.html` | Product |
| `app.html` / `index.html` / `timeline.html` | Redirect → explore |
| `#home` `#story` `#deeptime` `#tree` `#earth` `#overview` | Same page |

Design: [`../../../research/fable5-science-first-shell.md`](../../../research/fable5-science-first-shell.md).

## Modules

| Asset | Path |
|-------|------|
| Explorer | `explore.html` · `js/explore-shell.js` · `js/explore-resolve.js` · `js/explore-time.js` · `css/explore.css` |
| Tree | `../../../vendor/OZtree/local.html` (`EvoTree`) |
| Globe | `../../../vendor/ancient-earth/earth-globe.html` (`EvoEarth`) |
| Story asides | `../index.json` · `../asides/*.md` |
| Legacy (not loaded) | `js/poe-*.js` · `js/earth-viewer.js` · `data/network-pack.js` |

## Checks

```bash
node js/explore-shell.test.js
node js/evo-seams.test.js
python3 -m unittest data/test_index_tree_hooks.py data/test_period_gaps.py data/test_textures.py
```
