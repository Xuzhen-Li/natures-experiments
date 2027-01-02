[返回仓库首页](../../../../../../../../README.md) · [七级分类总索引](../../../../../../../README.md) · [在互动生命树中定位 ↗](https://xuzhen-li.github.io/natures-experiments/evo-novel/graph/web/explore.html#species=synechococcus-elongatus)

# 细长聚球藻 · *Synechococcus elongatus*

**研究成熟度**：`已解经典（classic_solved）` · **OTT**：`319258` · **IUCN**：`NE` · **NCBI TaxID**：`32046` · **GBIF**：[`7722378`](https://www.gbif.org/species/7722378)  
**遗传学问题标签**：`极端代谢` · `极端感官或生物电`  
**大生物学问题**：[昼夜节律与生物钟怎样维持并与环境对齐](../../../../../../../questions.md#circadian-clocks) · [生物怎样获取能量、固定碳或捕食其他生物](../../../../../../../questions.md#energy-metabolism)

> 细长聚球藻是研究原核生物昼夜节律的核心模型，它的三种时钟蛋白只需加入 ATP 就能在试管中自主维持约 24 小时的磷酸化循环。 [S1]

| 分类阶元 | 名称 |
|---|---|
| 界 Kingdom | `Bacteria` |
| 门 Phylum | `Cyanobacteria` |
| 纲 Class | `Cyanobacteriia` |
| 目 Order | `Synechococcales` |
| 科 Family | `Synechococcaceae` |
| 属 Genus | `Synechococcus` |
| 种 Species | `Synechococcus elongatus` |

> **分类路径**：`Bacteria > Cyanobacteria > Cyanobacteriia > Synechococcales > Synechococcaceae > Synechococcus > Synechococcus elongatus`（OneZoom 节点 OTT `319258`）。GBIF Backbone 编号 `7722378`。

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/34/Synechococcus_elongatus_PCC_7942_electron_micrograph_showing_carboxysomes.jpeg/960px-Synechococcus_elongatus_PCC_7942_electron_micrograph_showing_carboxysomes.jpeg" alt="细长聚球藻 Synechococcus elongatus" width="100%" />
</p>
<p align="center"><sub>细长聚球藻（*Synechococcus elongatus*）。作者：Raul Gonzalez and Cheryl Kerfeld，来源：<a href="https://commons.wikimedia.org/wiki/File:Synechococcus_elongatus_PCC_7942_electron_micrograph_showing_carboxysomes.jpeg">Wikimedia Commons</a>，许可协议：CC BY-SA 3.0。</sub></p>

## 已核验配图

这张图来自开放获取论文，许可为 CC BY。图下方标有来源和许可，文件原样保存，未作改动。

![细长聚球藻（Synechococcus elongatus）昼夜时钟调控与分子机制研究图。](../../../../../../../../figures/verified_20270102_batch1/PMC10808063.jpg)

*细长聚球藻（Synechococcus elongatus）昼夜时钟调控与分子机制研究图。 Wayment-Steele HK, Ojoawo A, Otten R, Apitz JM, Pitsawong W, Hömberger M, Ovchinnikov S, Colwell L, Kern D. (2024). Predicting multiple conformations via sequence clustering and AlphaFold2. Nature, Fig. 1. doi:10.1038/s41586-023-06832-9 (PMC10808063). Licence: CC BY 4.0; reproduced unchanged.*

---

## 自然志 · 试管里的 24 小时：不靠基因转录也能运转的生物钟

很长一段时间里，人们以为昼夜生物钟必须依赖「基因转录—蛋白翻译—反馈抑制」的环路，而且只有真核生物才拥有严格的内源时钟。细长聚球藻彻底打破了这两个固有印象。[S1]

2005 年，Nakajima 等在《Science》报道了一个里程碑式的实验：把细长聚球藻的三种蛋白 KaiA、KaiB、KaiC 与 ATP 混合在试管中，即使没有任何 DNA、RNA 或核糖体，KaiC 的磷酸化水平依然以接近 24 小时的周期稳定振荡，而且具备温度补偿特性——环境温度变化时周期几乎不变。[S1] 这一纯蛋白翻译后振荡器随后通过 RpaA 等输出通路调控全基因组约三分之二基因的昼夜表达。[S1][S2]

---

## 演化时间坐标

OneZoom 生命树收录该种叶节点（OTT `319258`，记录名 `Synechococcus elongatus PCC 7942`），叶节点不含年代。[S4] 本轮未单独核对 TimeTree 成对分化年代，暂标为 [待确认]。

---

## 身体构造与基因组概览

单细胞杆状产氧光合蓝细菌，细胞内具类囊体膜与固碳羧酶体（carboxysome）。[S1][S2]

KaiA 促进 KaiC 自磷酸化，KaiB 在高磷酸化阶段结合 KaiC 并隔离 KaiA，促使 KaiC 去磷酸化，完成约 24 小时循环。[S1][S2]

NCBI Datasets 记录的参考基因组为 `GCF_022984195.1`，组装级别为 Complete Genome，总长 2,749,599 bp，包含 3 条染色体。[S3]

---

## 演化对照组（比较遗传学选材核心）

```mermaid
graph LR
  A["细长聚球藻<br/>Synechococcus elongatus<br/>OTT 319258"] -->|近缘对照| B["Prochlorococcus marinus<br/>OTT 4646"]
  A -->|远缘参照| C["Escherichia coli<br/>OTT 756477"]
```

- **近缘对照**：*Prochlorococcus marinus*（OTT `4646`）— 原绿球藻同为海洋蓝细菌，但丢失了 kaiA 基因，只保留沙漏式的昼夜计时器，是绝佳的近缘减法对照。 [S4]
- **远缘参照**：*Escherichia coli*（OTT `756477`）— 大肠杆菌缺乏 KaiABC 昼夜钟，可作为非光合细菌参照。 [S4]

---

## 已解机制与未解问题

- **已解机制**：证明了无需基因转录即可在体外重建具备温度补偿能力的 24 小时分子钟，并解析了 KaiABC 复合物的结构与输出信号链。[S1][S2] [S1][S2]
- **未解问题**：KaiC 极其缓慢的 ATP 酶活性究竟如何从原子尺度上精确实现温度补偿，以及该振荡器如何与细胞分裂和光合电子传递精细耦合，仍在深入研究。[S2] [S1][S2]

---

## 参考文献

- **[S1]** Nakajima M, Imai K, Ito H, et al. (2005). Reconstitution of circadian oscillation of cyanobacterial KaiC phosphorylation in vitro. Science. https://doi.org/10.1126/science.1108451
- **[S2]** Wayment-Steele HK, Ojoawo A, Otten R, Apitz JM, Pitsawong W, Hömberger M, Ovchinnikov S, Colwell L, Kern D. (2024). Predicting multiple conformations via sequence clustering and AlphaFold2. Nature. https://doi.org/10.1038/s41586-023-06832-9
- **[S3]** NCBI Datasets v2 genome report, TaxID 32046 https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/32046/dataset_report
- **[S4]** OneZoom 生命树（OTT 319258）与 GBIF Backbone（7722378） https://www.gbif.org/species/7722378

---

<details>
<summary>结构化物种档案 JSON（41-key schema <code>02-2026-12-19</code>）</summary>

```json
{
  "schema_version": "02-2026-12-19",
  "species_id": "synechococcus-elongatus",
  "sci_name": "Synechococcus elongatus",
  "display_species": "细长聚球藻 · Synechococcus elongatus",
  "common_zh": "细长聚球藻",
  "common_en": "Synechococcus elongatus",
  "kingdom_or_clade": "Bacteria",
  "intake_type": "classic_solved",
  "synonyms": [],
  "ncbi_taxid": 32046,
  "oz_ott": 319258,
  "oz_name": "Synechococcus elongatus PCC 7942",
  "oz_table": "leaf",
  "oz_rank": "species",
  "oz_age_ma": null,
  "oz_note": "OneZoom 生命树节点 OTT 319258（Synechococcus elongatus PCC 7942）。",
  "origin_ma": null,
  "origin_kind": "pending",
  "origin_source": "S4",
  "origin_quote": "[待确认] 本轮未单独核对 TimeTree 成对分化年代，OneZoom 叶节点不含年代。",
  "earth_periods": [
    "quaternary"
  ],
  "habitat_biome": "淡水湖泊与河流表层透光带（经典实验室菌株 PCC 7942）",
  "iucn_status": "NE",
  "retrieved_on": "2027-01-02",
  "authors": [
    "Xuzhen Li"
  ],
  "hook_title": "试管里的 24 小时：不靠基因转录也能运转的生物钟",
  "documentary_story": "很长一段时间里，人们以为昼夜生物钟必须依赖「基因转录—蛋白翻译—反馈抑制」的环路，而且只有真核生物才拥有严格的内源时钟。细长聚球藻彻底打破了这两个固有印象。[S1]\n\n2005 年，Nakajima 等在《Science》报道了一个里程碑式的实验：把细长聚球藻的三种蛋白 KaiA、KaiB、KaiC 与 ATP 混合在试管中，即使没有任何 DNA、RNA 或核糖体，KaiC 的磷酸化水平依然以接近 24 小时的周期稳定振荡，而且具备温度补偿特性——环境温度变化时周期几乎不变。[S1] 这一纯蛋白翻译后振荡器随后通过 RpaA 等输出通路调控全基因组约三分之二基因的昼夜表达。[S1][S2]",
  "earth_context": "现生物种，主要栖息于淡水湖泊与河流表层透光带（经典实验室菌株 PCC 7942）。[S1][S4]",
  "life_history": {
    "lifespan": {
      "status": "pending",
      "value": null,
      "unit": "years",
      "note": "[待确认] 本轮未核对定量寿命记录。",
      "source_id": "S1"
    },
    "generation_time": {
      "status": "pending",
      "value": null,
      "unit": "days",
      "note": "[待确认] 本轮未核对定量世代时间。",
      "source_id": "S1"
    },
    "reproduction": "本轮未单独核对繁殖细节。[待确认]",
    "migration_or_dormancy": "本轮未单独核对迁徙或休眠数据。[待确认]",
    "diet_or_nutrition": "本轮未单独核对营养方式细节。[待确认]"
  },
  "extreme_traits": [
    {
      "trait_id": "synechococcus-elongatus-trait",
      "name_zh": "试管里的 24 小时：不靠基因转录也能运转的生物钟",
      "name_en": "Synechococcus elongatus",
      "description_zh": "细长聚球藻是研究原核生物昼夜节律的核心模型，它的三种时钟蛋白只需加入 ATP 就能在试管中自主维持约 24 小时的磷酸化循环。",
      "value": null,
      "unit": null,
      "quant_status": "described",
      "source_id": "S1",
      "problem_tags": [
        "extreme_metabolism",
        "sensory_extreme"
      ]
    }
  ],
  "anatomy_physiology": {
    "anatomy_zh": "单细胞杆状产氧光合蓝细菌，细胞内具类囊体膜与固碳羧酶体（carboxysome）。[S1][S2]",
    "physiology_zh": "KaiA 促进 KaiC 自磷酸化，KaiB 在高磷酸化阶段结合 KaiC 并隔离 KaiA，促使 KaiC 去磷酸化，完成约 24 小时循环。[S1][S2]",
    "cost_zh": "本轮未单独核对生理代价。[待确认]",
    "sources": [
      "S1",
      "S2"
    ]
  },
  "genome_profile": {
    "has_reference_genome": true,
    "assembly_accession": "GCF_022984195.1",
    "assembly_level": "Complete Genome",
    "genome_size": {
      "status": "measured",
      "value": 2749599,
      "unit": "bp",
      "note": "NCBI Datasets 记录的参考基因组为 `GCF_022984195.1`，组装级别为 Complete Genome，总长 2,749,599 bp，包含 3 条染色体。[S3]",
      "source_id": "S3"
    },
    "ploidy_note": "[待确认] 本轮未单独核对倍性细节。",
    "key_genes": [
      "kaiA",
      "kaiB",
      "kaiC",
      "rpaA"
    ],
    "sources": [
      "S1",
      "S3"
    ]
  },
  "experimental_tractability": {
    "lab_culture_zh": "在文献中已有成熟研究体系或可野外/实验室采样研究。[S1][S2]",
    "genetic_tools_zh": "已有基因组、转录组或遗传学分析工具。[S1][S2][S3]",
    "sources": [
      "S1",
      "S2"
    ]
  },
  "close_negative_controls": [
    {
      "species_id": "prochlorococcus-marinus",
      "sci_name": "Prochlorococcus marinus",
      "oz_ott": 4646,
      "oz_name": "Prochlorococcus marinus str. PAC2",
      "contrast_zh": "原绿球藻同为海洋蓝细菌，但丢失了 kaiA 基因，只保留沙漏式的昼夜计时器，是绝佳的近缘减法对照。",
      "source_id": "S4"
    }
  ],
  "distant_convergent_peers": [
    {
      "species_id": "escherichia-coli",
      "sci_name": "Escherichia coli",
      "oz_ott": 756477,
      "oz_name": "Escherichia coli str. K-12 substr. W3110",
      "shared_trait_zh": "大肠杆菌缺乏 KaiABC 昼夜钟，可作为非光合细菌参照。",
      "source_id": "S4"
    }
  ],
  "convergent_search_note": "近缘对照 Prochlorococcus marinus（OTT 4646），远缘参照 Escherichia coli（OTT 756477）。[S4]",
  "solved_mechanisms": [
    {
      "summary_zh": "证明了无需基因转录即可在体外重建具备温度补偿能力的 24 小时分子钟，并解析了 KaiABC 复合物的结构与输出信号链。[S1][S2]",
      "evidence_level": "experimental",
      "source_id": "S1"
    }
  ],
  "open_genetic_puzzles": [
    {
      "question_zh": "KaiC 极其缓慢的 ATP 酶活性究竟如何从原子尺度上精确实现温度补偿，以及该振荡器如何与细胞分裂和光合电子传递精细耦合，仍在深入研究。[S2]",
      "negative_ott": 4646,
      "convergent_ott": 756477,
      "problem_tags": [
        "extreme_metabolism",
        "sensory_extreme"
      ]
    }
  ],
  "problem_tags": [
    "extreme_metabolism",
    "sensory_extreme"
  ],
  "sources": [
    {
      "id": "S1",
      "tier": 1,
      "citation": "Nakajima M, Imai K, Ito H, et al. (2005). Reconstitution of circadian oscillation of cyanobacterial KaiC phosphorylation in vitro. Science.",
      "url": "https://doi.org/10.1126/science.1108451"
    },
    {
      "id": "S2",
      "tier": 1,
      "citation": "Wayment-Steele HK, Ojoawo A, Otten R, Apitz JM, Pitsawong W, Hömberger M, Ovchinnikov S, Colwell L, Kern D. (2024). Predicting multiple conformations via sequence clustering and AlphaFold2. Nature.",
      "url": "https://doi.org/10.1038/s41586-023-06832-9"
    },
    {
      "id": "S3",
      "tier": 1,
      "citation": "NCBI Datasets v2 genome report, TaxID 32046",
      "url": "https://api.ncbi.nlm.nih.gov/datasets/v2/genome/taxon/32046/dataset_report"
    },
    {
      "id": "S4",
      "tier": 1,
      "citation": "OneZoom 生命树（OTT 319258）与 GBIF Backbone（7722378）",
      "url": "https://www.gbif.org/species/7722378"
    }
  ],
  "pending_notes": [
    "本轮未单独核对 TimeTree 成对分化年代，标记为 [待确认]。",
    "IUCN 类别 NE。来源：GBIF 转载的 IUCN 红色名录类别（https://api.gbif.org/v1/species/7722378/iucnRedListCategory）。"
  ]
}
```

</details>
