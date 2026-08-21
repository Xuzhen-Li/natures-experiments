# Evolution Novel — 进化小说项目 / Evolution Novel Project

> **现网产品：科学探索** — [`evo-novel/graph/web/explore.html`](evo-novel/graph/web/explore.html)（OneZoom × 小地球）。网状选线小说是库存图层。线性连载是写作管线。
> **English Summary:** Live reader is a science explorer (`explore.html`). Writing pipeline + OA library remain; the open-world novel is inventory, not the nav.

## 目标

- 建成可探索的进化开放世界（选线 + 跨支线联系）
- 用科学门禁保证科普深度；信源用合法 OA / 公版书 + 分级科普站
- Auto 执行写作；Fable 5 负责设计规格

## 状态

- 线性技能包已落地；Ch.002 / Ch.005 定稿；游标 `ch003`
- ~1000 章大纲已建（remap 基底）
- **探索壳已落地**（`explore.html` · OneZoom × 小地球）；网状小说图层仍是库存
- 合法书库索引 + 科普网站索引已建（`references/`）

## 打开探索页

```bash
python3 serve_evo.py --port 8790 --offline
# http://127.0.0.1:8790/evo-novel/graph/web/explore.html
```

不要用裸 `python3 -m http.server` 开树（没有 `/API` 就没有缩略图）。

## 关键入口

| 入口 | 路径 |
|------|------|
| 现网阅读壳 | [research/fable5-science-first-shell.md](research/fable5-science-first-shell.md) · [explore.html](evo-novel/graph/web/explore.html) |
| 开放世界策略（库存） | [00-open-world-strategy.md](00-open-world-strategy.md) |
| 网状设计（Fable 5） | [research/fable5-network-tree-design.md](research/fable5-network-tree-design.md) |
| 见闻：游戏无限地图 ↔ 选线（只偷规则） | [../../ai-use-note/tools/godot-idle-pixel-workflow.md](../../ai-use-note/tools/godot-idle-pixel-workflow.md) §7.1 |
| 线性工作流设计 | [research/fable5-workflow-design.md](research/fable5-workflow-design.md) |
| 编排铁律 | [AGENTS.md](AGENTS.md) |
| 合法书库 | [references/oa-library.md](references/oa-library.md) |
| 科普网站 | [references/biology-sites.md](references/biology-sites.md) |
| 章表大纲 | [evo-novel/outline/00-series-outline.md](evo-novel/outline/00-series-outline.md) |

触发：「写下一章」→ 线性循环；「按网状方案落地」→ 建 `graph/` 与 next-node。

## 运行方式

- 纯 Markdown + Cursor/Claude agent。无 Python 小说引擎。
- 书籍：只下载公版 / OA；OpenStax PDF 请用浏览器从官网保存（见 `references/fetch-oa-books.sh`）。

## 项目结构

| 目录 | 大小 | 内容 |
|------|------|------|
| `evo-novel/` | ~98M | 正文、bible、truth、outline、chapters、graph web 阅读壳 |
| `vendor/OZtree/` | ~2.2G | **OneZoom 本地全量镜像**（客户端 + 拓扑 + 元数据库 + 缩略图），见下 |
| `agents/` / `workflows/` / `prompts/` | 小 | 自动连载技能包 |
| `research/` | 小 | Fable 5 设计 + 外部参考 |
| `references/` | ~123M | OA 书库、科普站、写作书单（PDF 不进 git） |
| `analysis/` / `notes/` / `templates/` | 小 | 拆书与写作资产 |

## OneZoom 本地镜像（可完全离线）

生命之树阅读体验直接复刻 OneZoom，并本地化了它的**全量数据库**，作为后续大改的基座。

- **开发日志 / 运行说明**：[vendor/OZtree/localdb/README.md](vendor/OZtree/localdb/README.md)
- **打开产品**：仓库根 `python3 serve_evo.py --port 8790 --offline` → `explore.html`（静态 + `/API`）
- **仅调试树**：`cd vendor/OZtree/localdb && CRAWL=0 bash start_local.sh` → <http://127.0.0.1:8799/local.html>（不是产品入口）
- **数据规模**：2.21M 节点 + 2.228M 叶子（连续无缺口）、俗名/IUCN/图片记录齐全、77,777 张缩略图，`oz.sqlite` ~560MB。
- **git 策略**：代码进版本；巨型可重建产物（`oz.sqlite`、`static/FinalOutputs/img/`、`node_modules/`、`backups/`）按 `.gitignore` 排除，用脚本重建。

## 下一步

1. 本机运行 `bash references/fetch-oa-books.sh`，并浏览器下载 OpenStax Biology 2e PDF
2. 「按网状方案落地」→ 新手村可玩环
3. 补 Ch.001 / Ch.003–004，并挂上 graph 边
4. 平台选择与首发（可选）
5. （可选）宣传试片已退役：[`evo-novel/graph/web/attic/promo-scroll-world/`](evo-novel/graph/web/attic/promo-scroll-world/)（retired 2026-08-21）

## 最近整理

- 2026-08-13 网状设计附录：游戏无限地图只对齐 tile 规则，不引入 FrameRonin（见闻 [godot-idle-pixel-workflow.md](../../ai-use-note/tools/godot-idle-pixel-workflow.md)）
- 2026-08-21 死页面归档 `evo-novel/graph/web/attic/`（`app.html` / `timeline.html` / promo-scroll-world）
- 2026-08-12 scroll-world 试片壳（现 `attic/promo-scroll-world/`；付费素材未生成）
- 2026-07-22 **OneZoom 本地全量镜像完成并完全离线**（数据 560MB + 图片 0.53GB）；git 存档点 `03eff0c`；生成压缩备份；清理垃圾（历史 tree 版本 141→6、日志/fixture/Finder 副本）。详见 [vendor/OZtree/localdb/README.md](vendor/OZtree/localdb/README.md)。
- 2026-07-17 开放世界策略锁定；OA/科普索引；网状树设计；线性技能包 + Ch.002 dry-run；~1000 章大纲
- 2026-07-13 从 `novel_writing/` 迁入 `projects/evolution-novel/`
