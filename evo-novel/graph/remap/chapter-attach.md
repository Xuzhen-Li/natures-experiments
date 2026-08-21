---
title: "Attach chapters to the explorer"
tags: [evolution-novel, explorer, chapters]
created: 2026-07-19
updated: 2026-08-20
status: budding
---

# Attach chapters (aside on the science explorer)

1. Add a node to [`../index.json`](../index.json) with stable `id`.
2. Set `path`, `t_ga`, `clade`, **`period_id`**, **`scientific_name`**.
3. Run `python3 evo-novel/graph/web/data/resolve_story_otts.py` to fill `ott` / `oz_pinpoint` (or set `unresolved`).
4. Open [`../web/explore.html`](../web/explore.html) — the node appears on the aside tab for that period; 「飞到树上」uses `ott`.

From OA/public-domain books (short asides, not full chapters): [`../../../workflows/oa-aside-fill.md`](../../../workflows/oa-aside-fill.md).

Remap inventory: [`vol01-network.md`](vol01-network.md).
