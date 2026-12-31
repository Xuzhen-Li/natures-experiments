---
title: "Vol.1 Network Remap — ch001–065 → graph"
tags: [evolution-novel, graph, remap]
created: 2026-07-17
updated: 2026-07-17
status: budding
---

# Vol.1 网状重映射（ch001–065）

> **English Summary:** Maps linear Vol.1 outline IDs onto the open-world graph: primary path, hubs, events, and branch stubs. Filename IDs stay stable (`ch002`, `ch005`).

## 原则

1. **零改名**：`ch002-first-famine` / `ch005-goe` 文件名保留。
2. **线性 outline = 内容库存 + 原路径**：v1 卷表已退役，见 [vol01-origin.md](../../../../../research/attic/outline-v1/volumes/vol01-origin.md)。
3. **图 = 导航层**：本文件 + [`../index.json`](../index.json) 定义边与时空坐标。

## 已落地节点（新手村 → GOE）

| Linear ID | Graph role | T (Ga) | S (0–10) | C | Status |
|-----------|------------|--------|----------|---|--------|
| ch001 | tutorial | 4.0 | 2.5 | mol | blueprint |
| ch002 | story | 3.75 | 0.8 | bac | **final** |
| — | **hub-luca** | 3.8 | 1.5 | mol | hub |
| ch003 | chapter stub | 3.5 | 3.0 | bac | stub |
| ch004 | chapter stub | 2.8 | 3.5 | bac | stub |
| ch005 | story | 2.4 | 3.8 | bac | **final** |
| ch006 | story | 2.4 | 0.8 | bac | **final**（氧气是毒） |
| nd-bac-014 | branch stub | 2.4 | 0.8 | bac | stub→ch006 |
| — | **ev-goe** | 2.4 | 5.0 | — | event |
| ch006-euk | foreshadow | 2.0 | 4.0 | euk | planned |

## 原路径（primary_path）

```
ch001 → ch002 → hub-luca → ch003 → ch004 → ch005 → ch006
                                    ↘ nd-bac-014 ──┐
                                      ch005/ch006 ─┼→ ev-goe（共享事件）
                                      ch005 ─·─→ ch006-euk（内共生伏笔）
```

权威数据：[`../index.json`](../index.json) · 3D：[`../viewer/spacetime-3d.html`](../viewer/spacetime-3d.html)

## 其余 ch006–ch065（待扩展）

| 块 | 建议图角色 | 备注 |
|----|------------|------|
| ch006–015 | 真核前奏 / 内共生入口 | 加 `hub-euk` 后再开枝 |
| ch016–030 | 多细胞 / 寒武前 | 动物线萌芽 |
| ch031–050 | 陆地登陆相关预热 | 与 vol2 交界 |
| ch051–065 | Vol.1 收束 + 钩子 | 保持原路径默认 |

**操作**：写下一章时用 `workflows/next-chapter.md`（线性）或日后 `next-node.md`（网状）；新节点先加 stub + `index.json` 边，再写正文。

## 时空坐标约定

见 [`../spacetime-map.md`](../spacetime-map.md)。3D 可视化：[`../viewer/spacetime-3d.html`](../viewer/spacetime-3d.html)。
