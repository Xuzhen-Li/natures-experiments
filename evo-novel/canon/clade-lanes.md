---
title: "Clade Lanes Dictionary — 谱系车道字典"
tags: [evolution-novel, canon, clade-lanes, spacetime]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
---

# Clade Lanes — 谱系车道字典

> **English Summary:** Maps controlled clade ids to 3D map C-axis lane numbers, representative S niches, and first-appearance ages. Bridge between canon and `graph/index.json` / viewer.
> Axes: [../graph/spacetime-map.md](../../archive/novel-era/evo-novel/graph/spacetime-map.md) — T=Ga BP (older=larger), S=niche 0–10, C=lane.

## Lane table

| clade | 车道 C | 代表 S 生境 | 首现年代（approx） | 对应卷 |
|-------|--------|-------------|--------------------|--------|
| mol | 0 | 2.5 浅海毒汤 | 4.1–3.5 Ga `[待确认]` | vol1 前段（新手村） |
| bac | 1 | 0.8–3.8 | ~3.5 Ga | vol1 |
| arc | 2 | 0–1 极端环境 | ~3.5 Ga | vol1–2 |
| euk | 3 | 4.0 | ~2.1–1.6 Ga `[待确认]` | vol2 |
| plantae | 4 | 4→7 陆地 | 水生~1.2 Ga；登陆 ~470 Ma | vol2 末→vol4 |
| fungi | 5 | 3→7 | ~1 Ga `[待确认]` | vol2→vol4 |
| metazoa | 6 | 3–5 | ~635 Ma（埃迪卡拉） | vol2 末→vol3 |
| arthropoda | 7 | 3→9 | 寒武 ~538 Ma | vol3–5 |
| chordata | 8 | 3→9 | 寒武 ~538 Ma | vol3→ |
| tetrapoda | 9 | 7 陆地 | ~375–360 Ma | vol4 |
| amniota | 10 | 7 | ~320 Ma | vol5–6 |
| dinosauria | 11 | 7→9 | ~230 Ma | vol6 |
| aves | 11 | 7→9 | ~150 Ma | vol6 |
| mammalia | 12 | 7 | ~225 Ma；辐射 66 Ma 后 | vol7 |
| primates | 13 | 7 | 灵长 ~66 Ma | vol8 |
| homo | 13 | 7 | Homo ~2.8 Ma；H. sapiens ~300 ka | vol8 |
| anthropocene | 14 | 5–9 | 全新世/工业至今 `[待确认]` | vol9 |
| xeno | 15 | 任意 `[推测]` | 外推 | vol10 |

> Note: `dinosauria` and `aves` share lane 11 (bird nested in dinosaurian radiation for map clarity). `primates` and `homo` share lane 13.

## Sync targets

When extending lanes, update **all** of:

1. This file
2. [`../../archive/novel-era/evo-novel/graph/index.json`](../../archive/novel-era/evo-novel/graph/index.json) → `axes.clade_lane`
3. Viewer FALLBACK in [`../../archive/novel-era/evo-novel/graph/viewer/spacetime-3d.html`](../../archive/novel-era/evo-novel/graph/viewer/spacetime-3d.html)
4. Web atlas clade key in [`../graph/web/`](../graph/web/)

## Links

- Tree: [tree-of-life.md](tree-of-life.md)
- Index: [00-canon-index.md](00-canon-index.md)
