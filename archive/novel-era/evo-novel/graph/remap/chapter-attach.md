---
title: "Attach chapters to the explorer"
tags: [evolution-novel, explorer, chapters]
created: 2026-07-19
updated: 2026-10-06
status: budding
---

# Attach chapters (aside on the science explorer)

## 放置规则（2026-10 起）

故事节点只手写两个字段。
`scene_ma` 是这一场发生的时间，单位是百万年。
`pov_clade` 是视角生物在 `clade_spine.json` 里的 key。
这一章没有树上的类群时（岩石、海洋或叙述者），`pov_clade` 写成 null。
`period_id` 和 `ott` 由脚本推出，不要手填。
时刻 x 属于 `earth_timeline.json` 里满足 from_ma ≥ x > to_ma 的那一纪，写进 `period_id`。
`ott` 取脊柱里该 key 的 ott。
类群没有 OTT，或 `pov_clade` 为 null 时，`ott` 写成 null。
已有的 `oz_pinpoint` 若不含这个 ott，就删掉，或按 @学名=ott 重写。
`origin_ma` 有数字时必须大于等于 `scene_ma`，否则该类群当时还不存在。
违反这一条时，`place_chapters.py --check` 报错并以状态 1 退出。
`origin_ma` 为空只打印警告，不挡写入。
`pov_clade` 为 null 的章只出现在该纪的旁白里，没有飞树目标。
`status` 为 planned 的预留节点（如 ch006-euk）留在图里，探索页不显示「飞到树上」。
不要删除或改名 ch006-euk。枢纽和 ev-* 事件不写这两个字段。
改完两个手写字段后运行 `python3 evo-novel/graph/web/data/place_chapters.py --write`，再用 `--check` 验收。
已经带有 `pov_clade` 的节点，`resolve_story_otts.py` 会跳过，避免第二个脚本改写 ott。

## 下一章落位

ch007–ch016 的放置建议已作废。这些章的 `scene_ma` 和 `pov_clade` 以 [V02 大纲](../../outline/v2/V02-rhyacian-tonian.md) 的表格行为准。下一章是 ch007，格子 L01@rhyacian。

1. Add a node to [`../index.json`](../index.json) with stable `id`.
2. Set `path`, `t_ga`, `clade`, **`period_id`**, **`scientific_name`**.
3. Run `python3 evo-novel/graph/web/data/resolve_story_otts.py` to fill `ott` / `oz_pinpoint` (or set `unresolved`).
4. Open [`../../../../../evo-novel/graph/web/explore.html`](../../../../../evo-novel/graph/web/explore.html) — the node appears on the aside tab for that period; 「飞到树上」uses `ott`.

> 上列第 2–3 步里手写 `period_id`、再用 `resolve_story_otts.py` 填 `ott` 的做法，已被文首「放置规则（2026-10 起）」取代。

From OA/public-domain books (short asides, not full chapters): [`../../../workflows/oa-aside-fill.md`](../../../workflows/oa-aside-fill.md).

Remap inventory: [`vol01-network.md`](vol01-network.md).
