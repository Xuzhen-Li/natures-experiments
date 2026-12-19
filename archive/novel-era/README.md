# 小说连载时代封存（novel-era）

本目录封存 **2026 年进化小说连载时代** 的完整资产。所有文件均以 `mv` 迁入，**零删除**，并保留迁入前的相对路径形状（`archive/novel-era/evo-novel/...` 对应原来的 `evo-novel/...`），便于按旧路径回查。

## 这里有什么

- **定稿正文 5 篇**：`evo-novel/chapters/final/ch002`–`ch006`
- **ch001 蓝图**：`evo-novel/chapters/chapter-001-blueprint.md`（当时未写成定稿）
- **章节草稿目录与写作报告**：`evo-novel/chapters/drafts/`、`evo-novel/chapters/reports/`
- **v2 大纲（约 1000 格连载网格）**：`evo-novel/outline/`（含 `00-series-outline.md` 与 `v2/`）
- **圣经、真相账本、世界观、故事弧、角色原型**：`bible/`、`truth/`、`world/`、`arcs/`、`characters/`
- **已被取代的连载总纲**：`evo-novel/00-master-plan.md`
- **网状小说图层**：`graph/index.json`、`asides/`、`hubs/`、`events/`、`stubs/`、`remap/`、`map.md`、`spacetime-map.md`、`viewer/spacetime-3d.html`
- **旧大纲 / 故事网机器数据与构建校验脚本**：`graph/web/data/` 下的 `outline_v2*.json`、`story_network.json`，以及对应的 build / check / budget / place / resolve / index_tree_hooks 脚本与测试

这些材料记录的是「线性连载 + 网状选线小说」产品，不再作为现网阅读入口。

## 现在的项目在哪里

现行产品是 **「天然实验 · Nature's Experiments」**：

- 物种档案真源：仓库根目录 [`species/`](../../species/)
- 现网探索页：[`evo-novel/graph/web/explore.html`](../../evo-novel/graph/web/explore.html)
- 本机打开：`python3 serve_evo.py --port 8790 --offline`  
  然后访问 `http://127.0.0.1:8790/evo-novel/graph/web/explore.html`  
  或仓库根 [`index.html`](../../index.html)

地球史正典仍留在 `evo-novel/canon/`，生命树脊柱与 27 纪数据仍留在 `evo-novel/graph/web/data/`，不在本封存目录内。

## 第二批：旧小说工具与写作辅助目录（2026-12-19）

同日将仓库根目录仍属小说连载时代的工具与写作辅助材料，继续以 `mv` 迁入本目录，**零删除**，相对路径形状保持不变。

- **角色 prompt**：`agents/`（`composer.md`、`planner.md`、`polisher.md`、`reviewer.md`、`router.md`、`science-qa.md`、`settler.md`、`writer.md`）
- **共享门禁与文风片段**：`prompts/`（`contracts.md`、`craft-gate.md`、`de-ai-checklist.md`、`science-gate.md`、`style-card.md`）
- **写作模板**：`templates/`（`chapter-outline.md`、`character-card.md`、`world-building.md`）
- **技法笔记**：`notes/`（`01`–`10`）
- **拆书与写作法则**：`analysis/`
- **过时策略稿**：`00-open-world-strategy.md`、`00-strategy.md`
- **旧小说流程 6 份**：`workflows/next-chapter.md`、`workflows/new-book.md`、`workflows/science-fix.md`、`workflows/oa-aside-fill.md`、`workflows/takeover.md`、`workflows/audit-only.md`

仓库根目录 `workflows/` 仍保留现用流程：`explore-audit.md`、`earth-globe.md`、`taxon-intro-fill.md`、`art-pipeline.md`。

## 第三批：过渡期扁平物种档案（2026-12-20）

4 份 M0 扁平副本已升级为七级分类学目录树（`species/<界>/<门>/<纲>/<目>/<科>/<属>/<种>/README.md`），41 键 JSON 与原文逐键对齐。旧扁平文件以 `mv` 迁入 [`flat-species-m0/`](flat-species-m0/)，**零删除**：

- `flat-species-m0/giraffe.md`
- `flat-species-m0/welwitschia-mirabilis.md`
- `flat-species-m0/turritopsis-dohrnii.md`
- `flat-species-m0/moloch-horridus.md`

现行阅读入口是七级目录树与自动生成的 [`species/README.md`](../../species/README.md)。
