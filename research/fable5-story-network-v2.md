---
title: "Fable 5 Story Network v2 — 车道 × 纪网格"
tags: [evolution-novel, story-network, clade-spine, design-doc]
created: 2026-10-06
updated: 2026-10-06
status: budding
audience: team
source_quality: A
---

# 网状叙事 v2：车道 × 纪

**English Summary:** The story network is derived from the clade spine and the 27-period timeline, not hand-drawn. A lane is a lineage; a slot is one lane in one period; a fork is a child lane's origin; a crossing is a shared Earth event; a lateral is a sourced non-descent link. The primary path walks toward humans. Chapter placement uses `scene_ma` plus `pov_clade`. This file supersedes the topology in `fable5-network-tree-design.md`.

机器可读结果：[`evo-novel/graph/web/data/story_network.json`](../archive/novel-era/evo-novel/graph/web/data/story_network.json)。车道成员锁在 [`.cursor/plans/evo-story-network-v2.md`](../.cursor/plans/evo-story-network-v2.md)，生成器只算跨度。计划标题写 14 条，表内是 L00–L14 共 15 行，15 行都保留。审阅批准的根列改动：L02 的根改为 `archaea`（canon 3500 Ma，ott 为空也可以当根）。L08 的根仍是 `mollusca`，年代来自 UCMP 引句里的 550 Ma（“more than 550 million years”，句中只有这一个数字）。

## 概念

- **车道 lane**：一条血脉。根类群 + 父车道 + 沿途站点。站点顺序以计划表为准。
- **格子 slot**：`(车道, 纪)`，id 如 `L13@jurassic`。从根类群起源所在纪排到第四纪。锚点 = 该车道上、在该纪结束前已经出现的最靠末端站点（`origin_ma > 纪.to_ma`；无年代的站点永不作锚；一个都没有就用根）。
- **岔口 fork**：子车道根起源所在纪，父车道该格 → 子车道首格。
- **交汇 crossing**：该纪所有还活着的车道格子连在一起。活着 = 这条车道在该纪有格子。
- **横线 lateral**：非祖裔的科学连线。没有允许来源的原文引句就不收。
- **主线 primary**：一串格子，默认走向人类。
- **落位 placement**：有 `scene_ma` 和 `pov_clade` 的图节点落到一条车道的一格，并标明该格是否在主线上。

纪的切分与 [`place_chapters.py`](../archive/novel-era/evo-novel/graph/web/data/place_chapters.py) 相同：`from_ma >= 年龄 > to_ma`（数字越大越老）。

## 车道与算出的根纪

| id | 名 | 根 | Ma | 根纪 | 父 | 格 |
|---|---|---|---:|---|---|---:|
| L00 | 起源 | biota | 4100 | hadean | — | 27 |
| L01 | 细菌 | bacteria | 3500 | paleoarchean | L00 | 25 |
| L02 | 古菌 | archaea | 3500 | paleoarchean | L00 | 25 |
| L03 | 原生真核 | eukaryota | 2150 | rhyacian | L00 | 21 |
| L04 | 植物 | plantae | 1850 | orosirian | L03 | 20 |
| L05 | 真菌 | fungi | 950 | tonian | L03 | 15 |
| L06 | 动物主干 | metazoa | 650 | cryogenian | L03 | 14 |
| L07 | 节肢 | arthropoda | 538 | cambrian | L06 | 12 |
| L08 | 其他两侧对称 | mollusca | 550 | ediacaran | L06 | 13 |
| L09 | 早期脊索与脊椎 | chordata | 540 | ediacaran | L06 | 13 |
| L10 | 软骨鱼 | chondrichthyes | 420 | silurian | L09 | 10 |
| L11 | 辐鳍鱼 | actinopterygii | 382.6 | devonian | L09 | 9 |
| L12 | 肉鳍→四足→两栖 | sarcopterygii | 420 | silurian | L09 | 10 |
| L13 | 合弓→哺乳→人 | amniota | 320 | carboniferous | L12 | 8 |
| L14 | 蜥形→恐龙→鸟 | sauropsida | 300 | carboniferous | L13 | 8 |

共 230 格。L02 的站点仍是 euryarchaeota、asgardarchaeota，两者都没有年代。L08 从埃迪卡拉纪起有格子；环节动物和腕足动物的允许页面没有给出起源年代的引句，所以没有写入 `TEXT_ORIGINS`。岔口的纪等于子车道根纪。无年代站点很多（变形菌、节肢各纲、被子植物等），名单在 JSON 的 `undated_stations`；没有缺席的站点键。

L11 的站点硬骨鱼比车道根更老，又排在表的末位，所以辐鳍鱼每一格的锚点都是硬骨鱼。这是表序加上「最靠末端、且已经存在」的结果。

## 一章怎么落进格子

1. `scene_ma` 落入唯一纪。
2. `pov_clade` 等于某车道的根或站点，车道就定了。共享同一个非空 ott 的脊柱别名算同一个类群（`euk`=`eukaryota`，`bac`=`bacteria`，`animalia`=`metazoa`）。`biota` 归 L00。
3. 格子 = 该车道在该纪的 slot。车道当时还没起源，就没有格子。
4. `on_primary` 只表示这一格在不在主线清单里。

现有节点：ch001、ch002 在 `L00@eoarchean`；ch003 在 `L01@paleoarchean`；ch004 在 `L01@neoarchean`；ch005、ch006、nd-bac-014 在 `L01@siderian`。这六章的格子都在主线上。`ch006-euk` 的 `pov_clade` 是 `euk`，与 `eukaryota` 共用 ott，落在 `L03@orosirian`，该格在主线上。

## 读者怎么走

沿当前车道向更年轻的纪前进。岔口可以选择进入子车道，也可以留在父车道。交汇事件上，该纪每一条活着的车道都能换过去。横线同样可以换道（内共生、菌根、传粉、飞行趋同）。不选的时候走主线，主线到人类：

`L00` 冥古宙→古太古代 →岔→ `L01` 到造山纪 →线粒体横线→ `L03` 到成冰纪 →岔→ `L06` 到埃迪卡拉纪 →岔→ `L09` 到志留纪 →岔→ `L12` 到石炭纪 →岔→ `L13` 直到第四纪。

同一车道的主线段不跳纪。换道那一格与上一格同纪或更年轻。

## 人物

每一章给一个新的短名，不让同一个名字活过几个地质纪。车道另有一份谱系账本，记这条血脉已经继承的性状。读者经横线换道时，性状写进新车道：例如线粒体横线之后，L03 及它的子车道都带上「有线粒体」。账本是写作规则，这一步还没有单独的数据文件。

## 自动与手写

自动：根纪、格子、锚点、该纪新出现的站点、岔口、交汇时哪些车道还活着、主线是否连续、章节落位。

手写：15 行车道表；交汇选哪些地球事件（大氧化、雪球、寒武爆发、植物登陆、四足登陆、五次大灭绝）；横线候选，以及每条留下的 URL 和原文。没有引句的候选进入 `laterals_dropped`。这一轮五条候选都找到了允许来源的引句，飞行趋同拆成三对。

## v1 错在哪

1. **枢纽没有可读的下一章。** `index.json` 里 hub-cambrian、hub-terrestrial、hub-amniota、hub-mammal-radiation、hub-primate 的出边只指向另一座枢纽或一场事件，读者走到枢纽却没有故事章可打开。
2. **三套拓扑互相打架。** 设计文 §4 的图是 LUCA 先于细菌、nd-bac-014 从 ch002 岔出；[`map.md`](../archive/novel-era/evo-novel/graph/map.md) 与 `index.json` 是 ch002→hub-luca→ch003，厌氧支从 ch005 岔出，同时 ch006 又是另一条下降边；[`remap/vol01-network.md`](../archive/novel-era/evo-novel/graph/remap/vol01-network.md) 的原路径则是 ch001→…→ch006 的一条链。
3. **nd-bac-014 与 ch006 是同一场戏。** 两者都是大氧化时的厌氧避难，stub 自己写着正文见 ch006，图上却分成 branch 与 descent 两个节点。
4. **LUCA 边倒着走。** ch002 的 `scene_ma` 是 3750，hub-luca 的 `t_ga` 是 3.8（3800 Ma）。边从较年轻的章指向更老的枢纽。设计图里 LUCA 本应在细菌章之前。
