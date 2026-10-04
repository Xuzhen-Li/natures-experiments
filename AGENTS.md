# AGENTS.md — EVO 进化史诗自动连载编排入口

> Cursor / Claude Code 打开本项目时读取本文件。
> **现网产品：科学探索** — 主入口 [`evo-novel/graph/web/explore.html`](evo-novel/graph/web/explore.html)（OneZoom × 小地球；结构 [`research/fable5-science-first-shell.md`](research/fable5-science-first-shell.md)；视觉 [`DESIGN.md`](DESIGN.md)）。用 [`serve_evo.py`](serve_evo.py) 打开。网状选线小说是**库存图层**（[`00-open-world-strategy.md`](00-open-world-strategy.md)），不是主导航。线性 `next-chapter` 仍可写库存。
> **English Summary:** Router for the writing pipeline. Live reader = `explore.html` science explorer (OneZoom × globe). Novel graph is an aside, not the nav.

## 必读（8 份）

1. [AGENTS.md](AGENTS.md) — 本入口
2. [PRODUCT.md](PRODUCT.md) — 产品定义
3. [research/fable5-science-first-shell.md](research/fable5-science-first-shell.md) — 现网阅读壳
4. [DESIGN.md](DESIGN.md) — 视觉
5. [evo-novel/outline/00-series-outline.md](evo-novel/outline/00-series-outline.md) — 章节与卷图（11 卷，仅 Mode C）
6. [evo-novel/truth/state.yaml](evo-novel/truth/state.yaml) — 连载游标
7. [evo-novel/graph/remap/chapter-attach.md](evo-novel/graph/remap/chapter-attach.md) — 章如何挂到树上
8. [workflows/explore-audit.md](workflows/explore-audit.md) / [workflows/next-chapter.md](workflows/next-chapter.md) — 探索页审核 / 写下一章

## 铁律

1. 只写本目录（`evolution-novel/`）内文件。
2. **进 `final/` 必须** ScienceQA ∈ {PASS, PASS_WITH_PENDING} **且** Reviewer ∈ {PASS, PASS_WITH_NOTES}，或人工 override 记入 `evo-novel/truth/state.yaml.overrides`。
3. 世界观/弧线/角色正文只通过相对链接引用，不复制进 `truth/` / `bible/`。
4. 未知科学标 `[待确认]`，禁止把领域通识伪装成某论文事实。科学优先引用 [`references/oa-library.md`](references/oa-library.md) 与 [`references/biology-sites.md`](references/biology-sites.md)。
5. 主角 Mode C：命名多物种 POV。章配方：科学~100 → 故事~2500 → 钩子+注释~100，全章 2500–3000 字。
6. 执行模型是 **Auto**；线性规格见 `research/fable5-workflow-design.md`；网状连载库存见 `research/fable5-network-tree-design.md`；**阅读壳主入口 = `evo-novel/graph/web/explore.html`**。日常循环见 [workflows/next-chapter.md](workflows/next-chapter.md)；Ralph 脚手架已归档于 [research/attic/ralph/](research/attic/ralph/)。
7. 书籍下载仅限公版 / OA；禁止镜像未授权商业电子书。

## 角色索引

| 角色 | 文件 | 职责 |
|------|------|------|
| Router | [agents/router.md](agents/router.md) | 选工作流 / 下一步 |
| Planner | [agents/planner.md](agents/planner.md) | 下一章 [PLAN] |
| Composer | [agents/composer.md](agents/composer.md) | [COMPOSER_PACK] |
| Writer | [agents/writer.md](agents/writer.md) | 写 drafts/ |
| ScienceQA | [agents/science-qa.md](agents/science-qa.md) | 科学门禁 |
| Reviewer | [agents/reviewer.md](agents/reviewer.md) | 技法门禁 |
| Polisher | [agents/polisher.md](agents/polisher.md) | 去 AI 味 |
| Settler | [agents/settler.md](agents/settler.md) | 归档 + 更新 truth |

## 工作流

| 工作流 | 何时 |
|--------|------|
| [workflows/new-book.md](workflows/new-book.md) | 首次建库 |
| [workflows/takeover.md](workflows/takeover.md) | 接管存量章节 |
| [workflows/next-chapter.md](workflows/next-chapter.md) | 线性循环（现状默认） |
| [workflows/audit-only.md](workflows/audit-only.md) | 只审不写 |
| [workflows/science-fix.md](workflows/science-fix.md) | 修科学待办 |
| [workflows/taxon-intro-fill.md](workflows/taxon-intro-fill.md) | 补旗舰类群介绍 |
| [workflows/explore-audit.md](workflows/explore-audit.md) | 探索页审核门禁 |
| [workflows/oa-aside-fill.md](workflows/oa-aside-fill.md) | 从 OA/公版书拆场面补旁白 |

## 记忆层

- [evo-novel/bible/bible.md](evo-novel/bible/bible.md)
- [evo-novel/truth/](evo-novel/truth/) — ledger / foreshadow / timeline / science-claims / state.yaml
- [evo-novel/outline/00-series-outline.md](evo-novel/outline/00-series-outline.md) — ~1000 章库存（remap 到图）
- **网状图层（已脚手架）**
  - [evo-novel/graph/web/explore.html](evo-novel/graph/web/explore.html) — 现网入口
  - [evo-novel/graph/index.json](evo-novel/graph/index.json) — 节点/边权威数据
  - [evo-novel/graph/map.md](evo-novel/graph/map.md) — 2D 系统发育图
  - [evo-novel/graph/spacetime-map.md](evo-novel/graph/spacetime-map.md) — T×S×C 坐标库存
  - [evo-novel/graph/remap/vol01-network.md](evo-novel/graph/remap/vol01-network.md) — Vol.1 线性→网状映射

## 信源

- [references/oa-library.md](references/oa-library.md) — 合法开放书库
- [references/biology-sites.md](references/biology-sites.md) — 科普网站分级
- [research/fable5-science-first-shell.md](research/fable5-science-first-shell.md) — **现网阅读壳**
- [research/fable5-explorer-text-data.md](research/fable5-explorer-text-data.md) — 探索页文字接地（Wave A 类群介绍）
- [00-open-world-strategy.md](00-open-world-strategy.md) — 开放世界小说（库存图层，非现网主导航）
- [research/attic/fable5-poe-network-atlas-design.md](research/attic/fable5-poe-network-atlas-design.md) — 旧 PoE 天赋图（已退役）
- [research/fable5-web-art-pipeline-design.md](research/fable5-web-art-pipeline-design.md) — **程序像素图**（纪/事件/徽章生成管线）
- [research/storm/](research/storm/) — Storm 调研（ToL / PoE UX / pixel maps）
- [research/attic/fable5-evo-spacetime-book-design.md](research/attic/fable5-evo-spacetime-book-design.md) — 旧版时空演化书（dendrogram）
- [research/benchmark-tol-earth-web-ux.md](research/benchmark-tol-earth-web-ux.md) — OneZoom / Lifemap / EarthViewer 对标

## 触发语

- 「写下一章」→ `next-chapter`
- 「跑一轮」→ 先过 [`workflows/explore-audit.md`](workflows/explore-audit.md)；再选 **A 轮**（[`workflows/taxon-intro-fill.md`](workflows/taxon-intro-fill.md) 补 10–15 条 Wave B 介绍）或 **B 轮**（[`workflows/next-chapter.md`](workflows/next-chapter.md) 写一章库存）。档间背景节奏：L1–L4 每验收一档插一轮。不复活搜索框、不编造介绍。
- 「按网状方案落地」→ graph 层已在，是库存（[`research/fable5-network-tree-design.md`](research/fable5-network-tree-design.md)）；不是现网入口
- 「天赋图 / network atlas / 打开网状图 / 打开总页面」→ [`evo-novel/graph/web/explore.html`](evo-novel/graph/web/explore.html)
- 「补类群介绍」→ [`workflows/taxon-intro-fill.md`](workflows/taxon-intro-fill.md)
- 「审核探索页」→ [`workflows/explore-audit.md`](workflows/explore-audit.md)
- 「拆书补旁白」→ [`workflows/oa-aside-fill.md`](workflows/oa-aside-fill.md)
- 「重生像素图 / art pipeline / 艺术管线」→ [`workflows/art-pipeline.md`](workflows/art-pipeline.md)
- 「小地球 / 地球史分区 / earth globe」→ [`workflows/earth-globe.md`](workflows/earth-globe.md)
- 「生命树×地球史时间轴 / 时间轴联动 / 演化书」→ [`evo-novel/graph/web/explore.html`](evo-novel/graph/web/explore.html)

## 阅读壳优先级

1. **探索页** `evo-novel/graph/web/explore.html`（`serve_evo.py :8790`）
2. 外链权威：OneZoom.org · Lifemap · EarthViewer · ICS Chart
