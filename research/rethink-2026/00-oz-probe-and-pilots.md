# 00 · `oz.sqlite` 摸底与 3 个样板物种预勘探

> 任务：R1c。只读探测本地 OneZoom 库，并预勘探「深化版动植物世界 + 遗传学研究对象选材引擎」的 3 个样板。  
> 日期：2026-12-19。  
> 本文件是本步唯一写入的仓库文件。未改 `README.md`、现网、旧小说或其他 `research/rethink-2026/` 文档。  
> 零编造：OTT / 学名 / 姐妹关系 / 年代均经本机查询核对；论文 DOI、URL 与英文引文均来自本轮实际打开的页面或 XML。查不到的写 `[待确认]`。潜在研究问题写 `[推测]`。

---

## 0. 本步怎么做的

1. 只读打开 `vendor/OZtree/localdb/oz.sqlite`。默认 `sqlite3 -readonly` 会因 WAL/`shm` 报 `disk I/O error`；本轮改用 URI `file:<绝对路径>?immutable=1`。
2. 查表结构、行数、字段、俗名、IUCN、节点 `age`。
3. 用学名与 OTT 核对候选物种是否以**物种级叶子**存在，而不是只剩高级类群节点。
4. `oz.sqlite` 没有 parent 列。姐妹群与祖先链另走 OneZoom 拓扑：本地 `vendor/OZtree/static/FinalOutputs/data/completetree_29194525.js` 与 `cut_position_map_29194525.js` 当前是 iCloud `dataless`（读文件 `Resource deadlock`）。本轮从 `https://www.onezoom.org/static/FinalOutputs/data/` 下载同 serial `29194525` 的同名文件到本机临时目录，按 OneZoom `midnode.js` 的 binary 切分规则回溯叶子，再用 sqlite 把 leaf/node id 解析成学名与 `age`。校验：leaf 1 = `Enterobacteriaceae bacterium GK-2`，leaf 2228001 = `Asura parallina`，长颈鹿叶子落在 `Giraffidae` 下。
5. 一手文献：本子代理环境里 `WebSearch` / `WebFetch` 返回 `Interaction not available to subagent`。改用 NCBI E-utilities XML、Europe PMC REST、Nature 文章 HTML、Dryad HTML、NCBI BioProject HTML、Open Tree of Life POST `taxon_info`。PMC HTML 遇 reCAPTCHA；`science.org`、Europe PMC HTML、DNA Research / OUP HTML 遇 Cloudflare。Science 2019 鹿角/驯鹿论文只读到 PubMed 摘要。
6. 中文名不在 sqlite 里。下文中文名是通行译名，不是库内字段。

---

## 1. `oz.sqlite` 摸底报告

### 1.1 文件与打开方式

| 项 | 实测 |
|----|------|
| 路径 | `vendor/OZtree/localdb/oz.sqlite` |
| 大小 | 561,700,864 字节 |
| 同时存在 | `oz.sqlite-wal`、`oz.sqlite-shm` |
| SQLite 版本（本机） | 3.54.0 |
| 可用只读打开 | `sqlite3 "file:.../oz.sqlite?immutable=1"` |

示范：

```sql
-- 必须 immutable=1；普通 -readonly 本轮失败
SELECT COUNT(*) FROM leaf;
```

### 1.2 表、行数、字段

| 表 | 行数 | 结构 | 存什么 |
|----|------|------|--------|
| `node` | 2,210,000 | `id INTEGER PRIMARY KEY, ott INTEGER, row TEXT` | 内部节点。`row` 是 JSON 数组，列头见下 |
| `leaf` | 2,228,001 | `id INTEGER PRIMARY KEY, ott INTEGER, row TEXT` | 物种/叶子。`row` 是 JSON 数组 |
| `vern_ott` | 125,612 | `ott, vern`，复合主键 | 按 OTT 挂的俗名 |
| `vern_name` | 475 | `name, vern`，复合主键 | 按科学名挂的俗名，多为高级类群标签 |
| `iucn` | 132,025 | `ott PRIMARY KEY, status` | IUCN 等级 |
| `pic` | 77,777 | `ott PRIMARY KEY, row TEXT` | 图片行 |
| `reservation` | 1,142 | `ott PRIMARY KEY, row TEXT` | 赞助信息 |
| `tours` | 28 | `ott PRIMARY KEY, js TEXT` | 导览 |
| `http_cache` | 4 | `url PRIMARY KEY, body TEXT` | 本地 API 缓存 |
| `meta` | 0 | `k PRIMARY KEY, v TEXT` | 空表 |

索引：`ix_leaf_ott(leaf.ott)`、`ix_node_ott(node.ott)`。按学名查叶子没有索引，全表 `json_extract` 扫描约数十秒。

`id` 连续：`node` 1–2,210,000；`leaf` 1–2,228,001。与 `vendor/OZtree/localdb/README.md` 所记规模一致。

列头来自 `vendor/OZtree/localdb/oz_local_api.py` 的 `COLNAMES`，与 OneZoom `colnames_*` 一致：

- 叶子 6 列：`id0, ott1, popularity2, name3, extinction_date4, price5`
- 节点 22 列：`id0, ott1, popularity2, age3, name4, iucnNE5 … iucnEX13, {pic}1..8`
- 图片 4 列：`ott, src_id, src, rating`

实测样例：

```text
leaf id=1  ott=4786956  row=[1, 4786956, 80049.71, "Enterobacteriaceae bacterium GK-2", null, 2000]
node id=1  ott=93302    row=[1, 93302, 13129351.08, null, "biota", ...]
leaf Giraffa camelopardalis: id=886240 ott=768674 popularity=209616.79 extinction_date=null price=15000
node Giraffidae: id=886245 ott=768685 age=6.475714 name="Giraffidae"
```

### 1.3 OTT、学名、中文名、年代分别存在哪

**OTT**

- 叶子：`leaf.ott` 与 `row[1]` 一致。`leaf.ott IS NULL` 共 233 行，例如 `Stereonema geiseri`、`Paramastix minuta`。这些叶子仍有学名，只是没有 OTT。
- 节点：`node.ott IS NULL` 共 2,090,571 行。大量内部节点无名、无 OTT，只承担拓扑。有名字的节点 131,880 行（2,210,000 − 2,078,120）。

**学名**

- 物种学名在 `leaf.row[3]`。
- 高级类群名在 `node.row[4]`。
- 2,228,001 片叶子的名字**全部含空格**：双名 2,153,803；三名及以上 74,198；单名 0。

**中文名**

- `vern_ott`、`vern_name` 用 Python 扫 Unicode CJK 统一汉字，计数均为 **0**。
- 实测俗名是英文或其他文字，例如 `Giraffe`、`Okapi`、`Welwitschia`、`Immortal jellyfish`、`ma huang`、`Great Basin bristlecone pine`。
- 中文标签在库外文件 `vendor/OZtree/localdb/zh_names.json`：`meta.count = 45`，只有高级类群，例如 `"244265": "哺乳"`、`"56610": "陆地植物"`。长颈鹿、百岁兰、灯塔水母都不在这 45 条里。`oz_local_api.py` 会把这些中文名注入 vernacular，但那是 API 层，不是 sqlite 原表。

**年代**

- 叶子没有 `age` 列。`test_clade_spine.py` 也写了 `leaf has no node age`。
- 节点年代在 `node.row[3]`（列名 `age`）。非空 **15,566** / 2,210,000；空 2,194,434。
- `dates_29194525.js` 的 `tree_date.nodes` 也是 15,566 条，抽查 `Giraffidae` 886245 = 6.475714、`Mammalia` 885325 = 180.0、`Cnidaria` 814313 = 520.0，与 sqlite 一致。`tree_date.leaves` 只有 5 条，不是物种起源年代的完整表。
- 植物侧大量节点 `age` 为空：`Embryophyta`、`Acrogymnospermae`、`Gnetidae`、`Gnetum`、`Gnetaceae`、`Pinus` 本轮查到的都是 `null`。
- 刺胞侧：`Cnidaria` 有 520.0；`Hydrozoa`、`Turritopsis` 为 `null`。

**亲缘**

- sqlite **没有** parent / sister 字段。只查 sqlite 能确认「这个 OTT 的物种叶子在不在、叫什么、俗名和 IUCN 是什么、某个有名节点的 age 是多少」。
- 姐妹种与祖先链要走 OneZoom 拓扑，或外接 Open Tree 谱系后再回 sqlite 核对 OTT。本轮两条都做了。

### 1.4 物种级覆盖结论

**结论：有物种级覆盖。动物、植物、真菌都有，冷门种也有。库里不止高级类群。**

证据：

1. 2,228,001 片叶子全部是含空格的种级或种下名，没有「只有属名、没有种加词」的叶子。
2. 动物物种实测存在：`Giraffa camelopardalis`、`Okapia johnstoni`、`Cervus elaphus`、`Rangifer tarandus`、`Moschus moschiferus`、`Tragulus javanicus`、`Turritopsis dohrnii`、`Elysia chlorotica`、`Riftia pachyptila`、`Heterocephalus glaber`、`Homo sapiens`。
3. 植物物种实测存在：`Welwitschia mirabilis`、`Gnetum montanum`、`Gnetum gnemon`、`Ephedra sinica`、`Pinus longaeva`、`Larrea tridentata`、`Arabidopsis thaliana`、`Oryza sativa`、`Amborella trichopoda`、`Ginkgo biloba`、`Rafflesia arnoldii`、`Balanophora fungosa`、`Dionaea muscipula`、`Cuscuta campestris`。
4. 真菌物种实测存在：`Saccharomyces cerevisiae` leaf 626903 / OTT 356221；`Physcomitrella patens` 也在（苔藓，leaf 142232 / OTT 821359）。
5. 冷门或非模式种实测存在：`Turritopsis dohrnii`、`Rafflesia arnoldii`、`Dorcoceras hygrometricum`、`Candidatus Magasanikbacteria bacterium RIFOXYC12 FULL 32 21b`。
6. 名称不完全等于旧名时，库内可能是接受名。`Boea hygrometrica` 精确叶子未命中；同 OTT 1053976 的叶子名是 `Dorcoceras hygrometricum`。`Spalax galili` 精确名未命中；`Spalax ehrenbergi` 命中。

覆盖边界：这是 OneZoom / Open Tree 叶子表，不是 NCBI 全物种名录。亚种、部分异名、无 OTT 叶子都可能对不上常用名。选材引擎必须先用接受名 + OTT 回查，不能只靠中文名。

### 1.5 查询示范 SQL

```sql
-- 打开：sqlite3 "file:/Users/lixuzhen/Desktop/script/AI_lib/projects/evolution-novel/vendor/OZtree/localdb/oz.sqlite?immutable=1"

-- 1) 物种叶子：长颈鹿
SELECT id, ott, json_extract(row,'$[3]') AS name
FROM leaf WHERE ott = 768674;
-- 实测：886240 | 768674 | Giraffa camelopardalis

-- 2) 有名节点 + 年代：长颈鹿科
SELECT id, ott, json_extract(row,'$[4]') AS name, json_extract(row,'$[3]') AS age
FROM node WHERE ott = 768685;
-- 实测：886245 | 768685 | Giraffidae | 6.475714

-- 3) 俗名（无中文）
SELECT vern FROM vern_ott WHERE ott = 768674;
-- 实测：Giraffe

-- 4) IUCN
SELECT status FROM iucn WHERE ott = 768674;
-- 实测：VU

-- 5) 按学名精确查（无索引，慢）
SELECT id, ott FROM leaf WHERE json_extract(row,'$[3]') = 'Welwitschia mirabilis';
-- 实测：173382 | 47947

-- 6) 属下全部叶子
SELECT id, ott, json_extract(row,'$[3]')
FROM leaf WHERE json_extract(row,'$[3]') LIKE 'Turritopsis %';
-- 实测 7 种：nutricula / lata / dohrnii / rubra / pacifica / polycirrha / minor
```

### 1.6 摸底限制

- 本地 completetree / cut map 本轮读失败，拓扑核验用的是官网同 serial 下载件。下载 URL：  
  `https://www.onezoom.org/static/FinalOutputs/data/completetree_29194525.js`  
  `https://www.onezoom.org/static/FinalOutputs/data/cut_position_map_29194525.js`
- 叶子 id 相邻只是 OneZoom 布局线索。`Welwitschia` 叶子 173382 旁边是 `Pinus taeda` 与化石叶，真正姐妹枝要靠拓扑，不能靠 id±1。
- `zh_names.json` 不能承担物种中文名。

---

## 2. 候选比较与最终 3 个样板

### 2.1 Pilot 1 在长颈鹿与鹿类之间怎么选

两边都在 sqlite 里：

| 学名 | leaf id | OTT |
|------|---------|-----|
| *Giraffa camelopardalis* | 886240 | 768674 |
| *Okapia johnstoni* | 886241 | 207426 |
| *Cervus elaphus* | 886293 | 936014 |
| *Rangifer tarandus* | 886254 | 410153 |
| *Moschus moschiferus* | 886242 | 233514 |
| *Tragulus javanicus* | 886235 | 986979 |

鹿类一手论文本轮只打开 PubMed 摘要，没有 PMC 全文：

- Wang et al. 2019 *Science*，PMID 31221830，DOI `10.1126/science.aav6335`。PubMed 无 PMC id。摘要原句：`The rapid regenerative properties of antler tissue involve exploitation of oncogenetic pathways, and at the same time some tumor suppressor genes are under strong selection in deer.`
- Lin et al. 2019 *Science*，PMID 31221829，DOI `10.1126/science.aav6312`。PubMed 无 PMC id。

长颈鹿 Liu et al. 2021 是 *Science Advances*，Europe PMC 记录 `isOpenAccess: Y`、`inPMC: Y`、PMCID `PMC7968835`。PMC XML 全文可读。对应作者栏原文：`Corresponding author: Email: qiuqiang@lzu.edu.cn (Q.Q.); huangjh@fmmu.edu.cn (J.H.); wwang@mail.kiz.ac.cn (W.W.); rheller@bio.ku.dk (R.H.)`

因此 Pilot 1 选长颈鹿：开放全文最完整，近缘阴性对照霍加狓清楚，且能代表王文 / Rasmus Heller 一线的比较基因组 + 基因编辑验证路径。

### 2.2 Pilot 2 选百岁兰

*Welwitschia mirabilis* 叶子唯一，OTT 47947。Wan et al. 2021 *Nature Communications* 开放获取，Nature HTML 与 PMC XML 都读到。论文自己把 *Gnetum montanum* 做成对照基因组。比 *Boea* / *Dionaea* / *Cuscuta* 更贴「极端寿命 + 荒漠 + 开放基因组」。

### 2.3 Pilot 3 选灯塔水母

比较过且 sqlite 有叶子的候选：*Elysia chlorotica*、*Riftia pachyptila*、*Rafflesia arnoldii*、*Balanophora*、*Heterocephalus glaber*、*Spalax ehrenbergi*。最终选 *Turritopsis dohrnii*，因为同时满足：

- sqlite 有主物种、同属阴性对照、远缘水螅对照；
- 2021–2023 有 PMC 开放基因组/转录组论文；
- NCBI Assembly 有多条 contig/scaffold 记录；
- 返老还童仍是未闭合的遗传难题。

限定：GBE 2021 写它 heavily understudied，但 2022 PNAS 与 2023 DNA Research 已经发表基因组，NCBI Assembly 也有多条组装记录。按 `02` §1.3，`understudied_experiment` 要求公开比较基因组文献明显不足；本种已越过那条线。关键性状的遗传机制仍未闭合，也还不是小鼠/拟南芥那种经典模型，因此 `intake_type` 标 `emerging_model`（基因组已有、机制未闭合），不宜写成「无人做过基因组」。纯 `understudied_experiment`、且尚无基因组论文的冷门种，留到 M1 另补。

---

## 3. 样板卡 1 · 长颈鹿

| 字段 | 值 |
|------|----|
| 学名 | *Giraffa camelopardalis* |
| 中文名 | 长颈鹿（通行名；sqlite 无中文） |
| 类别 | `classic_solved` |
| NCBI Taxonomy | taxid 9894，学名 `Giraffa camelopardalis`（本轮 efetch） |
| Open Tree | OTT 768674，rank species；谱系含 Giraffa 768687、Giraffidae 768685 |

### 3.1 `oz.sqlite` 实测

| 角色 | 学名 | leaf id | OTT | 俗名 | IUCN |
|------|------|---------|-----|------|------|
| 主物种 | *Giraffa camelopardalis* | 886240 | 768674 | Giraffe | VU |
| 近缘阴性对照 | *Okapia johnstoni* | 886241 | 207426 | Okapi | EN |
| 远缘趋同对照 | *Struthio camelus* | 890623 | 647692 | Ostrich 等 | LC |

拓扑实测（completetree + sqlite 回填）：

- 886240 与 886241 是直接姐妹叶。
- 二者共同父节点是 `Giraffidae`，node id 886245，OTT 768685，age **6.475714**。
- 再往上有名且带 age 的节点包括：`Cetartiodactyla` 886123 / OTT 622916 / **54.628458**；`Mammalia` 885325 / OTT 244265 / **180.0**。
- 属级节点 `Giraffa` OTT 768687、`Okapia` OTT 207428 在 sqlite **没有**有名 node 行。
- 长颈鹿叶子本身无 age。
- 鸵鸟父节点 `Palaeognathae` age 72.8；`Aves` age 113.25。鸵鸟与长颈鹿的最近共同有名祖先要上溯到 `Amniota` 320.0 一带。趋同点是高大体型与长颈，鸵鸟是否用同一套高血压遗传机制，本轮未读到对应一手论文，标 `[待确认]`。

Giraffidae 节点代表图 OTT 含 768674 与 207426，与姐妹关系一致。

### 3.2 本轮实际读过的来源

**来源 A. Liu et al. 2021, Science Advances（主文，开放全文）**

- URL：https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7968835/  
  本轮 PMC HTML 返回 reCAPTCHA。全文改读 NCBI E-utilities：  
  https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7968835&retmode=xml
- PubMed：https://pubmed.ncbi.nlm.nih.gov/33731352/  
  本轮 PubMed HTML 不稳，改读 efetch PubMed XML。
- Europe PMC：https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1126/sciadv.abe9459&format=json
- DOI：https://doi.org/10.1126/sciadv.abe9459
- 期刊与年：*Science Advances*, 2021
- PMID 33731352；PMCID PMC7968835
- 许可（PMC XML）：CC BY-NC 4.0
- 逐字引文：
  1. `The okapi (Okapia johnstoni) is the only other extant member of the Giraffidae family and provides a useful point of genomic comparison.`
  2. `Gene-edited mice with the giraffe-type FGFRL1 show exceptional hypertension resistance and higher bone mineral density, both of which are tightly connected with giraffe adaptations to high stature.`
  3. `giraffe sleep durations are among the lowest recorded (37). Concordantly, we found evidence of rapid evolution of PER1 in giraffe`
  4. `HCRT, which plays a role in the regulation of sleep and arousal (39), also shows accelerated evolution in giraffe.`

**来源 B. Agaba et al. 2016, Nature Communications（霍加狓对照的早期基因组）**

- PMC XML：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4873664&retmode=xml
- DOI：https://doi.org/10.1038/ncomms11519
- 期刊与年：*Nature Communications*, 2016
- PMID 27187213；PMCID PMC4873664
- 逐字引文：
  1. `Okapi, which lacks these unique features, is giraffe's closest relative and provides a useful comparison, to identify genetic variation underlying giraffe's long neck and cardiovascular system.`
  2. `Okapi (Okapia johnstoni), the giraffe's closest relative and the only other extant member of the Giraffidae family, provides a useful comparison, because it does not share these unique attributes seen in giraffe`

**来源 C. NCBI Assembly（基因组状态）**

- 检索：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=assembly&term=Giraffa%20camelopardalis%5BOrganism%5D&retmode=xml
- 摘要：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=assembly&id=10005871,9678241,3533611&retmode=xml
- 本轮读到 3 条：
  - `GCA_017591445.1` `ASM1759144v1` *Giraffa camelopardalis rothschildi* **Chromosome** 2021/03/30 Northwestern Polytechnical University
  - `GCA_018282235.1` scaffold 2021 Senckenberg
  - `GCA_006408565.1` scaffold 2019 Northwestern Polytechnical University

**来源 D. Open Tree 谱系**

- POST https://api.opentreeoflife.org/v3/taxonomy/taxon_info  body `{"ott_id":768674,"include_lineage":true}`
- 返回 `unique_name`/`name` = `Giraffa camelopardalis`，`ott_id` 768674，rank species。

### 3.3 为什么它最能体现产品价值

长颈鹿把表层奇观和深层选材钉在同一件事上：长颈、高血压却少见相应器官损伤、短睡眠。sqlite 能把它和唯一近缘霍加狓并排放在 `Giraffidae` 6.48 Ma 节点下；霍加狓没有长颈鹿那套极端体态，是现成阴性对照。开放论文已经把比较基因组推进到基因编辑小鼠，适合当 `classic_solved` 样板：大众读身体怎么活，选材引擎读「这道题已经解到哪一步、对照是谁、还有哪一段没闭合」。鹿角再生同样精彩，但本轮拿不到 Science 全文，不能当第一张开放文献样板。

---

## 4. 样板卡 2 · 百岁兰

| 字段 | 值 |
|------|----|
| 学名 | *Welwitschia mirabilis* |
| 中文名 | 百岁兰（通行名；sqlite 无中文） |
| 类别 | `classic_solved` |
| NCBI Taxonomy | taxid 3377，学名 `Welwitschia mirabilis` |
| Open Tree | OTT 47947；谱系 Welwitschia 47948、Welwitschiaceae 47949、Welwitschiales 47950、Gnetidae 5422413 |

### 4.1 `oz.sqlite` 实测

| 角色 | 学名 | leaf id | OTT | 俗名 | IUCN |
|------|------|---------|-----|------|------|
| 主物种 | *Welwitschia mirabilis* | 173382 | 47947 | Welwitschia | 无记录 |
| 近缘阴性对照 | *Gnetum montanum* | 173425 | 673440 | 无 | LC |
| 同纲近缘备选 | *Gnetum gnemon* | 173430 | 673436 | buko | LC |
| 同纲外群备选 | *Ephedra sinica* | 173493 | 332582 | ma huang | LC |
| 远缘趋同对照（长寿） | *Pinus longaeva* | 173262 | 568647 | Great Basin bristlecone pine | LC |
| 远缘荒漠对照备选 | *Larrea tridentata* | 321692 | 185815 | creosote bush | 无记录 |

拓扑实测：

- 属 *Welwitschia* 在 sqlite 只有 1 片叶子。
- 该叶的姐妹枝是 `Gnetaceae` node 173387 / OTT 47944，覆盖 leaf 173383–173439（含多种 *Gnetum* 与若干化石名）。
- 共同父节点 173386 无名、无 OTT、`age` 为 null。
- 再往上有名节点：`Gnetidae` 173385 / OTT 5422413 / age **null**；`Acrogymnospermae` 172292 / age **null**；`Embryophyta` 131074 / age **null**。
- `Welwitschia` / `Welwitschiaceae` / `Welwitschiales` 的 Open Tree OTT 在 sqlite **没有**有名 node 行。
- *Gnetum montanum* 的姐妹叶是 *Gnetum indicum*；它位于 `Gnetum` node 173390 之下。
- *Pinus longaeva* 姐妹叶是 *Pinus balfouriana*；有名祖先 `Pinus`、`Pinales`，age 皆 null。
- 因此：近缘对照用论文同款 *Gnetum montanum*；远缘长寿对照用 *Pinus longaeva*。荒漠趋同可用 *Larrea tridentata*，但其「千年寿命 + 两片不断生长的叶子」并不等同百岁兰，卡片上应分开写。

叶子 id 相邻**不能**当姐妹证据：173381 是 *Pinus taeda*，173383 是化石 *Sanmiguelia lewisi*。

### 4.2 本轮实际读过的来源

**来源 A. Wan et al. 2021, Nature Communications（主文）**

- Nature HTML（本轮打开成功）：https://www.nature.com/articles/s41467-021-24528-4
- PMC XML：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8275611&retmode=xml
- PMC HTML 本轮 reCAPTCHA：https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8275611/
- DOI：https://doi.org/10.1038/s41467-021-24528-4
- 期刊与年：*Nature Communications*, 2021
- PMID 34253727；PMCID PMC8275611
- Europe PMC `isOpenAccess` 记录本轮检索命中该 DOI
- 许可（PMC XML）：CC BY 4.0
- 逐字引文：
  1. `It is a unique desert plant with extreme longevity and two ever-elongating leaves.`
  2. `We also present a refined, high-quality assembly of Gnetum montanum to enhance our understanding of gnetophyte genome evolution.`
  3. `This can last several thousand years, resulting in the longest-lived leaves in the plant kingdom`
  4. `The species is within Gnetophyta, an ancient gymnosperm lineage that includes only two other genera, Gnetum (family Gnetaceae) and Ephedra (family Ephedraceae).`

**来源 B. NCBI BioProject**

- HTML：https://www.ncbi.nlm.nih.gov/bioproject/PRJNA680422
- XML：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=bioproject&id=680422&retmode=xml
- 本轮读到：Accession `PRJNA680422`；Title `Welwitschia genome project`；Description `Two leaves that cannot die: the Welwitschia mirabilis genome reveals a unique biology underpinning extreme longevity in deserts`；Organism `Welwitschia mirabilis` Taxonomy ID 3377。

**来源 C. Dryad 数据记录**

- https://datadryad.org/dataset/doi:10.5061/dryad.ht76hdrdr
- 本轮 HTML 标题：`Two leaves that cannot die: the genome sequence of Welwitschia mirabilis reveals its unique biology and evolutionary history`
- DOI：https://doi.org/10.5061/dryad.ht76hdrdr
- 页面引用论文 DOI `10.1038/s41467-021-24528-4`

**来源 D. NCBI Assembly 现状（与 2021 论文不是同一条组装）**

- esearch + esummary 本轮只返回 1 条：`GCA_051453625.1` `ASM5145362v1` *Welwitschia mirabilis* **Scaffold** 2025/07/21 Iridian Genomes。
- Wan 2021 的染色体级组装本轮在 NCBI Assembly 检索里**没有**以该物种名出现。论文数据应回到 BioProject / Dryad。R2 写档案时不要把 `GCA_051453625.1` 写成 Wan 2021 的染色体组装。

### 4.3 为什么它最能体现产品价值

百岁兰是植物侧的「先把物种看懂」样板：纳米布荒漠、两片终身伸长的叶子、千年寿命。sqlite 能把它放进 `Gnetidae`，并给出论文已经测过的近缘 *Gnetum montanum*。大众层读形态与寿命；选材层读「叶子为何不死、顶端分生组织如何维持、近缘买麻藤为何没有这套形态」。基因组与开放论文已经齐，适合 `classic_solved`；节点年代在 OneZoom 植物枝上大面积缺失，档案必须把「生命树节点估计」和论文里的 WGD 时间分开写，缺的标 `[待确认]`。

---

## 5. 样板卡 3 · 灯塔水母

| 字段 | 值 |
|------|----|
| 学名 | *Turritopsis dohrnii* |
| 中文名 | 灯塔水母（通行名；sqlite 无中文） |
| `intake_type` | `emerging_model` |
| NCBI Taxonomy | taxid 308579，学名 `Turritopsis dohrnii` |
| Open Tree | OTT 566397；谱系 Turritopsis 566398、Oceaniidae 975497、Hydrozoa 641030、Cnidaria 641033 |

### 5.1 `oz.sqlite` 实测

| 角色 | 学名 | leaf id | OTT | 俗名 | IUCN |
|------|------|---------|-----|------|------|
| 主物种 | *Turritopsis dohrnii* | 817240 | 566397 | Immortal jellyfish | 无记录 |
| 拓扑姐妹种 | *Turritopsis lata* | 817239 | 1085449 | 本轮未查俗名 | 本轮未查 |
| 文献阴性对照 | *Turritopsis rubra* | 817241 | 975495 | crimson jelly | 无记录 |
| 同属易混名 | *Turritopsis nutricula* | 817238 | 461175 | Immortal jellyfish | 无记录 |
| 远缘趋同/再生对照 | *Hydra vulgaris* | 816596 | 111442 | white hydra | 无记录 |
| 同纲水螅对照备选 | *Clytia hemisphaerica* | 818511 | 33385 | 本轮未查 | 本轮未查 |

拓扑实测：

- *T. dohrnii* 的直接姐妹叶是 *T. lata*，不是 *T. rubra*。
- *T. rubra* 的姐妹枝是 node 817248，覆盖 *T. pacifica* 与 *T. minor*（leaf 817242–817244）。
- 三者都在有名属节点 `Turritopsis` 817243 / OTT 566398 / age **null** 之下。
- 再往上：`Hydroidolina` 816195 / age null；`Hydrozoa` 816010 / age null；`Cnidaria` 814313 / OTT 641033 / age **520.0**。
- `Oceaniidae` OTT 975497 在 sqlite **没有** node 行。
- 水螅 *Hydra vulgaris* 姐妹叶是 *Hydra polymorpha*；有名祖先 `Hydridae`、`Hydrozoa`、`Cnidaria`。

选材含义：近缘阴性对照优先用文献已经做成对基因组的 *T. rubra*；若卡片要写「树上最近的姐妹」，必须写 *T. lata*，其是否也能成熟后反复逆转，本轮未读到实验论文，标 `[待确认]`。*T. nutricula* 与 *T. dohrnii* 共用俗名 Immortal jellyfish，档案里必须用学名，避免把两种水母并成一种。

### 5.2 本轮实际读过的来源

**来源 A. Hasegawa et al. 2023 / 网络版 2022, DNA Research（主基因组）**

- PMC XML：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9835754&retmode=xml
- PubMed XML：PMID 36519838
- DOI：https://doi.org/10.1093/dnares/dsac047
- 期刊：*DNA Research*；PMC 年记 2023；PubMed 注 `Published by Oxford University Press on behalf of Kazusa DNA Research Institute` 并带 2022 版权句
- PMCID PMC9835754
- OUP HTML 本轮 Cloudflare：未能打开期刊 HTML
- 逐字引文：
  1. `Only two hydromedusan species, Turritopsis dohrnii and T. sp., have exhibited experimental multiple-repeat life cycle reversion in the laboratory`
  2. `The total length of the draft genome sequence of T. dohrnii was 435.9 Mb (N50 length 747.2 kb).`
  3. `Our genome assembly and transcriptome data provide a key model system resource that will be useful for understanding cyclical rejuvenation.`

**来源 B. Pascual-Torner et al. 2022, PNAS（与 T. rubra 对照）**

- PMC XML：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9459311&retmode=xml
- DOI：https://doi.org/10.1073/pnas.2118763119
- 期刊与年：*PNAS*, 2022
- PMID 36037356；PMCID PMC9459311
- 逐字引文：
  1. `the hydrozoan Turritopsis dohrnii is the only species able to rejuvenate repeatedly after sexual reproduction, becoming biologically immortal.`
  2. `Here, we report the genome assembly of T. dohrnii and its congeneric species Turritopsis rubra, incapable of rejuvenating at mature stages.`
  3. `we have sequenced the genomes of T. dohrnii and T. rubra, a closely related species without reported evidence of postreproductive rejuvenation`

注意：引文 1 是 PNAS 作者的表述。DNA Research 2023 写的是 *T. dohrnii* 与 *T. sp.* 两种都有实验室多次逆转记录。两文不完全同句，档案应并列引用，不要合成一句。

**来源 C. Matsumoto & Miglietta 2021, Genome Biology and Evolution**

- PMC XML：https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8480191&retmode=xml
- DOI：https://doi.org/10.1093/gbe/evab136
- 期刊与年：*Genome Biology and Evolution*, 2021
- PMID 34132809；PMCID PMC8480191
- 逐字引文：
  1. `To gather insight on the genetic network of cell reprogramming and reverse development in a nonmodel cnidarian system`
  2. `briefly passing through an intermediate and uncharacterized stage (the cyst), where cellular transdifferentiation occurs.`
  3. `Turritopsis dohrnii is also heavily understudied, with fewer than a dozen papers published since the discovery of its life cycle (Alvarado and Yamanaka 2014).`

**来源 D. NCBI Assembly**

- 检索本轮返回 4 条：
  - `GCA_051903475.1` Contig 2025/08/08 Tsinghua University
  - `GCA_027922465.2` `TUR_r2.0.1` Contig 2024/01/27 Kazusa DNA Research Institute
  - `GCA_027922465.1` `TUR_r1.0` Contig 2022/12/26 Kazusa
  - `GCA_025167195.1` Scaffold 2022/09/13 Universidad de Oviedo
- 这些都还不是染色体级。基因组可及，组装质量仍是限制。

### 5.3 为什么它最能体现产品价值

灯塔水母示范选材引擎的增量：先承认这种水母会把水母体退回水螅体，再问同属谁做不到、远缘水螅用的是哪一套再生，再看基因组和饲养难度。按 `02` §1.3，它标 `emerging_model`：2022/2023 已有可引用基因组论文与 NCBI 组装，返老还童的遗传机制仍未闭合，也还不是经典遗传模型。开放问题仍然硬：成熟后反复逆转的充分条件、cyst 期转分化的基因调控、*T. dohrnii* 与 *T. rubra* / *T. lata* 的差异位点。`[推测]` 可写的方向包括：把逆转能力当数量性状做同属比较；把 DNA 修复与转座元件沉默当作候选通路；先解决实验室保种再谈正向遗传。这些都还不是本轮读到的定论。M0 因此没有一份真正的 `understudied_experiment` 样板；尚无基因组论文的冷门天然实验种，留到 M1 另补。

---

## 6. 给 R2 的直接建议

1. 三张样板就用：长颈鹿 / 百岁兰 / 灯塔水母。前两张 `classic_solved`，灯塔水母 `emerging_model`。M1 再补一份无基因组论文的 `understudied_experiment`。
2. 每张卡片的 OTT 以本文 sqlite 实测为准，不要改用未回查的俗名搜索结果。
3. 年代：动物长颈鹿可用 `Giraffidae` 6.475714 Ma、`Cetartiodactyla` 54.628458 Ma；植物三节点与 `Turritopsis` 属节点 age 为空，必须标 `[待确认]` 或改用论文自己的时间并分开来源。
4. 中文名不要写「来自 oz.sqlite」。
5. 长颈鹿远缘对照若用鸵鸟，只声称体型/长颈的远缘对照，不声称高血压机制已在鸵鸟验证。
6. 灯塔水母近缘对照写两行：文献对照 *T. rubra*；拓扑姐妹 *T. lata*。

---

## 7. 本轮失败与未打开的门

| 目标 | 结果 |
|------|------|
| Cursor WebSearch / WebFetch | 子代理不可用 |
| PMC HTML | reCAPTCHA |
| science.org 长颈鹿页 | Cloudflare |
| Europe PMC HTML | Cloudflare |
| DNA Research / OUP HTML | Cloudflare |
| Science 2019 鹿角/驯鹿全文 | 未打开；仅 PubMed 摘要 |
| Kew / POWO | 本轮未把植物分类页当作已读来源 |
| 本地 completetree / cut map | iCloud dataless，改用官网同 serial 下载件 |
| NCBI Assembly 检索 Welwitschia | 只有 2025 Iridian scaffold，不是 Wan 2021 染色体组装 |
| sqlite 中文名 | 无 |
| 植物与 Turritopsis 属级 OneZoom age | 无 |

以上不妨碍 3 个样板的 OTT 与开放主文核验；R2 写全文时仍须重新打开同一 URL，不要从本备忘录转抄未再核对的句子。
