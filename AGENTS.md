# AGENTS.md — EVO 进化史诗自动连载编排入口

> Cursor / Claude Code 打开本项目时读取本文件。
> **产品主策略：网状选线 × 开放世界**（见 `00-open-world-strategy.md`）。阅读壳主入口 = [`evo-novel/graph/web/app.html`](evo-novel/graph/web/app.html)（纵览 / 生命树 / 地球史）。线性 `next-chapter` 仍可用；图感知 `next-node` 见 `research/fable5-network-tree-design.md`。
> **English Summary:** Router for filesystem-as-memory pipeline. Primary reader = unified `app.html`; novel graph + linear chapter loop coexist.

## 铁律

1. 只写本目录（`evolution-novel/`）内文件。
2. **进 `final/` 必须** ScienceQA ∈ {PASS, PASS_WITH_PENDING} **且** Reviewer ∈ {PASS, PASS_WITH_NOTES}，或人工 override 记入 `evo-novel/truth/state.yaml.overrides`。
3. 世界观/弧线/角色正文只通过相对链接引用，不复制进 `truth/` / `bible/`。
4. 未知科学标 `[待确认]`，禁止把领域通识伪装成某论文事实。科学优先引用 [`references/oa-library.md`](references/oa-library.md) 与 [`references/biology-sites.md`](references/biology-sites.md)。
5. 主角 Mode C：命名多物种 POV。章配方：科学~100 → 故事~2500 → 钩子+注释~100，全章 2500–3000 字。
6. 执行模型是 **Auto**；线性规格见 `research/fable5-workflow-design.md`；网状连载见 `research/fable5-network-tree-design.md`；**阅读壳主入口 = `evo-novel/graph/web/app.html`**（设计背景见 `research/fable5-poe-network-atlas-design.md`）。Ralph 循环见 [`.ralph/`](.ralph/)。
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

## 记忆层

- [evo-novel/bible/bible.md](evo-novel/bible/bible.md)
- [evo-novel/truth/](evo-novel/truth/) — ledger / foreshadow / timeline / science-claims / state.yaml
- [evo-novel/outline/00-series-outline.md](evo-novel/outline/00-series-outline.md) — ~1000 章库存（remap 到图）
- **网状图层（已脚手架）**
  - [evo-novel/graph/START.md](evo-novel/graph/START.md) — 新手村入口
  - [evo-novel/graph/index.json](evo-novel/graph/index.json) — 节点/边权威数据
  - [evo-novel/graph/map.md](evo-novel/graph/map.md) — 2D 系统发育图
  - [evo-novel/graph/viewer/spacetime-3d.html](evo-novel/graph/viewer/spacetime-3d.html) — **3D 时间×空间×谱系地图**（浏览器打开）
  - [evo-novel/graph/spacetime-map.md](evo-novel/graph/spacetime-map.md) — 坐标表
  - [evo-novel/graph/remap/vol01-network.md](evo-novel/graph/remap/vol01-network.md) — Vol.1 线性→网状映射

## 信源

- [references/oa-library.md](references/oa-library.md) — 合法开放书库
- [references/biology-sites.md](references/biology-sites.md) — 科普网站分级
- [00-open-world-strategy.md](00-open-world-strategy.md) — 开放世界产品策略
- [research/fable5-poe-network-atlas-design.md](research/fable5-poe-network-atlas-design.md) — **网状天赋图**（主阅读壳）
- [research/fable5-web-art-pipeline-design.md](research/fable5-web-art-pipeline-design.md) — **程序像素图**（纪/事件/徽章生成管线）
- [research/storm/](research/storm/) — Storm 调研（ToL / PoE UX / pixel maps）
- [research/fable5-evo-spacetime-book-design.md](research/fable5-evo-spacetime-book-design.md) — 旧版时空演化书（dendrogram）
- [research/benchmark-tol-earth-web-ux.md](research/benchmark-tol-earth-web-ux.md) — OneZoom / Lifemap / EarthViewer 对标

## 触发语

- 「写下一章」→ `next-chapter`
- 「按网状方案落地」→ 实现 `fable5-network-tree-design.md` 的 graph 层
- 「天赋图 / network atlas / 打开网状图 / 打开总页面」→ [`evo-novel/graph/web/app.html`](evo-novel/graph/web/app.html)
- 「重生像素图 / art pipeline / 艺术管线」→ [`workflows/art-pipeline.md`](workflows/art-pipeline.md)
- 「小地球 / 地球史分区 / earth globe」→ [`workflows/earth-globe.md`](workflows/earth-globe.md)（设计 [`research/fable5-earth-globe-design.md`](research/fable5-earth-globe-design.md)；参照 `vendor/ancient-earth` MIT）
- 「生命树×地球史时间轴 / 时间轴联动」→ [`evo-novel/graph/web/timeline.html`](evo-novel/graph/web/timeline.html)（树+小地球共享一条滑轨，见 `workflows/earth-globe.md` §Phase E）
- 「演化书 / spacetime book」→ `app.html#tree`（旧 book.html 已删除）

## 阅读壳优先级

1. **总页面** `evo-novel/graph/web/app.html`（`#overview` · `#tree` · `#earth`）
2. 外链权威：OneZoom · Lifemap · EarthViewer · ICS Chart
