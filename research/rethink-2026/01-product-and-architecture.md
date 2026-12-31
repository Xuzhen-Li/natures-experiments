# 01 · 产品定位与总架构

> 本轮只设计，不改现网。现网仍是 [`explore.html`](../../evo-novel/graph/web/explore.html)。  
> 决策来源：`.cursor/plans/rethink-project.md`（本仓库未收录）（2026-12-19）。
> 现网锁：[`PRODUCT.md`](../../PRODUCT.md)、[`DESIGN.md`](../../DESIGN.md)。  
> 物种档案字段以 [`02-species-schema-and-workflow.md`](02-species-schema-and-workflow.md) 为 Schema 真源。本文只定产品边界、入口、数据流和模块职责。字段名、`problem_tags` 词表、`documentary_story` 字数均与 02 一致。  
> 本地库实测见 [`00-oz-probe-and-pilots.md`](00-oz-probe-and-pilots.md)。M0 三个样板的 OTT 以 00 第 2 节为准。灯塔水母的 `intake_type` 以样板证据与 02 §1.3 为准，定为 `emerging_model`，不再沿用 00 初稿的 `understudied_experiment`。

---

## 1. 重新定位与核心主张

### 1.1 旧项目实际停在哪里

仓库对外名仍是 `evolution-novel`。现网产品已经不是小说。

- [`PRODUCT.md`](../../PRODUCT.md) 写明：读者只用一页 `explore.html`。生命树是舞台，小地球是罗盘，27 纪时间条是相机。小说章节只在 `graph/index.json` 里当旁白，按 `period_id` + `ott` 挂上。
- [`DESIGN.md`](../../DESIGN.md) 写明：给想把深时握在手里的读者，不要双门户，也不要 1000 章地图。反参照包括「读故事 / 探索」双门户、顶栏搜索框、左侧 ICS 柱。
- [`evo-novel/truth/state.yaml`](../../archive/novel-era/evo-novel/truth/state.yaml)：`chapters_final: 5`，`last_final: ch006`，`next_chapter: ch007`。定稿是 `ch002`–`ch006`；`ch001` 仍是蓝图。
- [`evo-novel/outline/00-series-outline.md`](../../archive/novel-era/evo-novel/outline/00-series-outline.md)：v2 网格 835 行（主线 426、支线 409），V11/V12 旁白另计。游标停在 ch007、格子 `L01@rhyacian`。
- 现网页加载 [`outline_v2.json`](../../archive/novel-era/evo-novel/graph/web/data/outline_v2.json) 与 [`story_network.json`](../../archive/novel-era/evo-novel/graph/web/data/story_network.json)，在「本纪」里列出「这一纪的故事」。旁白 Tab 读 `index.json` 节点。

所以失败点已经发生过两次：先把连载做成 835 格写不完的网；再把网降成旁白，页面主体仍围着「这一纪有哪些章」。新项目要拆掉的是这条叙事主线，留下已经跑通的「树 × 地球 × 时间」。

### 1.2 新主张（一句话）

**把「深化版动植物世界」挂在已经活着的「进化树 × 地球史」单页上：表层是大众能读进去的深度自然观察，深层是科研向的生物世界底盘与遗传学研究对象选材引擎。**

两层读者共用同一张页、同一条树、同一套物种档案：

| 读者 | 他要带走什么 | 页面上怎么给 |
|------|----------------|--------------|
| 大众 | 这一种生物怎么活、活在哪、在树上和地球史上站哪一格 | 表层纪录片读本：生活史奇观、生态位、演化坐标 |
| 自己（未来遇到遗传学/生物学难题时） | 这道题自然界谁已经解过、近缘谁没解、远缘谁独立又解了一次、基因组和文献齐不齐、还有谁几乎没人挖 | 深层折叠账：解剖/生理/基因组底账、阴性对照、趋同对照、已解机制与一手论文、潜在可解问题 `[推测]` |

### 1.3 Krogh 原则的活地图

本项目采用的工作纪律来自 August Krogh 1929 年的论述：对大量生理学问题，总会有某一种或少数几种最方便研究该问题的动物。

02 本轮实际读到的书目记录（PubMed E-utilities `efetch`，PMID `17732865`，2026-12-19）：

- 题名：`THE PROGRESS OF PHYSIOLOGY.`
- 作者：`Krogh A.`
- 出处：`Science. 1929 Aug 30;70(1809):200-4.`
- DOI：`10.1126/science.70.1809.200`
- PMID：`17732865`
- 记录 URL：https://pubmed.ncbi.nlm.nih.gov/17732865/

该 PubMed 记录本次只返回题录，没有摘要正文。Science 原文页本次返回 403。因此原刊逐字句子一律标 `[待确认]`。本文初稿曾写 *American Journal of Physiology*，与上述 PubMed 题录不一致；以 PubMed 题录为准，AJP 那条标 `[待确认]`。本项目采用的是这条工作纪律，不把未核对的原句当科普金句。

活地图要做的事：

1. **先把物种本身看懂。** 生活史、极端表型、生理极限、基因组体量与丢失、共生与次生代谢，都写进该物种档案。没有底账，选材就是点名气。
2. **再问这道题谁最方便。** 同一表型可以出现在树上相隔很远的枝上。选材时比较的是：性状是否极端、近缘是否缺这一性状、远缘是否独立起源、材料与基因组是否可及。可及性缺数据就写 `[待确认]`，不编造「好养」「有参考基因组」。
3. **显式留下尚未被顶刊深挖的天然实验。** 难题页按三种 `intake_type` 分栏：`classic_solved`、`emerging_model`、`understudied_experiment`。第三类才是选材引擎相对「只收集已发表案例」的增量。
4. **对照必须成对出现。** 近缘阴性对照：姐妹群或同科近缘，缺这一性状，用来问「多出来的是什么」。远缘趋同对照：树上很远、独立解出同一道题，用来问「是不是同一套分子答案」。没有对照的「神奇物种」卡片，不算完成档案。

灵感方向是王文课题组这类非模式生物研究：先认物种，再认问题，再认对照。本轮不把任何具体课题组结论写进产品文案。

M0 三个样板种的 OTT 已由 [`00-oz-probe-and-pilots.md`](00-oz-probe-and-pilots.md) 回查本地 `oz.sqlite`。`intake_type` 按 02 §1.3 与样板已核证据判定：

| 样板 | 学名 | `oz_ott` | `oz_table` | `intake_type` |
|------|------|----------|------------|----------------|
| 比较基因组动物 | *Giraffa camelopardalis* | 768674 | `leaf` | `classic_solved` |
| 奇特植物 | *Welwitschia mirabilis* | 47947 | `leaf` | `classic_solved` |
| 新兴模型 | *Turritopsis dohrnii* | 566397 | `leaf` | `emerging_model` |

灯塔水母不得标 `understudied_experiment`：2022/2023 已有基因组论文，符合 02 §1.3 的新兴模型，机制仍未闭合。M0 三个样板因此是 2 个 `classic_solved` + 1 个 `emerging_model`。真正的 `understudied_experiment` 样板放到 M1 再补。

三片叶子都没有 `age`。长颈鹿可用的节点年代在 `Giraffidae`（ott 768685，age 6.475714）；百岁兰所在植物枝与 `Turritopsis` 属节点的 `age` 在 00 实测中为 null，档案必须分开写「生命树节点估计」与文献年代，缺的标 `[待确认]`。中文俗名不在 sqlite 里，不得写成「来自 oz.sqlite」。

### 1.4 产品边界（硬约束）

沿用现网已经锁死、本轮不得推翻的部分：

- **只保留一个入口页。** 仍是 `explore.html`，仍用 `python3 serve_evo.py --port 8790 --offline` 打开。禁止第二套平行产品壳。禁止回到「读故事 / 探索」双门户。
- **树是世界，时间是相机，地球是罗盘。** OneZoom 嵌入、小地球、27 纪 ICS 色带时间条、螺旋默认视图，全部保留。
- **不复活顶栏搜索框。** [`DESIGN.md`](../../DESIGN.md) 反参照写明 Search box in the bar；[`audit_explore.py`](../../evo-novel/graph/web/data/audit_explore.py) 的 `check_chrome` 会因 `type="search"` / `role="search"` / 「搜类群」直接 FAIL。
- **不重写 OneZoom 投影，不重写地球网格。** 接缝仍是 `EvoTree.flyTo` / `onNodeTap` / `setTimeCursor` 与 `EvoEarth`。
- **零编造。** 论文、DOI、基因名、基因组大小、OTT、分化年代，查不到写 `[待确认]`。潜在研究问题一律 `[推测]`。
- **本轮不移动、不删除旧小说资产。** 归档清单见 [`03-explore-migration-plan.md`](03-explore-migration-plan.md)。

新项目明确不做的事：

- 不再写连载，不再维护 835 格大纲，不再把「下一章」当进度。
- 不把 NCBI 全库、IUCN 全表、或 OneZoom 220 万节点做成「每种都有档案」。树上绝大多数节点继续只靠 OneZoom 自带标签与缩略图。
- 不做自由文本检索当主导航。文字仍是导航：纪名拨时间，物种名飞到树上。
- 不把付费墙后的正文细节凭记忆补全。

### 1.5 和现网「类群简介」的差别

现网 [`vendor/OZtree/taxon_intros.json`](../../vendor/OZtree/taxon_intros.json) 的 `meta.count` 为 98。每条是中英短介 + `period_hint` + 来源 URL。[`explore-resolve.js`](../../evo-novel/graph/web/js/explore-resolve.js) 的 `introReady` 要求中文 ≥80 字、英文 ≥40 词、来源命中 OpenStax / Berkeley evolution-101 / EOL pages / Utah learn.genetics / NatGeo education / ICS chart。这是**类群路牌**，不是物种档案。

入库完成定义与本文 §5.1 同一组六条：

1. Markdown 人读档案与文末 JSON 块字段一致。
2. `oz_ott` 在本地 `oz.sqlite` 存在，且库内学名与 `oz_name` 一致。
3. 至少 1 个近缘阴性对照有已核验 OTT；`distant_convergent_peers[]` 至少 1 条，或空数组 + `convergent_search_note` + `[待确认]`。
4. `documentary_story` 为 300–500 字；至少 1 个 `problem_tags`（至多 5 个，只许 02 的 18 个受控 id）。
5. 已解机制与 `[推测]` 分层；表层不出现 `[推测]`。
6. 非常识数值、基因名、年代均有本次读过的 URL/DOI + 逐字引文，否则写 `[待确认]`。

这六条把 02 §1.4 的核源底线，与 02 §3.4 的字数、02 §3.6.2 的远缘对照规则收成同一组。M0 样板还必须具备表层三块、深层底账、`open_genetic_puzzles[]`。缺近缘对照或远缘对照规则不成立，只能当路牌，不能进 `species_atlas`。

---

## 2. 三个候选项目名

仓库目录本轮不改名。对外名称等用户拍板。三个候选都避开 “novel / 小说 / 史诗连载”。

| # | 中文 | 英文 | 一句话理由 |
|---|------|------|------------|
| A | 活地图 | Living Atlas | 直接说清产品是「挂在树上的物种地图」，大众和选材共用同一张图。 |
| B | 天然实验 | Natural Experiments | 对准选材引擎：每个奇特物种是一道生物学难题的天然实验，对照写在卡片上。 |
| C | 深时标本 | Deep-time Specimens | 对准现网视觉锁「The specimen is the product」：树是舞台，标本是内容，时间是相机。 |

**推荐先用 A「活地图 / Living Atlas」做方案内称呼。** 理由：入口有三条（树、地球史、难题），「天然实验」容易被读成只做入口 C；「深时标本」容易被读成博物馆图录。活地图能同时罩住纪录片读本和选材底盘。顶栏字标仍可暂时保留现网 `EVO`（Fraunces、金色、无副标题），等改名决定后再动 [`explore.html`](../../evo-novel/graph/web/explore.html) 的 `<title>` 与 `.brand`。

---

## 3. 三条天然网状入口

旧主线是「沿车道走向人类」。新导航不设必读顺序。三条入口都能走到同一张物种档案；档案上的对照链接再跳回树或跳到另一物种。这就是网，不必再发明车道、岔口、交汇。

### 3.1 入口 A · 进化树枝条

**用户动作：** 在 OneZoom 上点一个类群或物种。

**现网已经具备的能力（保留）：**

- iframe：`vendor/OZtree/local.html?embed=1`
- 点选：`EvoTree.onNodeTap({sci, ott, ma, isLeaf})`，以及 `postMessage` 的 `evo-tree-tap`
- 飞行：`EvoTree.flyTo({ott, pinpoint, name})`，封装在 `explore-shell.js` 的 `flyNode`
- 时间闸：`futureCladeMessage` —— 光标 Ma 老于该支起源时，不飞，只提示「此支系尚未出现」
- OTT 真源：本地 `vendor/OZtree/localdb/oz.sqlite`。00 实测：`leaf` 2,228,001 行，物种级叶子覆盖动物、植物与冷门种；属节点经常缺失。`leaf` 无 `age`；年代只在 15,566 条 `node` 行上。sqlite 无 `parent` 列、无中文名。只读打开在本机 iCloud/WAL 盘上须用 `?immutable=1`。
- 页面侧路牌仍用 [`clade_spine.json`](../../evo-novel/graph/web/data/clade_spine.json) 做 key → OTT。`build_clade_spine.py` 写明 *ott is never invented*。现文件 104 个 key，其中 20 行 `ott` 为 null（例如 Archaea 在本地库无此名）。物种档案自己的 `oz_ott` 不塞进这 104 行。

**点选之后右侧应出现什么：**

1. 若该 `oz_ott`（或该学名）在 `species_atlas` 有完整档案 → 打开「物种」Tab，先给 `hook_title` / `documentary_story` / `earth_context`，深层默认折叠。
2. 若只有现网 `taxon_intros` 路牌且 `introReady` → 继续显示路牌，并标明「尚无深度档案」。
3. 若两者都没有 → 保持现网兜底句：「X 是生命之树上的叶节点/支系。」外加 OTT 与节点年代。不编简介。

**姐妹群对比怎么从树上长出来：**

档案里的 `close_negative_controls[]` 必须带已核验 `oz_ott`。卡片上的对照名是按钮：点下去 `flyTo` 该对照，打开对照物种的档案（若有）或路牌（若无），并在物种 Tab 顶部留一条「对比条」：焦点种有何性状、对照种缺何性状（`trait_absent_zh`）、性状判定来源。对比条只陈述档案里已写明的差异，不在前端临时推理。sqlite 没有 parent / sister 字段，姐妹关系必须写在档案里，不能靠页面现查库推断。

入口 A 取代的是旧「此类群」Tab 的短介，以及导读里靠小说节点飞树的路径。OneZoom 本身仍是入口，不另做一棵树。

### 3.2 入口 B · 地球史时间轴

**用户动作：** 拨 27 纪时间条，或点纪名 / 底部 hook。

**现网已经具备的能力（保留）：**

- [`earth_state.json`](../../evo-novel/graph/web/data/earth_state.json)：`periods` 共 27 纪，自 `hadean`（4567–4031 Ma）到 `quaternary`；另有 `extinction_events` 五次大灭绝。`meta.note` 写明这是行星状态示意，贴图不是古地理照片；CO₂/O₂ 是数量级模型值。
- 时间条：`#scrub` `min=0 max=26`，ICS 色带由 `explore-time.js` 的 `ICS_COLOR` 在运行时写入 `band_color`（`earth_state.json` 本身没有 `band_color` 字段）。
- 小地球：`vendor/ancient-earth/earth-globe.html`，贴图路径在各纪 `texture`。
- 本纪正文：`period_blurbs_thick.json` + `earth_state.periods[].ecology`（与 `period_ecology.json` 同源字段）+ `layer_zh` 线索。
- 去往芯片：`destinationsForPeriod`，现网从 `index.json` 节点和 `intro.period_hint` 取，且一旦加载脊柱，没有 OTT 的名字不能飞。

**换纪之后右侧应出现什么：**

「本纪」Tab 保留环境解说（大气、海洋、陆地、生物圈、不确定项、大灭绝行）。在环境之后，列出**该纪坐标上已入库的奇特物种**，不再列出 `chNNN` / `nd-Lxx-NNN`。

物种挂到哪一纪，只用档案里的 `earth_periods[]`（02 真源；主辐射纪放第一项）。规则：

- 每项必须是 `earth_state.json` 的 27 纪 id 之一；至少 1 项。
- 优先用物种或其所在冠群的可靠起源/辐射纪。物种在 `leaf` 上时 `oz_age_ma` 必为 null，不得把祖先 node 的 age 填进该物种的 `origin_ma` 并标 `oz_node`，除非 `oz_rank` 已降级挂靠到那个 node。
- 起源年代只能落到「某纪前后」时，允许挂 1 个主纪 + 可选邻纪，并写 `[待确认]`。
- 禁止为了填满 27 纪而给空纪编物种。空纪的「本纪」只保留环境文，外加一句「本纪尚无深度档案」。
- 去往芯片改为：该纪已入库且档案有 `oz_ott` 的物种，最多 3 个（与现网 hook 上限一致）。没有入库物种时，芯片可以空，不拿小说节点充数。

入口 B 要回答的问题是：**哪个时代的环境剧变，催生了哪些后来仍能在树上点到的奇特解法。** 树上只画现存后裔（现网 `SITE_CAVEAT` 已写明）。灭绝类群不在 OneZoom 上单独成枝；若某奇特解法只存在于化石类群，本纪可以写环境与化石证据，但不做假飞行动画。化石条目是否入库，M1 再定，M0 不做。

### 3.3 入口 C · 生物学 / 遗传学难题与表型极值

**用户动作：** 打开「难题」Tab，点一个封闭标签，看到一组跨枝物种。

这是旧小说主线真正的替代物。小说靠情节把长颈鹿、耐旱植物、再生动物串起来；难题索引靠**同一道题**把它们串起来。

**物种档案只许写 02 §3.7.3 的 18 个受控 `problem_tags`。** 物种 JSON 不得出现本文初稿的专题 id（如 `regen_cancer`、`bp_metabol`、`desiccation`、`cold`、`genome_size`、`dormancy_longevity`、`secondary_metab`、`hypoxia`）。

18 个受控 id（与 02 逐字相同）：

`regeneration`，`cancer_resistance`，`cardiovascular_extreme`，`desiccation_tolerance`，`longevity`，`dormancy`，`polyploidy`，`genome_expansion`，`genome_reduction`，`extreme_metabolism`，`hypoxia_tolerance`，`cold_tolerance`，`symbiosis`，`terrestrialization`，`secondary_metabolism`，`sensory_extreme`，`appendage_innovation`，`salinity_tolerance`。

页面 `problem_index.json` 可以把若干 `problem_tags` 聚合成 UI 专题芯片，但聚合表必须写死，且芯片背后仍指向上述 18 个 id。建议的 UI 聚合（只用于页面，不写入物种档案）：

| UI 专题（页面芯片） | 聚合的 `problem_tags` |
|---------------------|------------------------|
| 再生与抗癌 | `regeneration` + `cancer_resistance` |
| 极端心血管与代谢 | `cardiovascular_extreme` + `extreme_metabolism` |
| 耐脱水 | `desiccation_tolerance` |
| 极寒 | `cold_tolerance` |
| 基因组大小与倍性 | `polyploidy` + `genome_expansion` + `genome_reduction` |
| 休眠与长寿 | `dormancy` + `longevity` |
| 次生代谢 | `secondary_metabolism` |
| 共生 | `symbiosis` |
| 缺氧 | `hypoxia_tolerance` |
| 极端感官 | `sensory_extreme` |
| 登陆 | `terrestrialization` |
| 附肢创新 | `appendage_innovation` |
| 盐度 | `salinity_tolerance` |

M0 只展示与 3 个样板真正相交的芯片，不先做满空专题。M1 再按已入库物种实际挂上的标签打开更多芯片。新标签必须先改 02 词表，再改聚合表。

**每个难题页按 `intake_type` 分成三栏，禁止混排。** 01 入口 C 与 03 难题 Tab 使用同一套规则：

1. **`classic_solved`**：已有较清晰比较基因组/实验机制。每条挂物种、机制一句、一手 URL/DOI、逐字引文。机制句不得超出引文。
2. **`emerging_model`**：有基因组/初步线索但机制未闭合。可列已发表的基因组或初步机制线索，但必须标明机制未闭合；选材句只来自 `open_genetic_puzzles[]` 并带 `[推测]`。灯塔水母进这一栏，不进第三栏。
3. **`understudied_experiment`**：尚无比较基因组深挖的天然实验候选。表型或生活史有公开描述；`solved_mechanisms[]` 允许为空，但须写明未检索到。选材句一律 `[推测]`，且只来自 `open_genetic_puzzles[]`。

同一物种只进与其 `intake_type` 对应的那一栏。M0 三个样板覆盖 2 个 `classic_solved` + 1 个 `emerging_model`，第三栏在 M0 可以为空。M1 再补真正的 `understudied_experiment` 物种。

同一物种可以挂多个 `problem_tags`（1–5 个）。同一标签下，对照物种自己可以没有完整档案，但仍可作为对照节点出现。02 §1.4 规定 M0/M1 对照至少要有：学名、已核验 `oz_ott`、缺哪个性状或共享哪个性状、来源。主档里的对照记录仍按 02 §3.6 写齐必填子字段（近缘含 `relationship_zh` / `trait_absent_zh` / `difference_zh` / `why_close_zh`；远缘含 `shared_trait_zh` / `independence_zh` / `mechanism_similarity` / `mechanism_note_zh`）。完整物种档案可以后补。

**入口 C 的导航形态（明确不采用自由文本搜索）：**

- 顶栏不加搜索框。
- 「难题」Tab 内用标签芯片过滤，芯片来自闭词表。这是分类浏览，与 2026-08-20 废止的顶栏 search-fly 不是同一件事。
- 物种名、对照名、纪名继续走现网 `button.navlink` / `button.dest`：点名就飞树或拨时间。
- 若日后物种过百、芯片不够用，再单独立项讨论「只检索已入库 `common_zh` / `sci_name`」的受控查找；那是 M2 议题，不进 M0/M1。

### 3.4 三条入口如何互相跳

```
点树节点 ──► 物种档案 ──► 近缘/趋同对照按钮 ──► flyTo 对照 ──► 对照档案或路牌
                │
                ├──► 该物种挂着的难题标签 ──► 难题页（跨枝名单）
                └──► 该物种的辐射纪 ──► 拨时间条到该纪

拨时间条 ──► 本纪环境 ──► 本纪已入库物种 ──► 物种档案

点难题标签 ──► 已解机制栏 / 未深挖栏 ──► 点物种名 ──► flyTo + 物种档案
```

任意时刻，舞台仍是树（或用户主动切到的时间轴视图）。右侧面板是阅读器，不另开第二页。

---

## 4. 双层内容结构设计

### 4.1 表层：纪录片读本

给第一次点开的人。读完应能回答四件事：它是谁、它怎么活、它奇特在哪、它在树上和地球史上的位置。

表层固定三块正文，外加坐标行。字段名与 02 §3.4 相同：

1. **`hook_title`**：一句反常识悬念，建议 12–40 个汉字。不写基因名，不写 `[推测]`。
2. **`documentary_story`**：300–500 个汉字。回答怎么活、绝活在哪、付出什么代价。语气是自然观察，不写拟人情节，不写小说钩子。非常识数值用来源编号。
3. **`earth_context`**：80–200 个汉字。放到地球史舞台；纪名用 27 纪中文名。`origin_kind = oz_node` 时必须出现「生命树节点估计」。
4. **坐标行**（不是第四块正文）：`common_zh`、`sci_name`、`oz_ott`（等宽）、`earth_periods[0]`、`problem_tags`。只点出对照入口，不把基因名堆在表层。

表层禁止：未标来源的数值、基因故事、`[推测]` 选材建议。表层可以出现 `[待确认]`。本文初稿「开场 150–250 字」作废，以 02 的 300–500 字为准。

现网 `taxon_intros` 的中英短介，在该物种尚无深度档案时继续充当表层替身。有深度档案后，物种 Tab 以档案表层为准，路牌退到「尚无档案的邻近节点」场景。

### 4.2 深层：默认折叠的底账

用 `<details>` 折叠，避免 480px 宽的面板一打开就变成论文附录。DESIGN 已有 `.period-stories` / `.story-chap` 的折叠先例；新折叠沿用同一交互，不新做抽屉体系。

深层按 02 的三层展开，页面上仍用一块「展开底账」：

| 层 | 字段 | 完成标准 |
|----|------|----------|
| 深层 A · 底账 | `life_history`、`extreme_traits`、`anatomy_physiology`、`genome_profile`、`experimental_tractability` | 非常识数值带来源或 `[待确认]`；基因名必须出现在所引文献 |
| 深层 B · 对照 | `close_negative_controls[]`、`distant_convergent_peers[]` | 近缘至少 1 条且 `oz_ott` 已核；远缘至少 1 条，或空数组 + `convergent_search_note` + `[待确认]`（空数组不得进难题「已解机制」主名单） |
| 深层 C · 机制与问题 | `solved_mechanisms[]`、`open_genetic_puzzles[]`、`problem_tags[]` | 机制有 `doi_or_url` + `verbatim_quote`；每条 puzzle 含 `[推测]` 且 `speculation: true` |

`open_genetic_puzzles[]` 的句子格式以 02 §3.7.2 为准：

> `[推测]` 若要问「……」，可优先考虑本种作为阳性、〈近缘对照 sci_name / oz_ott〉作为阴性、〈远缘对照〉作为趋同重复。依据是已发表的〈事实〉（source_id）。建议策略：〈比较基因组 / 群体遗传 / 生理干预 / 杂交，择一或组合〉。前置瓶颈：〈基因组 / 饲养 / 世代 / 伦理 / 采样〉`[待确认]` 或已核事实。

没有合格 `close_negative_controls` 时，不得写选材建议，只能写「对照未定 `[待确认]`」，且本档不得入库。

### 4.3 面板上的双层，而不是两个网站

- 默认只渲染表层三块 + 对照按钮 + `problem_tags`。
- 「展开底账」一次展开深层 A/B/C；不按块做付费墙式逐步解锁。
- 「来源」Tab 汇总本物种全部 URL/DOI/引文，以及本纪来源。站点级一句仍用现网 `SITE_CAVEAT`：「生命树只画现存后裔；地球贴图为示意；争议见各条来源。」
- 视觉继续用 `explore.css` 令牌：`--bg #0b0d12`、`--panel #14161f`、`--ink #e8e4d9`、`--gold #c9a04a`、`--sheet-w 480px`。正文 16px。不引入第二强调色。难题「未深挖」用现有 `.badge.warn` 语法，不新做紫色标签。

### 4.4 类群节点与物种节点

OneZoom 上大量点击落在属以上节点。规则：

- 点到**已建档物种**：出该物种双层档案。
- 点到**属/科/目，且其下有已建档物种**：先出路牌（若有），再列出「此枝已建档物种」按钮，点按钮再飞到物种。
- 点到**无档案枝**：路牌或兜底句。不自动把子节点档案拼成「本枝综述」。
- 冷门种若物种叶未命中：00 实测属节点经常缺失（如 `Giraffa`、`Welwitschia` 在 sqlite 无有名 node）。按 02 §3.3.1，继续向上找本地存在的科或更高节点，档案显式写 `oz_rank`、`oz_note` 与 `display_species`。树上飞到的是挂靠节点，卡片标题仍写真实物种名。`leaf` 表本身已有 2,228,001 片物种级叶子，动物、植物、冷门种都在；挂靠是例外，不是默认。

---

## 5. 反无底洞的 MVP 分层推进

1000 章和 835 格失败的原因相同：先铺满格子，再发现每一格都要写成完整作品。新项目的格子是 OneZoom 的百万节点，铺满在物理上就不可能，也无必要。推进规则改成：**骨架用现成的树和 27 纪；血肉只给写完双层档案的物种；没写完的节点保持路牌或空白。**

### 5.1 完成定义（防止「先建 200 个空壳」）

一个物种算入库，当且仅当同时满足下面六条。本文 §1.5 与本节用同一组句子：

1. Markdown 人读档案与文末 JSON 块字段一致。
2. `oz_ott` 在本地 `oz.sqlite` 存在，且库内学名与 `oz_name` 一致。
3. 至少 1 个近缘阴性对照有已核验 OTT；`distant_convergent_peers[]` 至少 1 条，或空数组 + `convergent_search_note` + `[待确认]`。
4. `documentary_story` 为 300–500 字；至少 1 个 `problem_tags`（至多 5 个，只许 02 的 18 个受控 id）。
5. 已解机制与 `[推测]` 分层；表层不出现 `[推测]`。
6. 非常识数值、基因名、年代均有本次读过的 URL/DOI + 逐字引文，否则写 `[待确认]`。

对照：第 1、2、5、6 条对应 02 §1.4 第 1、2、5、6 条。第 3 条把 02 §1.4 第 3 条与 02 §3.6.2 的远缘对照规则收在一起。第 4 条把 02 §1.4 第 4 条与 02 §3.4 的 300–500 字收在一起。字段名只用 02 §3.9。只有学名和一段维基改写，不算入库。时间轴视图和去往芯片只挂已入库物种。

行数不是入库门槛。M1 默认交**瘦核（约 250–400 行）**：坐标、表层三块、底账最小集、近缘/远缘对照、1–3 条机制、`[推测]` 问题、支撑这些事实的来源。M0 三份样板（约 1000 行）只作为可选深附录示范，不作为每个物种的行数门槛。

### 5.2 三个里程碑

**M0 · 骨架与 3 个样板跑通页面**

目标：证明新阅读链路能在现网页上走通。本机现网旧审计的实测状态见 03 §3.4，本文不把它写成已经 PASS。

范围：

- 3 个样板物种：*Giraffa camelopardalis*（`oz_ott` 768674，`classic_solved`）、*Welwitschia mirabilis*（`oz_ott` 47947，`classic_solved`）、*Turritopsis dohrnii*（`oz_ott` 566397，`emerging_model`）。OTT 以 00 回查为准。
- 每个样板的 `close_negative_controls`、`distant_convergent_peers` 完成 OTT 核验；对照可以暂无完整档案。00 已给出的对照候选包括：长颈鹿 ↔ *Okapia johnstoni*（207426）；百岁兰 ↔ *Gnetum montanum*（673440）；灯塔水母文献阴性 ↔ *Turritopsis rubra*（975495），拓扑姐妹 ↔ *Turritopsis lata*（1085449）。R2 仍须自己回查 sqlite。
- 与这 3 个样板真正相交的 `problem_tags` / UI 芯片，先做实际挂上的那几个，不先做满空专题。
- 页面：物种 Tab 能渲染双层卡；对照按钮能 `flyTo`；本纪能列出这 3 个种里 `earth_periods` 落在该纪的种；难题 Tab 按三栏规则展示，灯塔水母进 `emerging_model` 栏。
- 导读改为「27 纪环境 + 已入库物种名」，拿掉「这一纪的故事」和旁白 Tab。
- 此阶段仍可在功能开关后保留旧 JSON 加载，便于回滚；开关默认走新数据。细节见 03。

M0 验收（命令/检查项）：

- 打开 `explore.html`，螺旋树、小地球、27 纪条仍在。
- 3 个样板从树、从本纪、从难题三条路都能打开同一张卡。
- 点近缘对照，树飞到该 OTT。
- `species_atlas` 审计：3 个 `oz_ott`（768674、47947、566397）均在 sqlite 且学名匹配；`intake_type` 分别为 `classic_solved`、`classic_solved`、`emerging_model`；`oz_table=leaf` 时 `oz_age_ma` 为 null；每条 `solved_mechanisms[]` 有 `doi_or_url` + `verbatim_quote`；非常识数值无引文则该处必须 `[待确认]`；`[推测]` 不出现在表层。
- 未切换完成前，不改现网 `audit_explore.py`。本机该命令当前因 WAL / `?mode=ro` 返回 `audit FAIL  1 fail / 1 warn`，详见 03 §3.4；修复旧测试 URI 须另开一轮并经用户同意。

**M1 · 跨界精选 20–30 个高信息量物种 + 已入库物种实际用到的难题芯片（目标覆盖 8–10 个 UI 专题或等量 `problem_tags`）**

目标：选材引擎开始有用。用户拿着一道题，能在难题页看到不止一个纲的解法，并且能看到三栏中的 `understudied_experiment` 栏。M1 默认交瘦核（约 250–400 行），不把 M0 样板的约 1000 行深附录当成每个物种的门槛。M1 必须补至少 1 个真正的 `understudied_experiment` 物种。

选材规则（同时满足才进 M1 名单）：

1. **跨界：** 动物、陆生植物、至少一类「非种子植物或非脊椎」；避免 30 个种全是哺乳动物。
2. **高信息量：** 至少具备下面两项——极端表型有公开描述；有可用的近缘阴性对照；有远缘趋同；有比较基因组或生理机制论文；或表型清楚但机制明显不足（专供 `understudied_experiment` 栏）。
3. **能挂树：** 本地 sqlite 有物种或可接受的挂靠节点。
4. **能挂纪：** `earth_periods` 至少 1 项，不确定就 `[待确认]`。

数量上限：物种 30。难题芯片只打开已有物种挂上的 `problem_tags` 或其 UI 聚合，不设「先做满 10 个空专题」。到上限就停，先把已入库卡片的对照和引文补齐，再考虑加种。

M1 期间 `taxon_intros` 98 条路牌继续服务未建档节点，不把 98 条扩写成 98 份深度档案。

**M2 · 持续增量入库**

目标：项目变成可维护的活地图，不再设「写完全树」终点。

节奏：

- 每读完一篇够硬的论文，或遇到一个真正有对照价值的物种，就新增或修订一个节点。
- 新节点必须走同一套核源与审计，不接受「先挂名后补文献」。
- 允许某难题下只有 2 个种，不允许为了对称而补一个没读过文献的种。
- 每季度（或每累计 +10 个种）做一次只读抽查：随机 3 张卡，核 OTT、核一条引文、核一条 `[推测]` 是否越界。
- 不把 Wave B 式「把剩余路牌补到 80 字」当成 M2 主业。路牌维持现网门禁即可。

### 5.3 明确拒绝的扩张

- 不按 OneZoom 热门物种榜批量生成档案。
- 不按 27 纪平均分配物种配额。
- 不把已归档小说改写成物种读本。小说句子不是科学来源。
- 不为「看起来完整」给无文献物种生成基因组段落。

---

## 6. 核心数据流与文件边界

### 6.1 与工人 B 的衔接

工人 B 交付 `02-species-schema-and-workflow.md`，并规定单物种 Markdown 与结构化字段。本文约定衔接方式，不抢 Schema 真源：

| 层 | 谁写 | 路径（落地阶段，本轮不创建） | 谁消费 |
|----|------|------------------------------|--------|
| 物种正文真源 | 按 02 写作 | 本轮 R2 在 `research/rethink-2026/pilots/`；日后正式目录等拍板后再建。文件名用 `species_id` | 人读、审查、构建脚本 |
| 构建产物 | `build_species_atlas.py`（新） | `evo-novel/graph/web/data/species_atlas.json` | `explore-shell.js` |
| 难题索引 | 由构建脚本从各物种的 `problem_tags` 与对照字段汇总；UI 专题按本文 §3.3 聚合表生成，必要时加专题导语 | `evo-novel/graph/web/data/problem_index.json` | 难题 Tab |
| 对照边 | 存在物种档案的 `close_negative_controls[]` / `distant_convergent_peers[]`，构建时抽出 | 含于上述两个 JSON | 对比条、飞树 |

页面**不**在浏览器里解析物种 Markdown。现网 `renderSimpleMd` 只服务旁白/章节，迁移后不再为物种卡走这条路。物种卡只吃 JSON，避免现场 Markdown 方言把审计绕开。

本轮 R2 样板按计划写在 `research/rethink-2026/pilots/`。M0 落地时，再把通过审查的样板复制或迁入正式 `species/` 真源目录；迁移动作另开步骤，本轮不做。

### 6.2 数据流

```
oz.sqlite ──► build_clade_spine.py ──► clade_spine.json ──► 飞树 / 时间闸 / 去往
                 ▲
                 └── 物种档案里的 `sci_name`、对照学名（新构建脚本必须用 `?mode=ro&immutable=1` 只读打开 sqlite：先查 `leaf`，再查 `node`；不手写 `oz_ott`。`leaf` 无 `age`，年代只在带 `age` 的 `node` 行；sqlite 无 `parent`、无中文名）

earth_timeline.json + 人工科学层 ──► gen_earth_state.py ──► earth_state.json ──► 时间条 / 小地球 / 本纪环境

period_ecology.json / period_blurbs_thick.json / period_layer_sources.json ──► 本纪正文与线索

species/*.md  ──► build_species_atlas.py ──► species_atlas.json
                                      └──► problem_index.json

taxon_intros.json ──► 未建档节点的路牌（降级，不再承担深度档案）

explore.html
  ├─ explore-time.js     时钟、ICS 色、灭绝钉
  ├─ explore-resolve.js  哈希、linkify、脊柱、未来枝、导读拼装
  └─ explore-shell.js    舞台、面板、飞树、Tab 渲染
```

旧链在切换完成后退出页面加载：

- `graph/index.json`（小说/枢纽/事件节点）
- `outline_v2.json`（835 章）
- `story_network.json`（车道、格子、交汇、横线）

这三份在归档前仍留在原路径，保证回滚。页面停止 `fetch` 它们，是代码切换，不是删文件。

### 6.3 模块职责表

| 模块 | 路径 | 职责 | 新项目里 |
|------|------|------|----------|
| 产品页 | `evo-novel/graph/web/explore.html` | 唯一入口 DOM | 保留舞台；改 Tab 文案与面板骨架 |
| 壳 | `js/explore-shell.js` | 加载数据、时钟回调、飞树、渲染各 Tab | 升级：物种卡、难题页、对照飞行、对比条 |
| 解析 | `js/explore-resolve.js` | 哈希、来源 HTML、脊柱、linkify、导读拼装、时间轴点 | 升级：导读改挂物种；`destinationsForPeriod` 改读 atlas；旁白分组函数退役 |
| 时钟 | `js/explore-time.js` | 27 纪、ICS 色、灭绝钉、播放 | 原样保留 |
| 样式 | `css/explore.css` | DESIGN 令牌与面板 | 小幅加物种卡/对照条/难题芯片；不改色板 |
| 地球状态 | `data/earth_state.json` + `gen_earth_state.py` | 27 纪行星状态与五次灭绝 | 原样保留 |
| 纪正文 | `period_blurbs_thick.json`、`period_ecology.json`、`period_layer_sources.json` | 本纪可读文本与带引文线索 | 原样保留 |
| 类群脊柱 | `data/clade_spine.json` + `build_clade_spine.py` | 104 个路牌级 key 的 OTT 与起源 Ma | 保留；物种级 OTT 不塞进这 104 行，另由 atlas 构建 |
| 类群路牌 | `vendor/OZtree/taxon_intros.json` | 98 条短介 | 降级保留 |
| 物种档案 | 02 规定的 Markdown + `species_atlas.json` | 双层物种真源与页面数据 | 新建 |
| 难题索引 | `problem_index.json` | 入口 C | 新建 |
| 树引擎 | `vendor/OZtree/` + `oz.sqlite` | 拓扑、飞行、点选、本地 API | 原样保留 |
| 地球引擎 | `vendor/ancient-earth/` | 小地球 | 原样保留 |
| 本地服务 | `serve_evo.py` | 静态文件 + `/API` | 原样保留 |
| 审计 | `data/audit_explore.py` | 现网门禁 | 升级：切换后改 Tab 名与新数据检查；切换前保持旧断言 |
| 小说大纲/正文/圣经/真相账 | `outline/` `chapters/` `bible/` `truth/` | 旧连载 | 归档，不进新数据流 |
| 网状叙事机器数据 | `story_network.json` `outline_v2.json` `index.json` | 旧旁白与 835 格 | 页面卸载后归档 |
| 正典科学笔记 | `evo-novel/canon/*.md` | 地球史、生命史、车道 | **暂留原地**：`build_clade_spine.py` 仍读 `clade-lanes.md` 与 `life-history.md`；`earth_state` 的 `layer_zh` 仍指向 canon 锚点。等脊柱与地球层改完引用，再决定是否迁走 |

### 6.4 `species_atlas.json` 页面最小字段（与 02 同名）

构建产物里，每个物种对象必须是完整的 02 Schema 对象，字段名全部采用 02 §3.9，不再保留草案别名。页面渲染至少要能直接读到下面这些键：

- `schema_version`（固定 `02-2026-12-19`），`species_id`，`sci_name`，`display_species`，`common_zh`，`kingdom_or_clade`，`intake_type`
- `oz_ott`，`oz_name`，`oz_table`，`oz_rank`，`oz_age_ma`，`oz_note`
- `origin_ma`，`origin_kind`，`origin_source`，`earth_periods`（入口 B）
- `habitat_biome`，`retrieved_on`，`authors`
- `problem_tags`（入口 C；只含 18 个受控 id）
- `hook_title`，`documentary_story`，`earth_context`
- `life_history`，`extreme_traits`，`anatomy_physiology`，`genome_profile`，`experimental_tractability`
- `close_negative_controls[]`：`sci_name`，`oz_ott`，`oz_name`，`oz_rank`，`relationship_zh`，`trait_absent_zh`，`difference_zh`，`why_close_zh`，`source_id`，`has_full_dossier`
- `distant_convergent_peers[]`：`sci_name`，`oz_ott`，`oz_name`，`oz_rank`，`shared_trait_zh`，`independence_zh`，`mechanism_similarity`，`mechanism_note_zh`，`source_id`，`has_full_dossier`
- `solved_mechanisms[]`：`claim_zh`，`evidence_level`，`source_id`，`doi_or_url`，`verbatim_quote`，`quote_location`，`applies_to_trait`
- `open_genetic_puzzles[]`：`puzzle_id`，`question_zh`（必须含 `[推测]`），`positive_species_id`，`negative_ott`，`recommended_strategy_zh`，`bottleneck_zh`，`depends_on_source_ids`，`speculation: true`
- `sources[]`

02 §3.9 的其余选填键（如 `common_en`、`synonyms`、`ncbi_taxid`、`origin_quote`）可以出现，但不得改名。

缺 `oz_ott` 的物种不得进入页面飞行名单。缺 `close_negative_controls` 的物种不得进入难题「已解/未深挖」主名单，只可留在草稿区，页面不加载草稿。

### 6.5 与 `clade_spine.json` 的分工

脊柱继续做**路牌级**解析：现有 104 key 覆盖域、门、纲和少量属种（目前双名法学名几乎只有 `Homo sapiens`）。深度档案是**物种级**，数量从 3 走到 30，不应把 30 个新种硬塞进脊柱 SEED_KEYS 充数。

页面解析顺序：

1. 用点选得到的 OTT 查 `species_atlas` 的 `oz_ott`（主路径）。
2. 未命中，再用学名查 `taxon_intros`。
3. 飞行动作用档案或脊柱里的已核 OTT；两者都无 OTT 则不飞。

`build_clade_spine.py` 的 sqlite 解析（同名异物要人工钉 OTT，例如栉水母 `Ctenophora` 不用昆虫里的同名节点）必须被物种构建脚本复用或原样调用，禁止另写一套「看起来像」的 OTT 猜测。物种级查询按 02：先 `leaf` 后 `node`；多名命中不得只取第一条。

### 6.6 文件边界（本轮 / 下轮）

本轮（rethink）只允许新增 `research/rethink-2026/` 下的方案与样板。

下轮若用户拍板开工，才允许改：

- `explore.html` / `explore-shell.js` / `explore-resolve.js` / `explore.css`
- 新建 `species_atlas.json`、`problem_index.json`、构建与审计脚本
- 切换完成后，再按 03 的清单归档旧小说资产

下轮仍不许：重写 OneZoom 拓扑、改 `oz.sqlite` 内容、删旧文件充数、把密钥或本机绝对路径写进档案。

---

## 7. 给主控与用户的取舍（本文范围）

1. **对外名：** 推荐「活地图 / Living Atlas」，顶栏暂时仍写 `EVO`。
2. **入口 C 用封闭难题芯片，不用搜索框。** 这与 DESIGN「文字是导航」同向，但 DESIGN 正文尚未写难题 Tab，落地时要改 DESIGN 的 Tab 名单。
3. **`taxon_intros` 98 条降级为路牌，不升级成 98 份深度档案。** 深度只给入库物种。
4. **`canon/` 暂留。** 它仍被脊柱构建和地球线索引用，不能跟小说正文一起先搬走。
5. **M0 只做 3 个样板（长颈鹿 768674 / `classic_solved`、百岁兰 47947 / `classic_solved`、灯塔水母 566397 / `emerging_model`）+ 它们实际挂上的 `problem_tags`，不先做空专题。真正的 `understudied_experiment` 放到 M1。**

现网改造步骤、保留/替换/退役清单、审计迁移和归档路径，见 [`03-explore-migration-plan.md`](03-explore-migration-plan.md)。
