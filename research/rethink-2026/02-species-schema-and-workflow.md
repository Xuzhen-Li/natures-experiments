# 02 · 单物种深度档案 Schema 与零编造工作流

> 本轮只设计，不改现网。现网仍是 [`explore.html`](../../evo-novel/graph/web/explore.html)。  
> 决策来源：[`.cursor/plans/rethink-project.md`](../../.cursor/plans/rethink-project.md)（2026-12-19）。  
> 产品边界与三条入口见并行文档 [`01-product-and-architecture.md`](01-product-and-architecture.md)。**字段名以本文为 Schema 真源。**  
> 本地生命树真源：[`vendor/OZtree/localdb/oz.sqlite`](../../vendor/OZtree/localdb/oz.sqlite)。只读打开必须带 `immutable=1`。推荐 URI：`file:<绝对路径>?mode=ro&immutable=1`。单独使用 `?mode=ro` 在本机 iCloud/WAL 盘上会报 `disk I/O error`，不得再用。  
> 现网年代约定：[`clade_spine.json`](../../evo-novel/graph/web/data/clade_spine.json) 的 `origin_kind` ∈ {`oz_node`, `canon`, `text`, `null`}；`origin_kind = oz_node` 的年代写作「生命树节点估计」，不当化石首次出现。  
> 27 纪 id 真源：[`earth_state.json`](../../evo-novel/graph/web/data/earth_state.json) 的 `periods[].id`。  
> 合法书库与科普站：[`references/oa-library.md`](../../references/oa-library.md)、[`references/biology-sites.md`](../../references/biology-sites.md)。

本文规定一件事：每一个入库物种必须成为完整知识单元，让陌生读者既能读懂这种生物本身，也能判断它能不能当某个遗传学问题的自然实验对象、近缘对照找谁、远缘趋同对照找谁、基因组和文献齐不齐。

---

## 1. 核心理念：克罗格原则的工程化

### 1.1 原则本身（先把出处钉死）

本项目采用的工作纪律来自 August Krogh 1929 年的论述：对大量生理学问题，总会有某一种或少数几种最方便研究该问题的动物。

本轮实际读到的书目记录（PubMed E-utilities `efetch`，PMID `17732865`，2026-12-19）：

- 题名：`THE PROGRESS OF PHYSIOLOGY.`
- 作者：`Krogh A.`
- 出处：`Science. 1929 Aug 30;70(1809):200-4.`
- DOI：`10.1126/science.70.1809.200`
- PMID：`17732865`
- 记录 URL：https://pubmed.ncbi.nlm.nih.gov/17732865/

该 PubMed 记录本次只返回题录，没有摘要正文。Science 原文页本次返回 403。因此：

- 原刊逐字句子本轮**没有**打开核对，一律标 `[待确认]`。
- 并行文档 01 写的 *American Journal of Physiology* 刊名，与上述 PubMed 题录不一致；以本轮实际读到的 PubMed 题录为准，AJP 那条标 `[待确认]`，R2 若打开原刊再校正。
- 英文维基「Krogh's principle」页给出一句引文，维基属 Tier 3，只作线索，不作定论。

工程上要落地的是这条纪律：**先认物种，再认问题，再认对照。** 选材看的是「这道题在谁身上最方便被看见」，物种名气和顶刊名单排在后面。

### 1.2 为什么不能只抄已经发过的 Nature / Science 论文

只收集「某课题组已经发过的比较基因组论文」，会得到一份明星物种剪报：

1. **物种本身是空的。** 论文通常只切与结论相关的那一层（某基因家族扩张、某正向选择位点）。读者仍不知道这种生物怎么活、寿命多长、实验室能不能养、近缘谁没有这个性状。没有底账，下一道新题无法判断它还能否再用。
2. **对照被论文作者选过一次，档案里却消失。** 比较基因组的力量来自「有此性状的种」对「最近但无此性状的亲戚」，以及「远缘独立又解了一次」。只抄结论句，选材引擎就无法复用这组对照。
3. **已解机制与未解问题缠在一起。** 顶刊摘要容易被读成「这个物种的遗传学已经做完」。实际上许多奇特表型只解开了一条通路，生活史、发育时序、生态代价仍是空白。档案必须把「论文写明的」和「还可以问的」分成两栏。
4. **冷门天然突变体进不了库。** 若入库门槛是「已经有顶刊」，复苏蕨、地方特有耐旱灌木、尚未做成模式的洞穴鱼都会被排除。选材引擎的增量恰恰在这些表型清楚、机制仍薄的物种。
5. **地球史坐标丢失。** 论文很少回答「这套本事是在哪个地质舞台上被选出来的」。产品仍挂在「进化树 × 地球史」单页上，物种必须能落到 27 纪之一，不确定就 `[待确认]`。

因此每个入库单元固定走完五步，缺一步不算档案：

```
物种客观深描
    → 极端表型拆解（量化或 [待确认]）
        → 天然演化对照组（近缘阴性 + 远缘趋同）
            → 遗传学可研究性评估（基因组、饲养、世代、操作现状）
                → 潜在难题索引（全部显式 [推测]）
```

五步的产出分别落入 Schema 的深层 A、深层 B、深层 C 与表层读本。表层给大众看「它怎么活」；深层给选材用。

### 1.3 三种入库类型

每个物种必须且只能标一个 `intake_type`。分类看**当前公开证据下，这个物种作为遗传学研究对象被挖到哪一层**，不看它是否著名。

| `intake_type` | 中文 | 判定（同时满足） | 档案必须额外写清 | 典型方向（举例，具体种由 R1c/R2 核源后定） |
|---------------|------|------------------|------------------|--------------------------------------------|
| `classic_solved` | 已深挖的明星非模式种 | ① 极端表型有公开描述；② 至少一篇同行评议比较基因组或功能论文把该表型连到可引用的基因/通路/选择信号；③ 近缘对照在文献或系统树上可指出 | `solved_mechanisms[]` 至少 1 条，且每条有 DOI/URL + 逐字引文；同时仍要写 `open_genetic_puzzles[]`，避免读成「已经做完」 | 鹿科角再生、长颈鹿循环、肺鱼、裸鼹鼠这一类已被前沿文献反复使用的方向 |
| `emerging_model` | 新兴模型 | ① 有可引用的参考基因组或染色体级组装（NCBI Datasets 或论文）；② 关键性状的遗传机制仍未完全解开，或只有生理描述、缺少因果实验 | `genome_profile.has_reference_genome = true`（或等价组装），并在 `open_genetic_puzzles[]` 写明「基因组已有、机制未闭合」的缺口 | 已有基因组、但某一招牌性状仍缺因果链的奇特动植物 |
| `understudied_experiment` | 尚未充分开发的天然实验 | ① 生活史或表型构成清楚的「天然突变体」（极端耐旱、极端长寿、极端再生、极端基因组等）；② 公开比较基因组/正向遗传学文献明显不足；③ 仍能找到近缘阴性对照 | `solved_mechanisms[]` 允许为空数组，但必须在该节写明「未检索到可引用机制论文」或列出已读但不够格的线索；`open_genetic_puzzles[]` 至少 2 条 `[推测]` | 冷门复苏植物、地方特有极端生境种、尚未做成实验室模型的奇特无脊椎或低等脊椎 |

升降级规则：

- 新论文把机制闭合后，由修订档案把 `understudied_experiment` 或 `emerging_model` 改为 `classic_solved`，旧判断留在修订记录，不改历史段落的原句。
- 基因组后来才发表：`understudied_experiment` 可升为 `emerging_model`。
- 禁止因为「听说有基因组」就标 `emerging_model`。组装必须来自本次打开的 NCBI Datasets / GoaT / 论文页面。

### 1.4 完整知识单元的完成定义

一个物种算入库，当且仅当同时满足下面六条。这六条与 [`01` §5.1](01-product-and-architecture.md) 同一组句子，逐条对得上：

1. Markdown 人读档案与文末 JSON 块字段一致。
2. `oz_ott` 在本地 `oz.sqlite` 存在，且库内学名与 `oz_name` 一致。
3. 至少 1 个近缘阴性对照有已核验 OTT；`distant_convergent_peers[]` 至少 1 条，或空数组 + `convergent_search_note` + `[待确认]`。
4. `documentary_story` 为 300–500 字；至少 1 个 `problem_tags`（至多 5 个，只许 02 的 18 个受控 id）。
5. 已解机制与 `[推测]` 分层；表层不出现 `[推测]`。
6. 非常识数值、基因名、年代均有本次读过的 URL/DOI + 逐字引文，否则写 `[待确认]`。

补充执行细则（不另立第七条入库门槛）：字段名只用本文 §3.9；JSON 顶层必须写出 `convergent_search_note`（可为 `null`）；自动校验 V18 对第 4 条字数允许 270–550 的 ±10% 宽限，人读验收仍按 300–500；每条已写机制必须有 `doi_or_url` + `verbatim_quote`；通过本文核源清单后，构建脚本才能把它写进 `species_atlas.json`。

只有学名加一段改写，不算入库。对照物种在 M0/M1 可以没有完整档案，但必须有：学名、OTT、缺哪个性状或共享哪个性状、来源。行数不是入库门槛，见 §1.5。

### 1.5 M1 默认入库瘦核 vs 可选深附录

M0 三份样板（长颈鹿 / 百岁兰 / 灯塔水母）各约 1000 行，是**深附录示范**：用来证明双层档案、对照、引文和 `[推测]` 分层能写满。它们**不是** M1 每物种的行数门槛。M1 若按 1000 行复制 20–30 种，会先在引文维护上垮掉。

**M1 默认交瘦核，约 250–400 行/种。** 瘦核仍须满足 §1.4 的入库条件，只是把每块写紧：

1. 坐标：学名、已核验 `oz_ott`、`intake_type`、`earth_periods`、`problem_tags`
2. 表层三块：`hook_title`、`documentary_story` 300–500 字、`earth_context`
3. 底账最小集：寿命或 `[待确认]`、**1–3** 条 `extreme_traits`、基因组快照（accession / 组装级别 / 是否参考基因组）、实验可及性一句
4. 对照：至少 1 个近缘阴性；远缘趋同 1 条，或空数组 + `convergent_search_note`
5. 机制：**1–3** 条，每条主张 ⊆ 该条 `verbatim_quote`
6. 问题：**2** 条 `[推测]`，带阴性 OTT
7. 来源：只保留支撑上述事实的条目

Schema 仍要求 `life_history`、`anatomy_physiology`、`experimental_tractability` 等对象存在；瘦核把它们写成短段，不省略键。

**可选深附录**（明星种、用户点名、或审查要求加厚时再写）：完整生活史表、额外对照、补充逐字句、长篇待确认清单。sqlite 原始输出由审查脚本按 `oz_ott` 回读，**M1 默认不把大段 sqlite dump 贴进 Markdown**。M0 样板里已有的 dump 可保留，不作为后来物种的交稿格式。

---

## 2. 与 01 的字段对齐（本文为真源）

当前 [`01`](01-product-and-architecture.md) **已经对齐**本文：字段名用 `common_zh`、`oz_ott`、`earth_periods`、`problem_tags`、`hook_title`、`documentary_story`、`earth_context`；`documentary_story` 字数用 300–500；物种档案只写 §3.7.3 的 18 个受控 `problem_tags`。01 初稿里的别名和「开场 150–250 字」已经作废。下表只供读旧草稿时对照，页面构建脚本只读右列，不再输出左列旧名。

| 01 初稿曾用名（已废） | 本文真源字段（01 现用） | 说明 |
|----------------------|-------------------------|------|
| `id` | `species_id` | 稳定机器 id |
| `label_zh` | `common_zh` | 中文俗名 |
| `ott` | `oz_ott` | 本地 OneZoom / OTT id |
| `period_ids` / `radiation_period` | `earth_periods` | 27 纪 id 数组；主辐射纪放第一项 |
| `problem_ids` | `problem_tags` | 受控词表 |
| `surface_zh` 四块 | `hook_title` + `documentary_story` + `earth_context` + 坐标字段 | 表层三块正文 + 基础坐标 |
| `contrasts.negative[]` | `close_negative_controls[]` | 近缘阴性 |
| `contrasts.convergent[]` | `distant_convergent_peers[]` | 远缘趋同 |
| `mechanisms[]` | `solved_mechanisms[]` | 已解机制 |
| `open_questions[]` | `open_genetic_puzzles[]` | 潜在问题，全部 `[推测]` |
| `display_species` | `display_species` | 两份现用此名 |
| `oz_rank` | `oz_rank` | 两份现用此名 |

01 入口 C 现规定：物种档案只许使用本文 **§3.7.3** 的 `problem_tags`。01 初稿专题 id（如 `regen_cancer`、`bp_metabol`）只可出现在页面 UI 聚合表，禁止写入物种正文。专题页若要合并展示，由构建脚本按 01 现行聚合表处理。

`documentary_story` 字数：01 与本文现已统一为 300–500 字。

---

## 3. 单物种深度档案 Schema（双视图）

人读真源是 Markdown。机器读真源是同一文件末尾的 JSON 块（R2 样板）或日后独立的 `.json`（M0 落地）。两份必须字段同名、同值。页面不在浏览器里解析 Markdown。

建议文件名（本轮 R2 仍按计划写在 `research/rethink-2026/pilots/`）：

- 人读：`pilot-0N-<slug>.md`
- JSON 可嵌在该 Markdown 最后一个 ` ```json ` 代码块中，便于单文件审查。

日后正式真源目录等用户拍板后再建；本轮不创建 `species/`。

### 3.1 人读 Markdown 模板

写作时整份复制，尖括号是填写说明，交稿时换成真实内容或规定标记。

```markdown
# <common_zh> · <sci_name>

- species_id: `<genus-species>`
- intake_type: `classic_solved` | `emerging_model` | `understudied_experiment`
- schema_version: `02-2026-12-19`
- 检索日期: YYYY-MM-DD
- 作者: <工人代号>

## 0. 基础坐标

| 字段 | 值 |
|------|----|
| sci_name | |
| common_zh | |
| kingdom_or_clade | |
| display_species | |
| oz_ott | （查库后填写，禁止手写猜测） |
| oz_name | （库内原名） |
| oz_table | `leaf` 或 `node` |
| oz_rank | `species` / `genus` / `family` / `order` / `class` / `phylum` |
| oz_age_ma | （仅 node 可能有值；leaf 为 null） |
| origin_ma | |
| origin_kind | `oz_node` / `text` / `canon` / 空 |
| origin_source | |
| earth_periods | |
| habitat_biome | |
| ncbi_taxid | 或 `[待确认]` |

查库记录：写下实际使用的 URI（必须含 `immutable=1`）、查询名、命中的 `oz_ott` / `oz_name` / `oz_table`。M0 深附录可以保留原始输出；**M1 瘦核不把 sqlite dump 贴进 Markdown**，审查时由脚本按 ott 回读。

## 1. 表层（纪录片读本）

### 1.1 hook_title

<一句话反常识悬念，≤40 字，不含基因名，不含 [推测]>

### 1.2 documentary_story

<300–500 字：怎么活、绝活在哪、付出什么代价。非常识数值带来源编号。>

### 1.3 earth_context

<它在地球史哪个环境舞台上长出这套本事。纪名用 27 纪中文名。年代来源写清是生命树节点估计、文献 text，还是 [待确认]。>

## 2. 深层 A · 物种客观底账

### 2.1 life_history
### 2.2 extreme_traits
### 2.3 anatomy_physiology
### 2.4 genome_profile
### 2.5 experimental_tractability

## 3. 深层 B · 生命树天然对照组

### 3.1 close_negative_controls
### 3.2 distant_convergent_peers

## 4. 深层 C · 已解机制与潜在问题

### 4.1 solved_mechanisms
### 4.2 open_genetic_puzzles
### 4.3 problem_tags

## 5. 来源表

| source_id | tier | URL/DOI | 读到的位置（摘要/正文/数据库字段） | 逐字引文 | 访问日期 |
|-----------|------|---------|--------------------------------------|----------|----------|

## 6. 本档待确认

- …

## 7. JSON

​```json
{ ... 与上文同值 ... }
​```
```

表层三块禁止出现基因故事和 `[推测]`。可以出现 `[待确认]`。深层 C 的 `open_genetic_puzzles[]` 每条必须含 `[推测]`。

### 3.2 通用标记与空值

| 标记 | 何时用 | 出现位置 |
|------|--------|----------|
| `[待确认]` | 查了但没读到、来源冲突、付墙后看不见、本地库无此节点 | 任何事实字段 |
| `[推测]` | 选材建议、未验证机制假设、未来实验设想 | 只允许 `open_genetic_puzzles[]` 及该节说明；禁止进入表层、`solved_mechanisms[]`、坐标数值 |
| `null` | JSON 里「本次确认库中无此值」（例如 leaf 无年代） | 仅 JSON；Markdown 写 `null` 或「库中无年代」 |
| 空数组 `[]` | 检索后确认没有合格条目 | `solved_mechanisms` 在 `understudied_experiment` 允许；`close_negative_controls` 不允许为空；`distant_convergent_peers` 允许为空，但必须同时给出非空 `convergent_search_note` 并标 `[待确认]` |

禁止用「大约」「据信」「研究表明」填补未读数字。禁止把记忆中的基因名写进档案。

### 3.3 基础坐标

| 字段 | 必填 | 类型 | 校验 |
|------|------|------|------|
| `schema_version` | 是 | string | 固定 `02-2026-12-19` |
| `species_id` | 是 | string | 小写，`^[a-z0-9]+(-[a-z0-9]+)*$`，由 `sci_name` 生成：空格改连字符，去掉命名人与亚种除非档案就是该亚种 |
| `sci_name` | 是 | string | 双名法或明确的亚种三名；与分类来源一致 |
| `display_species` | 是 | string | 卡片标题用的真实物种名；降级挂靠时仍写真实种名，不改成科名 |
| `common_zh` | 是 | string | 中文俗名；本地 `zh_names.json` 目前只有约 45 个类群路牌，物种俗名须另找 Tier 1/2 来源或 `[待确认]` |
| `common_en` | 否 | string 或 null | 可来自 `oz.sqlite` 的 `vern_ott`（本次查库：长颈鹿叶节点俗名为 `Giraffe`） |
| `kingdom_or_clade` | 是 | string | 受控：`Metazoa` / `Archaeplastida` / `Fungi` / `other`。本地库无 `Animalia`、`Plantae` 这两个精确名；动物用 `Metazoa`，植物界叙述对应本地 `Archaeplastida` |
| `intake_type` | 是 | enum | 见 §1.3 |
| `synonyms[]` | 否 | string[] | 本次读到的异名；每个异名若用于查库，须记录查库结果 |
| `ncbi_taxid` | 否 | integer 或 null | 来自 NCBI Datasets / Taxonomy 页面或 API；未查则 null 并在待确认列出 |
| `oz_ott` | 是 | integer | 必须能在 `oz.sqlite` 的 `leaf` 或 `node` 表按 `ott` 命中 |
| `oz_name` | 是 | string | 命中行 JSON 中的学名，大小写按库内原样 |
| `oz_table` | 是 | `leaf` \| `node` | 物种级通常在 `leaf`；属以上在 `node` |
| `oz_rank` | 是 | enum | 见 §3.3.1 |
| `oz_age_ma` | 是 | number 或 null | 仅 `node` 行第 4 列（0-based index 3）可能有值；`leaf` 无年代列，必须为 null |
| `origin_ma` | 是 | number 或 null | 单位 Ma。有值时必须能解释 `origin_kind` |
| `origin_kind` | 是 | `oz_node` \| `text` \| `canon` \| null | 与 `clade_spine.json` 同一套词 |
| `origin_source` | 条件 | string 或 null | `oz_node` 时固定写 `OneZoom node date (local oz.sqlite)`；`text` 时写实际 URL；`canon` 时写仓库内锚点；`origin_ma` 为 null 时本字段为 null |
| `origin_quote` | 条件 | string 或 null | `origin_kind = text` 时必填逐字引文 |
| `earth_periods[]` | 是 | string[] | 每项必须是 27 纪 id 之一；至少 1 项。不确定时仍给最可能的 1 个主纪，并在该条目标 `[待确认]` |
| `habitat_biome` | 是 | string | 短词：如 `savanna`、`namib_desert`、`freshwater`；须带来源或 `[待确认]` |
| `iucn_status` | 否 | string 或 null | 可从本地 `iucn` 表读取（例：ott 768674 → `VU`）；IUCN 数据许可偏非商业，页面展示策略另定，档案可记录 |
| `retrieved_on` | 是 | date | 本次核源日期 |
| `authors[]` | 是 | string[] | 写作者代号 |

#### 3.3.1 `oz_ott` 查库与降级挂靠

本地库事实（2026-12-19，只读 URI 查询）：

- `leaf` 行 6 列，索引：`0 id, 1 ott, 2 popularity, 3 name, 4 extinction_date, 5 price`。物种双名法通常在 `leaf`。例：`Giraffa camelopardalis` → leaf ott `768674`；`Welwitschia mirabilis` → leaf ott `47947`；`Heterocephalus glaber` → leaf ott `1048195`；`Homo sapiens` → leaf ott `770315`。
- `node` 行 22 列，索引：`0 id, 1 ott, 2 popularity, 3 age, 4 name, …`。例：`Cervidae` → node ott `460505`，age `14.694889`；`Bathyergidae` → node ott `692682`。
- 若干属名在本地库**没有** node：本次查询 `Giraffa`、`Welwitschia`、`Heterocephalus`、`Protopterus`、`Cervus`、`Okapia`、`Wollemia` 均为 MISS。属缺失时不得假装挂到属，应继续向上找本地存在的科或更高节点。
- 同名异物存在：`Ctenophora` 在 node 表有 ott `641212`（栉水母，age 550）与 ott `1043126`（另一同名节点）。多名命中时禁止只取第一条；按 `build_clade_spine.py` 的规则保留更高 popularity，并在 `oz_note` 写下其他命中；必要时人工钉死 OTT。
- `leaf` 没有 parent 列。sqlite **不能**直接给出「该种的科」。科名须来自 NCBI Taxonomy / Catalogue of Life / 本次读到的分类文献，再用科名回查 `node` 表。
- 按 ott 查询是主键级，快；按学名 `json_extract` 全表扫描，单次约十余秒，可接受。

查库顺序（工人逐步做，把原始输出贴进档案）：

1. 用 `sci_name` 精确查 `leaf`（`lower(name)`）。
2. 未命中再查 `node`。
3. 仍未命中：用本次读到的属名查 `node`；属也未命中则查科名，再目、纲。
4. 选定节点后，再用 `WHERE ott=?` 回读一行，核对学名。
5. `oz_rank` 记录实际挂靠等级：命中物种叶或物种节点 → `species`；否则为实际挂靠的 `genus` / `family` / `order` / `class` / `phylum`。
6. 降级挂靠时：`display_species` 仍为真实种名；`oz_name` 为挂靠节点库内名；`oz_note` 写明「本地库无此种/属，挂靠到 〈rank〉 〈name〉 ott 〈n〉」。

`oz_rank` 允许值：`species` | `genus` | `family` | `order` | `class` | `phylum` | `other`。计划原文写 `species/genus/family`；本地库属节点经常缺失，故向上扩展到目及以上，并强制写 `oz_note`。挂靠高于科时，该档可以完成 R2 样板，但 M0 飞树只能飞到挂靠节点，卡片必须标明「树上位置是挂靠节点」。

推荐只读查询（在仓库根目录执行）：

```bash
python3 - <<'PY'
import json, sqlite3
from pathlib import Path
p = Path("vendor/OZtree/localdb/oz.sqlite").resolve()
con = sqlite3.connect(f"file:{p}?mode=ro&immutable=1", uri=True)
name = "Giraffa camelopardalis"  # 换成当前学名
for table, idx in (("leaf", 3), ("node", 4)):
    rows = con.execute(
        f"SELECT ott, row FROM {table} WHERE lower(json_extract(row, '$[{idx}]')) = lower(?)",
        (name,),
    ).fetchall()
    for ott, row in rows:
        print(table, ott, json.loads(row)[:6])
# 回读
# con.execute("SELECT row FROM leaf WHERE ott=?", (768674,)).fetchone()
PY
```

上面示例里的命令字符串以实际可运行为准：只读打开必须带 `immutable=1`，推荐 `file:<绝对路径>?mode=ro&immutable=1`。单独 `?mode=ro` 在本机 iCloud/WAL 盘上会 `disk I/O error`。工人把查询名换成当前物种，不要把示例 OTT 抄进别的物种档案。

#### 3.3.2 `origin_ma` 与 `origin_kind`

与现网脊柱同一套语义：

| `origin_kind` | 何时用 | 正文怎么写 |
|---------------|--------|------------|
| `oz_node` | 挂靠的是 `node`，且该行 `age` 非空，并且档案决定采用这个节点年代 | 「生命树节点估计 X Ma」，并写 ott |
| `text` | 年代来自本次读到的文献/数据库句子 | 给出 URL + 逐字引文；引文里的数字必须能对上 `origin_ma` |
| `canon` | 仅当复用仓库已有正典锚点（旧脊柱/旧 canon）。新物种档案默认不用 | 写仓库内路径 |
| `null` | 物种叶节点无年代，且没有合格文献年代 | `origin_ma = null`，Markdown 写 `[待确认]` |

硬规则：

- 物种在 `leaf` 上时，`oz_age_ma` 必为 null。禁止把某个祖先 node 的 age 填进该物种的 `origin_ma` 并标 `oz_node`，除非 `oz_rank` 已经降级挂靠到那个 node，且正文明确写「这是挂靠节点的生命树节点估计，代表该节点冠群年代，代表该物种本身起源」。
- `origin_kind = oz_node` 的数字禁止写成「化石最早出现于」。
- 27 纪归属：用 `earth_periods[0]` 作为主纪。若只有节点估计，主纪按 `earth_state.json` 的 `from_ma >= age > to_ma` 落入对应纪；边界争议标 `[待确认]`。

27 纪 id（必须原样使用）：

`hadean`, `eoarchean`, `paleoarchean`, `mesoarchean`, `neoarchean`, `siderian`, `rhyacian`, `orosirian`, `statherian`, `calymmian`, `ectasian`, `stenian`, `tonian`, `cryogenian`, `ediacaran`, `cambrian`, `ordovician`, `silurian`, `devonian`, `carboniferous`, `permian`, `triassic`, `jurassic`, `cretaceous`, `paleogene`, `neogene`, `quaternary`。

### 3.4 表层（纪录片读本）

| 字段 | 必填 | 规则 |
|------|------|------|
| `hook_title` | 是 | 一句反常识悬念，建议 12–40 个汉字。不写基因名，不写 `[推测]`，不写无法核验的最高级（「世界上最……」除非来源原句如此且给出处） |
| `documentary_story` | 是 | 300–500 个汉字。回答三件事：怎么活、绝活在哪、付出什么代价。语气是自然观察，不写拟人情节，不写小说钩子。非常识数值在句末用来源编号，如 `[S3]` |
| `earth_context` | 是 | 80–200 个汉字。把它放到地球史舞台：主纪环境、当时选择压力的公开说法。环境描写优先复用 `earth_state.json` / 纪解说已有表述；新数字仍要来源。`origin_kind = oz_node` 时必须出现「生命树节点估计」 |

表层可以出现 `[待确认]`。表层禁止出现 `[推测]`、`open_genetic_puzzles` 的句子、未在来源表出现的基因符号。

字数按汉字计，英文名与数字不计入 300–500 的下限时，全文仍须落在该区间；审查时用去掉空白后的字符数核对，允许 ±10%。

### 3.5 深层 A · 物种客观底账

目标：深刻了解这个物种本身。没有底账，后面的对照和选材都是空话。

#### 3.5.1 `life_history`（对象，必填）

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `lifespan` | 是 | `{value, unit, note, source_id}` 或整段 `[待确认]`。unit 用 `year` / `day` / `generation` |
| `generation_time` | 是 | 同上；遗传学可研究性的关键量 |
| `reproduction` | 是 | 繁殖方式、胎生/卵生/孢子、一胎数量级；非常识细节带来源 |
| `migration_or_dormancy` | 是 | 迁徙、滞育、复苏、季节休眠；无则写「本次未读到迁徙或休眠描述」并给检索说明 |
| `diet_or_nutrition` | 是 | 动物食性或植物营养方式 |
| `sources[]` | 是 | 本节用到的 `source_id` |

AnAge（https://genomics.senescence.info/species/）可作寿命线索，默认 Tier 2；写入数值前必须打开该物种页，抄页面上的数字与字段名。

#### 3.5.2 `extreme_traits[]`（数组，必填，至少 1 条）

每条：

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `trait_id` | 是 | 短 id，如 `neck_length` |
| `name_zh` | 是 | 中文性状名 |
| `name_en` | 是 | 英文性状名 |
| `description_zh` | 是 | 客观描述，不写机制推测 |
| `value` | 条件 | 有量化则填数字或区间字符串 |
| `unit` | 条件 | 有 `value` 则必填，如 `m`、`mmHg`、`year`、`%` |
| `quant_status` | 是 | `measured` / `reported_range` / `qualitative` / `pending`。`pending` 时正文必须含 `[待确认]` |
| `source_id` | 条件 | `quant_status` 不是 `pending` 时必填 |
| `problem_tags[]` | 是 | 该性状关联的受控标签，至少 1 个 |

禁止把「耐旱」「长寿」只写成形容词。能量化就量化；不能量化就 `qualitative` 并给观察来源。

#### 3.5.3 `anatomy_physiology`（对象，必填）

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `anatomy_zh` | 是 | 与招牌性状直接相关的结构，80–250 字 |
| `physiology_zh` | 是 | 循环、呼吸、渗透、代谢、感官等极限，能量化则量化 |
| `cost_zh` | 是 | 这套本事的代价：能量、发育、繁殖、生态位收窄。对应表层「付出什么代价」的底账版 |
| `sources[]` | 是 | |

#### 3.5.4 `genome_profile`（对象，必填）

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `has_reference_genome` | 是 | `true` / `false` / `pending`。`true` 必须能指出 NCBI Datasets 或论文中的组装 accession |
| `assembly_accession` | 条件 | 如 `GCA_…` / `GCF_…`；多份组装时选本次页面标为 reference 或染色体级的那一份，并在 note 列出其他 |
| `assembly_level` | 是 | `Complete Genome` / `Chromosome` / `Scaffold` / `Contig` / `none` / `pending`。用 NCBI 页面原词 |
| `genome_size` | 是 | `{value, unit, source_id}` 或 `[待确认]`。unit 用 `bp` / `Mb` / `Gb` / `pg`（C 值）。NCBI `total_sequence_length` 是组装长度，写入时注明「组装长度」，避免与细胞学 C 值混用 |
| `chromosome_number` | 是 | 数字或 `[待确认]`。NCBI 字段 `total_number_of_chromosomes` 可引用，须打开该组装报告 |
| `ploidy` | 是 | 如 `diploid` 或 `[待确认]` |
| `sequencing_note` | 否 | 测序技术、是否有注释，均须来自本次页面 |
| `goat_url` | 否 | 实际打开的 GoaT 物种页 URL |
| `ncbi_datasets_url` | 否 | 实际打开的 NCBI 页或 API URL |
| `sources[]` | 是 | |

本轮核对过的可用入口（2026-12-19）：

- NCBI Datasets 基因组 API 例：`https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/Giraffa%20camelopardalis/dataset_report` 返回 JSON，含 `assembly_info.assembly_level`、`assembly_stats.total_sequence_length`、`refseq_category`。
- NCBI Taxonomy API 例：`https://api.ncbi.nlm.nih.gov/datasets/v2/taxonomy/taxon/Giraffa%20camelopardalis` 返回 `tax_id` 9894。
- GoaT 首页 https://goat.genomehubs.org/ 可打开，页面脚本写明 `GH_SITENAME_LONG = "Genomes on a Tree"`，API 根为 `https://goat.genomehubs.org/api/v2`。本轮用 `search?query=Giraffa camelopardalis` 试调用，返回条目与该学名不符，故 **R2 不得把这次 API 试调用当物种基因组证据**；必须打开具体物种页或改用已核对的 NCBI Datasets。

`emerging_model` 要求 `has_reference_genome = true` 或组装级别达到 Scaffold 以上且来源可打开。达不到就降为 `understudied_experiment` 或把基因组字段标 `[待确认]` 并保持原类型、在待确认列出原因——两种处理选哪一种，R2 写进该档「本档待确认」，由主模型验收时定。

#### 3.5.5 `experimental_tractability`（对象，必填）

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `lab_or_field` | 是 | `lab_colony` / `greenhouse` / `field_only` / `zoo_or_botanic` / `unknown` |
| `generation_time_note` | 是 | 与 `life_history.generation_time` 一致或解释差异 |
| `sampling_difficulty` | 是 | `easy` / `moderate` / `hard` / `pending`，并写理由（体型、保护级别、分布地） |
| `genetic_tools` | 是 | 已发表的遗传操作：杂交、转基因、CRISPR、RNAi、连锁图等。每条工具名必须出现在所引文献；否则写「本次未读到遗传操作文献」 |
| `ethics_or_permit` | 是 | 保护物种、CITES、采集许可等公开限制；不知则 `[待确认]` |
| `overall_score` | 是 | `high` / `medium` / `low` / `pending`。这是选材用的粗评，理由必须能回溯到底账字段 |
| `sources[]` | 是 | 可为空，若全部为 unknown/pending |

禁止把「好养」「容易做 CRISPR」写成无来源的常识。模式生物（小鼠、拟南芥）的可操作性不能类推到近缘非模式种。

### 3.6 深层 B · 生命树天然对照组（选材核心）

没有对照的奇特物种卡片，只能当路牌。

#### 3.6.1 `close_negative_controls[]`（必填，至少 1 条）

近缘、最近、但**没有**该极端性状的亲戚。用途：比较基因组、正向选择扫描、表达差异的天然阴性。

每条：

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `sci_name` | 是 | |
| `common_zh` | 否 | |
| `oz_ott` | 是 | 本地库核验 |
| `oz_name` | 是 | |
| `oz_rank` | 是 | |
| `relationship_zh` | 是 | 姐妹种、同属、同科等；关系判断须有分类来源或树上位置说明 |
| `trait_absent_zh` | 是 | 明确写缺的是哪一条 `extreme_traits.trait_id` |
| `difference_zh` | 是 | 除该性状外，已知的关键差异（体型、生境），避免把所有差异都归到一个基因 |
| `why_close_zh` | 是 | 为什么它是「最近」的阴性，而不是随便找一个无此性状的远亲 |
| `source_id` | 是 | 性状缺失的观察来源 |
| `has_full_dossier` | 是 | 本库是否已有完整档案；M0 允许 `false` |

选择顺序：同种不同种群（若性状多态且有文献）→ 姐妹种 → 同属其他种 → 同科。本地库无姐妹种叶节点时，对照仍写真实种名，OTT 按 §3.3.1 降级，并在 `oz_note` 说明。

禁止：把「尚未研究」写成「没有该性状」。阴性的定义是公开描述支持「无此极端表型」，来源不足则该对照不合格，换候选或标 `[待确认]` 且本档不得入库。

#### 3.6.2 `distant_convergent_peers[]`（必填，至少 1 条；确实找不到则见下方例外）

远缘、独立演化出相似性状的动植物。用途：问「是不是同一套分子答案」。

每条：

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `sci_name` | 是 | |
| `oz_ott` | 是 | |
| `oz_name` | 是 | |
| `oz_rank` | 是 | |
| `shared_trait_zh` | 是 | 共享的是哪一类功能，避免把「脖子长」和「腿长」混成同一性状 |
| `independence_zh` | 是 | 凭什么说独立起源：分类距离（不同目/纲/界）或文献明确写 convergent / independent |
| `mechanism_similarity` | 是 | `same_pathway` / `different_pathway` / `unknown` / `pending`。`same_pathway` 或 `different_pathway` 必须有机制文献；否则只能 `unknown` 或 `pending` |
| `mechanism_note_zh` | 是 | 机制异同；未知就写未知 |
| `source_id` | 是 | |
| `has_full_dossier` | 是 | |

JSON 顶层必须始终写出 `convergent_search_note`。有合格远缘对照时该键可为 `null`。例外：若穷尽检索仍找不到合格远缘趋同种，允许数组为空，但 `convergent_search_note` 必须是非空说明（检索词、数据库、日期）并标 `[待确认]`。空数组的档案可以进 R2 审查，但不得进入难题页「已解机制」主名单。

跨界趋同（动物耐旱 vs 复苏植物）允许，且往往更有选材价值；`independence_zh` 必须写明跨界。

### 3.7 深层 C · 已解机制与潜在研究问题

事实与推测严格隔离。审查时先看标签，再看句子。

#### 3.7.1 `solved_mechanisms[]`

每条必须同时具备：

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `claim_zh` | 是 | 一句机制主张，不得超出引文 |
| `claim_en` | 否 | |
| `evidence_level` | 是 | 见下表 |
| `source_id` | 是 | 指向来源表 |
| `doi_or_url` | 是 | 本次实际打开的 DOI 或 URL |
| `verbatim_quote` | 是 | 从该 URL 页面复制的逐字原文，保持原语言。中文档案不把引文译成中文后冒充原文 |
| `quote_location` | 是 | `abstract` / `fulltext_oa` / `database_field` / `textbook_page` |
| `genes_or_pathways[]` | 否 | 仅当基因符号或通路名出现在 `verbatim_quote` 或同一开放正文中 |
| `applies_to_trait` | 是 | 对应的 `trait_id` |

`evidence_level` 受控值：

| 值 | 含义 | 能否支撑 `classic_solved` |
|----|------|---------------------------|
| `experimental_causal` | 遗传或药理实验支持因果 | 能 |
| `comparative_genomics` | 比较基因组 / 选择扫描 / 基因家族 | 能 |
| `functional_assay` | 蛋白或细胞功能实验 | 能 |
| `physiological_measurement` | 生理测量，尚未连到基因 | 只能支撑表型，不够单独把物种标成 `classic_solved` |
| `database_record` | NCBI/GoaT 等数据库字段 | 只支撑基因组资源句 |

付墙论文：只许引用本次读到的公开摘要或 PMC 开放正文。摘要没写的基因名、样本量、统计值，一律不写。`quote_location = abstract` 时，`claim_zh` 不得出现摘要未出现的细节。

`classic_solved` 至少 1 条 `evidence_level` ∈ {`experimental_causal`, `comparative_genomics`, `functional_assay`}。  
`understudied_experiment` 允许 `solved_mechanisms = []`。

新闻、科普、维基不得进入 `solved_mechanisms[]`。

#### 3.7.2 `open_genetic_puzzles[]`（必填，至少 1 条；`understudied_experiment` 至少 2 条）

每条是选材引擎的输出，格式固定：

> `[推测]` 若要问「……」，可优先考虑本种作为阳性、〈近缘对照 sci_name / ott〉作为阴性、〈远缘对照〉作为趋同重复。依据是已发表的〈事实〉（source_id）。建议策略：〈比较基因组 / 群体遗传 / 生理干预 / 杂交，择一或组合〉。前置瓶颈：〈基因组 / 饲养 / 世代 / 伦理 / 采样〉`[待确认]` 或已核事实。

JSON 子字段：

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `puzzle_id` | 是 | |
| `question_zh` | 是 | 必须含 `[推测]` |
| `positive_species_id` | 是 | 本种 |
| `negative_ott` | 是 | 必须是某条 `close_negative_controls.oz_ott` |
| `convergent_ott` | 否 | 若使用趋同对照，必须来自 `distant_convergent_peers` |
| `recommended_strategy_zh` | 是 | 含 `[推测]` |
| `bottleneck_zh` | 是 | |
| `depends_on_source_ids[]` | 是 | 至少 1 个已发表事实 |
| `speculation` | 是 | 固定 `true` |

没有合格近缘阴性对照时，不得写选材建议，只能写「对照未定 `[待确认]`」，且本档不得入库。

#### 3.7.3 `problem_tags[]`

受控词表，初版 18 个。物种至少挂 1 个、至多 5 个。新标签必须先改本文词表，禁止正文私造同义词。

| id | 中文 | English | 这道题在问什么 | 与 01 现行 UI 专题的聚合关系 |
|----|------|---------|----------------|--------------------------|
| `regeneration` | 再生 | regeneration | 损伤后器官或附肢如何重建，哪些近缘失去了这种能力 | 01 `regen_cancer` |
| `cancer_resistance` | 抗癌 / 肿瘤抑制 | cancer resistance | 大体型、长寿或高再生背景下如何压低肿瘤发生 | 01 `regen_cancer` |
| `cardiovascular_extreme` | 极端心血管 | cardiovascular extreme | 高血压、长颈供血、潜水心率等循环极限 | 01 `bp_metabol` |
| `desiccation_tolerance` | 耐脱水 / 复苏 | desiccation tolerance | 失水后仍能存活或复苏的细胞与个体机制 | 01 `desiccation` |
| `longevity` | 长寿 | longevity | 寿命显著超出近缘的遗传与生理基础 | 01 `dormancy_longevity` |
| `dormancy` | 休眠 / 滞育 | dormancy | 代谢压低、季节或胁迫休眠、复苏时序 | 01 `dormancy_longevity` |
| `polyploidy` | 多倍性 | polyploidy | 全基因组加倍及其对表型、减数分裂、基因表达的影响 | 01 `genome_size` |
| `genome_expansion` | 基因组巨型化 | genome expansion | C 值或组装长度极端增大，重复序列与调控后果 | 01 `genome_size` |
| `genome_reduction` | 基因组缩小 / 丢失 | genome reduction | 寄生、共生或极端精简导致的基因与内含子丢失 | 01 `genome_size` |
| `extreme_metabolism` | 极端代谢 | extreme metabolism | 高血糖、低代谢、特殊能量底物、季节性代谢重编程 | 01 `bp_metabol` |
| `hypoxia_tolerance` | 缺氧耐受 | hypoxia tolerance | 潜水、高原、淤泥、潮间带低氧下的存活 | 01 `hypoxia` |
| `cold_tolerance` | 极寒耐受 | cold tolerance | 冰点下膜稳定性、抗冻、过冷却 | 01 `cold` |
| `symbiosis` | 特殊共生 | symbiosis | 固氮、光合共生、专性菌群等跨物种整合 | 01 `symbiosis` |
| `terrestrialization` | 登陆 / 陆生适应 | terrestrialization | 从水生到陆生或二次回到极端陆地环境的结构与基因变化 | （01 未单列，地球史入口需要） |
| `secondary_metabolism` | 特殊次生代谢 | secondary metabolism | 毒素、防御化合物、药用分子的合成与调控 | 01 `secondary_metab` |
| `sensory_extreme` | 极端感官或生物电 | sensory extreme | 电感受、回声定位、红外、极端视觉等 | 01 `sensory_extreme` |
| `appendage_innovation` | 附肢或角的创新 | appendage innovation | 角、鳍改肢、特殊附肢的发育与再生（鹿角等） | （01 未单列，鹿科样板需要） |
| `salinity_tolerance` | 极端盐度耐受 | salinity tolerance | 高盐或快速盐度变化下的渗透调节 | （01 未单列） |

01 现行 UI 专题芯片只用于页面；构建时按上表右列聚合。物种 JSON 只出现左列 18 个 id。

### 3.8 来源表 `sources[]`

每条：

| 子字段 | 必填 | 规则 |
|--------|------|------|
| `source_id` | 是 | `S1`、`S2`… 篇内唯一 |
| `tier` | 是 | `1` / `2` / `3` |
| `citation` | 是 | 作者、年、题名、刊名或数据库名；未读到的字段不补 |
| `doi_or_url` | 是 | 实际打开的地址 |
| `accessed_on` | 是 | 日期 |
| `read_scope` | 是 | `abstract` / `fulltext_oa` / `database_field` / `textbook_page` / `tier3_clue` |
| `verbatim_quote` | 条件 | Tier 1/2 且用于支撑事实时必填；Tier 3 可空 |
| `used_for[]` | 是 | 字段路径，如 `extreme_traits[0].value` |

同一 URL 支撑多条事实时，来源表仍一条，各事实引用同一 `source_id`，但每条事实若依赖不同句子，应各存自己的 `verbatim_quote`（可放在事实对象内）。

### 3.9 机器读 JSON Schema（完整）

R2 样板把符合下列 Schema 的对象放在 Markdown 最后一个 JSON 代码块。后续校验脚本以该 Schema 为准。`$schema` 使用 JSON Schema draft 2020-12。

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://local.evolution-novel/research/rethink-2026/species-dossier.schema.json",
  "title": "SpeciesDossier",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version", "species_id", "sci_name", "display_species", "common_zh",
    "kingdom_or_clade", "intake_type", "oz_ott", "oz_name", "oz_table", "oz_rank",
    "oz_age_ma", "origin_ma", "origin_kind", "origin_source", "earth_periods",
    "habitat_biome", "retrieved_on", "authors",
    "hook_title", "documentary_story", "earth_context",
    "life_history", "extreme_traits", "anatomy_physiology", "genome_profile",
    "experimental_tractability", "close_negative_controls", "distant_convergent_peers",
    "convergent_search_note",
    "solved_mechanisms", "open_genetic_puzzles", "problem_tags", "sources"
  ],
  "properties": {
    "schema_version": { "const": "02-2026-12-19" },
    "species_id": { "type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$" },
    "sci_name": { "type": "string", "minLength": 3 },
    "display_species": { "type": "string", "minLength": 3 },
    "common_zh": { "type": "string", "minLength": 1 },
    "common_en": { "type": ["string", "null"] },
    "kingdom_or_clade": { "enum": ["Metazoa", "Archaeplastida", "Fungi", "other"] },
    "intake_type": { "enum": ["classic_solved", "emerging_model", "understudied_experiment"] },
    "synonyms": { "type": "array", "items": { "type": "string" } },
    "ncbi_taxid": { "type": ["integer", "null"] },
    "oz_ott": { "type": "integer", "minimum": 1 },
    "oz_name": { "type": "string", "minLength": 1 },
    "oz_table": { "enum": ["leaf", "node"] },
    "oz_rank": { "enum": ["species", "genus", "family", "order", "class", "phylum", "other"] },
    "oz_age_ma": { "type": ["number", "null"] },
    "oz_note": { "type": ["string", "null"] },
    "origin_ma": { "type": ["number", "null"] },
    "origin_kind": { "enum": ["oz_node", "text", "canon", null] },
    "origin_source": { "type": ["string", "null"] },
    "origin_quote": { "type": ["string", "null"] },
    "earth_periods": {
      "type": "array",
      "minItems": 1,
      "items": {
        "enum": [
          "hadean", "eoarchean", "paleoarchean", "mesoarchean", "neoarchean",
          "siderian", "rhyacian", "orosirian", "statherian", "calymmian",
          "ectasian", "stenian", "tonian", "cryogenian", "ediacaran",
          "cambrian", "ordovician", "silurian", "devonian", "carboniferous",
          "permian", "triassic", "jurassic", "cretaceous", "paleogene",
          "neogene", "quaternary"
        ]
      }
    },
    "habitat_biome": { "type": "string", "minLength": 2 },
    "iucn_status": { "type": ["string", "null"] },
    "retrieved_on": { "type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$" },
    "authors": { "type": "array", "minItems": 1, "items": { "type": "string" } },
    "hook_title": { "type": "string", "minLength": 8, "maxLength": 80 },
    "documentary_story": { "type": "string", "minLength": 200 },
    "earth_context": { "type": "string", "minLength": 40 },
    "life_history": { "$ref": "#/$defs/lifeHistory" },
    "extreme_traits": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/extremeTrait" }
    },
    "anatomy_physiology": { "$ref": "#/$defs/anatomyPhysiology" },
    "genome_profile": { "$ref": "#/$defs/genomeProfile" },
    "experimental_tractability": { "$ref": "#/$defs/tractability" },
    "close_negative_controls": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/negativeControl" }
    },
    "distant_convergent_peers": {
      "type": "array",
      "items": { "$ref": "#/$defs/convergentPeer" }
    },
    "convergent_search_note": { "type": ["string", "null"] },
    "solved_mechanisms": {
      "type": "array",
      "items": { "$ref": "#/$defs/solvedMechanism" }
    },
    "open_genetic_puzzles": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/openPuzzle" }
    },
    "problem_tags": {
      "type": "array",
      "minItems": 1,
      "maxItems": 5,
      "uniqueItems": true,
      "items": {
        "enum": [
          "regeneration", "cancer_resistance", "cardiovascular_extreme",
          "desiccation_tolerance", "longevity", "dormancy", "polyploidy",
          "genome_expansion", "genome_reduction", "extreme_metabolism",
          "hypoxia_tolerance", "cold_tolerance", "symbiosis", "terrestrialization",
          "secondary_metabolism", "sensory_extreme", "appendage_innovation",
          "salinity_tolerance"
        ]
      }
    },
    "sources": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/source" }
    },
    "pending_notes": { "type": "array", "items": { "type": "string" } }
  },
  "$defs": {
    "quantOrPending": {
      "type": "object",
      "additionalProperties": false,
      "required": ["status"],
      "properties": {
        "status": { "enum": ["measured", "reported_range", "qualitative", "pending"] },
        "value": { "type": ["number", "string", "null"] },
        "unit": { "type": ["string", "null"] },
        "note": { "type": ["string", "null"] },
        "source_id": { "type": ["string", "null"] }
      }
    },
    "lifeHistory": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "lifespan", "generation_time", "reproduction",
        "migration_or_dormancy", "diet_or_nutrition", "sources"
      ],
      "properties": {
        "lifespan": { "$ref": "#/$defs/quantOrPending" },
        "generation_time": { "$ref": "#/$defs/quantOrPending" },
        "reproduction": { "type": "string", "minLength": 4 },
        "migration_or_dormancy": { "type": "string", "minLength": 4 },
        "diet_or_nutrition": { "type": "string", "minLength": 2 },
        "sources": { "type": "array", "items": { "type": "string" } }
      }
    },
    "extremeTrait": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "trait_id", "name_zh", "name_en", "description_zh",
        "quant_status", "problem_tags"
      ],
      "properties": {
        "trait_id": { "type": "string", "pattern": "^[a-z0-9_]+$" },
        "name_zh": { "type": "string" },
        "name_en": { "type": "string" },
        "description_zh": { "type": "string", "minLength": 8 },
        "value": { "type": ["number", "string", "null"] },
        "unit": { "type": ["string", "null"] },
        "quant_status": { "enum": ["measured", "reported_range", "qualitative", "pending"] },
        "source_id": { "type": ["string", "null"] },
        "problem_tags": { "type": "array", "minItems": 1, "items": { "type": "string" } }
      }
    },
    "anatomyPhysiology": {
      "type": "object",
      "additionalProperties": false,
      "required": ["anatomy_zh", "physiology_zh", "cost_zh", "sources"],
      "properties": {
        "anatomy_zh": { "type": "string", "minLength": 20 },
        "physiology_zh": { "type": "string", "minLength": 20 },
        "cost_zh": { "type": "string", "minLength": 10 },
        "sources": { "type": "array", "items": { "type": "string" } }
      }
    },
    "genomeProfile": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "has_reference_genome", "assembly_level", "genome_size",
        "chromosome_number", "ploidy", "sources"
      ],
      "properties": {
        "has_reference_genome": { "enum": [true, false, "pending"] },
        "assembly_accession": { "type": ["string", "null"] },
        "assembly_level": {
          "enum": ["Complete Genome", "Chromosome", "Scaffold", "Contig", "none", "pending"]
        },
        "genome_size": { "$ref": "#/$defs/quantOrPending" },
        "chromosome_number": { "type": ["integer", "string"] },
        "ploidy": { "type": "string" },
        "sequencing_note": { "type": ["string", "null"] },
        "goat_url": { "type": ["string", "null"] },
        "ncbi_datasets_url": { "type": ["string", "null"] },
        "sources": { "type": "array", "items": { "type": "string" } }
      }
    },
    "tractability": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "lab_or_field", "generation_time_note", "sampling_difficulty",
        "genetic_tools", "ethics_or_permit", "overall_score", "sources"
      ],
      "properties": {
        "lab_or_field": {
          "enum": ["lab_colony", "greenhouse", "field_only", "zoo_or_botanic", "unknown"]
        },
        "generation_time_note": { "type": "string" },
        "sampling_difficulty": { "enum": ["easy", "moderate", "hard", "pending"] },
        "genetic_tools": { "type": "string" },
        "ethics_or_permit": { "type": "string" },
        "overall_score": { "enum": ["high", "medium", "low", "pending"] },
        "sources": { "type": "array", "items": { "type": "string" } }
      }
    },
    "negativeControl": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "sci_name", "oz_ott", "oz_name", "oz_rank", "relationship_zh",
        "trait_absent_zh", "difference_zh", "why_close_zh", "source_id",
        "has_full_dossier"
      ],
      "properties": {
        "sci_name": { "type": "string" },
        "common_zh": { "type": ["string", "null"] },
        "oz_ott": { "type": "integer" },
        "oz_name": { "type": "string" },
        "oz_rank": { "enum": ["species", "genus", "family", "order", "class", "phylum", "other"] },
        "oz_note": { "type": ["string", "null"] },
        "relationship_zh": { "type": "string" },
        "trait_absent_zh": { "type": "string" },
        "difference_zh": { "type": "string" },
        "why_close_zh": { "type": "string" },
        "source_id": { "type": "string" },
        "has_full_dossier": { "type": "boolean" }
      }
    },
    "convergentPeer": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "sci_name", "oz_ott", "oz_name", "oz_rank", "shared_trait_zh",
        "independence_zh", "mechanism_similarity", "mechanism_note_zh",
        "source_id", "has_full_dossier"
      ],
      "properties": {
        "sci_name": { "type": "string" },
        "common_zh": { "type": ["string", "null"] },
        "oz_ott": { "type": "integer" },
        "oz_name": { "type": "string" },
        "oz_rank": { "enum": ["species", "genus", "family", "order", "class", "phylum", "other"] },
        "oz_note": { "type": ["string", "null"] },
        "shared_trait_zh": { "type": "string" },
        "independence_zh": { "type": "string" },
        "mechanism_similarity": {
          "enum": ["same_pathway", "different_pathway", "unknown", "pending"]
        },
        "mechanism_note_zh": { "type": "string" },
        "source_id": { "type": "string" },
        "has_full_dossier": { "type": "boolean" }
      }
    },
    "solvedMechanism": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "claim_zh", "evidence_level", "source_id", "doi_or_url",
        "verbatim_quote", "quote_location", "applies_to_trait"
      ],
      "properties": {
        "claim_zh": { "type": "string", "minLength": 8 },
        "claim_en": { "type": ["string", "null"] },
        "evidence_level": {
          "enum": [
            "experimental_causal", "comparative_genomics", "functional_assay",
            "physiological_measurement", "database_record"
          ]
        },
        "source_id": { "type": "string" },
        "doi_or_url": { "type": "string", "minLength": 8 },
        "verbatim_quote": { "type": "string", "minLength": 12 },
        "quote_location": {
          "enum": ["abstract", "fulltext_oa", "database_field", "textbook_page"]
        },
        "genes_or_pathways": { "type": "array", "items": { "type": "string" } },
        "applies_to_trait": { "type": "string" }
      }
    },
    "openPuzzle": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "puzzle_id", "question_zh", "positive_species_id", "negative_ott",
        "recommended_strategy_zh", "bottleneck_zh", "depends_on_source_ids",
        "speculation"
      ],
      "properties": {
        "puzzle_id": { "type": "string" },
        "question_zh": { "type": "string", "pattern": "\\[推测\\]" },
        "positive_species_id": { "type": "string" },
        "negative_ott": { "type": "integer" },
        "convergent_ott": { "type": ["integer", "null"] },
        "recommended_strategy_zh": { "type": "string", "pattern": "\\[推测\\]" },
        "bottleneck_zh": { "type": "string" },
        "depends_on_source_ids": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string" }
        },
        "speculation": { "const": true }
      }
    },
    "source": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "source_id", "tier", "citation", "doi_or_url",
        "accessed_on", "read_scope", "used_for"
      ],
      "properties": {
        "source_id": { "type": "string", "pattern": "^S[0-9]+$" },
        "tier": { "enum": [1, 2, 3] },
        "citation": { "type": "string" },
        "doi_or_url": { "type": "string" },
        "accessed_on": { "type": "string" },
        "read_scope": {
          "enum": ["abstract", "fulltext_oa", "database_field", "textbook_page", "tier3_clue"]
        },
        "verbatim_quote": { "type": ["string", "null"] },
        "used_for": { "type": "array", "minItems": 1, "items": { "type": "string" } }
      }
    }
  }
}
```

JSON Schema 管类型与必填。下列规则 Schema 表达不全，由第 5 节校验清单补上：OTT 查库、引文与页面一致、表层禁 `[推测]`、`classic_solved` 机制条数、Markdown 与 JSON 同值、字数。

顶层键固定为 41 个：§3.9 `required` 现为 34 键（含必填可 null 的 `convergent_search_note`），再加上 7 个可选取值键 `common_en`、`synonyms`、`ncbi_taxid`、`oz_note`、`origin_quote`、`iucn_status`、`pending_notes`。每份档案 JSON 必须写出这 41 个键；无值时按类型写 `null` 或 `[]`。缺 `convergent_search_note` 即不合格。

`documentary_story` 的 `minLength: 200` 是机器下限（防空壳）；人读验收仍按 300–500 汉字。

---

## 4. 来源分级与零编造铁律

### 4.1 分级表

| Tier | 可当作定论？ | 本项目采用的来源 | 用法 |
|------|--------------|------------------|------|
| **Tier 1** | 可以，且必须实际打开 | 同行评议一手论文的 PMC 全文或出版社公开摘要（DOI 可解析）；NCBI Genome / Datasets / Taxonomy；GoaT（Genomes on a Tree）具体物种页；本地 OneZoom `oz.sqlite`（OTT、库内学名、node 年代、vern、iucn） | 机制、基因组、OTT、年代（`oz_node`）、基因名 |
| **Tier 2** | 可以支撑自然史、教材级事实、分类地位 | OpenStax Biology 2e（见 `oa-library.md`）；UCMP / Understanding Evolution（`biology-sites.md` S 级）；Kew POWO；Catalogue of Life；Smithsonian NMNH；NCBI Bookshelf；AnAge 物种页；ICS 年代地层表（纪界） | 生活史、形态、分布、教材机制、分类。POWO 本次 curl 返回 403，R2 须用浏览器打开物种页，打不开则该条改 `[待确认]` |
| **Tier 3** | 只作线索，不作定论 | Wikipedia、新闻、Quanta、Nature News、实验室主页新闻稿、博客、视频脚本、AI 记忆 | 用来发现「该去读哪篇论文 / 哪个数据库」。写入档案前必须回到 Tier 1 或 Tier 2。`references/biology-sites.md` 已把百度百科、无出处论坛列为禁止主证据 |

补充：

- `biology-sites.md` 的 S/A/B/C 是科普站分级。映射到本文：S ≈ Tier 2；A 须交叉核对后才可当 Tier 2；B/C = Tier 3。
- TimeTree（`biology-sites.md` 已列）可作分歧时间线索；写入 `origin_ma` 时 `origin_kind = text`，并保存页面逐字数字。未打开页面则不用。
- 本地 `oz.sqlite` 的 node `age` 是生命树节点估计，属 Tier 1 库内值，正文必须标明「生命树节点估计」。
- Catalogue of Life 本次打开首页成功，页面写明 Active Version `COL26.11 XR`，Issued `2026-11-20`。引用分类时写具体物种页 URL 与访问日期。
- IUCN 等级可从本地 `iucn` 表读出；`vendor/OZtree/localdb/README.md` 写明 IUCN 等级为非商业用途。档案可记录，商业化展示另议。

### 4.2 硬规则（零编造）

1. **所有非通识数值、基因名、年代，必须有实际读过的 URL/DOI + 逐字引文。** 否则写 `[待确认]`。通识仅限：该物种是动物或植物、双名法本身、27 纪中文名这类不依赖新测量的标签。身高、血压、基因组大小、染色体数、寿命、分化 Ma、基因符号，全部不是通识。
2. **付墙论文只能引用已读到的公开摘要**（或 PMC / 出版社明确开放的正文）。绝不靠记忆补正文里的基因、样本量、图表数字。
3. **所有选材建议与未验证假设一律标 `[推测]`。** 出现在 `open_genetic_puzzles[]`。表层、机制栏、坐标栏出现 `[推测]` 即不合格。
4. **OTT 只从本地 `oz.sqlite` 读出。** 禁止从网页记忆、旧笔记或其他项目抄 OTT。`build_clade_spine.py` 的纪律同样适用：*ott is never invented*。
5. **引文保持原语言、原拼写。** 审查时按字符串包含关系核对（允许首尾空白差异）。
6. **打不开的页面 = 没读过。** 403、登录墙、空白页，该条改 `[待确认]` 或换开放来源。
7. **数据库字段引用要写字段名。** 例如 NCBI `assembly_level=Chromosome`，引文即该字段在 JSON 或页面上的原值。
8. **禁止把 Tier 3 句子改写成无出处的肯定句。**
9. **禁止为填满 Schema 编造近缘对照。** 找不到合格阴性，本档停在草稿，不入库。
10. **修订不改旧句。** 后来发现错了，另起一段校正，并指回原段。本轮 R2 样板是新文件，交稿前的自我修正直接改草稿即可；一旦进入审查，按「另起校正段」执行。

### 4.3 推荐检索顺序（单物种）

1. 本地 `oz.sqlite`：OTT、俗名、IUCN、node 年代。
2. NCBI Taxonomy + Datasets：taxid、组装、染色体、组装长度。
3. PubMed / PMC：机制论文，先读摘要。
4. GoaT 物种页：基因组跨树比较线索（打开失败则跳过，改 NCBI）。
5. Tier 2：OpenStax / UCMP / POWO / COL / AnAge / Smithsonian，补生活史与分类。
6. Tier 3 只用来发现线索，随即回到 3–5。

每打开一个 URL，立刻把逐字句抄进工作草稿的来源表，再写中文。先写中文再补链接，视为违规。

---

## 5. 单物种生产、校验与独立审查 SOP

### 5.1 六步流水线

一名写作工人做完第 1–4 步。第 5 步由脚本执行（R2 若脚本尚未落地，主模型用同等检查项手工跑）。第 6 步必须由**没有写过该档**的 Grok 4.7 执行。写的人和审的人分开。

```
① 选材
② 查 oz.sqlite 验 OTT（含对照）
③ 联网核源（先抄引文，再写中文）
④ 写 Markdown + JSON
⑤ 自动化校验
⑥ 独立审查：逐条开链接核验引文
```

#### 步骤 ① 选材

输入：计划中的三类样板方向，或日后难题标签。

动作：

1. 写下候选 `sci_name`、拟议 `intake_type`、招牌性状一句话。
2. 预判能否找到近缘阴性与远缘趋同（只作工作假设，此时不写进档案正文）。
3. 排除：本地库连科级都挂不上、且完全无开放文献的名字。
4. 产出：选材条，含检索日期。不在此步写机制。

验收：候选有学名；三类样板方向不互相重复。

#### 步骤 ② 查 `oz.sqlite` 验 OTT

动作：

1. 用 §3.3.1 的只读 URI 打开数据库：必须带 `immutable=1`，推荐 `file:<绝对路径>?mode=ro&immutable=1`。
2. 查焦点种；按同样方法查每一个对照种。
3. 多名命中则列出全部 ott / popularity / age，再选定。
4. 属缺失则向上挂靠，写 `oz_rank` 与 `oz_note`。
5. 用 `WHERE ott=?` 回读，确认学名。
6. 在档案里记下 URI、查询名、命中 ott 与学名。M0 深附录可以保留原始输出；M1 瘦核不把 sqlite dump 贴进 Markdown。

验收：每个 `oz_ott` 都能回读到与 `oz_name` 一致的行；`leaf` 的 `oz_age_ma` 为 null。

本步失败：停，不进入写作。换挂靠或换对照。

#### 步骤 ③ 联网核源

动作：

1. 按 §4.3 顺序打开页面。
2. 来源表先填：URL、访问日期、`read_scope`、逐字引文。
3. 基因组数字只从 NCBI/GoaT/论文已打开页面抄。
4. 付墙：停在摘要。
5. 检索不到机制论文：如实记录检索式与日期，供 `understudied_experiment` 使用。

验收：档案里每一个非常识数字都能在来源表找到对应引文，或该数字位置写着 `[待确认]`。

#### 步骤 ④ 写 Markdown / JSON

动作：

1. 按 §3.1 模板填写。
2. 先写深层 A 底账，再写对照，再写机制，最后写表层。表层数字必须能在深层找到同一来源。
3. `open_genetic_puzzles` 最后写，且每条带 `[推测]`。
4. 从 Markdown 抽出 JSON，或先写 JSON 再生成 Markdown；交稿前做一次同值核对。
5. 文末「本档待确认」列出所有 `[待确认]`。

验收：模板各节齐全；JSON 能被解析。

#### 步骤 ⑤ 自动化校验脚本

本轮不实现脚本。下列规则是后续工人实现 `validate_species_dossier.py` 的清单。R2 交稿后，主模型至少手工执行带 ★ 的项。

脚本输入：一份 Markdown 或抽出的 JSON + `oz.sqlite` 路径。  
脚本输出：`PASS` 或逐条 `FAIL` 原因。不改档案。

#### 步骤 ⑥ 独立 Grok 4.7 逐条开链接核验引文

审查者只读，不改被审文件。对每一条 `sources[]`：

1. 打开 `doi_or_url`。
2. 确认页面确实是该物种 / 该论文 / 该数据库记录。
3. 确认 `verbatim_quote` 在页面上逐字出现。
4. 确认中文主张没有超出引文。
5. 付墙记录：确认作者只使用了摘要可见句。
6. 对每个 `oz_ott` 复查 sqlite。
7. 确认所有 `open_genetic_puzzles` 含 `[推测]`，表层不含。
8. 写出问题清单：must-fix / should-fix。must-fix 未关闭则不得入库。

### 5.2 自动化校验规则清单（供后续实现）

| 编号 | 规则 | 失败条件 |
|------|------|----------|
| ★ V1 | JSON 可解析，且通过 §3.9 Schema | 缺必填、类型错、枚举越界、`additionalProperties` |
| ★ V2 | Markdown 与 JSON 关键字段同值 | `species_id` `sci_name` `oz_ott` `intake_type` `problem_tags` 不一致 |
| ★ V3 | 字段完整性 | §1.4 完成定义任一条不满足 |
| ★ V4 | OTT 查库 | `oz_ott` 在 `leaf`/`node` 不存在，或回读学名 ≠ `oz_name` |
| ★ V5 | 对照 OTT 查库 | 任一对照的 `oz_ott` 失败，规则同 V4 |
| ★ V6 | `oz_table` 与库一致 | 声称 `leaf` 但 ott 只在 `node`，或相反 |
| ★ V7 | leaf 无年代 | `oz_table=leaf` 但 `oz_age_ma` 非 null |
| ★ V8 | `origin_kind` 一致性 | `oz_node` 但 `origin_source` 不是规定句；`text` 但缺 `origin_quote`；`origin_ma` 为 null 但 `origin_kind` 非 null |
| ★ V9 | 27 纪 id | `earth_periods` 含词表外的值 |
| ★ V10 | 引文非空 | `solved_mechanisms[].verbatim_quote` 空或短于 12 字符；Tier 1/2 来源缺引文却支撑了事实 |
| ★ V11 | 来源指针 | 任何 `source_id` 在 `sources[]` 中不存在 |
| ★ V12 | 推测隔离 | `hook_title` / `documentary_story` / `earth_context` / `solved_mechanisms` / `extreme_traits` 出现 `[推测]`；或 `open_genetic_puzzles` 任一条缺少 `[推测]` 或 `speculation != true` |
| ★ V13 | 待确认隔离 | `quant_status=pending` 或数值字段为 pending 时，对应 Markdown 未出现 `[待确认]` |
| ★ V14 | 受控标签 | `problem_tags` 或性状上的标签不在 18 词表内 |
| ★ V15 | 对照数量 | `close_negative_controls` 少于 1；或 `distant_convergent_peers` 为空且 `convergent_search_note` 为空/`null` |
| ★ V16 | 难题指针 | `negative_ott` 不是本档近缘对照的 ott |
| ★ V17 | `intake_type` 与证据匹配 | `classic_solved` 但无合格机制条；`emerging_model` 但 `has_reference_genome` 不是 true 且组装为 none/pending；`understudied_experiment` 但 `open_genetic_puzzles` 少于 2 |
| ★ V18 | 表层字数 | `documentary_story` 汉字数不在 270–550（含 ±10% 宽限）；人读验收仍按 300–500 |
| V19 | 基因名出现在引文 | `genes_or_pathways` 中任一符号在对应 `verbatim_quote` 及该 `source_id` 其他引文中都找不到 |
| V20 | 表层无基因符号 | `documentary_story` 出现 `genes_or_pathways` 中的符号 |
| V21 | 同名多命中未记录 | 查库多名命中但 `oz_note` 为空 |
| V22 | 降级挂靠未声明 | `oz_rank != species` 但 `oz_note` 为空，或 `display_species` 被改成挂靠类群名 |
| V23 | 来源分级 | `solved_mechanisms` 指向 `tier=3` |
| V24 | DOI/URL 形态 | `doi_or_url` 既不是 `http` 开头也不是 `10.` 开头 |
| V25 | 日期 | `retrieved_on` / `accessed_on` 非 ISO 日期 |
| ★ V26 | 顶层 41 键 | JSON 缺 `convergent_search_note`，或顶层键集合不是 §3.9 列出的 41 键 |

脚本实现约束：只读打开 sqlite 必须带 `immutable=1`（推荐 `mode=ro&immutable=1`）；不访问网络（引文与页面一致留给步骤 ⑥）；不修改档案；退出码 0 表示 PASS。

### 5.3 角色与禁区

| 角色 | 做 | 不做 |
|------|----|------|
| 写作工人 | ①–④，只写自己的那一份样板 | 不改 01/02/03，不改别人的 pilot，不编 OTT |
| 校验执行者 | ⑤，只报告 FAIL | 不顺手改档案 |
| 独立审查者 | ⑥，只写审查报告 | 不改被审文件 |
| 主模型 | 派工、验收、把 must-fix 打回原作者 | 本轮不改现网 |

本轮禁止：改 `evo-novel/`、`README.md`、`AGENTS.md`；git commit；把未跑过的校验写成已经通过。

### 5.4 R2 样板交稿清单

每份 pilot 交稿时，作者自检：

- [ ] Pilot 01 *Giraffa camelopardalis*：`intake_type = classic_solved`
- [ ] Pilot 02 *Welwitschia mirabilis*：`intake_type = classic_solved`
- [ ] Pilot 03 *Turritopsis dohrnii*：`intake_type = emerging_model`（已有参考基因组记录、招牌机制未闭合）。真正的 `understudied_experiment` 不在 M0 三份样板里，改到 M1 再补
- [ ] 焦点种与全部对照的 sqlite 命中已记录（URI 含 `immutable=1`）；M0 深附录可保留原始输出，M1 瘦核不贴 dump
- [ ] 表层 300–500 字，无基因堆砌，无 `[推测]`
- [ ] 至少 1 个近缘阴性对照，OTT 已核；远缘趋同至少 1 条，或空数组 + `convergent_search_note`
- [ ] 机制条均有 URL/DOI + 逐字引文；主张 ⊆ 该条引文。`emerging_model` 须有可打开的基因组记录
- [ ] 每条潜在问题含 `[推测]`
- [ ] JSON 与 Markdown 同值；JSON 顶层 41 键齐全，含 `convergent_search_note`
- [ ] 「本档待确认」已列全

---

## 6. 给 R2 试写工人的最短操作卡

1. 读本文 §1.3，确认自己的 `intake_type`。M0 第三样板灯塔水母是 `emerging_model`。
2. 读本文 §1.4 与 01 §5.1 的完成定义，确认条件一致。
3. 用带 `immutable=1` 的 URI 查库，记下命中；M1 不贴 dump。
4. 打开 NCBI Datasets 与 PubMed，先抄引文。
5. 按模板写，最后写表层。M1 默认交 §1.5 瘦核。
6. 自检 §5.4。
7. 不改其他文件。

查库失败、文献全付墙、对照找不到：停下来写进该档「本档待确认」，不要用记忆填空。

---

## 7. 本轮已核实的工程事实（供 R2 直接用）

下列条目是本文作者在 2026-12-19 实际查到的，供工人少走弯路。它们**不是**样板正文，R2 仍须自己重查并记下命中。

1. `oz.sqlite` 默认连接或单独 `?mode=ro` 可能 `disk I/O error`；只读打开必须带 `immutable=1`，推荐 `mode=ro&immutable=1`。`node` 2,210,000 行，`leaf` 2,228,001 行。
2. 物种双名法多在 `leaf`，且 leaf 无 age。例：`Giraffa camelopardalis` leaf ott 768674；`Welwitschia mirabilis` leaf ott 47947；`Heterocephalus glaber` leaf ott 1048195。
3. 属节点经常缺失：`Giraffa`、`Welwitschia`、`Heterocephalus`、`Cervus` 本次为 MISS。科节点可用：`Cervidae` ott 460505；`Bathyergidae` ott 692682。
4. `zh_names.json` 只有 45 个类群中文路牌，不含长颈鹿、百岁兰等物种俗名。
5. NCBI Datasets API 可返回长颈鹿组装列表；写基因组字段时以工人自己打开的那次响应为准。
6. Krogh 1929 的 PubMed 题录是 *Science* 70:200-4，DOI `10.1126/science.70.1809.200`；原句未核，`[待确认]`。
7. GoaT 首页可访问；本轮一次 search API 试调用未返回所查学名，R2 改走物种页或 NCBI。

---

## 8. 给 R2 的开放问题（主模型拍板前，工人按本文推荐做）

1. **属缺失时的默认挂靠。** 推荐：物种叶节点优先；叶也没有再找科，不在属上耗时。若 00 给出更稳的挂靠表，从其表。
2. **01 专题 id 与本文 18 标签。** 01 已对齐：物种只写本文 §3.7.3 的 18 个 id；页面专题由构建脚本聚合。物种正文不要使用 `regen_cancer` 这类 01 初稿 id。
3. **`documentary_story` 字数。** 01 与本文现已统一为 300–500 字。01 初稿 150–250 字开场已作废。
4. **找不到远缘趋同。** 允许空数组 + 非空 `convergent_search_note` + `[待确认]`，但该档不进难题主名单。JSON 仍必须写出 `convergent_search_note` 键。
5. **Krogh 刊名。** 推荐：R2 样板不引用原句；若必须提到原则，只写 PubMed 题录并标原句 `[待确认]`。
6. **三个样板的具体种与类型。** 已定为 *Giraffa camelopardalis*（`classic_solved`）、*Welwitschia mirabilis*（`classic_solved`）、*Turritopsis dohrnii*（`emerging_model`）。真正的 `understudied_experiment` 放到 M1 再补。
7. **GoaT 与 POWO 的 403/API 不稳。** 推荐：基因组以 NCBI Datasets 为第一证据；植物分类以工人浏览器实际打开的 POWO 或 COL 页为准。
8. **行数门槛。** M0 三份约 1000 行样板是深附录示范。M1 默认交 §1.5 瘦核（约 250–400 行/种）。

以上条目已按 01 现行文本和 pilot-03 的 `emerging_model` 判定收口。若主模型再改其中任何一条，先改本文对应段，再派写作工人。
