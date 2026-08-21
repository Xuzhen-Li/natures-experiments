---
title: "EVO explorer text data — storm research"
tags: [evolution-novel, storm, onezoom, openstax]
created: 2026-08-20
updated: 2026-08-20
status: budding
audience: team
source_quality: A
---

# 摘要

探索页的文字导航要长，但长文不能靠模型记忆补字。[1][5] 本轮用 storm 多视角提问，只从 OpenStax Biology 2e、Understanding Evolution、EOL 条目、OneZoom 数据说明、ICS 官网与犹他遗传「为何研究鸽子」取证，把 `index.json` 里 18 个学名（外加植物/真菌/古菌路标）的介绍加厚到 80–220 汉字，并把来源从站点根 URL 换成章节页。[3][5][26]

背景：导读拼装已有纪解说时，类群介绍中位只有约 38 字，芯片导航会变成空壳。产品铁律仍是旗舰类群、不写 220 万叶、不整书粘贴。[24][25]

为何重要：读者点「蓝细菌」「智人」时，正文必须能回指教材句，而不是复述通识。[5][19]

主要争议：系统树在教材里包含灭绝后裔，OneZoom 现网却基本是现存梢；蓝细菌产氧年代、真核起源、现代人扩散路径，教材自己也标未定。[1][5][19][25]

## 产品该采什么、不该采什么

文字导航需要的是**可点的旗舰段落**，不是新的生命树拓扑。[3][24] OpenStax 把树写成假说，会随化石与分子数据改枝。[3] Understanding Evolution 把枝定义为共同祖先加全部后裔（含灭绝）。[1] OneZoom 的论文与数据页则写：完整树可视化的下一步才是灭绝种；主树大量依赖 Open Tree，高等级关系仍有问题。[24][25]

因此写入 `taxon_intros.json` 的句子只陈述教材已写明的特征与年代量级；探索页原有「只画现存后裔」继续作为站点一次说明，不在每条介绍里复制粘贴。[1][24]

不采：百度百科、未打开的论文 PDF、Gutenberg 全书粘贴、把 1859 年系统发育当现代树。[26]

## 地质时间权威

地质纪名与数值边界的权威是 ICS 国际年代地层表，官网发布图表与 2026/06 等修订新闻。[20][21][22] 本轮**没有**把 27 条 `detail_zh` 按新表重写——产品已有纪解说与厚导语；纪名链接只负责拨相机。若下一轮要对齐 Anisian / Olenekian / Wuchiapingian 的新数，应对照 chart 数据，而不是改散文口味。[22]

## Wave A 类群：检索到的可写事实

### 原核与氧化

原核是教材中的最早细胞生命；前约二十亿年大气缺氧；微生物席与叠层石是早期记录；蓝细菌（蓝绿藻）随后开始氧化大气。[5] 蓝细菌属于细菌域光合门类；真核叶绿体被写成蓝细菌后裔。[6][7] EOL 条目把蓝细菌记为产氧的光合细菌门。[23] 古菌与细菌同为原核域，由膜与 rRNA 差异划出；极端环境是教材举例，不是古菌的唯一定义。[4][5]

未检索到可写死的「产氧光合精确 Ma」——介绍里标不确定。[5]

### 真核、植物、真菌

真核细胞被写成远古原核群落后裔。[5] 古色素体类的质体来自蓝细菌内共生。[7] 动物与真菌同属后鞭毛生物。[12] 维管植物约在晚奥陶出现；泥盆纪末已有蕨、木贼与种子植物成林。[9] 开花植物化石约 1.25 亿年、中白垩急剧多样化，并与传粉昆虫同期。[10][11] 真菌更近动物；化石可到泥盆约 410 Ma，也有更早线索。[8]

### 动物到人

动物：异养、常运动、无细胞壁；五支单系包括刺胞与两侧对称动物。[12] 刺胞：两胚层、约 99% 海生，花虫纲与钵水母支。[13] 脊索动物五特征；四足类含四肢改作他用的后裔；羊膜卵四膜。[14][28] 恐龙陆地主宰约 150 Myr，白垩纪末大部分消失，鸟是兽脚类后裔。[15][17] 龟鳖：壳并入骨骼，最早约 240 Ma，现生约 325 种。[16] 有鳞类：蜥蜴与蛇，为现生非鸟爬行四支之一。[16][28] 哺乳：毛与乳腺，现生唯一合弓类；晚三叠起源、早侏罗化石。[18] 灵长类与人–黑猩猩约 6 Ma 分裂；智人是唯一种，古智人路径有争论。[19][28]

### 鸽子与选择

犹他遗传与国家地理教育页写：达尔文用家鸽品种证明人工选择，并作为自然选择类比；极不同品种仍可育，故同一物种。[26][27] 这是旁白科学句，不是把鸽房写进系统树当新叶。

## 矛盾分析

| 点 | 立场 A | 立场 B | 为何分歧 |
|----|--------|--------|----------|
| 树要不要画灭绝 | UE：枝=祖先+全部后裔含灭绝 [1] | OneZoom 现网：完整现存树，灭绝种是下一步 [25] | 产品选择现存引擎，文案必须说清，不能假装画了三叶虫死枝 |
| 蓝细菌何时产氧 | OpenStax：缺氧二十亿年后、简单光合之后至少十亿年 [5] | 分子钟/地质「微涌」更早或更碎 | 教材给的是教学时间表，不是单篇年代学论文 |
| 鸟是不是恐龙 | OpenStax 明确鸟在恐龙兽脚类内 [17] | 口语「恐龙灭绝了」 | 定义：非鸟恐龙 vs 恐龙总系 |
| 现代人起源 | 教材承认化石+基因仍争 [19] | 大众叙事一条走出非洲直线 | 证据类型不同 |
| ICS 数 | 官网持续改边界 [22] | 产品 `earth_state.json` 已冻结一版 | 表会动，散文不必每季重写 |

共识：三域教材框架 [3][4]；树是假说 [2][3]；旗舰介绍必须带章节 URL，禁止只写站名。

盲区：本轮未打开昆虫专章（OpenStax ecdysozoa URL 404）；未用 PubMed MCP（环境未挂载）；98 条非 Wave A 介绍仍短；27 纪解说未按 ICS 2026/06 重校。

## 参考来源

[1] Understanding phylogenies — https://evolution.berkeley.edu/evolution-101/the-history-of-life-looking-at-the-patterns/understanding-phylogenies/  
[2] The family tree — https://evolution.berkeley.edu/evolution-101/the-history-of-life-looking-at-the-patterns/the-family-tree/  
[3] OpenStax Biology 2e 20.1 — https://openstax.org/books/biology-2e/pages/20-1-organizing-life-on-earth  
[4] OpenStax 22 Introduction — https://openstax.org/books/biology-2e/pages/22-introduction  
[5] OpenStax 22.1 Prokaryotic Diversity — https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity  
[6] OpenStax 22.2 Bacteria and Archaea — https://openstax.org/books/biology-2e/pages/22-2-structure-of-prokaryotes-bacteria-and-archaea  
[7] OpenStax 23.3 Protists — https://openstax.org/books/biology-2e/pages/23-3-groups-of-protists  
[8] OpenStax 24.1 Fungi — https://openstax.org/books/biology-2e/pages/24-1-characteristics-of-fungi  
[9] OpenStax 25.1 Early Plant Life — https://openstax.org/books/biology-2e/pages/25-1-early-plant-life  
[10] OpenStax 26.1 Seed Plants — https://openstax.org/books/biology-2e/pages/26-1-evolution-of-seed-plants  
[11] OpenStax 26.4 Role of Seed Plants — https://openstax.org/books/biology-2e/pages/26-4-the-role-of-seed-plants  
[12] OpenStax 27.1 Animal Kingdom — https://openstax.org/books/biology-2e/pages/27-1-features-of-the-animal-kingdom  
[13] OpenStax 28.2 Cnidaria — https://openstax.org/books/biology-2e/pages/28-2-phylum-cnidaria  
[14] OpenStax 29.1 Chordates — https://openstax.org/books/biology-2e/pages/29-1-chordates  
[15] OpenStax 29 Introduction — https://openstax.org/books/biology-2e/pages/29-introduction  
[16] OpenStax 29.4 Reptiles — https://openstax.org/books/biology-2e/pages/29-4-reptiles  
[17] OpenStax 29.5 Birds — https://openstax.org/books/biology-2e/pages/29-5-birds  
[18] OpenStax 29.6 Mammals — https://openstax.org/books/biology-2e/pages/29-6-mammals  
[19] OpenStax 29.7 Primates — https://openstax.org/books/biology-2e/pages/29-7-the-evolution-of-primates  
[20] ICS home — https://stratigraphy.org/  
[21] ICS chart — https://stratigraphy.org/chart  
[22] ICS chart update 2026/06 — https://stratigraphy.org/news/156  
[23] EOL Cyanobacteria — https://eol.org/pages/3223  
[24] OneZoom data sources — https://www.onezoom.org/data_sources.html  
[25] Wong & Rosindell 2022 Methods Ecol Evol — https://besjournals.onlinelibrary.wiley.com/doi/10.1111/2041-210X.13766  
[26] Why Study Pigeons? — https://learn.genetics.utah.edu/content/pigeons/whypigeons/  
[27] National Geographic Education: Natural Selection — https://education.nationalgeographic.org/resource/natural-selection/  
[28] OpenStax 29 Chapter Summary — https://openstax.org/books/biology-2e/pages/29-chapter-summary  
[29] OneZoom home — https://www.onezoom.org/

（工具：WebSearch / WebFetch。nature-academic-search 的 PubMed MCP 本会话未挂载。）

## 自查报告

- **强论点：** 三域、蓝细菌氧化、羊膜卵、鸟在恐龙内、龟壳是骨骼、鸽为人工选择——均有教材或教学页原文。[5][14][16][17][26]
- **弱论点：** 昆虫专章未抓到（404）；石炭纪昆虫只留 uncertain；OneZoom「不含恐龙」来自论文展望句，不是 data_sources 正文。[25]
- **偏见：** 来源几乎全是英语通识教材 + UE，偏向北美课堂框架，缺少中文馆方页与综述 DOI。
- **错配风险：** 未把 ICS 2026/06 的阶段数字写进 intro（刻意）；勿把 OpenStax「至少十亿年后」读成精确 1.0 Ga。[5]
- **缺失：** 其余 ~80 条介绍仍短；纪解说未重校。
- **可靠性：** 7/10。够写旗舰介绍，不够当年代学权威。

⚠️ 本报告基于可检索的主流教材页综合而成，可能偏向课堂框架，遗漏非常规或前沿视角。

## 已写入产品

- [`vendor/OZtree/taxon_intros.json`](../vendor/OZtree/taxon_intros.json) v1.2.0：Wave A + 路标加厚
- 生成脚本 [`evo-novel/graph/web/data/fill_wave_a_intros.py`](../evo-novel/graph/web/data/fill_wave_a_intros.py)
- 检验 [`evo-novel/graph/web/data/test_wave_a_intros.py`](../evo-novel/graph/web/data/test_wave_a_intros.py)
