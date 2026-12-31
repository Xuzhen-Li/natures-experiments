# 全书连载大纲索引 — v2

> **English Summary:** Index of the v2 story grid: lanes × geological periods, 835 rows. Primary chapters (`chNNN`) walk toward humans. Side lanes, forks, crossings, and laterals share that grid. V11 and V12 are off-grid asides (outlines in `v2/asides/`).

网格是车道 × 地质时期。一格是一条血脉在一个纪里的位置。读者沿当前车道往更年轻的纪走。岔口可以进入子车道。交汇是共享的地球事件，这一纪还活着的车道可以换道。横线是写了出处的非祖裔连线，例如内共生。不另选时走主线，主线走向人类。

车道、格子、岔口、交汇、横线的机器可读结果在 [story_network.json](../graph/web/data/story_network.json)。网格怎样从类群脊柱和纪表算出来，见 [网状叙事 v2](../../../../research/fable5-story-network-v2.md)。每卷章数在 [outline_v2_budget.json](../graph/web/data/outline_v2_budget.json)。

## 卷

主线章号是 `chNNN`，沿主线格子往下编。支线章号是 `nd-Lxx-NNN`，`Lxx` 是车道号。下表时期用中文，主线章号、主线章数、支线章数取自预算文件。网格共 835 行：主线 426，支线 409。

| 卷 | 时期 | 主线章号 | 主线 | 支线 | 大纲 |
|----|------|----------|------|------|------|
| V01 | 冥古宙、始太古代、古太古代、中太古代、新太古代、成铁纪 | ch001–ch006 | 6 | 24 | [V01](v2/V01-hadean-siderian.md) |
| V02 | 层侵纪、造山纪、固结纪、盖层纪、延展纪、狭带纪、拉伸纪 | ch007–ch042 | 36 | 19 | [V02](v2/V02-rhyacian-tonian.md) |
| V03 | 成冰纪、埃迪卡拉纪 | ch043–ch075 | 33 | 17 | [V03](v2/V03-cryogenian-ediacaran.md) |
| V04 | 寒武纪、奥陶纪 | ch076–ch125 | 50 | 50 | [V04](v2/V04-cambrian-ordovician.md) |
| V05 | 志留纪、泥盆纪 | ch126–ch170 | 45 | 45 | [V05](v2/V05-silurian-devonian.md) |
| V06 | 石炭纪、二叠纪 | ch171–ch213 | 43 | 42 | [V06](v2/V06-carboniferous-permian.md) |
| V07 | 三叠纪、侏罗纪 | ch214–ch252 | 39 | 71 | [V07](v2/V07-triassic-jurassic.md) |
| V08 | 白垩纪 | ch253–ch284 | 32 | 58 | [V08](v2/V08-cretaceous.md) |
| V09 | 古近纪、新近纪 | ch285–ch345 | 61 | 49 | [V09](v2/V09-paleogene-neogene.md) |
| V10 | 第四纪 | ch346–ch426 | 81 | 34 | [V10](v2/V10-quaternary.md) |

V01 的主线是已经写完的 ch001–ch006。这一卷名义上多出的 14 章主线配额记在 V01 支线（L00、L02）。

## 编号与落位

一章落在哪一格，看两个字段：`scene_ma`（这一场距今百万年）和 `pov_clade`（视角类群在 `clade_spine.json` 里的 key）。车道和纪由这两个字段推出。

检查脚本是 [check_outline_v2.py](../graph/web/data/check_outline_v2.py)，命令 `python3 evo-novel/graph/web/data/check_outline_v2.py`。各卷审阅在 [v2/review/](v2/review/)。

## 不在网格上

| 卷 | 名称 | 章数 | 大纲 |
|----|------|------|------|
| V11 | 他星 | 70 | [V11-xeno](v2/asides/V11-xeno.md) |
| V12 | 框架 | 95 | [V12-frame](v2/asides/V12-frame.md) |

这两卷是旁白，不占网格格子；每行用「挂点」列指向它评注的网格章。V12 的 F&H 列覆盖第 1–6、14、19 章。

## 游标

ch001–ch006 已定稿。下一章是 ch007，格子 L01@rhyacian，行在 [V02](v2/V02-rhyacian-tonian.md)。

## 未决

旧大纲的 Freeman & Herron 二十章覆盖矩阵还在 [v1 归档](../../../../research/attic/outline-v1/00-series-outline-v1.md) 的「F&H 二十章覆盖矩阵」一节，第 1–6、14、19 章已由 V12 覆盖；其余章（7–13、15–18、20）尚未改挂到网格章号。

V10 的 `[待确认]` 已试点核源：[V10-sources](v2/sources/V10-sources.md)（核对报告 [V10-sources-verify](v2/review/V10-sources-verify.md)）。其余卷待办。
