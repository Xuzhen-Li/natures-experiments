---
name: EVO spine-first
supersedes: ~/.cursor/plans/evo_completion_roadmap_45ffea09.plan.md
created: 2026-10-03
---

# EVO 脊柱优先计划（Spine-first）

**English Summary:** Tree, period scrubber and chapters run on three unsynced clocks. Build one verified clade spine table, make every clock read it, write one chapter-placement rule, thicken period background with a sourced layer, archive dead docs. Only then resume ch007.

用户决定（2026-10-03）：先建脊柱；27 篇纪短文不动，另加一层；退役文档移进 `research/attic/`。

执行：Grok 4.7 子代理干活；Opus 只拆分、审核、验收。每步结束 `python3 evo-novel/graph/web/data/audit_explore.py` 必须 PASS。

## S1 类群脊柱表

- 新文件 `evo-novel/graph/web/data/clade_spine.json`，由 `build_clade_spine.py` 生成，种子名单写在脚本里。
- 范围：`vendor/OZtree/taxon_intros.json` 全部键 + `index.json` 节点用到的类群 + `canon/clade-lanes.md` 的类群。
- 每行：`key`、`sci_name`、`label_zh`、`ott`、`oz_age_ma`、`origin_ma`、`origin_kind`（`oz_node` / `text`）、`origin_source`、`signpost_period`。
- OTT 只取本地 `oz.sqlite` 里存在、且名字与学名一致的节点；查不到就填 null，不猜。
- `origin_ma`：有 OneZoom 年龄就用它；没有就用正典或 OpenStax 区间，附来源；仍没有就填 null 并标 `[待确认]`。
- 已知错误必须在表里修正：Amniota 229558 是 Theria，应为 229560；Plantae 543 是叶子；Cyanobacteria 877769、Dinosauria 90215、Embryophyta 5342317 本地不存在。
- 同步修正 `resolve_story_otts.py`、`gen_zh_names.py` 里的手填 OTT，改成读脊柱表或与之一致。
- 单测 `test_clade_spine.py`：每个非空 OTT 在本地库存在且名字匹配；`origin_ma` 非空时 `origin_kind` 与来源也非空；Amniota 为 229560。

## S2 三把钟都读脊柱

- `explore-resolve.js`：删除重复的 `periodFromMa` / `originMaForIntro` / `isFutureClade` / `futureCladeMessage`（只留一份）。
- `isFutureClade` 用脊柱 `origin_ma`；脊柱无值时退回 `period_hint`。
- 导读「去往」只列脊柱里 OTT 非空的名；路标纪用 `signpost_period`。
- 树剪枝（`time_prune.js`）不动。
- 单测：哺乳类在侏罗纪（约 170 Ma）可飞；真菌在拉伸纪（约 900 Ma）可飞；后鞭毛生物在 1500 Ma 不可飞。

## S3 章节放置规则

- 规则写进 `evo-novel/graph/remap/chapter-attach.md`：每章 `scene_ma` + `pov_clade`（脊柱键或 null）。
- `period_id` 由 `scene_ma` 推出；`ott` 取脊柱。`pov_clade` 为 null 的章只挂纪，不显示飞树按钮。
- 校验脚本 `place_chapters.py --check`：`period_id` 与 `scene_ma` 一致；`pov_clade` 的 `origin_ma` ≥ `scene_ma`；无文件的预留节点（如 `ch006-euk`）不显示飞树按钮。
- 回填 ch001–ch006 与现有 nd-* 节点；ch001 的 4.0 Ga 与冥古宙标注二选一，由 Opus 读正文后定。
- 给 ch007–ch016 各提一行放置建议，写进同一文件，不改大纲正文。

## S4 纪背景加一层

- 改生成器 `gen_earth_state.py`，不手改 `earth_state.json`。
- 每纪新增一层带来源的「这时活着什么 / 发生什么」，素材只取 `canon/earth-history.md`、`canon/life-history.md`、`canon/clade-lanes.md`、OpenStax、ICS。
- 显示已存的灭绝损失百分比；来源能映射到 URL 的做成链接。
- 只有地层年表做来源的纪不显示氧气百分比徽章。
- 修事实：寒武纪 / 奥陶纪界线 485.4 → 486.9 Ma（短文里只改这个数，不改其他文字）。
- 去掉导语对短文开头的重复。

## S5 文档归位

- 已退役和已被替代的文档 `git mv` 到 `research/attic/`，修好仓库内入链。清单先交 Opus 审核再移动。
- 修正：`AGENTS.md` 的 3D 页指针；`state.yaml` 的 `graph.entry` 和 `viewer_3d`；README 游标；`00-master-plan.md` 顶部注明已被 `00-series-outline.md` 取代。
- `AGENTS.md` 写明 8 份必读：AGENTS、PRODUCT、science-first-shell、DESIGN、00-series-outline、state.yaml、chapter-attach、explore-audit / next-chapter。

## S6 恢复连载

- ch005 账本冲突（36 ATP、O₂ 1–2%、安努视角）按正典收口。
- ch007 按 S3 规则放置后，走 `next-chapter` 双门禁。

## 不做

- 不复活搜索；不改默认螺旋视图；不覆盖 `ch006-euk`；不编造介绍、OTT、DOI。
- 不提交 `.superpowers/`、`.cursor/settings.json`、`oz.sqlite*`、缩略图目录。
- README 里用户自己加的 2026-09-12 那一行保留原样。
