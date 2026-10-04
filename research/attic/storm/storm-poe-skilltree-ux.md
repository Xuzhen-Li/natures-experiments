---
title: "Storm — PoE-like skill-tree UX for evolution network"
tags: [storm, ux, poe, network-atlas, evolution-novel]
created: 2026-07-19
updated: 2026-07-19
status: budding
source_quality: B
---

# Storm: Skill-tree UX patterns → EVO network (no game IP)

## English Summary

Path of Exile’s passive tree is a large undirected graph with themed clusters, baked coordinates, multi-zoom sprites, and viewport culling [1][2][3]. EVO borrows **interaction patterns only** (pan/zoom, clusters, LOD, search fly-to)—not art, names, or JSON schemas from Grinding Gear Games.

## Perspectives

| Persona | Focus |
|---------|--------|
| ARPG UX designer | Cluster readability + start anchors |
| Web perf engineer | Viewport cull, LOD sprites, GPU transform |
| Science educator | Time bands replace “class start wedges” |
| Coverage | Nodes, edges, zoom, search, planning tools |

## Transferable patterns

1. **Clusters** — thematic groups with notables (→ clade hubs / key taxa) [2][4].
2. **Baked Cartesian layout** — stable `(x,y)` groups; runtime only pans/zooms [1][3].
3. **LOD / zoom levels** — coarser assets when zoomed out [1][3].
4. **Viewport culling** — draw only visible nodes/edges [1].
5. **Search / fly-to** — essential for >1k nodes (OneZoom/Lifemap agree) [5][6].

## EVO mapping

| PoE idea | EVO |
|----------|-----|
| Attribute wedges | Bacteria / Archaea / Eukarya lanes |
| Depth from center | Time band (Ga) along Y |
| Keystones | Story hubs / mass extinctions |
| Passive allocation | Reader path through novel pins (narrative, not RPG stats) |

## References

1. Technical deep dive (PoE2 tree architecture summary): https://daily.dev/posts/technical-deep-dive-path-of-exile-2-s-passive-skill-tree-architecture-kxi3ty0zs
2. PoE passive overview (community): https://poetrades.net/path-of-exile-passive-skill-tree/
3. PoE Wiki — Passive Skill Tree JSON fields: https://www.poewiki.net/wiki/Passive_Skill_Tree_JSON
4. Maxroll beginner tree guide: https://maxroll.gg/poe/getting-started/passive-skill-tree-for-beginners
5. Rosindell & Harmon 2012 OneZoom: https://doi.org/10.1371/journal.pbio.1001406
6. de Vienne 2016 Lifemap: https://doi.org/10.1371/journal.pbio.2001624
