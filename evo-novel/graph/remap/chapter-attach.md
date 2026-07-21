---
title: "Attach chapters to Network Atlas"
tags: [evolution-novel, network-atlas, chapters]
created: 2026-07-19
updated: 2026-07-20
status: budding
---

# Attach future chapters to the network

1. Add a node to [`../index.json`](../index.json) with stable `id` (do not rename `ch001`/`ch002`/`ch005`).
2. Set `path` to the Markdown file, `t_ga`, `clade`, optional `taxon_id` matching a `network-pack` taxon.
3. Refresh `graph/web/data/graph-pack.js` embed if used; otherwise `fetch('../index.json')` is enough over HTTP.
4. Open [`../web/app.html#tree`](../web/app.html) — chapter link on taxon when `chapter_path` present.

Remap inventory: [`vol01-network.md`](vol01-network.md).
