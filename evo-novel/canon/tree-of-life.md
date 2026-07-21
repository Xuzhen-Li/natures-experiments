---
title: "Tree of Life Canon — 生命之树正典"
tags: [evolution-novel, canon, tree-of-life, endosymbiosis, phylogeny]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
---

# Tree of Life — 全分支教材支架

> **English Summary:** Complete textbook scaffold (~430+ nodes). No major animal phylum omitted; insects/birds/mammals to order; angiosperms to major orders; fungi phyla + protist supergroups. Data: [`../graph/web/data/canon-pack.json`](../graph/web/data/canon-pack.json). Rebuild: [`../graph/web/data/build_tree_expand.py`](../graph/web/data/build_tree_expand.py).

## Coverage（不要漏支）

| 层 | 覆盖 |
|----|------|
| 域 | Bacteria / Archaea / Eukarya + LUCA + 内共生 |
| 细菌 / 古菌 | OpenStax 主要门 + Asgard 四支（Spang 2015） |
| 原生生物 | Excavata / SAR / Archaeplastida / Amorphea 全超群 |
| 植物 | 苔藓三门 · 维管 · 蕨纲 · 裸子四目 · 被子植物主要目 + 大科 |
| 真菌 | Cryptomycota→Basidiomycota 各门 + 主要纲 |
| 动物 | OpenStax Ch.27–28 + 标准小门（铠甲、动吻、鳃曳、有爪、缓步、腕足、外肛…） |
| 节肢 | 四亚门 · 昆虫纲 **28 目** |
| 脊索 | 盲鳗→鸟兽全纲；鸟 **~38 目**；哺乳现生目全；灵长到科/属/种 |

## Sources

- OpenStax Biology 2e（多样性章节）
- Understanding Evolution
- Spang et al. 2015 *Nature* [doi:10.1038/nature14447](https://doi.org/10.1038/nature14447)

节点默认 `confidence: A`、`pending: false`。对立假说只用虚线边 + contested 面板。

## Contested

1. 三域 vs Asgard 二域  
2. 后生动物基底（Porifera / Ctenophora；Placozoa 保留）

## Links

- UI: [`../graph/web/pixel-canon.html`](../graph/web/pixel-canon.html)
- Lanes: [clade-lanes.md](clade-lanes.md)
- Index: [00-canon-index.md](00-canon-index.md)
