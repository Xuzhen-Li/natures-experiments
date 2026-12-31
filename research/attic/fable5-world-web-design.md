---
title: "Fable 5 World-Web Design — EVO 世界正典 + 全章架构 + 插图 + 三维时空地图网页设计 / EVO World Canon + Chapter Architecture + Art + Web Atlas Design"
tags: [novel-workflow, network-novel, world-canon, tree-of-life, earth-history, art-direction, web-atlas, three-js, evolution-novel, design-doc]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
---

# Fable 5 World-Web Design — EVO 世界正典 · 全章架构 · 插图 · 三维时空地图网页

> **CN 标题**：EVO 进化史诗 · 世界正典 + 全书章节架构 + 插图策略 + 三维时空地图网页设计
> **模型分工**：本文件由 **Claude Fable 5**（design-only）撰写；**Grok**（`cursor-grok-4.5-high-fast`）据此落地文件。本文件**不实现** HTML / 章节正文 / canon 正文——只出设计与可执行文件清单。
> **关系**：本文件**扩展**、不覆盖 [`../fable5-workflow-design.md`](../fable5-workflow-design.md)（线性 8 角色 + 5 工作流 + truth 五表 + 双门禁）与 [`../fable5-network-tree-design.md`](../fable5-network-tree-design.md)（图数据模型 / hub / event / remap / 三新角色）。冲突时：图层规则以网状设计为准，科学正典以本文件 §2 canon 为准。
> **写入范围**：仅 `evolution-novel/`。

---

## 1. English Summary + CN 标题

**English Summary:** This is the single design document that lets Grok build EVO's missing three layers on top of the already-scaffolded phylogenetic open-world pipeline: (1) a **research-grounded science canon** (`evo-novel/canon/`) covering Earth history (eons/eras/periods with ICS boundary ages), the history of life (a dated biotic-event ledger), and a tree-of-life backbone (controlled clade lanes + honest `[待确认]` marks on contested nodes such as 2-domain vs 3-domain eukaryogenesis and sponge-vs-ctenophore basal metazoan); (2) a **full chapter architecture** that maps the existing ~1000-chapter linear outline (vol01–vol11) and the network's hubs/events onto that canon — defining a registry of 8 event nodes (GOE, snowballs, the five mass extinctions, Anthropocene) and 8 clade hubs, a `canon_ref` cross-reference that never renames `ch001/ch002/ch005`, and a strict split of what Grok writes into `outline/` (nothing renumbered) vs `graph/` (event/hub pages, remap tables, `index.json`); (3) an **illustration strategy** with a museum-plate art direction, per-node image types (era plate / organism / process / map glyph), a legal source policy (public-domain, CC, PhyloPic, museum open-access, plus clearly-labelled AI "artist's impression") and an explicit anti-hallucination rule that AI images may never be presented as real fossils or real specimens; and (4) a **web atlas** — one beautiful, backend-free static landing page (`evo-novel/graph/web/`) that hosts and frames the existing Three.js 3D spacetime map, reading the canonical `graph/index.json`, with a deep-time stratigraphic palette (deliberately avoiding the generic AI purple/cream gradient), a reading-path rail, a legend, a keyboard-accessible node list fallback, mobile support, and `prefers-reduced-motion` handling. The work is sequenced into four Grok phases (canon → chapter/graph sync → art stubs → web MVP), each with exact file lists and acceptance checks, and no TBD-as-blocker: scientific uncertainty is expressed as `[待确认]` + `confidence`, never as empty architecture.

**核心约束（继承并锁定）**：研究先行→正典→章节→插图→网页；网状/开放世界为主产品，线性 outline 为库存/remap 底座；Cursor 原生 Markdown + 静态 HTML，无后端、无 Python 引擎；ScienceQA + Reviewer（+ LinkQA）门禁不降；Mode C 多物种命名 POV，章配方 2500–3000 字；`ch001/ch002/ch005` 零重命名；科学不确定标 `[待确认]` + `confidence`，禁止把领域通识伪装成某论文事实；插图 PD/CC/自证，AI 图不得冒充真实化石；只写 `evolution-novel/` 下文件。

---

## 2. Research Canon Blueprint — 世界正典蓝图

> **设计意图**：给 EVO 一个**独立、可被 ScienceQA / Planner / 章末注释引用的科学正典**。它是「地球史 + 生命史 + 生命之树」的 canonical 单一事实源，落在新目录 `evo-novel/canon/`。正典**只写有据的事实**，争议标 `[待确认]` + `confidence`；不复制 `world/evolution-as-system.md`（六法则）正文，只相对链接。
> **信源政策**：边界年代优先引 **ICS 国际年代地层表**（S）与 **OpenStax Biology 2e**（CC BY-NC-SA, S/A）；机制与教学优先 **Understanding Evolution (UCMP Berkeley)**（S）；F&H 商业教材仅本地对照，不镜像；具体机制论文以 DOI/经典引用标注并允许 `[待确认]`。见 [`references/oa-library.md`](../../references/oa-library.md)、[`references/biology-sites.md`](../../references/biology-sites.md)。

### 2.1 Grok 要创建的 canon 文件（相对链接目标）

| 文件 | 内容 | canonical 主题 |
|------|------|----------------|
| `evo-novel/canon/00-canon-index.md` | canon MOC：链接下列四表 + 信源政策 + `[待确认]` 登记入口 | 索引 |
| `evo-novel/canon/earth-history.md` | 宙/代/纪 + ICS 边界年代 + 大地质事件（§2.2） | 地球史 |
| `evo-novel/canon/life-history.md` | 生命史大事件时间线台账（`ev-*` 挂钩，§2.3） | 生命史 |
| `evo-novel/canon/tree-of-life.md` | 生命之树骨架 + 受控 clade 车道 + 争议节点（§2.4） | 生命之树 |
| `evo-novel/canon/clade-lanes.md` | clade 受控词表 ↔ 车道号 ↔ 生境/年代范围（§2.5，供坐标与地图） | 车道字典 |

约束（写给 Grok）：① 每个边界年代行必须带 `source` 列（ICS / OpenStax / UE / DOI）；② 争议行 `confidence: 待确认` 且并列两说；③ canon 表用 kebab-case 文件名、带 frontmatter（title/tags/created/updated/status/audience/source_quality）；④ 不复制 `world/`、`arcs/`、`characters/` 正文，只相对链接；⑤ 年代用「区间 + 代表值」，禁止把争议值写成精确定论。

### 2.2 地球史骨架 / Earth History（→ `canon/earth-history.md`）

> 边界年代取 **ICS International Chronostratigraphic Chart**（权威 S；Grok 落地时以 ICS 官网当前版本核对并在 `source` 列写版本号）。数值为教材级通识，非某单篇论文事实。

| 宙 Eon | 代 Era | 起讫（Ga/Ma, approx） | 关键地质背景 | source |
|--------|--------|----------------------|--------------|--------|
| 冥古宙 Hadean | — | 4.567–4.03 Ga | 地球吸积、月球形成（大碰撞）、后期重轰击、原始海洋 | ICS; OpenStax Bio 2e |
| 太古宙 Archean | 始/古/中/新太古代 | 4.03–2.5 Ga | 首个大陆地壳、还原性大气、热液系统 | ICS |
| 元古宙 Proterozoic | 古/中/新元古代 | 2.5–0.5388 Ga | 大氧化、真核起源、雪球地球、埃迪卡拉纪 | ICS |
| 显生宙 Phanerozoic | 古生代 Paleozoic | 538.8–251.9 Ma | 寒武爆发→登陆→二叠末灭绝 | ICS |
| 显生宙 | 中生代 Mesozoic | 251.9–66.0 Ma | 恐龙时代、开花植物、鸟类 | ICS |
| 显生宙 | 新生代 Cenozoic | 66.0 Ma–今 | 哺乳/鸟辐射、灵长→人、第四纪冰期 | ICS |

补充地质里程碑（`earth-history.md` 二级表）：大碰撞成月 ~4.5 Ga `[待确认 精确值]`；条带状铁建造盛期 ~2.4–1.8 Ga；Cryogenian 雪球（Sturtian ~717 Ma、Marinoan ~650–635 Ma）；显生宙纪级边界全部引 ICS。

### 2.3 生命史大事件台账 / History of Life（→ `canon/life-history.md`）

> 这是**驱动 `event` 节点与卷末高潮的 canonical 时间线**。每行给 `event_id`（对齐 `graph/events/ev-*.md`）、年代区间、代表值、置信、信源。争议年代必须区间 + `[待确认]`。

| event_id | 事件 | 年代（approx） | 置信 | 代表信源（Grok 落地核对） |
|----------|------|----------------|------|---------------------------|
| （无 ev，写入 canon） | 地球形成 | ~4.54 Ga | A | ICS / OpenStax |
| （canon 起点） | 生命起源（最早证据） | ~4.1–3.5 Ga `[待确认]` | 待确认 | 最早证据争议（石墨/微化石/叠层石解释各异）；UE + 综述 DOI |
| （canon） | LUCA | ~3.5–3.8 Ga `[待确认]` | 待确认 | 分子钟区间宽；TimeTree 标 `[待确认]` |
| `ev-goe` ✅已存在 | 大氧化事件 GOE | ~2.4–2.3 Ga | A | Lyons et al. 2014 *Nature*（综述）；Kasting 1993 *Science*；OpenStax |
| `ev-snowball` | 雪球地球（Cryogenian） | ~717 及 ~650–635 Ma | A | ICS（Sturtian/Marinoan）；综述 DOI |
| （canon） | 真核起源 / 内共生 | ~2.1–1.6 Ga `[待确认]` | 待确认 | 线粒体宿主谱系争议；F&H Ch.5/17 对照 |
| （canon） | 埃迪卡拉生物群 | ~635–538.8 Ma | A | ICS（埃迪卡拉纪） |
| （clade-hub，非 event） | 寒武大爆发 | 起 ~538.8 Ma | A | ICS（寒武系底）；F&H Ch.18 |
| `ev-ordovician` | 奥陶纪末大灭绝 | ~445–443 Ma | A | 五大灭绝之一；综述 DOI |
| `ev-devonian` | 泥盆纪晚期灭绝 | ~372 Ma（Frasnian–Famennian） | A `[待确认 分幕]` | 多幕争议 |
| `ev-permian` | 二叠纪末大灭绝（最大） | ~251.9 Ma | A | ICS；史上最惨烈 |
| `ev-triassic` | 三叠纪末灭绝 | ~201.4 Ma | A | ICS |
| `ev-kpg` | 白垩纪末 K–Pg 灭绝 | ~66.0 Ma | A | ICS；撞击说（Alvarez 1980 起）+ 德干火山争议 `[待确认 权重]` |
| `ev-anthropocene` | 人类世（非正式/争议） | ~工业革命至今；起点未定 `[待确认]` | 待确认 | 地层学界未正式批准为世；标争议 |

关键机制主张（写入 `life-history.md`，供 ScienceQA 复用）：GOE 大气 O₂ 由 <0.001% 升至约 1–2%（条带状铁建造为证）；有氧呼吸能量杠杆（相对无氧发酵大幅提升 ATP 产率，具体数值以教材为准，勿写成绝对精确定论）；内共生：线粒体源自 α-变形菌、质体源自蓝藻。凡具体数值/谱系身份不确定→`[待确认]`。

### 2.4 生命之树骨架 / Tree of Life（→ `canon/tree-of-life.md`）

> 骨架 = 三域/二域主干 + 内共生合并 + 真核超群 + 后生动物基底。**争议节点是一等公民**：并列两说、标 `confidence: 待确认`，禁止择一伪装成定论。

| 树节点 | 现状 | 争议 / 置信 | 落地边类型（graph） |
|--------|------|-------------|---------------------|
| LUCA → 三域 | Woese 三域（细菌/古菌/真核） | vs **二域**（真核内嵌于 Asgard 古菌）→ `confidence: 待确认`，并列 | `descent`（arc→euk 标 待确认） |
| 线粒体内共生 | α-变形菌被古菌宿主吞并 | 宿主确切古菌谱系 `[待确认]` | `endosymbiosis`（双父合并） |
| 质体内共生 | 蓝藻被真核吞并（初级）+ 次级内共生 | 次级/三级路线复杂，标注 | `endosymbiosis` |
| 真核超群 | Amorphea（含动物/真菌）/ Diaphoretickes（含植物）等 | 超群拓扑仍在修订 `[待确认]` | `radiation` @ hub-eukarya |
| 后生动物基底 | 海绵（Porifera） vs 栉水母（Ctenophora）谁最基底 | `confidence: 待确认`，并列两说 | `descent`（metazoa hub 下标 待确认） |
| 有颌/四足/羊膜 | 脊椎动物主干较稳 | 细节化石标定 A | `descent` |

受控 clade 词表（禁止即兴造，承网状设计 §4.3）：
`mol, bac, arc, euk, plantae, fungi, metazoa, porifera, ctenophora, cnidaria, arthropoda, chordata, tetrapoda, amniota, dinosauria, aves, mammalia, primates, homo, anthropocene, xeno`（`xeno` = 他星/硅基，全为 `[推测]`）。新增 clade 需人工加词表 + LinkQA 放行。

### 2.5 clade 车道字典 / Clade Lanes（→ `canon/clade-lanes.md`）

> 把 clade 词表映射到 **3D 地图坐标轴** 的车道号（C 轴）与代表生境（S 轴）、年代范围（T 轴）。这是 canon 与 `graph/index.json` / 3D viewer 之间的桥。轴定义承 [`graph/spacetime-map.md`](../../archive/novel-era/evo-novel/graph/spacetime-map.md)：T=Ga 距今（越大越古老），S=生境 0–10（0 喷口→5 潮间→9 空中），C=clade 枚举→车道号。

| clade | 车道 C | 代表 S 生境 | 首现年代（approx） | 对应卷 |
|-------|--------|-------------|--------------------|--------|
| mol | 0 | 2.5 浅海毒汤 | 4.1–3.5 Ga `[待确认]` | vol1 前段（新手村） |
| bac | 1 | 0.8–3.8 | ~3.5 Ga | vol1 |
| arc | 2 | 0–1 极端环境 | ~3.5 Ga | vol1–2 |
| euk | 3 | 4.0 | ~2.1–1.6 Ga `[待确认]` | vol2 |
| plantae | 4 | 4→7 陆地 | 水生~1.2 Ga；登陆 ~470 Ma | vol2 末→vol4 |
| fungi | 5 | 3→7 | ~1 Ga `[待确认]` | vol2→vol4 |
| metazoa | 6 | 3–5 | ~635 Ma（埃迪卡拉） | vol2 末→vol3 |
| arthropoda | 7\* | 3→9 | 寒武 ~538 Ma | vol3–5 |
| chordata | 8\* | 3→9 | 寒武 ~538 Ma | vol3→ |
| tetrapoda | 9\* | 7 陆地 | ~375–360 Ma | vol4 |
| amniota | 10\* | 7 | ~320 Ma | vol5–6 |
| dinosauria / aves | 11\* | 7→9 | ~230 Ma / 鸟 ~150 Ma | vol6 |
| mammalia | 12\* | 7 | ~225 Ma；辐射 66 Ma 后 | vol7 |
| primates / homo | 13\* | 7 | 灵长 ~66 Ma；Homo ~2.8 Ma；H. sapiens ~300 ka | vol8 |
| anthropocene | 14\* | 5–9 | 全新世/工业至今 `[待确认]` | vol9 |
| xeno | 15\* | 任意 `[推测]` | 外推 | vol10 |

> \* 现有 `graph/index.json` 的 `axes.clade_lane` 只定义到 `metazoa=6`。Grok 在 Phase 1 **扩展** `axes.clade_lane` 词典到上表（新增 `arthropoda`…`xeno` 车道号），viewer 内置 fallback 同步扩展。这是纯增量、不破坏既有节点坐标。

---

## 3. Full Chapter Architecture — 全书章节架构

> **目标**：把 vol01–vol11（~1000 章库存）与网络的 hub/event 挂到 §2 canon 上，明确 **primary_path（主线）vs branch stub（支线）vs event（共享事件）**，给出 `ch001/ch002/ch005` 的 remap 规则，并**严格区分 Grok 往 `outline/` 写什么、往 `graph/` 写什么**。
> **不改号铁律**：outline 章号（ch001–ch1000）与 `reconcile-legacy-numbers.md` 既定映射**零重命名**；架构靠 `graph/` 叠加，不重排 outline。

### 3.1 Operator 分工：outline/ vs graph/（关键）

| 目录 | Grok 本轮动作 | 禁止 |
|------|---------------|------|
| `evo-novel/outline/` | **只读为主**。允许的唯一写入：在 `00-series-outline.md` 追加**一列/一段** `canon_ref`（章→canon event/hub id 的交叉引用），不改章号、不改卷表章数 | 重排章号、删章、改写卷表主体 |
| `evo-novel/graph/` | 主战场：建 `events/ev-*.md`、`hubs/hub-*.md`、`remap/volNN-network.md`、更新 `index.json` / `spacetime-map.md` / `map.md` | 复制 canon/outline 正文（只相对链接） |
| `evo-novel/canon/` | Phase 0 新建（§2） | — |

> 结论：**章级 canonical 仍是 `outline/`（不动）；网状架构 canonical 是 `graph/`（叠加）；科学 canonical 是 `canon/`（新增）。** remap = 投影，不是重写（承网状设计 §5）。

### 3.2 卷 ↔ 车道 ↔ canon 事件 映射总表

> 每卷落一张 `graph/remap/volNN-network.md`（vol01 已存在，格式见 [`graph/remap/vol01-network.md`](../../archive/novel-era/evo-novel/graph/remap/vol01-network.md)）。下表是 Grok 生成 remap 的**主索引**。

| 卷 | 章号 | 主 clade 车道 | 关键 hub（clade-hub） | 关键 event | canon 锚 |
|----|------|---------------|------------------------|------------|----------|
| 一·起源 | ch001–065 | mol→bac→arc | `hub-luca`✅ | `ev-goe`✅、`ev-snowball`(卷末在望) | life-history: 起源/LUCA/GOE/雪球 |
| 二·真核与性 | ch066–155 | euk | `hub-eukarya`★ | `ev-snowball` | ToL: 内共生/二域争议、真核超群 |
| 三·寒武 | ch156–265 | metazoa/arthropoda/chordata | `hub-cambrian`★ | `ev-ordovician` | life-history: 埃迪卡拉/寒武爆发 |
| 四·登陆 | ch266–355 | plantae/tetrapoda | `hub-terrestrial`★ | `ev-devonian` | earth-history: 登陆 ~470/375 Ma |
| 五·巨虫灭世 | ch356–425 | amniota | `hub-amniota`★ | `ev-permian` | life-history: 二叠末（最大灭绝） |
| 六·恐龙 | ch426–555 | dinosauria/aves | `hub-amniota`（延续） | `ev-triassic`、`ev-kpg` | earth-history: 中生代 |
| 七·哺乳 | ch556–665 | mammalia | `hub-kpg-survivors`★、`hub-mammal-radiation`★ | `ev-kpg`（多视角入口） | life-history: 哺乳辐射 |
| 八·人类 | ch666–755 | primates/homo | `hub-primate`★ | — | life-history: 灵长→Homo→H. sapiens |
| 九·人类世 | ch756–835 | anthropocene | — | `ev-anthropocene` `[待确认]` | life-history: 第六次灭绝（进行中） |
| 十·他星 | ch836–905 | xeno `[推测]` | （xeno hub，全推测） | — | 外推，非地球史实 |
| 十一·框架收束 | ch906–1000 | 贯穿 | — | 回看所有 event | ToL / 证据 / 系统树（F&H 1–4,19） |

★ = 本轮需 Grok 新建的 hub 页；✅ = 已存在。

### 3.3 Event 节点注册表（→ `graph/events/`）

> `ev-goe.md` 已存在（格式见 [`graph/events/ev-goe.md`](../../archive/novel-era/evo-novel/graph/events/ev-goe.md)）。Grok 按同格式建下列事件页：科学锚（≤120 字 + 信源）+「同场不同视角」表（≥2 个 POV 节点/占位）+ 坐标 + 返回链接。多视角节点科学事实必须一致（LinkQA 校验）。

| event_id | 标题 | t_ga | s_niche | 触及车道 | 视角占位（≥2） | 状态 |
|----------|------|------|---------|----------|----------------|------|
| `ev-goe` | 大氧化 | 2.4 | 5.0 | bac/arc | ch005 图拉 ✅ / nd-bac-014 厌氧 ✅ | 已存在 |
| `ev-snowball` | 雪球地球 | 0.68 | 5.0 | euk/bac | 冰下避难支 / 解冻辐射支（占位 stub） | 新建 |
| `ev-ordovician` | 奥陶末灭绝 | 0.444 | 4.0 | metazoa/arthropoda | 浅海遇难支 / 深水幸存支 | 新建 |
| `ev-devonian` | 泥盆晚期灭绝 | 0.372 | 5.0 | chordata/metazoa | 造礁崩溃支 / 登陆先锋支 | 新建 |
| `ev-permian` | 二叠末大灭绝 | 0.252 | 5.0 | amniota/arthropoda | 兽孔类幸存支 / 海洋清场支 | 新建 |
| `ev-triassic` | 三叠末灭绝 | 0.201 | 6.0 | dinosauria/amniota | 恐龙上位支 / 主龙退场支 | 新建 |
| `ev-kpg` | K–Pg 灭绝 | 0.066 | 7.0 | dinosauria/mammalia/aves | 鸟系幸存支 / 哺乳崛起支 / 非鸟恐龙终局支 | 新建 |
| `ev-anthropocene` | 人类世 `[待确认]` | 0.0 | 5–9 | homo/anthropocene | 人类视角 / 被影响物种视角 | 新建（标争议） |

### 3.4 Hub 节点注册表（→ `graph/hubs/`）

> `hub-luca.md` 已存在。Hub 页固定结构（承网状设计 §7.3）：① 科学背景 ≤100 字；② 选项卡列表（每卡=一条 `descent` child：谱系名/POV 流派/teaser/trade-off 预告/链接）；③ 返回链接。

| hub_id | 标题 | t_ga | 主选项（≥1 primary + ≥1 branch） | canon 锚 |
|--------|------|------|----------------------------------|----------|
| `hub-luca` ✅ | LUCA 第一次选线 | 3.8 | 细菌主线 / 古菌支 | ToL 三域 |
| `hub-eukarya` ★ | 真核辐射 | ~1.8 | 植物/真菌/动物三支（内共生双父入口）；二域争议标注 | ToL 真核超群 `[待确认]` |
| `hub-cambrian` ★ | 寒武大爆发 | 0.538 | 节肢主线 / 脊索支 / 其他门类；基底后生动物争议标注 | 寒武爆发 |
| `hub-terrestrial` ★ | 征服陆地 | ~0.45 | 植物登陆 / 节肢登陆 / 四足登陆 | 登陆 |
| `hub-amniota` ★ | 羊膜辐射 | ~0.32 | 蜥形（→恐龙/鸟） / 合弓（→哺乳） | 羊膜卵 |
| `hub-kpg-survivors` ★ | K–Pg 幸存者 | 0.066 | 鸟系 / 哺乳 / 其他幸存 | K–Pg 后 |
| `hub-mammal-radiation` ★ | 哺乳大辐射 | ~0.06 | 有蹄/鲸偶蹄 / 啮齿 / 灵长 | 哺乳辐射 |
| `hub-primate` ★ | 灵长→人 | ~0.02 | 猿系 / 人族（→Homo） | 灵长/人类 |

### 3.5 primary_path / branch / stub 规则

- **primary_path（线性兜底）**：承 `index.json.primary_path`（现 `ch001→ch002→hub-luca→ch003→ch004→ch005`）。每卷 remap 时把该卷主干串成连续 `descent`，`children` 恒有一个 `{kind: primary}`；一路点「➡️ 主线」≈ 读原线性小说。Phase 1 将 primary_path 延伸到 `hub-eukarya`（下一个未写枢纽）作为 frontier。
- **branch stub**：每个 hub 的非主线支先建**占位 stub**（`status: stub`，frontmatter + 「🚧 待连载」，无正文），命名 `nd-<clade>-<seq>`（承 `stubs/nd-bac-014-anaerobe.md`）。stub 可入图、可导航、可在 3D 图显示为空心/灰球。
- **event**：卷末大灭绝/雪球建 `ev-*` 事件页并把相关车道章挂 `shared-event` 边（§3.3）。
- **零悬空/零死路**：非 hub 的 story 至少一条 primary 出边；车道末端指回最近 event 或 hub（LinkQA）。

### 3.6 ch001 / ch002 / ch005 remap 规则（零重命名）

> 三章已入 `index.json`。本轮**只加 canon 交叉引用与事件对齐，不动文件名、不动正文**（承网状设计 §13、workflow 设计 §7；不修错误的错误 = Occam）。

| node | 现状 | 本轮动作 | canon_ref |
|------|------|----------|-----------|
| `ch001` | tutorial · mol · blueprint（`chapters/chapter-001-blueprint.md`） | 保留；`canon_ref` 指向 life-history「生命起源 `[待确认]`」；确认 primary→ch002 | life-history#origin-of-life |
| `ch002` | story · bac · final（化能自养 恩基） | 保留；`canon_ref` 指向 life-history「LUCA/化能自养」 | life-history#luca |
| `ch005` | story · bac · final（GOE 图拉） | 保留；已 alias `ev-goe`；`canon_ref` 指向 `ev-goe` 与 GOE 机制主张 | life-history#ev-goe |

---

## 4. Illustration Strategy — 插图策略

> **目标**：图像服务「读章 + 逛图」，统一美术方向；明确**每种节点配哪类图**、**合法来源**、**命名与目录**、**章内摆放**、**AI 图红线**。本轮 Grok 只建**策略 + 目录 + 清单 stub**，不批量生成/下载图像。

### 4.1 美术方向 / Art Direction

- **主视觉基调**：**自然博物馆铜版画 × 深时地层**（copperplate natural-history plate meets deep-time stratigraphy）。克制、科学、有质感——对标 19 世纪博物学插画 + 现代信息图，**刻意避开**通用 AI「紫色渐变 + 奶油米色 + 发光魔法」廉价感。
- **配色**（与 §5 网页统一）：深空海军蓝底（`#0b1020`，承现有 viewer）+ 地层色带做次级点缀（ICS 地质代色系的降饱和版）+ 生命绿（叶绿/氧气）与事件琥珀-赤（灭绝/大氧化）两个功能色。**禁止**霓虹紫主色、纯奶油背景。
- **线条/材质**：优先线描 + 单色淡彩 / 双色调；organism 用剪影或线描而非「照片写实假化石」。
- **一致性**：每类图有固定画幅比与留白；同一 clade 车道用同一色相锚。

### 4.2 每节点图像类型 / Per-node Image Types

| 类型 | 用于 | 内容 | 优先来源 |
|------|------|------|----------|
| **era plate 时代版画** | `event` 页、卷首 | 一个地质时代的全景（大氧化的锈海、雪球、寒武海）| 自证概念图（标 artist's impression）+ PD 老版画 |
| **organism 生物像** | `story`/`clade-hub` | POV 物种/类群形态 | **PhyloPic**（CC/PD 剪影）、Wikimedia Commons、博物馆 open-access |
| **process 过程图** | `tutorial`、机制章 | 内共生/光合/减数分裂等机制示意 | 自证信息图（不冒充照片）、OpenStax 图（CC BY-NC-SA，注归因）|
| **map glyph 地图标记** | 3D/2D 地图节点 | clade 车道图标、event 标记、hub 罗盘 | 自证矢量 glyph（SVG） |

### 4.3 合法来源政策 / Legal Sources

| 来源 | 许可 | 用途 | 归因要求 |
|------|------|------|----------|
| **PhyloPic** | 多为 PD / CC BY | organism 剪影 | 按条目许可标注作者 |
| **Wikimedia Commons** | PD / CC（逐图核） | organism、老版画 | 图注写作者+许可+链接 |
| **Smithsonian Open Access** | CC0 | 化石/标本 | CC0 可免注但建议注来源 |
| **OpenStax Biology 2e 图** | CC BY-NC-SA 4.0 | process 图 | 用 [`oa-library.md`](../../references/oa-library.md) 归因模板 |
| **PD 博物学版画（Gutenberg/BHL）** | Public Domain | era plate | 注出处 |
| **AI 自证图** | 自持 | era plate / process 概念图 | **必须标「artist's impression · AI 生成 · 非真实化石/标本」** |

### 4.4 命名与目录 / Naming & Folder Layout（→ `evo-novel/art/`）

```
evo-novel/art/
├── 00-art-direction.md        ★ 美术方向（§4.1）
├── sources.md                 ★ 合法来源 + 归因模板（§4.3）
├── placement-rules.md         ★ 章内/图内摆放 + 红线（§4.5）
├── art-manifest.json          ★ 每节点图像登记表（派生/可增量）
├── plates/                    era plate（时代版画）
├── organisms/                 生物像
├── processes/                 过程图
├── maps/                      地图 glyph / SVG
└── glyphs/                    clade/event 图标
```

文件命名：`<nodeid-or-clade>__<type>__<slug>.<ext>`，如 `ev-goe__plate__rust-ocean.webp`、`bac__organism__cyanobacteria.svg`。`art-manifest.json` 每条：`{node_id, type, file, source, license, attribution, hallucination_flag}`；未产图的节点先登记空槽（`file: null`）。

### 4.5 章内摆放 + AI 幻觉红线 / Placement & Anti-hallucination

- **摆放**：`story` 章顶配 1 张 organism 或 era plate；机制段可内嵌 1 张 process；`event`/`hub` 页顶配 era plate / 罗盘 glyph；3D 图节点用 map glyph。每章图 ≤2 张，不喧宾夺主。
- **图注**：每图必带 `alt` + 来源 + 许可；AI 图额外标「artist's impression（AI），非真实化石」。
- **红线（must not）**：① AI 生成图**绝不**冒充真实化石照片、真实标本或某具体真实物种的写实复原并当作证据；② 不给未定物种编造「已知外形」当事实——外形不确定标 `[待确认]` 或用中性剪影；③ 不把 CC BY-NC-SA 图去归因或商用越界；④ 争议形态（如埃迪卡拉生物亲缘）图注须与 canon `[待确认]` 一致。

---

## 5. Web Atlas UX Design — 三维时空地图网页

> **目标**：一张**好看、无后端**的静态落地页，**承载并扩展**已有的 Three.js 3D 时空地图（[`graph/viewer/spacetime-3d.html`](../../archive/novel-era/evo-novel/graph/viewer/spacetime-3d.html)），读取 canonical [`graph/index.json`](../../archive/novel-era/evo-novel/graph/index.json)。**不重写** viewer 引擎——落地页做「外壳 + 导览 + 图例 + 无障碍回退」，通过 iframe 内嵌现有 viewer（viewer 已 `fetch ../index.json`，路径天然正确）。

### 5.1 信息架构 / Information Architecture

落地页 `evo-novel/graph/web/index.html` 单页分区（从上到下）：

1. **Hero**：书名 + 一句 kicker（「你是一段还没有名字的化学反应」）+ 主 CTA「进入新手村 →」链 [`START.md`](START.md)。
2. **3D Atlas**：全宽内嵌 `../viewer/spacetime-3d.html`（iframe），旁置**图例面板**（颜色/形状/边类型，承 viewer HUD）与**轴说明**（T 时间 / S 生境 / C 谱系）。
3. **Node Inspector**：点击 3D 节点时，由 `atlas.js` 读 `index.json` 在侧栏显示节点详情（id/status/title/坐标/`canon_ref`）+「打开章节」链接（无 iframe 跨域问题时用 postMessage；MVP 可先在 iframe 内跳转）。
4. **Reading-path Rail 读法导轨**：横向时间轴，高亮 `primary_path`（线性兜底读法）+ 「事件多视角」入口（列 `ev-*`）。
5. **Legend / Clade Key**：clade 车道色卡（§2.5）+ 节点状态图例 + `[待确认]` 说明。
6. **Fallback 无障碍区**：纯文本**节点列表**（按 T 排序，可键盘 Tab 导航，直接链章）+ 指向 [`map.md`](../../archive/novel-era/evo-novel/graph/map.md) 2D 图与 [`spacetime-map.md`](../../archive/novel-era/evo-novel/graph/spacetime-map.md) 坐标表。
7. **Footer**：信源政策链接（oa-library / biology-sites）+ 许可声明。

### 5.2 视觉方向 / Visual Direction（避开 AI 陈词滥调）

- **调色板**：深时地层。底 `#0b1020`（承 viewer）；文字 `#e8eefc`；功能色——生命/氧气 **teal-green** `#4caf50`、事件/灭绝 **amber-red** `#d94a4a`、枢纽 **gold** `#d9a441`、教程 **blue** `#4a90d9`（全部承 viewer COLORS，保证 3D 与网页一致）。次级用 ICS 地质代色带的降饱和版做时间刻度。**禁止**：通用 AI 紫色渐变主色、纯奶油/米色背景、玻璃拟态发光滥用。
- **字体**：标题用衬线（博物学版画气质，如 `Georgia`/系统 serif 栈，避免下载依赖）；正文用系统 sans（承 viewer `ui-sans-serif, system-ui`）。
- **质感**：细网格 + 地层刻度线呼应 viewer 的 time rings；克制动效，重信息密度而非炫光。

### 5.3 技术选型 / Tech（v1）

- **纯静态**：HTML + CSS + 原生 JS + Three.js（沿用现有 importmap + unpkg CDN，见 viewer）。**无后端、无构建、无框架**。
- **数据流**：唯一事实源 `graph/index.json`。viewer 已 `fetch('../index.json')`（相对 viewer/），落地页 `atlas.js` 从 `graph/web/` 读 `../index.json`。两者均带**内置 fallback**（承 viewer FALLBACK 模式）以兼容 `file://`。
- **不改 viewer 引擎**：落地页 iframe 复用之；仅当需要 Phase 3b 增强（按 era/clade/status 过滤）时，再对 viewer 追加 URL 参数 hook（可选，非 MVP 阻塞项）。

### 5.4 文件树 / File Tree（→ `evo-novel/graph/web/`）

```
evo-novel/graph/web/
├── index.html        ★ 落地页（Hero + iframe atlas + inspector + rail + legend + fallback）
├── css/atlas.css     ★ 深时地层样式（§5.2）
├── js/atlas.js       ★ 读 ../index.json 渲染 inspector/rail/fallback 列表
└── README.md         ★ 如何本地打开 + 数据源说明 + 归因
```

> 放在 `graph/web/` 而非顶层 `web/`：与 `viewer/`、`index.json` 同级父目录，相对路径最短、最稳（`../index.json`、`../viewer/spacetime-3d.html`、`../START.md`）。

### 5.5 移动端 + 无障碍 / Mobile & Accessibility

- **移动端**：响应式布局，图例/侧栏在窄屏折叠为可展开抽屉；OrbitControls 支持触摸；低性能设备提供「切换 2D 文本地图」按钮（跳 fallback 区/`map.md`）。
- **无障碍**：① §5.1 第 6 区纯文本节点列表 = 3D 的语义等价物，键盘可达、可读屏；② 不只靠颜色区分——节点类型同时用形状/文字标签（事件更大、stub 空心、附文字徽标）；③ `prefers-reduced-motion` 时禁用自动旋转/减弱动效；④ iframe 加 `title`；图像 `alt`；对比度达 WCAG AA；⑤ `[待确认]` 在 UI 显式呈现（不隐藏不确定性）。

---

## 6. Phased Grok Execution Plan — 分阶段落地计划

> 每阶段 = 有序工作包 + 精确文件 + 验收检查。**无 TBD 阻塞**：不确定的科学以 `[待确认]` + `confidence` 落地，不留空架构。阶段间可独立验收；Phase 0 是其余阶段的科学底座，建议先行。

### Phase 0 — 研究正典文件（canon）

1. 建目录 `evo-novel/canon/`。
2. 写 `canon/00-canon-index.md`（MOC + 信源政策 + `[待确认]` 入口）。
3. 写 `canon/earth-history.md`（§2.2；每边界年代带 `source`，核对 ICS 当前版本号）。
4. 写 `canon/life-history.md`（§2.3；event_id 对齐 `graph/events/`；争议区间 + `[待确认]`）。
5. 写 `canon/tree-of-life.md`（§2.4；三域/二域、基底后生动物等争议并列 + `confidence: 待确认`）。
6. 写 `canon/clade-lanes.md`（§2.5；clade↔车道↔生境↔年代）。

**验收**：6 文件均有 frontmatter；每条边界年代有 `source`；每个争议节点标 `[待确认]`+`confidence` 并并列两说；无 `world/`·`outline/` 正文被复制（仅相对链接）；`clade-lanes.md` 的车道号与 §2.5 一致、含 `arthropoda`…`xeno` 扩展。

### Phase 1 — 章节 / 图同步（graph）

7. 建 8 个 event 页（`ev-goe` 已存在→只补 `canon_ref`）：`graph/events/ev-snowball.md`、`ev-ordovician.md`、`ev-devonian.md`、`ev-permian.md`、`ev-triassic.md`、`ev-kpg.md`、`ev-anthropocene.md`（§3.3 格式）。
8. 建 7 个 hub 页（`hub-luca` 已存在）：`graph/hubs/hub-eukarya.md`、`hub-cambrian.md`、`hub-terrestrial.md`、`hub-amniota.md`、`hub-kpg-survivors.md`、`hub-mammal-radiation.md`、`hub-primate.md`（§3.4 格式）。
9. 建卷级 remap 表（`vol01-network.md` 已存在）：`graph/remap/vol02-network.md` … `vol11-network.md`（§3.2 主索引 + 网状设计 §5.1 算法）。
10. 更新 `graph/index.json`：扩展 `axes.clade_lane`（§2.5）；新增 event/hub 节点 + `descent`/`fork`/`branch`/`shared-event` 边；每新节点带 `t_ga/s_niche/clade` + `canon_ref`；延伸 `primary_path` 到 `hub-eukarya`；`ch001/ch002/ch005` 只加 `canon_ref`（零改名）。
11. 更新 `graph/spacetime-map.md`（新节点坐标行）与 `graph/map.md`（Mermaid 增量，可选）与 viewer 内置 `FALLBACK`（同步新 clade_lane，避免 file:// 下缺车道）。
12. 在 `outline/00-series-outline.md` 追加 `canon_ref` 交叉引用列/段（不改章号）。

**验收**：`index.json` 为合法 JSON；无悬空边、父子镜像、`descent` 时间单调（LinkQA 口径）；每 event 页 ≥2 视角且科学一致；`ch001/002/005` 未改名；`primary_path` 连续可走；outline 章号与卷表章数未变。

### Phase 2 — 插图策略 stub（art）

13. 建目录 `evo-novel/art/` 及子目录 `plates/ organisms/ processes/ maps/ glyphs/`（各放 `README.md` 占位）。
14. 写 `art/00-art-direction.md`（§4.1–4.2）。
15. 写 `art/sources.md`（§4.3 来源 + 归因模板，链接 `oa-library.md`）。
16. 写 `art/placement-rules.md`（§4.5 摆放 + AI 红线）。
17. 写 `art/art-manifest.json`（为现有 8 节点 + 8 event + 8 hub 登记空图槽，字段见 §4.4）。

**验收**：目录与 5 子目录就位；manifest 每条含 `type/source/license/hallucination_flag`；AI 反幻觉红线成文；**未生成/未下载任何图像二进制**（本轮只策略 + 空槽）。

### Phase 3 — Web Atlas MVP（web）

18. 建 `graph/web/` 及 `css/`、`js/`。
19. 写 `graph/web/index.html`（§5.1 分区；iframe `../viewer/spacetime-3d.html`；Hero CTA 链 `../START.md`）。
20. 写 `graph/web/css/atlas.css`（§5.2 深时地层调色板；响应式；`prefers-reduced-motion`）。
21. 写 `graph/web/js/atlas.js`（`fetch('../index.json')` + 内置 fallback；渲染 inspector / reading-path rail / 纯文本节点列表）。
22. 写 `graph/web/README.md`（本地打开方式 + 数据源 + 归因）。

**验收**：浏览器打开 `index.html` 即见 3D atlas（读 `graph/index.json`，file:// 下走 fallback 不白屏）；有图例 + clade 车道色卡 + 轴说明 + reading-path rail + 「进入新手村」CTA；点击节点可在侧栏看详情并能打开章节；窄屏可用、`prefers-reduced-motion` 生效、纯文本节点列表键盘可达；主色非紫/奶油，与 viewer 配色一致。

---

## 7. Out of Scope / Anti-scope（本轮 Grok 不做）

- **不写章节正文**（`story` 正文由既有 `next-chapter`/`next-node` 流水线在别轮产出）。
- **不重命名/重排** `ch001–ch1000` 或 outline 卷表；不改 `reconcile-legacy-numbers.md` 既定映射。
- **不生成/下载图像二进制**（Phase 2 只出策略 + 空槽 manifest）。
- **不引入后端 / 构建工具 / 前端框架 / Python 引擎**（网页纯静态 HTML+CSS+JS+Three.js CDN）。
- **不重写 3D viewer 引擎**（落地页 iframe 复用；过滤增强为可选 Phase 3b，非验收阻塞）。
- **不把争议当定论**：二域/三域、基底后生动物、人类世起点、生命起源/LUCA 年代——一律 `[待确认]` + 并列。
- **不镜像未授权商业书**（F&H 仅本地对照）；不把 AI 图当真实化石。
- **不复制** canon/world/outline 正文进 graph/art/web（只相对链接）。

---

## 8. OUTPUT CONTRACT

```
[DESIGN_STATUS]
status: COMPLETE
executor: grok
primary_deliverable: research/fable5-world-web-design.md
phase0_files: [evo-novel/canon/00-canon-index.md, evo-novel/canon/earth-history.md, evo-novel/canon/life-history.md, evo-novel/canon/tree-of-life.md, evo-novel/canon/clade-lanes.md]
phase1_files: [evo-novel/graph/events/ev-snowball.md, evo-novel/graph/events/ev-ordovician.md, evo-novel/graph/events/ev-devonian.md, evo-novel/graph/events/ev-permian.md, evo-novel/graph/events/ev-triassic.md, evo-novel/graph/events/ev-kpg.md, evo-novel/graph/events/ev-anthropocene.md, evo-novel/graph/hubs/hub-eukarya.md, evo-novel/graph/hubs/hub-cambrian.md, evo-novel/graph/hubs/hub-terrestrial.md, evo-novel/graph/hubs/hub-amniota.md, evo-novel/graph/hubs/hub-kpg-survivors.md, evo-novel/graph/hubs/hub-mammal-radiation.md, evo-novel/graph/hubs/hub-primate.md, evo-novel/graph/remap/vol02-network.md, evo-novel/graph/remap/vol03-network.md, evo-novel/graph/remap/vol04-network.md, evo-novel/graph/remap/vol05-network.md, evo-novel/graph/remap/vol06-network.md, evo-novel/graph/remap/vol07-network.md, evo-novel/graph/remap/vol08-network.md, evo-novel/graph/remap/vol09-network.md, evo-novel/graph/remap/vol10-network.md, evo-novel/graph/remap/vol11-network.md, evo-novel/graph/index.json, evo-novel/graph/spacetime-map.md, evo-novel/graph/map.md, evo-novel/graph/viewer/spacetime-3d.html, evo-novel/outline/00-series-outline.md]
phase2_files: [evo-novel/art/00-art-direction.md, evo-novel/art/sources.md, evo-novel/art/placement-rules.md, evo-novel/art/art-manifest.json, evo-novel/art/plates/README.md, evo-novel/art/organisms/README.md, evo-novel/art/processes/README.md, evo-novel/art/maps/README.md, evo-novel/art/glyphs/README.md]
phase3_files: [evo-novel/graph/web/index.html, evo-novel/graph/web/css/atlas.css, evo-novel/graph/web/js/atlas.js, evo-novel/graph/web/README.md]
acceptance: ["canon: every boundary age has a source column and every contested node is marked [待确认]+confidence with both hypotheses stated", "graph: index.json is valid JSON, no dangling edges, parent/child mirrored, descent time monotonic, ch001/ch002/ch005 not renamed, primary_path continuous", "art: manifest logs type/source/license/hallucination_flag per node and no image binaries were generated this run", "web: index.html opens backend-free, loads graph/index.json (fallback under file://), shows legend+clade key+reading rail+START CTA, node click opens chapter, mobile + prefers-reduced-motion + keyboard-accessible node list, palette not purple/cream and consistent with viewer", "scope: no chapter prose, no renumbering, no image generation, no backend, contested science stays [待确认]"]
[/DESIGN_STATUS]
```
