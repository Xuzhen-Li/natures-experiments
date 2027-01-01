[返回仓库首页](../../../../../../../../README.md) · [七级分类总索引](../../../../../../../README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=strongylocentrotus-purpuratus)

# 紫海胆 · *Strongylocentrotus purpuratus*

**研究成熟度**：`已解经典（classic_solved）` · **OTT**：`564702` · **IUCN**：`未评估 (IUCN 无记录)` · **NCBI TaxID**：`7668` · **GBIF**：[`2278852`](https://www.gbif.org/species/2278852)  
**遗传学问题标签**：`免疫与脾脏创新`
**大生物学问题**：[适应性免疫怎样出现，又怎样被拆掉](../../../../../../../questions.md#adaptive-immunity)

> 紫海胆是后口动物中的无脊椎对照。它只靠先天免疫系统抵御海洋病原，却把 Toll 样受体扩增到 222 个，还保留了与脊椎动物 `Rag1/Rag2` 相似且紧密连锁的 `SpRag1L`/`SpRag2L`。棘皮动物中未见 V(D)J 重组，`SpTransformer` 蛋白则会在免疫挑战后上调，并与病原相互作用。

| 分类阶元 | 名称 |
|---|---|
| 界 Kingdom | `Animalia` |
| 门 Phylum | `Echinodermata` |
| 纲 Class | `Echinoidea` |
| 目 Order | `Camarodonta` |
| 科 Family | `Strongylocentrotidae` |
| 属 Genus | `Strongylocentrotus` |
| 种 Species | `Strongylocentrotus purpuratus` |

> **分类路径**：`Animalia > Echinodermata > Echinoidea > Camarodonta > Strongylocentrotidae > Strongylocentrotus > Strongylocentrotus purpuratus`（本地生命树叶节点 OTT `564702`）。  
> **分类阶元说明**：GBIF Backbone（usageKey `2278852`）与 NCBI 的目级分类一致，均为 `Camarodonta`。NCBI 将界名写作 `Metazoa`（TaxID `33208`），本目录按林奈七级惯例写作 `Animalia`。本地 OneZoom 未收录 `Camarodonta` 节点；科 `Strongylocentrotidae`（OTT `312575`）、属 `Strongylocentrotus`（OTT `564714`）与纲 `Echinoidea`（OTT `669472`）的 age 均为 `None`，因此不宜写成 0 Ma 起源。可供挂靠的有年代上级节点包括门 `Echinodermata`（OTT `451020`，age `509.0`）、`Eleutherozoa`（OTT `317277`，age `480.0`）与 `Deuterostomia`（OTT `147604`，age `550.0`）。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/1e/Purple_Sea_Urchins_%287622488604%29.jpg/960px-Purple_Sea_Urchins_%287622488604%29.jpg" alt="紫海胆 Strongylocentrotus purpuratus 加州 Ventura 水下紫色海胆群" width="100%" />
</p>
<p align="center"><sub>紫海胆（<em>Strongylocentrotus purpuratus</em>）加州 Ventura 水下群体：紫色壳体与棘刺清楚。摄影：Ed Bierman from CA, usa，<a href="https://commons.wikimedia.org/wiki/File:Purple_Sea_Urchins_(7622488604).jpg">Wikimedia Commons 文件页</a>，许可协议：<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>。</sub></p>

---

## 已核验配图

![紫海胆 SpTrf 基因位点的结构](../../../../../../../../figures/verified_20270101_wave13_supplement/PMC8634487.jpg)

紫海胆 SpTrf 基因位点的结构。Barela Hudgell MA, et al. (2021). Sequence Diversity, Locus Structure, and Evolutionary History of the SpTransformer Genes in the Sea Urchin Genome. Frontiers in immunology, Fig. 1. [doi:10.3389/fimmu.2021.744783](https://doi.org/10.3389/fimmu.2021.744783) ([PMC8634487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8634487/)). Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); reproduced unchanged.

---

## 自然志 · 没有适应性免疫，却把先天识别受体扩成大家族

紫海胆常见于加州沿岸，是发育生物学和系统生物学的经典模式种。2006 年，*Science* 首次发表了它的基因组序列与分析。这篇论文的摘要报告了约 814 Mb 的测序规模，并将紫海胆定位为脊索动物的演化外群。[S1] 目前 NCBI 收录的参考组装是 2019 年发布的 Scaffold 级版本 `Spur_5.0`（`GCF_000002235.5`），总长 `921,840,143 bp`，与 2006 年论文中的 814 Mb 属于不同组装版本。[S8]

紫海胆完全依靠先天免疫系统应对海洋中的多种病原。[S7] 2006 年同期发表的基因组伴随论文发现，与当时已研究过的其他动物相比，海胆先天免疫识别受体的复杂度前所未见。它的基因组里有 222 个 Toll 样受体、超过 200 个 NACHT 结构域–亮氨酸丰富重复蛋白（类似于脊椎动物的 NOD 与 NALP），以及一个庞大的清道夫受体半胱氨酸丰富蛋白家族。[S2] 草稿中曾记录 `203 NLR` 和 `218 SRCR` 这两个精确计数，但它们没有出现在该文的 PubMed 摘要里，目前都标为 `[待确认]`。

紫海胆基因组里还有一条容易引起误读的演化线索。2006 年，*PNAS* 在紫海胆中找到了紧密连锁的 `SpRag1L` 和 `SpRag2L`，它们的序列特征和基因组排布都与脊椎动物的 `Rag1`、`Rag2` 相似。这项研究同时指出，棘皮动物中未见 V(D)J 重组。作者据此推断，连锁的 Rag1/Rag2 样基因在现生后口动物共同祖先中就已存在，当时承担其他功能，直到早期有颌脊椎动物出现后才专门用于适应性免疫。[S3] 2016 年 *Genes & Development* 的实验进一步说明，紫海胆的 RAG1-like 蛋白与 Transib 转座酶在和 RAG2 共表达时，依然有能力启动 V(D)J 重组。[S4]

效应分子和信号传导方面，紫海胆同样分化明显。`SpTransformer`（旧称 `Sp185/333`）家族在受到免疫挑战后表达上调，编码的蛋白会在免疫应答中直接与病原相互作用；已测序基因组里共有 4 个 `SpTrf` 基因簇、合计 17 个基因。[S5] 2017 年的一篇综述沿用了 `Sp185/333` 旧称，估计该家族约有 50 个成员，且个体间可能存在差异。[S10] 2024 年的功能实验测试了 6 个重组 SpTrf 蛋白，发现它们在三种吞噬细胞亚型上的表面结合模式不同，增强吞噬的效果也各有差异。[S7] 下游的信号衔接分子也并非全部保守：紫海胆有 5 个 `SpMyD88`，其中只有 `SpMyD88A` 和 `SpMyD88B` 能在哺乳动物细胞中推动 NF-κB 激活。[S6]

查阅近缘物种的文献时，必须把不同物种的实验结果严格分开。2024 年与 2026 年发表在 *Fish & Shellfish Immunology* 上的 Rel 与 TRAF3 研究，实验对象是同属的 *Strongylocentrotus intermedius*；2025 年发表在 *Immunology & Cell Biology* 上的幼体免疫研究，主要材料是同纲的 *Lytechinus pictus*。这些结论都不能直接算作紫海胆本种的事实。另外，紫海胆有没有经典树突状细胞或脾脏同源器官，现有摘要尚未给出结论，目前暂标 `[待确认]`。

---

## 演化时间坐标

紫海胆的演化坐标对应于 `埃迪卡拉纪（Ediacaran）`、`寒武纪（Cambrian）`、`奥陶纪（Ordovician）` 与 `第四纪（Quaternary）`。在本地 OneZoom 生命树中，叶节点 *Strongylocentrotus purpuratus*（OTT `564702`）以及对应的属、科、纲节点都没有年代标注（age 为 `None`）。可供参照的上级节点有门级 `Echinodermata`（OTT `451020`，age `509.0 Ma`，寒武纪）、`Eleutherozoa`（OTT `317277`，age `480.0 Ma`，奥陶纪）、`Deuterostomia`（OTT `147604`，age `550.0 Ma`，埃迪卡拉纪）和 `Metazoa`（OTT `691846`，age `650.0 Ma`）。紫海胆本身的精确物种级起源年代目前仍 `[待确认]`，现生个体延续至第四纪。

---

## 身体构造与关键表型

紫海胆只靠先天免疫系统抵御海洋病原，现有文献里没有它具备适应性免疫受体或淋巴细胞的本种证据。[S7] 它的基因组编码了庞大的先天识别受体库，包括 222 个 Toll 样受体、超过 200 个 NACHT-LRR 蛋白以及庞大的 SRCR 家族。[S2] 同时，基因组内保留了连锁基因对 `SpRag1L`/`SpRag2L`，在序列和排布上都与脊椎动物 `Rag1/Rag2` 相似，但棘皮动物中未见 V(D)J 重组。[S3]

效应分子和信号通路方面，`SpTransformer` 免疫效应家族在测序基因组中分布于 4 个基因簇、共含 17 个基因，重组 SpTrf 蛋白可以调节吞噬细胞的表面结合与吞噬活性。[S5][S7] 它的 MyD88 家族也出现了功能分化，5 个 `SpMyD88` 成员中只有 `SpMyD88A` 和 `SpMyD88B` 能在哺乳动物细胞中推动 NF-κB 激活。[S6] 基因组资源方面，目前已有 Scaffold 级参考组装 `Spur_5.0`（`GCF_000002235.5`，配对 `GCA_000002235.4`），总长 `921,840,143 bp`，但 NCBI Datasets 还没有返回染色体条数。[S8]

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Fish4641_-_Flickr_-_NOAA_Photo_Library.jpg/960px-Fish4641_-_Flickr_-_NOAA_Photo_Library.jpg" alt="紫海胆 Strongylocentrotus purpuratus 加州 Monterey 单只近景" width="100%" />
</p>
<p align="center"><sub>紫海胆（<em>Strongylocentrotus purpuratus</em>）加州 Monterey 单只近景：紫色棘刺与管足清楚。摄影：Dr. Dwayne Meadows, NOAA/NMFS/OPR.，<a href="https://commons.wikimedia.org/wiki/File:Fish4641_-_Flickr_-_NOAA_Photo_Library.jpg">Wikimedia Commons 文件页</a>，许可协议：Public domain。</sub></p>

---

## 演化对照组（比较遗传学选材核心）

```mermaid
graph LR
  A["焦点种 · 紫海胆<br/>Strongylocentrotus purpuratus (OTT 564702)<br/>先天免疫 · 222 TLR · SpRag1L/SpRag2L · SpTrf"]
  B["同属近缘 · 绿海胆<br/>Strongylocentrotus droebachiensis (OTT 43578)<br/>同属对照"]
  C["同属近缘 · 中间球海胆<br/>Strongylocentrotus intermedius (OTT 564715)<br/>2024/2026 先天免疫论文实验种"]
  D["同纲近缘 · 彩绘海胆<br/>Lytechinus pictus (OTT 561247)<br/>2025 幼体免疫对照种"]
  E["后口无脊椎对照 · 佛罗里达文昌鱼<br/>Branchiostoma floridae (OTT 176532)<br/>无淋巴细胞 · ProtoRAG"]
  F["无颌前免疫对照 · 海七鳃鳗<br/>Petromyzon marinus (OTT 227494)<br/>VLR 平行适应性免疫"]
  A ---|同属近缘| B
  A ---|同属文献拆种| C
  A ---|同纲幼体免疫对照| D
  A -.-|后口动物先天免疫基线| E
  A -.-|无脊椎先天 vs 无颌 VLR| F
```

| 角色 | 物种 | OTT | 选材对照逻辑 |
|---|---|---|---|
| 焦点种 | **紫海胆** *Strongylocentrotus purpuratus* | `564702` | 先天免疫受体大爆发、`SpRag1L/SpRag2L` 与 `SpTrf` 证据最完整；Scaffold 级参考基因组 |
| 近缘阴性对照 | **绿海胆** *Strongylocentrotus droebachiensis* | `43578` | 同属近缘，本地库俗名 green sea urchin |
| 近缘阴性对照 | **中间球海胆** *Strongylocentrotus intermedius* | `564715` | 同属；2024/2026 先天免疫论文实验种是本种，不能写成紫海胆事实 |
| 近缘阴性对照 | **彩绘海胆** *Lytechinus pictus* | `561247` | 同纲；2025 幼体免疫论文主材料，并与紫海胆幼体作对照 |
| 远缘比较对照 | **佛罗里达文昌鱼** *Branchiostoma floridae* | `176532` | 站内已有；后口动物、无脊椎对照，无淋巴细胞 |
| 远缘比较对照 | **海七鳃鳗** *Petromyzon marinus* | `227494` | 站内已有；后口动物有颌前免疫对照，使用 VLR |

同科的红海胆 *Mesocentrotus franciscanus*（OTT `564712`）在本地库中的接受名已从旧名 *Strongylocentrotus franciscanus* 迁出。半索动物 *Saccoglossus kowalevskii*（OTT `570370`）可以作为 `Ambulacraria` 分支内的对照，不过现有资料还没有收录该种的直接免疫文献摘录。

---

## 科研底账与选材评估

### 1. 基因组与实验就绪度

紫海胆目前已有 Scaffold 级参考基因组。在 NCBI Datasets 中，该 TaxID 对应的当前参考版本是 `GCF_000002235.5`（配对 GenBank 版本 `GCA_000002235.4`），组装名为 `Spur_5.0`，由 Baylor College of Medicine 于 `2019-09-06` 发布（BioProject `PRJNA10736`，BioSample `SAMN00829422`）。这一组装基于 PacBio Sequel 测序，取样自雄性精子 isolate `Spur 01`，总长 `921,840,143 bp`，Scaffold N50 为 `37,282,239`，Contig N50 为 `2,052,140`。配套的 NCBI Annotation Release 102（`2019-09-18`）共注释了 `33503` 个基因，其中蛋白编码基因 `27447` 个。Datasets 没有返回染色体数目，且该 TaxID 下目前只有这一组装对应的 GenBank 与 RefSeq 配对，共计 2 条 Scaffold 记录。[S8]

紫海胆的实验可及性较高（`high`）。早在 2006 年的基因组论文中，它就已经是发育生物学与系统生物学的模式种，针对先天免疫受体、RAG 样基因、`SpTrf` 及 MyD88 的功能实验也都已在本种中完成。不过，本体基因编辑流程目前尚未核实 `[待确认]`。

### 2. 已阐明的核心分子机制

2006 年的两项研究确立了紫海胆先天免疫的基本认识。*Science* 的基因组分析报告了其前所未见的先天识别受体复杂度，包括 222 个 Toll 样受体、超过 200 个 NACHT-LRR 蛋白以及庞大的 SRCR 家族。[S2] 同年，*PNAS* 鉴定出紧密连锁的 `SpRag1L`/`SpRag2L` 基因对，指出它们在序列和基因组组织上都与脊椎动物 `Rag1/Rag2` 相似，同时也确认棘皮动物中未见 V(D)J 重组。[S3] 2016 年的功能实验进一步证明，紫海胆 RAG1-like 蛋白与 Transib 转座酶在和 RAG2 共表达时能够启动 V(D)J 重组，说明它们仍保留着潜在的重组活性。[S4]

近年的研究进一步理清了下游效应分子和信号通路的分工。2021 年和 2024 年的研究先后表明，`SpTransformer` 家族在测序基因组中由 4 个基因簇、共 17 个基因组成，6 个重组 SpTrf 蛋白在三种吞噬细胞亚型上表现出不同的表面结合模式和吞噬增强效应。[S5][S7] 2023 年对信号衔接分子的测试显示，紫海胆 MyD88 家族中只有 `SpMyD88A` 与 `SpMyD88B` 两员能够在哺乳动物细胞中促进 NF-κB 激活。[S6]

### 3. 仍有待攻克的开放问题 `[推测]`

第一，需要回读 Rast 2006 的正文或补充材料，核实受体家族的精确计数 `[推测]`。目前从摘要只能核对到 222 个 TLR、超过 200 个 NACHT-LRR 和庞大的 SRCR 家族，`203 NLR` 与 `218 SRCR` 这两个精确计数仍 `[待确认]`。

第二，紫海胆是否存在经典树突状细胞或脾脏同源器官，现有摘要还没有答案 `[推测]`。后续可以用体腔细胞单细胞图谱对照护士鲨脾脏髓系 APC，并与文昌鱼吞噬细胞基线做跨物种比较。

### 4. 待核实事项

- Rast 等（2006）摘要写的是 222 个 Toll 样受体、超过 200 个 NACHT 结构域-富亮氨酸重复蛋白，以及一个很大的 SRCR 蛋白家族。摘要没有给出 203 个 NLR 或 218 个 SRCR 这两个精确计数。来源：Rast et al. 2006, Science, doi:10.1126/science.1134301。
- NCBI 参考组装 GCF_000002235.5（Spur_5.0）级别为 Scaffold，总长 921,840,143 bp，组装报告没有列出染色体数。来源：NCBI Assembly（https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/）。
- NCBI Datasets 目前只列出 Strongylocentrotus purpuratus 的 Spur_5.0，登录号 GCA_000002235.4 与 GCF_000002235.5，级别都是 Scaffold，当前没有染色体级更新组装。来源：NCBI Datasets genome taxon report。
- 本页引用的紫海胆文献讨论的是免疫受体基因和吞噬细胞亚型，没有报道经典树突状细胞或脾脏同源器官。来源：本页来源表 S1–S7。
- 本地 OneZoom 无 IUCN 记录。
- AnAge 记录的最大寿命为 50 年（样本来源：unknown；数据质量：questionable）。这是 AnAge 的最大寿命记录，不等于野外平均寿命，AnAge 也不提供世代时间。来源：AnAge（https://genomics.senescence.info/species/entry.php?species=Strongylocentrotus_purpuratus）。 AnAge 不提供世代时间，本页没有另找到可引用的世代时间数值。
- 2024/2026 *S. intermedius* 与 2025 *L. pictus* 论文结果不得写入本种事实。

---

## 一手文献与数据来源

| 编号 | 级别 | 来源 | 类型 | 核对要点 |
|---|---|---|---|---|
| `S1` | `1` | Sea Urchin Genome Sequencing Consortium (2006), *Science*, [doi:10.1126/science.1133609](https://doi.org/10.1126/science.1133609)（PMID `17095691`） | 同行评议论文 | 紫海胆基因组序列与分析；摘要写 814-megabase；脊索动物演化外群 |
| `S2` | `1` | Rast JP et al. (2006), *Science*, [doi:10.1126/science.1134301](https://doi.org/10.1126/science.1134301)（PMID `17095692`） | 同行评议论文 | 222 TLR；超过 200 个 NACHT-LRR；SRCR 大家族。`203/218` 精确计数 `[待确认]` |
| `S3` | `1` | Fugmann SD et al. (2006), *PNAS*, [doi:10.1073/pnas.0509720103](https://doi.org/10.1073/pnas.0509720103)（PMID `16505374`） | 同行评议论文 | `SpRag1L`/`SpRag2L`；棘皮动物未见 V(D)J 重组 |
| `S4` | `1` | Carmona LM et al. (2016), *Genes & Development*, [doi:10.1101/gad.278432.116](https://doi.org/10.1101/gad.278432.116)（PMID `27056670`） | 同行评议论文 | 紫海胆 RAG1-like 与 Transib 在共表达 RAG2 时可启动 V(D)J 重组 |
| `S5` | `1` | Barela Hudgell MA, Smith LC. (2021), *Frontiers in Immunology*, [doi:10.3389/fimmu.2021.744783](https://doi.org/10.3389/fimmu.2021.744783)（PMID `34867968`） | 同行评议论文 | 测序基因组 4 个 `SpTrf` 基因簇、共 17 个基因 |
| `S6` | `1` | Chou ST et al. (2023), *Developmental & Comparative Immunology*, [doi:10.1016/j.dci.2022.104580](https://doi.org/10.1016/j.dci.2022.104580)（PMID `36306972`） | 同行评议论文 | 5 个 `SpMyD88` 中仅 `SpMyD88A`/`SpMyD88B` 能推动 NF-κB |
| `S7` | `1` | Crow RS et al. (2024), *Frontiers in Immunology*, [doi:10.3389/fimmu.2024.1372904](https://doi.org/10.3389/fimmu.2024.1372904)（PMID `38742116`） | 同行评议论文 | 只靠先天免疫；6 个重组 SpTrf 在三种吞噬细胞亚型上功能不同 |
| `S8` | `1` | [NCBI Datasets v2 Genome API（TaxID 7668）](https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/7668/dataset_report) | 基因组数据库 | `GCF_000002235.5` / `Spur_5.0`，Scaffold，`921,840,143 bp`，`PRJNA10736` |
| `S9` | `1` | [OneZoom 生命树](https://www.onezoom.org/)（本地镜像只读核验）与 [GBIF `2278852`](https://www.gbif.org/species/2278852) | 分类与系统树数据库 | OTT `564702`（leaf `834226`）；本地库无 IUCN；`Echinodermata` `451020`（`509.0 Ma`） |
| `S10` | `1` | Smith LC, Lun CM. (2017), *Frontiers in Immunology*, [doi:10.3389/fimmu.2017.00725](https://doi.org/10.3389/fimmu.2017.00725)（PMID `28713368`） | 同行评议综述 | 家族旧称 `Sp185/333`；估计约 50 个成员，个体间可能不同 |
| `S11` | `1` | Crow RS et al. (2024), *Frontiers in Immunology*, [doi:10.3389/fimmu.2024.1496832](https://doi.org/10.3389/fimmu.2024.1496832)（PMID `39936151`） | 同行评议论文 | 重组 SpTrf 结合吞噬细胞并调节基因表达；PubMed 年 2024 |

### 图片版权与署名

- 主图：[File:Purple Sea Urchins (7622488604).jpg](https://commons.wikimedia.org/wiki/File:Purple_Sea_Urchins_(7622488604).jpg)，摄影：Ed Bierman from CA, usa，许可协议：[CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)。
- 配图：[File:Fish4641 - Flickr - NOAA Photo Library.jpg](https://commons.wikimedia.org/wiki/File:Fish4641_-_Flickr_-_NOAA_Photo_Library.jpg)，摄影：Dr. Dwayne Meadows, NOAA/NMFS/OPR.，许可协议：Public domain。
- 论文配图：Barela Hudgell MA, et al. (2021). [Sequence Diversity, Locus Structure, and Evolutionary History of the SpTransformer Genes in the Sea Urchin Genome](https://doi.org/10.3389/fimmu.2021.744783), Fig. 1. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。原图未改动。

---

<details>
<summary>结构化物种数据（41 键标准 JSON，供网页抽屉与图谱编译使用）</summary>

```json
{
  "schema_version": "02-2026-12-19",
  "species_id": "strongylocentrotus-purpuratus",
  "sci_name": "Strongylocentrotus purpuratus",
  "display_species": "Strongylocentrotus purpuratus",
  "common_zh": "紫海胆",
  "common_en": "Purple sea urchin",
  "kingdom_or_clade": "Animalia / Echinodermata / Echinoidea / Camarodonta / Strongylocentrotidae",
  "intake_type": "classic_solved",
  "synonyms": [],
  "ncbi_taxid": 7668,
  "oz_ott": 564702,
  "oz_name": "Strongylocentrotus purpuratus",
  "oz_table": "leaf",
  "oz_rank": "species",
  "oz_age_ma": null,
  "oz_note": "本地 OneZoom 生命树叶节点 OTT 564702（leaf 834226，本地库无 IUCN 记录）；属 Strongylocentrotus（564714）、科 Strongylocentrotidae（312575）、纲 Echinoidea（669472）age 均为 None。本地无 Camarodonta 节点。Echinodermata（451020）age 509.0；Eleutherozoa（317277）age 480.0；Deuterostomia（147604）age 550.0。",
  "origin_ma": null,
  "origin_kind": null,
  "origin_source": "S9",
  "origin_quote": "Echinodermata node 451020 age 509.0 Ma, Eleutherozoa node 317277 age 480.0 Ma, and Deuterostomia node 147604 age 550.0 Ma in local oz.sqlite; family, genus, and class ages are None; species-level origin of Strongylocentrotus purpuratus [待确认].",
  "earth_periods": [
    "ediacaran",
    "cambrian",
    "ordovician",
    "quaternary"
  ],
  "habitat_biome": "加州近海水下；本轮配图拍摄于 Ventura 与 Monterey。精确分布定量 [待确认]。",
  "iucn_status": "未评估 (IUCN 无记录)",
  "retrieved_on": "2026-12-23",
  "authors": [
    "grok-4.7-high"
  ],
  "hook_title": "后口动物无脊椎对照：只靠先天免疫，却把 Toll 样受体扩到 222 个，并保留连锁的 SpRag1L/SpRag2L；棘皮动物未见 V(D)J 重组",
  "documentary_story": "紫海胆是加州沿岸的紫色海胆，也是发育生物学的经典模式种。2006 年基因组论文把它写成脊索动物的演化外群。[S1] 它只靠先天免疫系统应付海洋病原。[S7] 同年另一篇 Science 论文写明，海胆先天免疫识别受体的复杂度前所未见：222 个 Toll 样受体、超过 200 个 NACHT 结构域–亮氨酸丰富重复蛋白，以及庞大的清道夫受体半胱氨酸丰富蛋白家族。[S2] 精确计数 203 NLR 与 218 SRCR 未出现在该文摘要中，目前待确认。紫海胆还有紧密连锁的 SpRag1L 与 SpRag2L，序列和基因组组织都与脊椎动物 Rag1、Rag2 相似；棘皮动物中未见 V(D)J 重组。[S3] 2016 年实验证明，紫海胆 RAG1-like 蛋白在与 RAG2 共表达时具有启动 V(D)J 重组的潜在能力。[S4] 免疫挑战后上调的 SpTransformer 家族，在测序基因组里有 4 个基因簇、共 17 个基因。[S5] 重组 SpTrf 蛋白能改变三种吞噬细胞亚型的表面结合与吞噬。[S7] 2024 与 2026 年若干先天免疫论文的实验种是同属中间球海胆，2025 年幼体免疫主材料是同纲彩绘海胆，这些结果不能写成紫海胆本种事实。",
  "earth_context": "本地 OneZoom 叶节点 Strongylocentrotus purpuratus（OTT 564702）无年代。属、科、纲 age 为 None。门 Echinodermata（OTT 451020）age 509.0 Ma，Eleutherozoa（OTT 317277）age 480.0 Ma，Deuterostomia（OTT 147604）age 550.0 Ma。物种级起源仍 [待确认]。现生个体存续至第四纪。[S9]",
  "life_history": {
    "lifespan": {
      "status": "pending",
      "value": null,
      "unit": "years",
      "note": "[待确认] 本轮真源笔记未给出紫海胆自然寿命定量值。",
      "source_id": "S1"
    },
    "generation_time": {
      "status": "pending",
      "value": null,
      "unit": "years",
      "note": "[待确认] 本轮真源笔记未给出本种精确世代时间。",
      "source_id": "S1"
    },
    "reproduction": "[待确认] 本轮真源笔记未给出紫海胆繁殖方式的定量描述。参考基因组样本为雄性精子。",
    "migration_or_dormancy": "[待确认] 本轮真源笔记未给出迁徙或休眠参数。",
    "diet_or_nutrition": "[待确认] 本轮真源笔记未给出本种食性定量描述。"
  },
  "extreme_traits": [
    {
      "trait_id": "strongylocentrotus_purpuratus_innate_receptor_expansion",
      "name_zh": "先天免疫识别受体大爆发",
      "name_en": "expanded innate immune recognition receptors",
      "description_zh": "相对当时已刻画的其他动物，海胆先天免疫识别受体复杂度前所未见：222 个 Toll 样受体、超过 200 个 NACHT-LRR 蛋白，以及庞大的 SRCR 家族。",
      "value": "222 Toll-like receptors; more than 200 NACHT-LRR proteins",
      "unit": "gene_family_count",
      "quant_status": "measured",
      "source_id": "S2",
      "problem_tags": [
        "immune_innovation"
      ]
    },
    {
      "trait_id": "strongylocentrotus_purpuratus_sprag_linked_no_vdj",
      "name_zh": "连锁 SpRag1L/SpRag2L 且未见 V(D)J 重组",
      "name_en": "linked SpRag1L/SpRag2L without echinoderm V(D)J recombination",
      "description_zh": "紫海胆紧密连锁的 SpRag1L 与 SpRag2L 在序列和基因组组织上与脊椎动物 Rag1/Rag2 相似；棘皮动物中未见 V(D)J 重组。",
      "value": "linked SpRag1L and SpRag2L; apparent absence of V(D)J recombination in echinoderms",
      "unit": "immune_gene_organization",
      "quant_status": "measured",
      "source_id": "S3",
      "problem_tags": [
        "immune_innovation"
      ]
    },
    {
      "trait_id": "strongylocentrotus_purpuratus_sptransformer_phagocytosis",
      "name_zh": "SpTransformer 免疫效应家族与吞噬细胞结合",
      "name_en": "SpTransformer effector family and phagocyte binding",
      "description_zh": "测序基因组有 4 个 SpTrf 基因簇、共 17 个基因；重组 SpTrf 蛋白在三种吞噬细胞亚型上表现不同的表面结合与吞噬增强。",
      "value": "4 SpTrf gene clusters, 17 genes",
      "unit": "gene_count",
      "quant_status": "measured",
      "source_id": "S5",
      "problem_tags": [
        "immune_innovation"
      ]
    }
  ],
  "anatomy_physiology": {
    "anatomy_zh": "棘皮动物海胆纲，具钙质壳与棘刺。本轮真源未给出经典树突状细胞或脾脏同源器官的本种组织学证据 [待确认]。",
    "physiology_zh": "只靠先天免疫。识别受体包括 222 个 TLR、超过 200 个 NACHT-LRR 与 SRCR 大家族。SpTransformer 蛋白在免疫挑战后上调并与病原相互作用；重组 SpTrf 可改变吞噬细胞结合与吞噬。5 个 SpMyD88 中仅 SpMyD88A 与 SpMyD88B 能在哺乳动物细胞中推动 NF-κB 激活。",
    "cost_zh": "没有适应性免疫受体系统。参考基因组仅为 Scaffold 级，染色体条数 Datasets 未返回。2006 年论文的 814 Mb 与当前 921840143 bp 组装不是同一版本。",
    "sources": [
      "S2",
      "S3",
      "S5",
      "S6",
      "S7"
    ]
  },
  "genome_profile": {
    "has_reference_genome": true,
    "assembly_accession": "GCF_000002235.5",
    "assembly_level": "Scaffold",
    "genome_size": {
      "status": "measured",
      "value": 921840143,
      "unit": "bp",
      "note": "NCBI Datasets 当前 reference GCF_000002235.5 / Spur_5.0，配对 GCA_000002235.4，Scaffold，Scaffold N50 37282239，Contig N50 2052140，BioProject PRJNA10736，Baylor College of Medicine，release 2019-09-06。2006 年 Science 摘要写 814-megabase，与当前组装不是同一版本。Datasets 未返回染色体数。",
      "source_id": "S8"
    },
    "chromosome_number": "[待确认]",
    "ploidy": "[待确认]",
    "sequencing_note": "Scaffold 级组装 Spur_5.0；测序技术 PacBio Sequel；注释 NCBI Annotation Release 102，基因总数 33503，蛋白编码 27447。样本为雄性精子 isolate Spur 01。本轮该 TaxID 仅见 Scaffold 记录。",
    "goat_url": null,
    "ncbi_datasets_url": "https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/7668/dataset_report",
    "sources": [
      "S1",
      "S8"
    ]
  },
  "experimental_tractability": {
    "lab_or_field": "lab",
    "generation_time_note": "[待确认] 本轮真源笔记未给出世代时间；基因组与先天免疫实验已在本种完成。",
    "sampling_difficulty": "low",
    "genetic_tools": "拥有参考基因组、先天免疫受体注释、SpTrf 重组蛋白与 MyD88 哺乳动物细胞功能实验。本体基因编辑流程本轮未核到 [待确认]。",
    "ethics_or_permit": "本地库无 IUCN 记录；海胆采样与饲养须遵循当地渔业与实验动物规范。",
    "overall_score": "high",
    "sources": [
      "S1",
      "S7",
      "S8"
    ]
  },
  "close_negative_controls": [
    {
      "sci_name": "Strongylocentrotus droebachiensis",
      "common_zh": "绿海胆",
      "oz_ott": 43578,
      "oz_name": "Strongylocentrotus droebachiensis",
      "oz_rank": "species",
      "oz_note": "本地库无 IUCN 记录",
      "relationship_zh": "同属近缘种。",
      "trait_absent_zh": "本轮未核到绿海胆 222 TLR 或 SpTrf 17 基因的本种逐字证据。",
      "difference_zh": "同属对照，本地库俗名 green sea urchin。",
      "why_close_zh": "同属近缘对照。",
      "source_id": "S9",
      "has_full_dossier": false
    },
    {
      "sci_name": "Strongylocentrotus intermedius",
      "common_zh": "中间球海胆",
      "oz_ott": 564715,
      "oz_name": "Strongylocentrotus intermedius",
      "oz_rank": "species",
      "oz_note": "本地库无 IUCN 记录",
      "relationship_zh": "同属近缘种。",
      "trait_absent_zh": "2024/2026 先天免疫论文实验种是本种，不能写成紫海胆事实。",
      "difference_zh": "Rel 与 TRAF3 论文主材料是中间球海胆；紫海胆 p65 仅作聚类对照。",
      "why_close_zh": "同属文献拆种对照。",
      "source_id": "S9",
      "has_full_dossier": false
    },
    {
      "sci_name": "Lytechinus pictus",
      "common_zh": "彩绘海胆",
      "oz_ott": 561247,
      "oz_name": "Lytechinus pictus",
      "oz_rank": "species",
      "oz_note": "本地库无 IUCN 记录",
      "relationship_zh": "同纲海胆，不同属。",
      "trait_absent_zh": "2025 幼体免疫论文主材料是本种，并与紫海胆幼体作对照。",
      "difference_zh": "同纲幼体免疫对照种。",
      "why_close_zh": "同纲近缘对照。",
      "source_id": "S9",
      "has_full_dossier": false
    }
  ],
  "distant_convergent_peers": [
    {
      "sci_name": "Branchiostoma floridae",
      "common_zh": "佛罗里达文昌鱼",
      "oz_ott": 176532,
      "oz_name": "Branchiostoma floridae",
      "oz_rank": "species",
      "oz_note": "本地库无 IUCN 记录",
      "relationship_zh": "后口动物头索类，与棘皮动物紫海胆为后口动物两大支中的远缘对照。",
      "shared_trait_zh": "都是后口无脊椎动物；文昌鱼无淋巴细胞，防御主要靠吞噬，紫海胆则把先天识别受体扩成大家族。",
      "independence_zh": "后口动物先天免疫基线对照。",
      "source_id": "S1",
      "has_full_dossier": true
    },
    {
      "sci_name": "Petromyzon marinus",
      "common_zh": "海七鳃鳗",
      "oz_ott": 227494,
      "oz_name": "Petromyzon marinus",
      "oz_rank": "species",
      "oz_note": "IUCN LC",
      "relationship_zh": "无颌脊椎动物，与无脊椎紫海胆在后口动物内部较早分岔。",
      "shared_trait_zh": "紫海胆只靠先天免疫并保留 Rag 样基因但未见 V(D)J 重组；海七鳃鳗用 VLR 平行演化出适应性免疫淋巴细胞。",
      "independence_zh": "先天免疫大爆发 vs 无颌 VLR 平行免疫。",
      "source_id": "S3",
      "has_full_dossier": true
    }
  ],
  "convergent_search_note": null,
  "solved_mechanisms": [
    {
      "mechanism_id": "strongylocentrotus-innate-receptor-complexity",
      "title_zh": "先天免疫识别受体复杂度前所未见",
      "genes_or_pathways": [
        "Toll-like receptors",
        "NACHT-LRR",
        "SRCR"
      ],
      "summary_zh": "紫海胆有 222 个 Toll 样受体、超过 200 个 NACHT-LRR 蛋白，以及庞大的 SRCR 家族。203 NLR 与 218 SRCR 精确计数待确认。",
      "evidence_type": "genome_annotation",
      "doi_or_url": "https://doi.org/10.1126/science.1134301",
      "source_id": "S2",
      "verbatim_quote": "These receptor genes include a vast repertoire of 222 Toll-like receptors, a superfamily of more than 200 NACHT domain-leucine-rich repeat proteins (similar to nucleotide-binding and oligomerization domain (NOD) and NALP proteins of vertebrates), and a large family of scavenger receptor cysteine-rich proteins."
    },
    {
      "mechanism_id": "strongylocentrotus-sprag-linked-no-vdj",
      "title_zh": "连锁 SpRag1L/SpRag2L，棘皮动物未见 V(D)J 重组",
      "genes_or_pathways": [
        "SpRag1L",
        "SpRag2L",
        "Rag1",
        "Rag2"
      ],
      "summary_zh": "紫海胆紧密连锁的 SpRag1L 与 SpRag2L 在序列和基因组组织上与脊椎动物 Rag1/Rag2 相似；棘皮动物中未见 V(D)J 重组。",
      "evidence_type": "gene_identification_and_genomic_organization",
      "doi_or_url": "https://doi.org/10.1073/pnas.0509720103",
      "source_id": "S3",
      "verbatim_quote": "In combination with the apparent absence of V(D)J recombination in echinoderms, this finding strongly suggests that linked Rag1- and Rag2-like genes were already present and functioning in a different capacity in the common ancestor of living deuterostomes, and that their specific role in the adaptive immune system was acquired much later in an early jawed vertebrate."
    },
    {
      "mechanism_id": "strongylocentrotus-sptrf-17-genes-phagocytosis",
      "title_zh": "SpTransformer 家族 17 个基因并调节吞噬细胞结合",
      "genes_or_pathways": [
        "SpTransformer",
        "SpTrf",
        "Sp185/333"
      ],
      "summary_zh": "测序基因组有 4 个 SpTrf 基因簇、共 17 个基因。重组 SpTrf 蛋白在三种吞噬细胞亚型上表现不同的表面结合与吞噬增强。",
      "evidence_type": "genome_annotation_and_phagocyte_binding_assay",
      "doi_or_url": "https://doi.org/10.3389/fimmu.2021.744783",
      "source_id": "S5",
      "verbatim_quote": "In the sequenced sea urchin genome, there are four SpTrf gene clusters for a total of 17 genes."
    }
  ],
  "open_genetic_puzzles": [
    {
      "puzzle_id": "strongylocentrotus-nlr-srcr-exact-counts",
      "question_zh": "[推测] Rast 2006 正文或补充材料里，NACHT-LRR 与 SRCR 的精确基因计数是否分别为 203 与 218？",
      "why_tractable_zh": "PubMed 摘要只核到 more than 200 NACHT-LRR 与 large family of SRCR。可回读 PMC3707132 正文与补充表，并与当前 Spur_5.0 注释重计。",
      "negative_ott": 564715,
      "convergent_ott": 176532,
      "problem_tags": [
        "immune_innovation"
      ]
    },
    {
      "puzzle_id": "strongylocentrotus-cdc-or-spleen-homolog",
      "question_zh": "[推测] 紫海胆是否存在经典树突状细胞，或与脊椎动物脾脏同源的免疫器官？",
      "why_tractable_zh": "本种已有 Scaffold 级基因组与吞噬细胞分型。可做体腔细胞单细胞图谱，并与护士鲨（OTT 400227）脾脏髓系 APC、文昌鱼（OTT 176532）吞噬细胞基线对照。",
      "negative_ott": 176532,
      "convergent_ott": 400227,
      "problem_tags": [
        "immune_innovation"
      ]
    }
  ],
  "problem_tags": [
    "immune_innovation"
  ],
  "sources": [
    {
      "id": "S1",
      "tier": 1,
      "citation": "Sea Urchin Genome Sequencing Consortium (2006). Science. PMID: 17095691. The 814-megabase genome of Strongylocentrotus purpuratus.",
      "url": "https://doi.org/10.1126/science.1133609"
    },
    {
      "id": "S2",
      "tier": 1,
      "citation": "Rast JP et al. (2006). Science. PMID: 17095692. 222 Toll-like receptors and more than 200 NACHT-LRR proteins. Exact 203 NLR / 218 SRCR counts [待确认].",
      "url": "https://doi.org/10.1126/science.1134301"
    },
    {
      "id": "S3",
      "tier": 1,
      "citation": "Fugmann SD et al. (2006). PNAS. PMID: 16505374. SpRag1L and SpRag2L; apparent absence of V(D)J recombination in echinoderms.",
      "url": "https://doi.org/10.1073/pnas.0509720103"
    },
    {
      "id": "S4",
      "tier": 1,
      "citation": "Carmona LM et al. (2016). Genes & Development. PMID: 27056670. Purple sea urchin RAG1-like can initiate V(D)J recombination when coexpressed with RAG2.",
      "url": "https://doi.org/10.1101/gad.278432.116"
    },
    {
      "id": "S5",
      "tier": 1,
      "citation": "Barela Hudgell MA, Smith LC. (2021). Frontiers in Immunology. PMID: 34867968. Four SpTrf gene clusters, 17 genes.",
      "url": "https://doi.org/10.3389/fimmu.2021.744783"
    },
    {
      "id": "S6",
      "tier": 1,
      "citation": "Chou ST et al. (2023). Developmental & Comparative Immunology. PMID: 36306972. Only SpMyD88A and SpMyD88B facilitate NF-κB activation in mammalian cell lines.",
      "url": "https://doi.org/10.1016/j.dci.2022.104580"
    },
    {
      "id": "S7",
      "tier": 1,
      "citation": "Crow RS et al. (2024). Frontiers in Immunology. PMID: 38742116. Relies solely on innate immunity; rSpTrf beads differ in phagocyte binding and phagocytosis.",
      "url": "https://doi.org/10.3389/fimmu.2024.1372904"
    },
    {
      "id": "S8",
      "tier": 1,
      "citation": "NCBI Datasets v2 Genome report for Strongylocentrotus purpuratus (TaxID 7668): GCF_000002235.5 (Spur_5.0, Scaffold, 921,840,143 bp, PRJNA10736).",
      "url": "https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/7668/dataset_report"
    },
    {
      "id": "S9",
      "tier": 1,
      "citation": "Local OneZoom oz.sqlite (leaf 834226, OTT 564702, no IUCN record; Echinodermata node 451020 age 509.0; Eleutherozoa 317277 age 480.0; Deuterostomia 147604 age 550.0) & GBIF Backbone usageKey 2278852.",
      "url": "https://www.gbif.org/species/2278852"
    },
    {
      "id": "S10",
      "tier": 1,
      "citation": "Smith LC, Lun CM. (2017). Frontiers in Immunology. PMID: 28713368. Former name Sp185/333; estimated about 50 members, possibly differing among individuals.",
      "url": "https://doi.org/10.3389/fimmu.2017.00725"
    },
    {
      "id": "S11",
      "tier": 1,
      "citation": "Crow RS et al. (2024). Frontiers in Immunology. PMID: 39936151. Recombinant SpTrf proteins bind phagocytes and modulate gene expression.",
      "url": "https://doi.org/10.3389/fimmu.2024.1496832"
    }
  ],
  "pending_notes": [
    "Rast 2006 的 203 NLR 与 218 SRCR 精确计数 [待确认]",
    "当前参考组装 Spur_5.0 染色体条数 [待确认]",
    "染色体级更新组装是否存在 [待确认]",
    "紫海胆是否存在经典树突状细胞或脾脏同源器官 [待确认]",
    "本地 OneZoom 无 IUCN 记录",
    "本种自然寿命与精确世代时间 [待确认]",
    "2024/2026 S. intermedius 与 2025 L. pictus 论文结果不得写入本种事实"
  ]
}
```

</details>
