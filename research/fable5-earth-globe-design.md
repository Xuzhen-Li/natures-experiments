---
title: "EVO Small-Earth Globe Design — 与生命树并行的地球史小地球"
tags: [evolution-novel, design, earth-history, globe, paleogeography, fable5]
created: 2026-07-22
updated: 2026-07-22
status: design
audience: team
source_quality: A
---

# EVO Small-Earth Globe · 与生命树并行的地球史小地球

> **English Summary:** Design for a period-by-period "small Earth" that renders a distinct planet per geological interval (land / ocean / biota / atmosphere), shown as a companion panel **beside the (untouched) OneZoom tree**. Recommends copying **Ancient Earth (typpo/ancient-earth, MIT)** — a three.js WebGL globe swapping Scotese/PALEOMAP equirectangular textures — and augmenting it with a data-driven **atmosphere halo + biota cast** from a new sourced table `earth_state.json`. Precambrian (>600 Ma) has no paleogeography texture → stylized procedural globe.
>
> **中文摘要：** 不动 OneZoom 树；在它旁边并行一个「地球史分区」，用一个随地质纪变化的小地球展示陆地/海洋/生物/大气。推荐**抄 Ancient Earth（MIT，three.js 贴图地球）**，再叠加由 `earth_state.json` 驱动的大气光晕与生物图例。>600 Ma 无古地理贴图 → 程序化风格化地球。

**Status:** design（研究完成，待你确认渲染路线后开工）。触发语：「小地球 / 地球史分区 / earth globe」。

---

## 0. 用户意图（本次转向）

1. **树别动了** — OneZoom 生命树保持现状（上一轮的地质纪配色太隐蔽、被否）。
2. **并行一个同级别的「地球史分区」** — 与树并列，不是叠在树上。
3. **旁边一个小地球随地质纪/时间变化显示不同样式**。
4. 小地球要能一眼看出该时期状态：**陆地 · 海洋 · 植物/动物/菌 · 大气**。
5. 流程要求：**先找能抄的 → 配好 skill/工作流 → 查全资料 → 再开工**。

本文即「找能抄的 + 查资料 + 定方案」的产物；工作流见 [`../workflows/earth-globe.md`](../workflows/earth-globe.md)。

---

## 1. 能抄的参照（已核实 + 已落盘）

| 参照 | 形态 | 许可 / 可抄性 | 结论 |
|------|------|--------------|------|
| **Ancient Earth** [typpo/ancient-earth](https://github.com/typpo/ancient-earth) · [演示](https://dinosaurpictures.org/ancient-earth) | three.js WebGL 地球，按时间切换 Scotese 古地理**等距柱状贴图**（26 个时间点 0–600 Ma） | **MIT**（`LICENSE`：可用/改/分发） | **主抄对象**。已 `vendor/ancient-earth/`（8.6MB，含 26 张贴图 + `js/main.js` 221 行 + `three.min.js`）。 |
| **PALEOMAP / Scotese** [earthbyte](https://www.earthbyte.org/paleomap-paleoatlas-for-gplates/) | 古地理/板块重建数据源 | 学术引用 | Ancient Earth 贴图的原始来源；作**署名**，不再单独镜像。 |
| **EarthViewer**（HHMI BioInteractive） | 时间轴拖拽 + 大气/温度/多样性曲线叠加 | 教育站，**外链参考不镜像** | 抄它的**交互隐喻**（时间轴 + 叠加曲线），不抄资源。 |
| **GEOCARB III / COPSE / Royer 2014 / Krause 2022** | CO₂/O₂ 深时曲线 | 论文数据 | 抄**数据**（已进 `earth_state.json`，见 §3）。 |

**关键事实（已核对源码）：** Ancient Earth 贴图命名 `images/scrape/{Ma}Marect.jpg`（`000present` + `020..600`）。`main.js` 只做「时间→贴图文件名→loadTexture 贴到球」，逻辑极薄，非常好改。

**贴图覆盖断点：最深 600 Ma。** 因此 22 纪里：
- **14 纪有真实古地理贴图**：成冰纪…第四纪（Cryogenian→Quaternary）。
- **8 纪无贴图（>600 Ma）**：成铁→拉伸纪（Siderian→Tonian）+ 更早的宙 → 必须**程序化风格化地球**（诚实：无可靠古地理，标示意）。

---

## 2. 方案（三选一，含推荐）

用户既有工作习惯是「先抄出来给我看，我再说怎么改」。因此**先把 Ancient Earth 跑起来**，再谈改法。渲染路线三选一：

### 路线 A — 直接抄 Ancient Earth 贴图地球（真实古地理）
- 真实感强、现成、MIT；14 纪立刻有真古地理。
- 缺：只到 600 Ma；大气/生物不在贴图里（需叠加）；three.js（~600KB）。

### 路线 B — 全程序化「生物圈圆盘/球」（示意，覆盖全 22 纪 + 宙）
- 覆盖完整时间线；轻量（SVG/Canvas）；完全可控「陆/海/植物/动物/菌/大气」符号；与既有像素艺术哲学一致。
- 缺：非真实古地理；美术工作量大。

### ★ 路线 C — 混合（推荐）
- **0–600 Ma：抄 Ancient Earth 贴图球**（真实古地理底）。
- **>600 Ma：程序化风格化球**（无贴图时的诚实回退）。
- **全程叠加数据层**（两种底都叠）：
  - **大气光晕**：颜色/雾度编码该纪 O₂/CO₂/气候（`atmosphere_rgb`）。
  - **生物 cast 图例**：该纪出场生物 token（`cast`：cell/trilobite/fern/dino/mammal…），一眼看「菌→藻→海洋动物→登陆植物→森林→陆生动物→花→草→人」的推进。
  - **状态徽标**：气候（温室/冰室/雪球）、冰盖、海平面、超大陆名。
- 交互抄 EarthViewer：**时间轴滑块 + 上/下一纪**，与 §5 的并行布局联动。

> **推荐 C。** 先落 A 的球（能抄的先抄出来），叠上 §3 数据层，再对 8 个深时纪做程序回退。

---

## 3. 已查全的资料（落盘 `earth_state.json`）

生成器：[`../evo-novel/graph/web/data/gen_earth_state.py`](../evo-novel/graph/web/data/gen_earth_state.py)（读 `earth_timeline.json` 的名字/年代 + 内嵌**带引用**的科学层）。每纪字段：

| 字段 | 含义 | 来源 |
|------|------|------|
| `co2_ppm` | 代表性 CO₂（≈GEOCARB III RCO₂×280ppm；中生代偏高，标 approx） | GEOCARB III (Berner & Kothavala 2001) |
| `o2_pct` | 代表性 O₂%；显生宙 15–25%，石炭—二叠峰 ~30–35% | Berner 2006 GEOCARBSULF · Royer 2014 · Krause 2022 |
| `climate` | greenhouse/transitional/icehouse/snowball | ICS + Royer 2014（冰室 340–260、35–0 Ma） |
| `sea_level` / `ice` | 海平面 / 冰盖等级 | ICS 叙事 |
| `continents` | 超大陆格局（Nuna→Rodinia→Pannotia→Pangaea→裂解→现代） | PALEOMAP/ICS |
| `biosphere` / `cast` | 生物圈开关 + 球上图例 token | ICS 首现叙事 |
| `atmosphere_rgb`/`land_rgb`/`ocean_rgb` | 示意配色（驱动大气光晕与程序球） | 本项目设定 |
| `paleomap_ma` | 最近 Scotese 贴图时间点（0–600Ma，否则 null=程序化） | vendor/ancient-earth |
| `sources` / `confidence` / `pending` | 引用 / 置信 / 待确认 | — |

**诚实标注：** 8 个前寒武纪 O₂/CO₂ 标 `pending=true`、`confidence=C`（GOE 前后分压细节 [待确认]）。CO₂ 全程标 approx（模型量级）。此表是**状态示意**，非古地理、非化石照。

---

## 4. 数据来源（Sources）

- GEOCARB III — Berner & Kothavala 2001, *Am. J. Sci.* doi:10.2475/ajs.301.2.182（含 NOAA 数值表）
- COPSE — Bergman, Lenton & Watson 2004, *Am. J. Sci.* doi:10.2475/ajs.304.5.397
- Royer 2014 — *Atmospheric CO₂ and O₂ During the Phanerozoic*, Treatise on Geochemistry 2e
- Krause et al. 2022 — *Evolution of Atmospheric O₂ Through the Phanerozoic, Revisited*, AREPS
- Lyons, Reinhard & Planavsky 2014 — *The rise of oxygen…*, Nature 506:307, doi:10.1038/nature13068
- Scotese PALEOMAP — earthbyte.org/paleomap-paleoatlas-for-gplates
- ICS Chart v2023 — stratigraphy.org/chart
- Ancient Earth — github.com/typpo/ancient-earth（MIT, © Ian Webster 2015）

---

## 5. UI 与布局（与树并行，不动树）

```
┌───────────────────────────── Earth-history 分区 (companion) ─────────────────────────────┐
│  [时间轴滑块  4.567 Ga ───●─────────────── NOW]   [◀ 上一纪]  纪名  [下一纪 ▶]            │
│  ┌─────────────── 小地球 ───────────────┐   ┌──────── 状态面板 ────────┐                  │
│  │  贴图球(0–600Ma) / 程序球(>600Ma)     │   │ 纪名(中/英) · 年代区间     │                  │
│  │  + 大气光晕(O₂/CO₂/气候)               │   │ 🌡 气候 · 🧊 冰盖 · 🌊 海平面 │                  │
│  │  + 生物 cast 图例(菌/藻/…/人)          │   │ 🫁 O₂% · CO₂ ppm · 超大陆   │                  │
│  └───────────────────────────────────────┘   │ 环境描述(中/英) · 来源      │                  │
│  ICS 竖色柱(可选，复用现有 earth-viewer)                                     │                  │
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

**放哪：** 两种承载法，实现时二选一（见工作流）——
1. **并入 OneZoom `vendor/OZtree/local.html`**：树左/右分栏出现 Earth 分区（真「同级并行」）。
2. **回到 `app.html` 壳**：把 `#earth` 视图升级成小地球（树视图仍外链/嵌 OneZoom）。

推荐 (1)：用户当前实际在看 OneZoom `local.html`，并行分栏最贴合「同级别」诉求。

---

## 6. 落地阶段

| Phase | 交付 | 退出条件 |
|-------|------|----------|
| **R（本文）** | 参照核实 + `earth_state.json` + 设计/工作流 | 用户确认渲染路线 |
| **A** | 抄 Ancient Earth 球跑起来（0–600Ma 贴图切换 + 时间轴） | 浏览器里拖时间轴看到大陆漂移 |
| **B** | 叠数据层：大气光晕 + 生物 cast + 状态面板（读 `earth_state.json`） | 每纪一眼看出陆/海/生物/大气 |
| **C** | >600Ma 程序化回退球 + 与树并行布局落位 | 全 22 纪 + 宙可切；与树同屏并行 |
| **D（可选）** | ICS 竖柱联动 / 事件钉 / 章节深链 | — |

---

## 7. 铁律

1. 只写 `evolution-novel/`；`vendor/ancient-earth` 保留 MIT `LICENSE` 与 Ian Webster / Scotese 署名。
2. 小地球是**状态示意**：贴图球标「古地理近似，±100km」；程序球标「非古地理示意」。
3. 未知分压标 `[待确认]`，不把领域通识伪装成某模型精确值。
4. **不动 OneZoom 树的渲染**（本轮教训）。

---

## 8. 分叉裁决（已定）

**深时（>600 Ma，13 个单元：冥古宙 + 4 太古代 + 8 元古代）→ 自制 Scotese 风格等距贴图**（用户 2026-07-22 定：「更早的按照这个风格自己设计贴图干上去」；随后「从地球/生命诞生开始」→ 补齐冥古宙 4567Ma 与太古代 4 代，覆盖到生命起源 ~3.8–3.5 Ga）。

- 时间轴现覆盖 **27 个单元，4567 Ma → 今**（冥古宙=岩浆洋 molten 贴图；始太古—新太古=海洋世界+渐长陆核）。

- 实现：[`../evo-novel/graph/web/data/gen_deeptime_maps.py`](../evo-novel/graph/web/data/gen_deeptime_maps.py) —
  numpy 分形噪声 + 大陆种子（按超大陆格局 clump/seeds 参数化）→ 阈值定海陆比 →
  深海(navy)/近岸陆架(cyan)/陆地高程(olive→tan→brown→sparse peak) + 冰盖极冠；per-id 确定性。
- 输出 `vendor/ancient-earth/images/deeptime/<id>.jpg`（750×375，2:1）。
- 贴图球统一读 `earth_state.json.texture`；深时标「自制示意·非古地理」徽标。

**剩余待你定（已收口 2026-08-21）：** 现网入口是 `explore.html`；`app.html` 在 [`attic/`](../evo-novel/graph/web/attic/)。
