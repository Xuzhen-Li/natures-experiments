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
