---
name: EVO story network v2
created: 2026-10-06
depends_on: .cursor/plans/evo-spine-first.md
---

# 网状叙事 v2：车道 × 纪网格

**English Summary:** Derive the story network from the clade spine tree and the 27-period timeline instead of hand-drawing it. 14 lanes (lineages) × periods = slots. Forks come from clade origins, crossings from shared Earth events, a dozen sourced lateral edges are hand-written. The primary path walks toward humans. Then rewrite the 1000-chapter outline onto the grid.

用户决定（2026-10-06）：14 条主干车道；读者沿车道前进、岔口选子车道、交汇事件可换道、主线默认走向人类；大纲按网格重排。

执行：Grok 4.7 干活；Opus 审核。每步 `audit_explore.py` PASS。

## 概念

- **车道 lane**：一条血脉。根类群（spine key）+ 父车道 + 站点（沿途 spine 类群）。
- **格子 slot**：(车道, 纪)。车道根类群起源所在纪起，到第四纪止。格子的锚点类群 = 该纪已存在的最深站点。
- **岔口 fork**：子车道根类群起源所在纪，父车道该格 → 子车道首格。
- **交汇 crossing**：共享地球事件（大氧化、雪球、寒武爆发、五次大灭绝、登陆）。该纪所有活着的车道格子相连。
- **横线 lateral**：手写科学连线，每条要有 URL + 原文引句，否则不收。
- **主线 primary**：一串格子，走向人类；线性章号 chNNN 沿主线编号。
- **章落位**：章的 `scene_ma` + `pov_clade` → 车道（pov_clade 所属车道）+ 纪 → 格子。

## 14 条车道（Opus 定稿，Grok 只算跨度）

| id | 名 | 根 | 父车道 | 站点 |
|---|---|---|---|---|
| L00 | 起源 | biota | — | biota |
| L01 | 细菌 | bacteria | L00 | cyanobacteria, proteobacteria, firmicutes, actinobacteria |
| L02 | 古菌 | euryarchaeota（archaea 无 OTT） | L00 | asgardarchaeota |
| L03 | 原生真核 | eukaryota | L00 | alveolata, dinoflagellata, ciliophora, apicomplexa, foraminifera, radiolaria, amoebozoa, oomycota, opisthokonta, choanoflagellata |
| L04 | 植物 | plantae | L03 | glaucophyta, rhodophyta, chlorophyta, viridiplantae, streptophyta, charophyta, embryophyta, bryophyta, lycopodiophyta, polypodiopsida, gymnospermae, pinophyta, ginkgoales, cycadales, angiospermae, monocots, eudicots |
| L05 | 真菌 | fungi | L03 | ascomycota, basidiomycota |
| L06 | 动物主干 | metazoa | L03 | porifera, ctenophora, cnidaria |
| L07 | 节肢 | arthropoda | L06 | chelicerata, myriapoda, crustacea, hexapoda, insecta, onychophora, tardigrada |
| L08 | 其他两侧对称 | mollusca | L06 | annelida, brachiopoda, bryozoa, platyhelminthes, rotifera, nematoda, echinodermata, hemichordata |
| L09 | 早期脊索与脊椎 | chordata | L06 | cephalochordata, tunicata, vertebrata |
| L10 | 软骨鱼 | chondrichthyes | L09 | — |
| L11 | 辐鳍鱼 | actinopterygii | L09 | osteichthyes |
| L12 | 肉鳍→四足→两栖 | sarcopterygii | L09 | tetrapoda, amphibia |
| L13 | 合弓→哺乳→人 | amniota | L12 | synapsida, mammalia, rodentia, chiroptera, carnivora, artiodactyla, cetacea, primates, hominidae, pan, homo, homo sapiens |
| L14 | 蜥形→恐龙→鸟 | sauropsida | L13 | reptilia, testudines, squamata, crocodylia, dinosauria, theropoda, aves, passeriformes, columba |

主线：L00 → L01（ch002–ch006）→ 内共生横线 → L03 → L06 → L09 → L12 → L13 到智人。

## N1 网结构（先做）

- 修总表：ctenophora 用 641212（1043126 是大蚊属）。
- `evo-novel/graph/web/data/build_story_network.py` → `story_network.json`：lanes、slots、forks、crossings、laterals、primary、已有章节落位。
- 横线候选：线粒体内共生 L01→L03；质体内共生 L01→L04；菌根 L05↔L04；开花植物与昆虫协同演化 L04↔L07；飞行趋同 L07/L14/L13。只收有 OpenStax / UCMP / Understanding Evolution 原文引句的。
- 设计文档 `research/fable5-story-network-v2.md`：取代 `fable5-network-tree-design.md` 的拓扑部分（旧文顶部加一行指向）。
- 单测：每格锚点已存在；岔口纪 = 子车道根起源纪；主线连续且时间单调；ch001–ch006 落在主线格子里。

## N2 大纲重排（N1 审过后）

- ch001–ch006 不动。ch007 起按主线格子顺序重排为 chNNN；支线车道章节编号 `nd-<lane>-NNN`。
- 每格配额按：纪时长、首现类群数、交汇事件数；总数约 900（主线 + 支线）。
- 他星卷、框架卷不进网格，作为末尾旁白卷保留。
- 旧大纲移到 `research/attic/outline-v1/`，新大纲按卷（时间带）分文件。
- 按卷分批交 Opus 审。

## 不做

- 不改 ch001–ch006 正文；不覆盖 `ch006-euk`（N2 时决定是否并入 L03 首格）。
- 不编造类群年代、OTT、出处。
