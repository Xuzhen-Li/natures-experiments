# 产品策略 — 网状选线 × 开放世界（库存图层）

> **2026-08-18：** 这是**库存 / 日后图层**，不是现网主导航。现网产品是科学探索页 [`../../evo-novel/graph/web/explore.html`](../../evo-novel/graph/web/explore.html)，见 [`../../research/fable5-science-first-shell.md`](../../research/fable5-science-first-shell.md)。
>
> **English Summary:** Inventory layer (2026-07-17 lock): phylogenetic open-world novel. **Not** the live reader nav as of 2026-08-18.

## 一句话

**库存图层：** 生命之树选线（分子新手村 → 系统发育树选线 → 横向网 → 共享大事件）。读者默认入口是 [`explore.html`](../../evo-novel/graph/web/explore.html)；小说是旁白，定稿 ch002–ch006。

## 为什么「开放世界」讨人喜欢（要保留的体验）

| 玩家/读者爽点 | EVO 对应 | 设计约束 |
|---------------|----------|----------|
| 我选路线 | clade-hub 选谱系 | 每岔口 ≤4 选项，标注 trade-off |
| 地图可逛 | `graph/map.md` + hub 页 | v1 Markdown；日后 web 读 `index.json` |
| 同世界不同人生 | 同场不同视角（GOE/大灭绝） | `event` 节点多进多出 |
| 养成/构筑 | 轻量 trait loadout | 叙事数值，不做数值战系统 |
| 可回去重开 | 任意 hub 跳线；主线 `primary` 仍在 | 不删线性读法 |
| 世界有深度 | 科普证据链 + OA 书库 | ScienceQA 门禁不降 |

## 与线性大纲的关系

```
开放世界体验（库存图层；默认入口是 explore.html）
        ↑ 图层
graph / next-node / BranchPlanner …
        ↑ remap
~1000 章线性 outline（内容库存）
        ↑ 科学底座
OA 书 + biology-sites + 本地 F&H PDF（只读）
```

- **内容生产**：仍可按卷写；写入时带 graph frontmatter。
- **读者默认路径**：`explore.html`。小说是旁白；定稿 ch002–ch006，不是 ch001→ch1000 强制顺序。
- **权威设计**：[`research/fable5-network-tree-design.md`](../../research/fable5-network-tree-design.md)

## 落地优先级（建议）

1. **信源层**（本轮）— `references/oa-library.md` + `biology-sites.md` + 公版书下载  
2. **图层脚手架** — graph 层已在（`map.md` / `index.json`），作库存；START 入口已退役  
3. **新手村 3–5 节点可玩环** — 教学选择 → LUCA hub  
4. **定稿 ch002–ch006** — 下一章 ch007  
5. **再扩支线** — 细菌/古菌/真核干道

## 明确不做（防范围爆炸）

- 不做 MMO / 实时多人  
- 不做复杂战斗数值  
- 不把开放世界做成「无限随机生成」——分支必须科学合法  
- 不下载未授权商业书

## 成功标准（体验）

读者能在 **不读完全部 1000 章** 的情况下：

1. 从新手村走完一次教学选择；  
2. 在 LUCA 或光合岔口选一条线；  
3. 撞上一个共享事件并从第二视角回看；  
4. 章末注释能点到 OA/科普 URL 或 DOI。
