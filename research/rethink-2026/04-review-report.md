# 04 · 独立只读审查报告（R3 / Worker F）

- 审查日期：2026-12-19
- 审查者：独立 Grok 4.7（Worker F）。未参与 `00`/`01`/`02`/`03` 与三份样板的写作。
- 范围：只读审查 `.cursor/plans/rethink-project.md`、`research/rethink-2026/` 既有交付物、三份样板，以及现网 `evo-novel/graph/web/` 只读对照。
- 本文件是本轮唯一写入。未改被审文档，未改 `evo-novel/`，未 git commit。

---

## 总评

**R4b Verdict（2026-12-19）：`PASS_WITH_NOTES`**  
**R4 Verdict（原文保留）：`REVISE`**  
**R3 Verdict（原文保留）：`REVISE`**

R4b 终审见文末「R4b 终审结果」。MF5 已关闭；MF1–MF8 全部关闭。仍留计划旧第三槽表述、本机旧审计 FAIL、M0 无真正 `understudied_experiment` 等备注。

三份样板的物种坐标、OTT、表层纪录片、对照、已解机制引文和 `[推测]` 分层，主体是扎实的。联网回源后，**没有发现幻觉论文**：长颈鹿 / 百岁兰 / 灯塔水母的机制引文都能在一手全文、摘要或数据库字段中找到；点名核验的 2025–2026 文献（Xu 2025、Sun 2026、Neale 2026、PMID 43166466、PMID 42408946、PMC13755914，以及 Hydra 2026）全部实存，题名、年份、DOI 与档案一致。

不能给 `PASS` 或 `PASS_WITH_NOTES` 的原因是：完成标准 2 要求 `01`/`02`/`03` 术语完全一致，但灯塔水母的 `intake_type`、入库完成定义、难题页「尚未深挖」栏规则互相打架；完成标准 4 / `02` §3.7.1 要求机制主张不得超出引文，样板里有多条主张写进了同篇论文的其他句子，却没有放进该条 `verbatim_quote`；完成标准 5 在本机实测为 `audit FAIL`。计划完成标准 6 写明：审查报告中无未关闭的 must-fix 才算通过。

| 类别 | 条数 |
|------|------|
| must-fix | **8** |
| should-fix / 去肥建议 | **14** |

---

## 完成标准核对（1–6）

### 1. 目录隔离 — **有条件通过（现网未改；工作区本就脏）**

本轮审查时：

```text
$ git status --short
 D AGENTS.md
 M README.md
?? .cursor/plans/rethink-project.md
?? .cursor/settings.json
?? .superpowers/
?? research/rethink-2026/

$ git status --short -- evo-novel README.md AGENTS.md
 D AGENTS.md
 M README.md

$ git diff --name-only
AGENTS.md
README.md
```

- `evo-novel/`：**无改动**。`git diff --name-only` 不含任何 `evo-novel/` 路径。
- `README.md`：有改动，但是 **2026-09-12** 的见闻条目，早于本轮 rethink。对话开始时的 git 快照已是 `M README.md`。
- `AGENTS.md`：工作区为删除状态。对话开始时的 git 快照已是 `D AGENTS.md`。本轮 rethink 交付物没有改它。
- 新增 rethink 文件目前只在 `.cursor/plans/rethink-project.md` 与 `research/rethink-2026/`。另有审查开始前已存在的 `?? .cursor/settings.json`、`?? .superpowers/`。

结论：本轮没有改现网。计划原文「`README.md`、`AGENTS.md` 均未被本轮改动」按字面核对时，这两份文件在工作区仍是脏的，脏状态来自本轮之前，不是 R1/R2 写入造成的。

### 2. 结构完整 — **未通过**

五类交付物均存在且非空：

```text
$ wc -l research/rethink-2026/*.md research/rethink-2026/pilots/*.md
     473 research/rethink-2026/00-oz-probe-and-pilots.md
     493 research/rethink-2026/01-product-and-architecture.md
    1139 research/rethink-2026/02-species-schema-and-workflow.md
     561 research/rethink-2026/03-explore-migration-plan.md
     911 research/rethink-2026/pilots/pilot-01-giraffe.md
    1098 research/rethink-2026/pilots/pilot-02-welwitschia.md
    1036 research/rethink-2026/pilots/pilot-03-turritopsis-dohrnii.md
```

计划交付物第 4 条仍写旧文件名 `pilot-01-animal-ruminant-or-giraffe.md` 等；实际文件是 `pilot-01-giraffe.md`、`pilot-02-welwitschia.md`、`pilot-03-turritopsis-dohrnii.md`。R2 证据行已改用实际文件名。这是计划自身的命名漂移，不单独构成样板缺失。

`01`/`02`/`03` **没有**做到术语完全一致。见 must-fix MF1、MF2、MF3。字段名本身大体已对齐到 `02`：`hook_title`、`documentary_story`、`earth_context`、`problem_tags`、`species_atlas`。`01` 已声明初稿 `regen_cancer` / 150–250 字作废。残留问题是完成定义、入库类型、难题分栏规则没有收口。

### 3. 双层与选材引擎落地 — **样板本体通过；跨文档类型未对齐**

三份样板都具备：

| 样板 | 表层 | 深层底账 | 近缘阴性 | 远缘趋同 | 已解机制 | 潜在问题 |
|------|------|----------|----------|----------|----------|----------|
| pilot-01 长颈鹿 | hook + 303 字故事 + 地球史 | 有 | Okapia 207426 | Struthio 647692 | 5 | 5，皆 `[推测]` 且 `speculation: true` |
| pilot-02 百岁兰 | hook + 372 字故事 + 地球史 | 有 | Gnetum 673440、Ephedra 332582 | Pinus 568647 | 8 | 4，皆 `[推测]` |
| pilot-03 灯塔水母 | hook + 315 字故事 + 地球史 | 有 | T. rubra 975495、T. nutricula 461175 | Hydra 111442、Mnemiopsis 161877 | 7 | 7，皆 `[推测]` |

用户要的「深化版动植物世界」+「深刻理解物种本身，为未来遗传学问题选材与找对照」，三份样板都做到了：先写怎么活，再写对照和未闭合问题。缺口见 should-fix：M0 没有一份真正的 `understudied_experiment`（公开比较基因组明显不足、且无基因组论文）样板。pilot-03 改标 `emerging_model` 有证据，但 `00`/`01`/计划仍把它写成冷门未深挖。

### 4. 零编造与可核验 — **OTT 与论文存在性通过；主张超出所存引文未通过**

- 样板引用的物种 / 对照 OTT 均在 `oz.sqlite` 命中，学名一致。明确写成 MISS 的编号（47948/47949/47950、207428、768687、975497）复查仍不存在，档案没有把它们写成命中。
- 20 条 `solved_mechanisms[]` 的 `verbatim_quote` 均能在对应一手文本中找到（允许空白 / 标签 / 标点归一）。
- 未发现凭记忆编造的 2025–2026 论文。
- 未通过点：若干 `claim_zh` 超出**该条所存**引文（MF5）；pilot-02 Markdown 与 JSON 的 M4 主张不一致（MF4）；pilot-01 S16、pilot-02 S20 的 JSON `doi_or_url` 指向 ICS 图表页，引文实际来自本地 `earth_state.json`（MF6）。

### 5. 现网审核不受影响 — **未通过（本机实测）**

```text
$ python3 evo-novel/graph/web/data/audit_explore.py
WARN Wave B unready intros: 45 (do not pad from memory)
FAIL .../test_clade_spine.py failed: ...
  File ".../test_clade_spine.py", line 101, in test_spine
    node = con.execute("SELECT row FROM node WHERE ott=?", (ott,)).fetchone()
sqlite3.OperationalError: disk I/O error
audit FAIL  1 fail / 1 warn
```

计划要求返回 `audit PASS  0 fail / 1 warn`。本机当前不是这个结果。

原因不是本轮改了现网：`evo-novel/` 无 diff。`test_clade_spine.py` 第 94 行仍是：

```python
con = sqlite3.connect(f"file:{SQLITE_PATH}?mode=ro", uri=True)
```

本机打开同一库：

```text
OPEN ?mode=ro FAIL OperationalError disk I/O error
OPEN ?immutable=1 OK 2228001
OPEN ?mode=ro&immutable=1 OK 2228001
```

`03` §3.4 仍写「切换前……现命令仍返回 `audit PASS  0 fail / 1 warn`」，没有记录本机现网审计已经因 WAL / `mode=ro` 失败。见 MF8。

### 6. 独立审查通过 — **未通过**

本报告列出未关闭 must-fix。按计划，须打回原工人返修后再审。

---

## 1. 跨文档一致性与 Schema 校验

环境：本机未安装 `jsonschema` 包。审查用内联 `python3`（无临时文件）按 `02` §3.9 做了必填键、类型、枚举、`additionalProperties: false`、嵌套必填子字段检查。

```text
earth_periods 27
pilot-01 keys=41 missing=[] extra=[] intake=classic_solved ott=768674 Giraffa camelopardalis leaf
  earth=['neogene','quaternary'] tags=4 story_cjk=303 earth_cjk=102 hook_cjk=15
  surface_[推测]=False puzzles=5 all_spec=True mechs=5 sources=17
pilot-02 keys=40 missing=[] extra=[] intake=classic_solved ott=47947 Welwitschia mirabilis leaf
  earth=['cretaceous','paleogene','neogene','quaternary'] tags=4 story_cjk=372
  surface_[推测]=False puzzles=4 all_spec=True mechs=8 sources=24
  has_convergent_search_note=False
pilot-03 keys=41 missing=[] extra=[] intake=emerging_model ott=566397 Turritopsis dohrnii leaf
  earth=['quaternary','cambrian'] tags=3 story_cjk=315
  surface_[推测]=False puzzles=7 all_spec=True mechs=7 sources=28
```

**pilot-02 为何是 40 键、另外两份是 41 键：** `02` 必填 33 键。可选键为 `common_en`、`convergent_search_note`、`iucn_status`、`ncbi_taxid`、`origin_quote`、`oz_note`、`pending_notes`、`synonyms`。pilot-01 / pilot-03 写了 `"convergent_search_note": null`；pilot-02 省略了这个可选键。33 + 7 = 40，33 + 8 = 41。这不是 Schema 违规。

其他自动检查：

- 三份 `earth_periods` 全部落在 `earth_state.json` 的 27 个纪 id 内。
- 三份 `problem_tags` 全部落在 18 个受控词内，数量 3–4，符合 1–5。
- `documentary_story` 汉字数 303 / 372 / 315，满足 300–500，也满足 V18 的 270–550。
- 表层三块均无 `[推测]`。pilot-01 / pilot-03 表层有 `[待确认]`，`01` 允许。
- 表层未出现基因符号堆砌。pilot-03 表层出现 `DNA`，这是普通名词，不是基因符号泄漏。
- 三份 JSON 均可解析，顶层无多余键。

跨文档矛盾见 must-fix。另有过期交叉引用，见 should-fix：`02` 第 110 行仍写「本文第 2.8 节」，实际词表在 §3.7.3；`02` §2 仍按「01 初稿别名 / 150–250 字」说话，而当前 `01` 已经改口。

---

## 2. `oz.sqlite` 全部 OTT 实测

打开方式：`file:vendor/OZtree/localdb/oz.sqlite?immutable=1`。

```text
leaf_count 2228001
node_count 2210000
```

### 2.1 样板与 01/03 引用、且声称存在的 OTT

| OTT | 表 | 库内名称 | 档案声称 | 结果 |
|-----|----|----------|----------|------|
| 768674 | leaf | Giraffa camelopardalis | 长颈鹿 | HIT |
| 207426 | leaf | Okapia johnstoni | 霍加狓阴性 | HIT |
| 647692 | leaf | Struthio camelus | 鸵鸟趋同 | HIT |
| 768685 | node | Giraffidae | age 6.475714 | HIT，age 匹配 |
| 47947 | leaf | Welwitschia mirabilis | 百岁兰 | HIT |
| 673440 | leaf | Gnetum montanum | 买麻藤阴性 | HIT |
| 332582 | leaf | Ephedra sinica | 麻黄对照 | HIT |
| 568647 | leaf | Pinus longaeva | 刺果松趋同 | HIT |
| 5422413 | node | Gnetidae | age null | HIT，age 匹配 |
| 673430 | node | Ephedra | age null | HIT |
| 566397 | leaf | Turritopsis dohrnii | 灯塔水母 | HIT |
| 975495 | leaf | Turritopsis rubra | 文献阴性 | HIT |
| 461175 | leaf | Turritopsis nutricula | 易混名对照 | HIT |
| 1085449 | leaf | Turritopsis lata | 拓扑姐妹，未当阴性 | HIT |
| 111442 | leaf | Hydra vulgaris | 水螅趋同 | HIT |
| 161877 | leaf | Mnemiopsis leidyi | 栉水母趋同 | HIT |
| 566398 | node | Turritopsis | age null | HIT |
| 641033 | node | Cnidaria | age 520.0 | HIT，age 匹配 |
| 641030 | node | Hydrozoa | age null | HIT |

### 2.2 档案明确写成 MISS 的编号

| OTT | 档案说法 | 复查 |
|-----|----------|------|
| 47948 / 47949 / 47950 | Welwitschia / Welwitschiaceae / Welwitschiales 本地库 MISS | 仍 MISS |
| 207428 | Okapia 属节点 MISS | 仍 MISS |
| 768687 | Giraffa 属节点 MISS | 仍 MISS |
| 975497 | `00` 写 Oceaniidae 无 node 行；pilot-03 写本地 sqlite 没有该 node | 仍 MISS |

### 2.3 档案引用的节点年代

| 节点 | 档案数字 | `node.row[3]` |
|------|----------|----------------|
| Giraffidae 768685 | 6.475714 | 6.475714 |
| Cetartiodactyla 622916 | 54.628458 | 54.628458 |
| Mammalia 244265 | 180.0 | 180.0 |
| Palaeognathae 81443 | 72.8 | 72.8 |
| Aves 81461 | 113.25 | 113.25 |
| Amniota 229560 | 320.0 | 320.0 |
| Cnidaria 641033 | 520.0 | 520.0 |
| Gnetidae / Turritopsis / Hydrozoa | null | null |

`01`/`03` 写 `clade_spine.json` 现 104 key、20 行 `ott: null`：实测 `len=104`，`null ott=20`。匹配。

`leaf` 无 age；物种样板 `oz_age_ma` 均为 null。匹配。

---

## 3. 一手文献与逐字引文

抓取通道：NCBI E-utilities XML（PubMed / PMC）、NCBI Datasets API、Europe PMC（本轮部分 503）、Nature/DOI（本轮部分 403）、AnAge、GBIF、WoRMS、COL、ITIS、iPlant、Dryad、OpenStax、本地 sqlite / `earth_state.json`。

引文核对规则：去标签、反转义、空白与常见破折号/引号归一后，句子必须出现在**该条声称读过的文本**中。DOI 解析页 403 或 Europe PMC 503 时，改用档案 Markdown 来源表已经给出的 PubMed/PMC efetch URL 回源。这不把「DOI 能解析」和「引文在开放文本里」混为一谈。

### 3.1 2025–2026 文献身份（防幻觉）

| 档案称呼 | 打开的记录 | 年 | DOI | 题名核对 | 结果 |
|----------|------------|----|-----|----------|------|
| Xu 2025 | PMC12665073 | 2025 | 10.1111/pbi.70290 | The Module WmABF1-1-WmMYB111 Manipulates the Leaf Senescence of Welwitschia… | 实存 |
| Sun 2026 | PMID 41533512 | 2026 | 10.1016/j.celrep.2025.116836 | Genomic divergence and sex-linked region of Welwitschia mirabilis revealed by whole-genome re-sequencing. | 实存 |
| Neale 2026 | PMID 41843762 | 2026 | 10.1093/g3journal/jkag064 | A reference genome sequence for the exceptionally long-lived Great Basin bristlecone pine, Pinus longaeva. | 实存 |
| Cell 2026 | PMID 43166466 | 2026 | 10.1016/j.cell.2026.10.048 | Genome reprogramming drives life cycle reversal and organismal rejuvenation. | 实存 |
| Zootaxa 2026 | PMID 42408946 | 2026 | 10.11646/zootaxa.5750.1.5 | The Identity of Turritopsis nutricula McCrady 1857 (Hydrozoa, Cnidaria). | 实存 |
| RSTB 2026 | PMC13755914 | 2026 | 10.1098/rstb.2026.0005 | Rejuvenation in invertebrates and their relevance for ageing biology | 实存 |
| Hydra 2026 | PMC13529943 | 2026 | 10.3389/fcell.2026.1893030 | Telomerase expression and activity in the immortal cnidarian Hydra | 实存 |

**结论：上述 2025–2026 文献全部真实，没有幻觉编号。**

附带：pilot-02 S24 使用 PMID 28309897。PubMed 题名是 1982 年 *Oecologia* 的 Welwitschia 气体交换论文，DOI `10.1007/BF00386713`。记录年字段出现 2019，是 PubMed 条目年，不是另造一篇 2019 论文。引文句在该摘要中。

### 3.2 机制引文

20/20 条 `solved_mechanisms[].verbatim_quote` 在回源文本中找到。pilot-03 有几条因 PMC XML 在斜体/上标周围插入空格，原始字符串不完全连续，归一化后连续。这不是假引文。

主张是否忠实，见第 4 节和 must-fix MF5。引文在，不等于中文主张没有把同篇其他句子并进来。

### 3.3 基因组与关键数据库字段（抽核）

本轮 NCBI Datasets 回读：

| 分类单元 | accession | assembly_level | 与档案 |
|----------|-----------|----------------|--------|
| Giraffa camelopardalis | GCA_017591445.1 | Chromosome | 一致 |
| Welwitschia mirabilis | GCA_051453625.1 | Scaffold | 一致；档案正确把它与 Wan 2021 染色体组装分开 |
| Turritopsis dohrnii | GCA_027922465.2 | Contig | 一致 |
| Okapia johnstoni | GCA_024291935.2 | Chromosome | 一致 |
| Gnetum montanum | GCA_015680685.1 | Scaffold | 一致 |
| Hydra vulgaris | GCF_037890685.1 | Complete Genome | 一致 |
| Turritopsis rubra | GCA_039566895.2 | Chromosome | 一致 |

AnAge 长颈鹿：`39.5 years (captivity)` 在页面中。pilot-02 S23 esummary `29192681` 对应 Iridian Genomes / Scaffold，档案没有把它写成 Wan 染色体组装。

---

## 4. 事实 vs `[推测]` vs `[待确认]`

通过的部分：

- 16 条 `open_genetic_puzzles[]` 的 `question_zh` 与 `recommended_strategy_zh` 均含 `[推测]`，且 `speculation: true`。
- 表层无 `[推测]`。
- 长颈鹿血压 mmHg、世代时间、灯塔水母实测寿命、*T. lata* 会不会逆转、百岁兰稳定转化等，大体标了 `[待确认]`。
- *T. rubra* 阴性身份有文献争论，pilot-03 写入待确认，没有把争议抹平。
- 鸵鸟作为长颈鹿远缘体型对照，`mechanism_similarity` 标 `unknown`。

未通过的部分：

- `02` §3.7.1：`claim_zh`「不得超出引文」。多条机制把同篇论文其他句子写进主张，但该条 `verbatim_quote` 没有覆盖。事实往往仍在论文里，所以这不是幻觉；按本项目自己的零编造审计规则，后来的审查者只看该条引文无法核对主张。见 MF5。
- pilot-02 Markdown M4 写了 DRM2，JSON 没写。DRM2 在 Wan 2021 正文，但不在该条引文里。见 MF4。
- `suggests` 被写成「显示」（pilot-02 M1）属于轻度语气升级。86 mya 本身在同篇另一句，补充引文已录。

---

## 5. 架构可行性与过度设计

### 5.1 一千行档案不可按原样扩到 M1

当前体量：

- `02`：1139 行，含完整 JSON Schema、V1–V25、逐步工作流。
- 三份样板：911 / 1098 / 1036 行；来源 17 / 24 / 28 条。
- `01` M1 目标是 20–30 个物种。若每份都按样板复制，仅档案就会到 2–3 万行，外加数百条需要人工回源的引文。

这会重蹈计划里写过的无底洞：先铺格子，再发现每一格都要写成完整作品。科学严谨和选材引擎并不需要每物种 8 条机制、20+ 来源、Markdown 与 JSON 全文双写。

建议改成两层，不降低核源标准：

**入库必填瘦核（建议 250–400 行 / 种）：**

1. 坐标：学名、OTT、`intake_type`、`earth_periods`、`problem_tags`
2. 表层三块：`hook_title`、`documentary_story` 300–500 字、`earth_context`
3. 底账最小集：寿命或 `[待确认]`、1–3 条极端性状、基因组快照（accession / 级别 / 是否参考）、实验可及性一句
4. 对照：至少 1 个近缘阴性；远缘趋同 1 条，或空数组 + 检索说明
5. 机制：1–3 条，每条主张 ⊆ 该条引文
6. 问题：2 条 `[推测]`，带阴性 OTT
7. 来源：只保留支撑上述事实的条目

**可选深附录（明星种 / 用户点名再写）：** 完整生活史表、额外对照、补充逐字句、长篇待确认清单、sqlite 原始输出粘贴。

M0 三份样板可以保留为「深附录示范」，但 `02` 必须写明：M1 默认交瘦核，不把 1000 行当成入库门槛。否则 20–30 种会在引文维护上先垮。

### 5.2 `03` 对现网代码的盘点

对照现网文件，`03` 对现状的描述基本准确：

- `explore.html` 五 Tab 仍是 导读 / 本纪 / 此类群 / 旁白 / 来源。
- `explore-shell.js` 的 `setTab` 仍写死 `["guide","period","taxon","aside","src"]`。
- `Promise.all` 仍请求 7 份数据：`earth_state.json`、`index.json`、`taxon_intros.json`、`period_blurbs_thick.json`、`clade_spine.json`、`outline_v2.json`、`story_network.json`。
- `audit_explore.py` `check_chrome` 仍要求「此类群」「旁白」；`run_tests` 仍跑 `test_clade_spine.py`。
- 本轮不改现网，与仓库现状一致。页面上还没有「物种 / 难题」Tab，这是预期，不是本轮漏改。

`03` 没写准的地方：

- 它要求未来脚本用 `immutable=1`，这是对的。
- 它仍把切换前审计写成应返回 PASS。本机现网 `test_clade_spine.py` / `build_clade_spine.py` 仍只用 `mode=ro`，当前审计已经 FAIL。
- `02` 第 300 行写「URI 必须是 `mode=ro`」，与同文件第 6、286 行推荐的 `mode=ro&immutable=1` 相反，也与本机实测相反。

### 5.3 是否满足用户核心愿望

满足的部分：三份样板都是「先把这种生物看懂」，再给对照和可追问的遗传学问题。长颈鹿的 FGFRL1 小鼠实验、百岁兰的叶盘 VIGS、灯塔水母的囊期转分化，都能让选材的人判断「这题已经挖到哪、对照找谁、基因组齐不齐」。

缺口：计划第三槽要的是「冷门或尚未被充分开发成经典模型」的示范。pilot-03 因 2022/2023 基因组论文改标 `emerging_model`，这个判断本身符合 `02` §1.3。缺的是文档没跟上，以及 M0 因此没有一份真正的 `understudied_experiment` 样板。对 M0 可以接受，前提是 `00`/`01`/`03` 改口，并在 M1 补一个无基因组论文的冷门种。现在就宣称三类样板已经齐，不成立。

---

## 6. 仓库隔离与现网安全

见完成标准 1 与 5。

- 现网代码与数据：本轮未改。
- 现网审计：本机失败，原因是既有 `mode=ro` / WAL，不是 rethink 写入。
- 本审查只新建本文件。

---

## Must-fix

只列真实错误、引文/主张越界、Schema 或完成定义冲突、跨文档矛盾。幻觉论文：无。

### MF1. 灯塔水母 `intake_type` 跨文档互相否定

- **文件 / 位置：**
  - `00-oz-probe-and-pilots.md` 第 201、366 行：仍写 `understudied_experiment`
  - `01-product-and-architecture.md` 第 62–66 行表：第三样板 `understudied_experiment`；全文检索不到 `emerging_model`
  - `03-explore-migration-plan.md` 第 178 行：尚未深挖栏只收 `intake_type = understudied_experiment`
  - `02` 第 1090 行 R2 清单仍写「冷门天然实验」
  - `pilots/pilot-03-turritopsis-dohrnii.md` 第 4、11、402 行：已改 `emerging_model`，并按 `02` §1.3 给了理由
- **问题：** 完成标准 2 要求术语完全一致。按 `01`/`00` 落地，第三样板会被标成未深挖；按 pilot-03 与 `02` §1.3，它是新兴模型。`01` 第 209 行又允许尚未深挖栏收入「机制尚未闭合的种」，`03` 第 178 行不允许。M0 若按 `03` 做页，尚未深挖栏会是空的。
- **修复：** 以 pilot-03 的证据判断为准，把 `00`/`01`/`03`/计划第三槽说明改成 `emerging_model`。同时改 `01` §3.3 与 `03` §2.3：尚未深挖栏只收 `understudied_experiment`；`emerging_model` 进「已有机制 / 机制未闭合」栏，或单列，禁止两份文档各写一套。若产品仍要展示「冷门天然实验」，M1 另补真正的 `understudied_experiment` 样板。

### MF2. `01` 声称完成定义与 `02` §1.4 相同，实际不同

- **文件 / 位置：** `01` 第 92 行「与 02 §1.4 相同」、第 296 行「与 02 §1.4 同义」；`02` 第 76–87 行。
- **问题：** `01` §1.5 / §5.1 要求表层 300–500 字、`distant_convergent_peers[]` 至少 1 条或空数组加检索说明。`02` §1.4 的六条入库定义没有这两项。执行的人按 `02` 可以交出没有远缘对照、故事字数不合格的档案，按 `01` 则不能入库。
- **修复：** 把 `02` §1.4 补成与 `01` §5.1 同一组条件，或改 `01` 删掉「相同/同义」并声明以哪一份为准。两份必须能逐条对上。

### MF3. `02` 工作流把 sqlite URI 写成必须 `mode=ro`

- **文件 / 位置：** `02-species-schema-and-workflow.md` 第 300 行：「URI 必须是 `mode=ro`。」
- **问题：** 同文件第 6、286 行推荐 `mode=ro&immutable=1`。本机 `?mode=ro` 实测 `disk I/O error`，`?immutable=1` 与 `?mode=ro&immutable=1` 成功。按第 300 行做，工人会打不开库。
- **修复：** 删掉「必须是 `mode=ro`」。统一写成：只读打开必须带 `immutable=1`，推荐 `file:<绝对路径>?mode=ro&immutable=1`。

### MF4. pilot-02 M4 的 Markdown 与 JSON 主张不一致

- **文件 / 位置：** `pilots/pilot-02-welwitschia.md` 第 286 行 Markdown `claim_zh` 含 DRM2；第 739 行 JSON `claim_zh` 不含 DRM2。`genes_or_pathways` 两边都是 `NRPD4, RDR2, DCL3`。
- **问题：** `02` §1.4 第 1 条要求 Markdown 与 JSON 字段一致。DRM2 出现在 Wan 2021 正文，但不在该条 `verbatim_quote` 中。
- **修复：** 两处改成同一句。若保留 DRM2，必须把含 DRM2 的原句补进该条或并列引文；否则 Markdown 删掉 DRM2，与 JSON 及现引文对齐。

### MF5. 机制 `claim_zh` 超出该条所存 `verbatim_quote`

`02` 第 477 行、第 1037 行和 `01` 第 208 行都要求主张不得超出引文。下列条目的中文主张含有该条引文没有的事实。这些事实多数能在**同一篇**开放全文的其他句子里找到，所以不是假论文；按本项目审计规则仍须返修。

| 条目 | 位置 | 引文覆盖到的内容 | 主张多写的内容 | 修复 |
|------|------|------------------|----------------|------|
| pilot-01 M1 | JSON 第 606–611 行；Markdown 第 225 行 | 小鼠高血压抗性与更高骨密度 | 7 个氨基酸替换、血管紧张素 II、该基因不足以解释颈伸长 | 把 Liu 2021 中对应原句补进该条或拆成多条机制；或把主张收缩到现引文 |
| pilot-01 M4 | JSON 第 639–644 行；Markdown 第 266 行 | 血小板激活与 COL1A2 / LYN / PLCB1 | 心肌细胞肾上腺素信号、近端小管碳酸氢盐回收、钙重吸收 | 同上，补引同篇原句或收缩主张 |
| pilot-02 M1 | JSON 第 706–711 行；Markdown 第 256 行 | `suggests` 百岁兰有、买麻藤无 WGD | 「显示」；加倍时间约 86 mya | 语气改回「作者提出/估计」；86 mya 另引同篇 dating 句 |
| pilot-02 M2 | JSON 第 717–722 行；Markdown 第 266 行 | 近 1–2 mya LTR 爆发 | 「基因组大部分由重复序列构成」 | 补引同篇 86.85% 句，或删去该半句 |
| pilot-02 M4 Markdown | 第 286 行 | NRPD4 / RDR2 / DCL3 | DRM2 | 与 MF4 一并改 |
| pilot-03 M4 | JSON 第 618–623 行；Markdown 第 226 行 | 本种 GLI3 加倍 | *T. rubra* 单拷贝；作者 suggest 干细胞机制加强 | 补引同篇 `T. rubra only exhibits a single GLI3 copy` 句 |
| pilot-03 M5 | JSON 第 629–634 行；Markdown 第 229 行 | 衰老/寿命、转座元件、DNA 修复与损伤 | 泛素相关过程 | 补引 GBE 正文 `ubiquitin-related processes` 句，或从主张删去泛素 |

数据库条（pilot-01 M5、pilot-03 M7）主张列出多个字段、引文只留一个字段，来源表里有更全字段。这降低可核性，列入 should-fix，不单列为假数据。

### MF6. JSON 来源 URL 与引文不是同一出处

- **文件 / 位置：**
  - pilot-01 JSON S16 第 879 行：`doi_or_url` = `https://stratigraphy.org/chart`，`verbatim_quote` 是 `earth_state.json` 新近纪中文句。Markdown 第 332 行写的是本地 `earth_state.json`。
  - pilot-02 JSON S20 第 1036 行：同样指向 ICS 图表页，引文是 `"id": "cretaceous"`。Markdown 第 403 行写的是 `earth_state.json`。
- **问题：** `02` 步骤 ⑥ 要求打开 `doi_or_url` 并在该页找到引文。ICS 图表页没有这句中文 blurb，也没有 `"id": "cretaceous"`。本地文件里有。Markdown 与 JSON 也不一致。
- **修复：** JSON `doi_or_url` 改为与 Markdown 相同的本地路径说明，或改引真正从 ICS 页读到的句子。禁止来源 URL 与引文分属两份材料。

### MF7. pilot-03 Markdown 机制条与 JSON 不是同文字段

- **文件 / 位置：** pilot-03 第 214–240 行 Markdown 机制叙述；JSON 第 583–660 行。
- **问题：** `02` §1.4 要求 Markdown 与 JSON 字段一致。抽查 JSON `claim_zh` 前 18 字，M1、M2、M4、M5、M6、M7 均未在 Markdown 正文原样出现。Markdown 把 2026 *Cell* 写成第 7 条，又另写数据库条；JSON 把 *Cell* 作为 M6、NCBI 作为 M7。人读层和机器层无法逐条对账。
- **修复：** 按 `02` 模板，Markdown 每条机制列出与 JSON 同值的 `claim_zh` / `verbatim_quote` / `evidence_level` / `source_id`。叙述可以保留，字段不能只在 JSON 里出现。

### MF8. 完成标准 5 本机未满足，且 `03` 未记录

- **文件 / 位置：** 计划完成标准 5；`03` 第 385 行；现网 `test_clade_spine.py` 第 94 行。
- **问题：** 本机 `audit_explore.py` 返回 `audit FAIL  1 fail / 1 warn`。失败点是现网测试仍用 `?mode=ro` 打开 sqlite。本轮按计划不得改现网，所以这不是 R1/R2 改坏了页面；但完成标准按命令输出核对，当前就是 FAIL。`03` 仍按 PASS 来写切换前状态。
- **修复：** 在 `03` 与计划里如实记录：本机现网审计因 WAL/`mode=ro` 失败；切换前若要恢复 PASS，必须另开一轮、经用户同意后改 `test_clade_spine.py` 与 `build_clade_spine.py` 的打开 URI。本轮审查不改这些文件。在用户接受「标准 5 因既有环境失败、与本轮交付无关」之前，不能把标准 5 勾成通过。

---

## Should-fix 与去肥建议

1. **`02` 第 110 行**写「本文第 2.8 节」的 `problem_tags`，实际在 §3.7.3。`02` 没有 2.8 节。
2. **`02` §2 与文末**仍按「01 还在用草案别名 / 150–250 字」来写。当前 `01` 已改用 02 字段名和 300–500 字。交叉表应改成「01 已对齐」，避免后人再改回去。
3. **`convergent_search_note` 改为必填可 null**，避免 40/41 键继续被误判为缺字段。
4. **引文去掉 HTML/XML 标签。** pilot-02 多条保存了 `<i>`、`<italic toggle="yes">`、`<sub>`。内容忠实，但后续自动审计会被标签绊住。保留可读逐字句，另注「源文件含斜体标签」。
5. **pilot-02 JSON 大量 `doi.org`。** 本轮 DOI 解析页多次 403，Markdown 来源表里的 PubMed/PMC URL 才能回源。JSON 应保存本次实际打开并读到引文的 URL。
6. **pilot-03 JSON S1–S3 依赖 Europe PMC fullTextXML。** 本轮该接口 503；NCBI PMC efetch 可打开且引文在。来源 URL 改用本次稳定读到的地址。
7. **pilot-03 `earth_periods` 现为 `["quaternary","cambrian"]`。** `02` 要求主辐射纪放第一项。正文已解释寒武纪只是刺胞动物冠群舞台。建议主舞台仍放第一项，或在 Schema 里允许「现存记录纪 + 门级舞台纪」并写明顺序规则。
8. **pilot-03 M1 `evidence_level: comparative_genomics`** 用于基因组长度资源句，偏高。更贴的是资源/数据库类标签。
9. **pilot-03 M6 仅凭 Cell 2026 摘要标 `experimental_causal`。** 档案已声明全文未读。在全文打开前，更稳妥的是单独证据级，或保持摘要级并禁止进入 `classic_solved`。
10. **数据库机制条把多个字段写进主张、引文只留一个字段。** 把来源表已有的 accession / level / length 一并放进该条 `verbatim_quote`。
11. **`01` 全文不出现 `emerging_model`。** 即使 MF1 修完第三样板标签，产品文档也要定义这一类在三条入口和难题页上怎么展示。
12. **M0 缺少真正的 `understudied_experiment`。** 可接受为 M0 缺口，但必须在计划里改口，并在 M1 补一个公开比较基因组明显不足的种。
13. **去肥：M1 默认瘦核，样板深附录不作为每物种门槛。** 见第 5.1 节。同时停止在每份档案粘贴大段 sqlite 原始输出；改由审查脚本回读。
14. **`03` 写清现网 sqlite 打开失败。** 未来 `build_species_atlas.py` / 审计必须 `immutable=1`；现网旧测试在用户同意前保持不动，但文档不能假装本机审计仍是 PASS。

---

## 引文核验总表

`resolved?`：记录或页面能打开，且身份与档案一致。  
`quote verbatim?`：逐字或仅空白/标签/标点归一后出现。  
`faithful?`：中文主张或来源用途没有超出该条引文、没有把相关写成因果。来源表行按「引文是否支撑其所列用途」判断。

### 机制条

| pilot | id | source | resolved? | quote verbatim? | faithful? | note |
|-------|----|--------|-----------|-----------------|-----------|------|
| p1 | M1 | Liu 2021 PMC7968835 / DOI 10.1126/sciadv.abe9459 | yes | yes | no | 引文在；主张超出该条引文，见 MF5 |
| p1 | M2 | 同上 | yes | yes | yes | 睡眠与 PER1/PER2/HCRT 句覆盖主张 |
| p1 | M3 | Agaba 2016 PMC4873664 | yes | yes | yes | 保留 suggesting 语气 |
| p1 | M4 | Liu 2021 | yes | yes | no | 引文只覆盖血小板通路，见 MF5 |
| p1 | M5 | NCBI Datasets giraffe | yes | yes | partial | 引文只有 assembly_level；主张还有长度与染色体数，来源表可回读 |
| p2 | M1 | Wan 2021 PMC8275611 | yes | yes | no | suggests 写成「显示」，并加入 86 mya |
| p2 | M2 | Wan 2021 | yes | yes | no | 引文只有 LTR 爆发，主张加入高重复基因组 |
| p2 | M3 | Wan 2021 | yes | yes | yes | CHH / TE 句覆盖主张 |
| p2 | M4 | Wan 2021 | yes | yes | partial | JSON 主张与引文对齐；Markdown 多写 DRM2 |
| p2 | M5 | Wan 2021 | yes | yes | yes | ARP/KNOX 句在；主张未把不定生长写成已证明因果 |
| p2 | M6 | Wan 2021 | yes | yes | yes | 11 copies 句覆盖主张 |
| p2 | M7 | Xu 2025 PMC12665073 | yes | yes | yes | VIGS 叶盘证据；主张未写成全株稳定转化。DOI 页本轮 403，PMC XML 回源成功 |
| p2 | M8 | NCBI Datasets Welwitschia | yes | yes | yes | Scaffold 与当前 NCBI 记录一致 |
| p3 | M1 | Hasegawa 2023 PMC9835754 | yes | yes | partial | 长度/N50 句在；「理解周期性返幼的资源」在同篇补充句，未进该条引文 |
| p3 | M2 | Pascual-Torner 2022 PMC9459311 | yes | yes | yes | 基因变异与扩增句覆盖主张 |
| p3 | M3 | 同上 | yes | yes | yes | 保留 points to / 提议语气 |
| p3 | M4 | 同上 | yes | yes | no | 引文只有本种 GLI3 加倍，主张加入 T. rubra 单拷贝 |
| p3 | M5 | Matsumoto/Pascual-Torner GBE 2021 PMC8480191 | yes | yes | no | 引文无泛素；正文有 ubiquitin-related processes |
| p3 | M6 | Cell 2026 PMID 43166466 | yes | yes | yes | 摘要句覆盖 RAS / PI3K/AKT；全文未开放，档案已声明 |
| p3 | M7 | NCBI Datasets Turritopsis | yes | yes | partial | 引文只有 accession；主张还有 Contig 与长度，来源表 S8 有这些字段 |

### 2025–2026 与关键抽核来源

| pilot | id | source | resolved? | quote verbatim? | faithful? | note |
|-------|----|--------|-----------|-----------------|-----------|------|
| p2 | S16 | Xu 2025 DOI 10.1111/pbi.70290 / PMC12665073 | yes | yes | yes | 论文实存；VIGS 句在 PMC XML |
| p2 | S17 | Sun 2026 PMID 41533512 | yes | yes | yes | 论文实存；XY / chr6 72.04–92.82 Mb 句在摘要 |
| p2 | S19 | Neale 2026 PMID 41843762 | yes | yes | yes | 论文实存；摘要未把 NLR/端粒写成已证实机制 |
| p2 | S18 | Pinus longaeva PMID 16608397 | yes | yes | yes | 4770 years old in 2005 句在 |
| p3 | S20 | Cell 2026 PMID 43166466 | yes | yes | yes | 论文实存；化学遗传学句在摘要 |
| p3 | S21 | Zootaxa 2026 PMID 42408946 | yes | yes | yes | 论文实存 |
| p3 | S15 | RSTB 2026 PMC13755914 | yes | yes | yes | 「without any noticeable limits」句在 |
| p3 | S16 | Hydra 2026 PMC13529943 | yes | yes | yes | 组织动态句在；XML 空白归一后匹配 |
| p2 | S24 | PMID 28309897 | yes | yes | yes | 1982 Oecologia 论文；PubMed 年字段不是另造文献 |

### 三份样板来源表

| pilot | id | source | resolved? | quote verbatim? | faithful? | note |
|-------|----|--------|-----------|-----------------|-----------|------|
| p1 | S1 | PMC7968835 Liu 2021 | yes | yes | yes | 高血压/骨密度句在 |
| p1 | S2 | PMC4873664 Agaba 2016 | yes | yes | yes | 霍加狓对照句在 |
| p1 | S3 | NCBI genome giraffe | yes | yes | yes | Chromosome |
| p1 | S4 | NCBI taxonomy giraffe | yes | yes | yes | tax_id 9894 |
| p1 | S5 | oz.sqlite | yes | yes | yes | 本地库 |
| p1 | S6 | AnAge giraffe | yes | yes | yes | 39.5 years (captivity) |
| p1 | S7 | PMC11139672 Gitau 2024 | yes | yes | yes | 特殊连字符归一后匹配 |
| p1 | S8 | PMC10339880 Deacon 2023 | yes | yes | yes | |
| p1 | S9 | PMC9584810 Winter 2022 | yes | yes | yes | 学名两侧 XML 空白，归一后匹配 |
| p1 | S10 | PMID 25969728 ostrich | yes | yes | yes | |
| p1 | S11 | GBIF vernacular | yes | yes | yes | 长颈鹿 |
| p1 | S12 | NCBI genome okapi | yes | yes | yes | GCA_024291935.2 Chromosome |
| p1 | S13 | NCBI taxonomy okapi | yes | yes | yes | |
| p1 | S14 | ChecklistBank | yes | yes | yes | |
| p1 | S15 | PMID 33731352 | yes | yes | yes | |
| p1 | S16 | JSON URL=ICS chart；引文=earth_state 新近纪 | partial | yes in earth_state, no on ICS page | no | MF6 |
| p1 | S17 | ITIS | yes | yes | yes | |
| p2 | S1 | Wan 2021 Nature/PMC8275611 | yes | yes | yes | |
| p2 | S2 | NCBI genome Welwitschia | yes | yes | yes | Scaffold |
| p2 | S3 | NCBI taxonomy Welwitschia | yes | yes | yes | |
| p2 | S4 | oz.sqlite | yes | yes | yes | |
| p2 | S5 | Jürgens 2021 PMC7840819 | yes | yes | yes | |
| p2 | S6 | BioProject 680422 | yes | yes | yes | |
| p2 | S7 | Dryad 10.5061/dryad.ht76hdrdr | yes | yes | yes | |
| p2 | S8 | OpenStax 26.2 | yes | yes | yes | |
| p2 | S9 | Wan 2018 Nat Plants | yes | yes | yes | 引文含 `<i>` 标签 |
| p2 | S10 | iPlant | yes | yes | yes | |
| p2 | S11 | ChecklistBank | yes | yes | yes | |
| p2 | S12 | Dilcher 2005；JSON 为 doi.org，Markdown 为 PMID 21646150 | yes via PubMed | yes | yes | DOI 页本轮 403 |
| p2 | S13 | Friedman 2015 PMID 25667083 | yes via PubMed | yes | yes | DOI 页本轮 403 |
| p2 | S14 | von Willert 2005 PMID 32689141 | yes via PubMed | yes | yes | DOI 页本轮 403 |
| p2 | S15 | PMID 34288504 | yes via PubMed | yes | yes | 引文保留 `&#xa0;`，与 PubMed XML 一致 |
| p2 | S16 | Xu 2025 | yes via PMC | yes | yes | DOI 页本轮 403 |
| p2 | S17 | Sun 2026 | yes via PubMed | yes | yes | DOI 页 200 但无摘要正文；PubMed XML 有引文 |
| p2 | S18 | PMID 16608397 | yes via PubMed | yes | yes | DOI 页本轮 403 |
| p2 | S19 | Neale 2026 | yes via PubMed | yes | yes | DOI 页本轮 403 |
| p2 | S20 | JSON URL=ICS chart；引文=earth_state `"id": "cretaceous"` | partial | yes in earth_state, no on ICS page | no | MF6 |
| p2 | S21 | PMC8575257 | yes | yes | yes | |
| p2 | S22 | NCBI genome Gnetum | yes | yes | yes | Scaffold |
| p2 | S23 | assembly esummary 29192681 | yes | yes | yes | Iridian Genomes |
| p2 | S24 | PMID 28309897 | yes | yes | yes | |
| p3 | S1 | PMC9835754；JSON 为 Europe PMC | yes via NCBI PMC | yes | yes | Europe PMC 本轮 503 |
| p3 | S2 | PMC9459311 | yes via NCBI PMC | yes | yes | Europe PMC 本轮 503 |
| p3 | S3 | PMC8480191 | yes via NCBI PMC | yes | yes | Europe PMC 本轮 503 |
| p3 | S4 | PMC6893190 | yes | yes | yes | |
| p3 | S5 | PMC10089194 Miglietta | yes | yes | yes | 争议句保留 |
| p3 | S6 | PMC10089189 | yes | yes | yes | XML 空白归一后匹配 |
| p3 | S7 | PMC10083558 | yes | yes | yes | |
| p3 | S8 | NCBI genome T. dohrnii | yes | yes | yes | |
| p3 | S9 | NCBI taxonomy T. dohrnii | yes | yes | yes | |
| p3 | S10 | oz.sqlite | yes | yes | yes | |
| p3 | S11 | WoRMS | yes | yes | yes | |
| p3 | S12 | COL | yes | yes | yes | |
| p3 | S13 | GBIF | yes | yes | yes | |
| p3 | S14 | PMC8205065 | yes | yes | yes | |
| p3 | S15 | PMC13755914 RSTB 2026 | yes | yes | yes | |
| p3 | S16 | PMC13529943 Hydra 2026 | yes | yes | yes | |
| p3 | S17 | PMC4479502 Hydra 2010 | yes | yes | yes | 上标数字被 XML 拆开，字母数字归一后匹配 |
| p3 | S18 | NCBI genome Hydra | yes | yes | yes | |
| p3 | S19 | NCBI genome T. rubra | yes | yes | yes | |
| p3 | S20 | PMID 43166466 | yes | yes | yes | |
| p3 | S21 | PMID 42408946 | yes | yes | yes | |
| p3 | S22 | PMC11551415 Mnemiopsis | yes | yes | yes | |
| p3 | S23 | PMID 17183464 | yes | yes | yes | |
| p3 | S24 | earth_state cambrian | yes | yes | yes | JSON 用了本地伪 URL，引文能在本地文件核对 |
| p3 | S25 | PMC12464823 | yes | yes | yes | |
| p3 | S26 | WoRMS Hydra | yes | yes | yes | |
| p3 | S27 | PMID 36519838 | yes | yes | yes | |
| p3 | S28 | PMID 36037356 | yes | yes | yes | |

来源表统计：69 条来源，引文都能在档案声称的实际读物中找到；其中 p1 S16、p2 S20 的 **JSON URL 指错了页面**。机制 20 条引文全部能回源；其中 7 条主张超出该条所存引文。

---

## 建议打回顺序

1. 先改 `00`/`01`/`02`/`03` 的 `intake_type`、完成定义、sqlite URI、难题分栏（MF1–MF3、MF8 的文档记录）。
2. 再改三份样板的主张/引文对齐、Markdown/JSON 同值、S16/S20 URL（MF4–MF7）。
3. 返修后由未参与返修的审查者只复核 must-fix，不重开已经通过的 OTT 与 2025–2026 身份核验，除非引文被改写。
4. 去肥和瘦核可以放在用户拍板后的 M1 规范里做，但 `02` 至少要先写明「样板是深附录示范，不是每物种行数门槛」，否则 M1 会按 1000 行复制。

本审查未改任何被审文件。

---

## R4 复核结果（2026-12-19）

- 复核日期：2026-12-19
- 复核者：独立 Grok 4.7（Worker F）。未参与 R4 返修写作。
- 范围：只复核 MF1–MF8。不重开 R3 已通过的 OTT 与 2025–2026 文献身份核验。上文 R3 原文全部保留。
- 本轮唯一写入：本文件。未改 `00`/`01`/`02`/`03`、三份样板、计划、`evo-novel/`、`README.md`、`AGENTS.md`。未 git commit。

### R4 Verdict

**`REVISE`**

MF1–MF4、MF6–MF8 已关闭。MF5 仍开放：pilot-02 M1、M2 的扩写 `verbatim_quote` 不是 Wan et al. 2021 PMC 全文里的逐字连续句。主张现在能被档案里保存的句子覆盖，但保存句本身经过截断、补句号和拼接，不满足「逐字引文」。

### MF1–MF8 状态

| 编号 | 状态 | 复核结论 |
|------|------|----------|
| MF1 | CLOSED | `00`/`01`/`02`/`03` 与三份样板均把 *T. dohrnii* 标为 `emerging_model`。`01` §3.3 与 `03` §2.3 三栏规则一致：灯塔水母进 `emerging_model` 栏；第三栏只收 `understudied_experiment`；M0 第三栏可空。 |
| MF2 | CLOSED | `01` §1.5、`01` §5.1、`02` §1.4 六条入库定义逐字相同。 |
| MF3 | CLOSED | `02` 已删「URI 必须是 `mode=ro`」。全文只读打开统一要求带 `immutable=1`，推荐 `?mode=ro&immutable=1`。`02` §1.5 写明 M1 默认瘦核约 250–400 行，M0 样板是深附录示范。 |
| MF4 | CLOSED | pilot-02 全文检索不到 `DRM2`。M4 Markdown 与 JSON 的 `claim_zh` / `verbatim_quote` 同值，主张只含 NRPD4、RDR2、DCL3。 |
| MF5 | OPEN | p1 M1/M4/M5、p3 M4/M5/M7 扩写引文经 NCBI 回源通过，且 `claim_zh` ⊆ 该条引文。p2 M1/M2 主张 ⊆ 档案内存句，但存句不是 PMC8275611 逐字原文。 |
| MF6 | CLOSED | pilot-01 JSON S16、pilot-02 JSON S20 的 `doi_or_url` 均为 `evo-novel/graph/web/data/earth_state.json`。对应引文能在该本地文件中找到。 |
| MF7 | CLOSED | 三份样板 Markdown 与 JSON 机制条 `claim_zh`、`verbatim_quote` 按 M1–M5 / M1–M8 / M1–M7 逐条同值。 |
| MF8 | CLOSED | `03` §3.4 如实记录本机 `audit FAIL  1 fail / 1 warn`，原因是既有 `test_clade_spine.py` 仍用 `?mode=ro`，与本轮 rethink 文档无关；并要求新建脚本使用 `?mode=ro&immutable=1`。本轮按计划不改现网。 |

### MF1–MF3 文档核对

- `00` 第 201、366、442、448 行：灯塔水母 `emerging_model`。第 429 行保留的是 GBE 原文引文 `heavily understudied`，不是入库类型。
- `01` 第 7、66、68、322、496 行：第三样板 `emerging_model`。
- `02` R2 清单与文末决定：Pilot 03 = `emerging_model`；真正的 `understudied_experiment` 放到 M1。
- `03` 第 7、325、423 行：灯塔水母 `emerging_model`；若写成 `understudied_experiment` 即 FAIL。
- pilot-03 文首、判定段、JSON：`emerging_model`。
- `01` §3.3 与 `03` §2.3 前两栏句子相同。第三栏 `03` 多一句「`.badge.warn` 只用于这一栏」；`01` §3.4 已写难题「未深挖」用现有 `.badge.warn`。分栏归属没有第二套规则。
- `01` §1.5 六条 = `01` §5.1 六条 = `02` §1.4 六条，脚本比对为 True。
- `02` 第 6、91–107、180、302、316、1007、1093、1141 行：sqlite URI 均要求 `immutable=1`。全文无「URI 必须是 `mode=ro`」。

### MF4–MF7 样板核对

三份 JSON 均能被 `json.loads` 解析；顶层键均为 41，键名集合相同；含必填 `convergent_search_note`（值为 `null`）。机制条与来源条的引文字段中，原始 XML/HTML 标签为 0。

| 样板 | 顶层键 | intake_type | 机制条 | Markdown/JSON `claim_zh`+`verbatim_quote` |
|------|--------|-------------|--------|------------------------------------------|
| pilot-01 | 41 | `classic_solved` | M1–M5 | 5/5 同值 |
| pilot-02 | 41 | `classic_solved` | M1–M8 | 8/8 同值 |
| pilot-03 | 41 | `emerging_model` | M1–M7 | 7/7 同值 |

S16 / S20：

- pilot-01 JSON S16 `doi_or_url` = `evo-novel/graph/web/data/earth_state.json`；引文「新近纪草原与开阔生境扩张……」在该文件中。
- pilot-02 JSON S20 `doi_or_url` = `evo-novel/graph/web/data/earth_state.json`；引文 `"id": "cretaceous"` 在该文件中。

### 扩写引文现场回源

比对规则：NCBI PMC XML 去标签、HTML 反转义、空白折叠；PMC 斜体/下标造成的 `K S`、标点前空格按原文可读句归一。归一后仍须是来源中的连续字符串。主张按中文事实是否被该条英文引文覆盖核对。

| 条目 | 来源 | 连续逐字 | 主张 ⊆ 引文 | 结果 |
|------|------|----------|-------------|------|
| p1 M1 | PMC7968835 efetch XML，2026-12-19 HTTP 200 | 是 | 是（7 个替换、小鼠高血压抵抗与更高骨密度） | 通过 |
| p1 M4 | PMC7968835 | 是 | 是（血小板激活、心肌细胞肾上腺素信号、近端小管碳酸氢盐回收、钙重吸收、`may reduce the pressure gradient`） | 通过 |
| p1 M5 | NCBI Datasets `taxon/Giraffa camelopardalis/dataset_report` HTTP 200 | 五个紧凑字段均在 API 正文 | 是（GCA_017591445.1 / reference genome / Chromosome / 2441480433 / 15） | 通过 |
| p2 M1 | PMC8275611 HTTP 200 | **否** | 档案内存句覆盖 WGD、买麻藤无、约 86 mya | **失败** |
| p2 M2 | PMC8275611 | **否** | 档案内存句覆盖 86.85%、LTR、1–2 mya | **失败** |
| p3 M4 | PMC9459311 HTTP 200 | 是 | 是（GLI3 加倍、*T. rubra* 单拷贝、suggest 干细胞机制加强） | 通过 |
| p3 M5 | PMC8480191 HTTP 200 | 是 | 是（含 Ubiquitin-related processes） | 通过 |
| p3 M7 | NCBI Datasets `taxon/Turritopsis dohrnii/dataset_report` HTTP 200 | 四个紧凑字段均在 API 正文 | 是（GCA_027922465.2 / Contig / reference genome / 435923997） | 通过 |

p2 M1 档案存句：

> The distribution of synonymous substitutions per synonymous site (KS) for all paralogous genes in the genomes of Welwitschia and Gnetum, as well as for paralogous genes in collinear or syntenic regions, suggests an ancient whole-genome duplication (WGD) event for Welwitschia, but not Gnetum. Absolute dating of the WGD in Welwitschia suggests that the WGD event occurred ~86 mya with a 90% confidence interval (CI) giving a range of 78–96 mya

PMC8275611 原文对应处：

- 第一句在 `not Gnetum` 之后是 ` (Fig. 2a, b, Supplementary Fig. 3).`，档案把括号删掉并补了句号。
- 下一句原文是 `In Welwitschia, there is a signature peak...`。dating 句在后文，与第一句不相邻。档案把两句拼成一段。
- dating 句在 `78–96 mya` 之后原文还有 ` (Supplementary Fig. 4).`

p2 M2 档案存句：

> The majority (86.85%) of the genome of Welwitschia consists of repetitive elements. The most abundant repeats in Welwitschia are long terminal repeat-retrotransposons (LTR-RTs), which comprise 55.26% of the genome. Estimates of sequence divergence times between adjacent 5′ and 3′ LTRs of the same retrotransposon suggest that there was a burst of LTR-RT activity within the last 1–2 mya

PMC8275611 原文对应处：

- 第一句在 `repetitive elements` 之后是 ` that are distributed over all chromosomes, with no indication from the density ...`，档案截成 `repetitive elements.`
- 第二句在 `55.26% of the genome` 之后是 ` (Supplementary Table 4).`，档案截成 `55.26% of the genome.`
- 第三句在 `1–2 mya` 之后原文还有 ` (Fig. 2d), dominated by both autonomous and non-autonomous LTRs...`

修复要求：每条 `verbatim_quote` 改回 PMC 连续原句。不相邻的句子拆成同条多段引文，或拆成两条机制。禁止删括号、补句号、拼接后再当作逐字引文。主张继续 ⊆ 实际存入的原句。

### MF8 与现网实测

2026-12-19 本机重跑：

```text
$ python3 evo-novel/graph/web/data/audit_explore.py
WARN Wave B unready intros: 45 (do not pad from memory)
FAIL .../test_clade_spine.py failed: ...
sqlite3.OperationalError: disk I/O error
audit FAIL  1 fail / 1 warn
```

`evo-novel/graph/web/data/test_clade_spine.py` 第 94、222 行仍是 `?mode=ro`。`build_clade_spine.py` 第 678 行同样仍是 `?mode=ro`。`03` §3.4 第 393–409 行与文末第 5 条已按这次输出书写，并写明新建 `build_species_atlas.py` 与物种审计必须用 `?mode=ro&immutable=1`。计划完成标准 5 仍写旧审计应返回 PASS；该条是否改口由用户决定。本复核按 R4 指定项，把 MF8 记为文档已关闭。

### 目录隔离

`git status --short`：

```text
 D AGENTS.md
 M README.md
?? .cursor/plans/rethink-project.md
?? .cursor/settings.json
?? .superpowers/
?? research/rethink-2026/
```

`git diff --stat -- evo-novel` 为空。`evo-novel/` 无本轮改动。`README.md` 的 diff 仍是 2026-09-12 见闻一条；`AGENTS.md` 仍是进入本轮前已删除的工作区状态。这两处与 rethink 交付无关，本复核未改它们。

### 仍留给用户的事项

1. **MF5 未关。** 只需改 pilot-02 M1、M2 的 `verbatim_quote`（Markdown 与 JSON 一起改），改回 Wan 2021 PMC 连续原句。
2. **计划文件仍是旧第三槽表述。** `.cursor/plans/rethink-project.md` 第 15、48、54、101 行仍写 `pilot-03-understudied-candidate.md` / 「冷门未深挖」。R4 指定复核文件不含计划；`00`/`01`/`02`/`03` 与样板已改口。计划要不要改，由用户决定。本复核未改计划。
3. **现网旧审计仍是 FAIL。** 修复 `test_clade_spine.py` / `build_clade_spine.py` 的 URI 须另开一轮并经用户同意。
4. **M0 仍没有真正的 `understudied_experiment` 样板。** `00`/`01`/`02`/`03` 已写明放到 M1 再补。
5. NCBI 数据库条引文是紧凑 JSON 字段，字段值与本次 Datasets API 正文一致。

本复核未改任何被审文件。

---

## R4b 终审结果

- 终审日期：2026-12-19
- 范围：只核 `pilot-02-welwitschia.md` 的 M1、M2，以及 `git diff --name-only -- evo-novel/ README.md`。上文 R3、R4 原文保留。
- 本轮唯一写入：本文件。未改样板或其他交付物。未 git commit。

### MF5

**CLOSED**

2026-12-19 现场打开 `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8275611&retmode=xml`，HTTP 200。比对：HTML 反转义、去 XML 标签、空白折叠、`K S`→`KS`、en-dash 归一。

| 条目 | `quote_norm in fulltext_norm` | `claim_zh` 是否被该连续引文支撑 | Markdown == JSON |
|------|-------------------------------|----------------------------------|------------------|
| M1 | 是 | 是。主张只写同义替换分布提示百岁兰有古代 WGD、小叶买麻藤没有；引文含 `suggests`、`WGD`、`not Gnetum` | 是 |
| M2 | 是。PMC 原文为 `LTRs<sup>…18…</sup>`，去标签后与存句 `LTRs18` 连续 | 是。主张只写相邻 LTR 分歧时间估计提示近 1–2 mya 有 LTR-RT 爆发；引文含对应英文句 | 是 |

M1 存句已恢复原文括号 `(Fig. 2a, b, Supplementary Fig. 3)`，不再拼接 dating 句。M2 存句已恢复原文至 `(Fig. 2e, Supplementary Table 5)`，不再截成自补句号的短句。86 mya、86.85%、55.26% 仍出现在档案其他有来源的位置，不再塞进这两条机制主张。

同文件其余核对：JSON 可解析；顶层 41 键；机制条 Markdown/JSON 的 `claim_zh` 与 `verbatim_quote` 8/8 同值；引文字段原始 XML 标签 0。

### git 隔离

```text
$ git diff --name-only -- evo-novel/ README.md
README.md
```

`git diff --name-only -- evo-novel/` 为空。`README.md` 的 diff 仍是进入本轮前已有的 2026-09-12 见闻一条，不是这次 M1/M2 返修写入。`AGENTS.md` 仍是进入本轮前已删除的工作区状态。

### 最终总评

**`PASS_WITH_NOTES`**

MF1–MF8 全部关闭。不给无备注 `PASS`，因为下面几条仍在，且都不构成本轮 must-fix：

1. `.cursor/plans/rethink-project.md` 第 15、48、54、101 行仍写第三槽「冷门未深挖」。`00`/`01`/`02`/`03` 与样板已改口为灯塔水母 `emerging_model`。
2. 本机 `audit_explore.py` 仍因现网 `test_clade_spine.py` 的 `?mode=ro` 返回 FAIL。`03` §3.4 已记录。修复须另开一轮并经用户同意。
3. M0 仍没有真正的 `understudied_experiment` 样板；文档已写明放到 M1 再补。
4. `README.md` 工作区仍有上述既有 diff。

本终审未改任何被审文件。

---

## R5 终审结果（pilot-04 澳洲棘蜥）

- 终审日期：2026-12-19
- 审查者：独立 Grok 4.7（Worker F）。未参与 pilot-04 写作。
- 范围：只读审查 `research/rethink-2026/pilots/pilot-04-moloch-horridus.md`（1001 行）。对照 `02-species-schema-and-workflow.md`、本地 `oz.sqlite`、`earth_state.json`，并现场打开 NCBI / PubMed / PMC / GBIF / ITIS / COL / AnAge。
- 本轮唯一写入：本文件文末本节。未改 pilot-04，未改其他交付物，未 git commit。上文 R3 / R4 / R4b 原文保留。

### Verdict

**`PASS_WITH_NOTES`**

无 must-fix。Schema、OTT、基因组空白、对照组装数字、28 条来源主引文与 68 条补充引文均能回源。不给无备注 `PASS`，因为还有标签贴合、对照 JSON 缩写、难题第 4 条 `convergent_ott` 未写入 Markdown 等 should-fix。

### Must-fix

无。

### 已核对通过的硬项

**Schema。** JSON 可解析；顶层正好 41 键，与 `02` §3.9 / V26 一致；无多余键。`intake_type = understudied_experiment`；`solved_mechanisms = []`，并写明未检索到可引用机制论文。`open_genetic_puzzles` 6 条，均含 `[推测]` 且 `speculation: true`。`problem_tags = ["desiccation_tolerance"]`，属于 18 词表。`earth_periods = ["neogene","quaternary","paleogene"]`，三项都在 `earth_state.json` 的 27 纪 id 中。Schema 字段名是 `earth_periods`，档案没有、也不该另造 `earth_history_coordinate` / `period_id`。90 Ma 落入白垩纪（145.0–66.0），43.0 Ma 落入古近纪（66.0–23.03）。

**表层。** `hook_title`、`documentary_story`、`earth_context` 与 JSON 同文。去掉 `[S#]` 后，纪录片正文汉字 356，落在 300–500。表层三块无 `[推测]`。寿命、世代、宿主基因组大小等未核数字标了 `[待确认]`。

**`oz.sqlite`（`?mode=ro&immutable=1`）。** 下列 leaf 均命中且学名一致：

| ott | 学名 |
|-----|------|
| 116307 | Moloch horridus |
| 913382 | Pogona vitticeps |
| 968168 | Phrynosoma cornutum |
| 671419 | Phrynosoma platyrhinos |
| 4124863 | Phrynocephalus arabicus |
| 913427 | Chlamydosaurus kingii |

属节点 `Moloch` MISS。`Agamidae` 101200、`Pogona` 58620 存在，age 为 null。`116307` 的 vern = Thorny Devil，iucn = LC。

**NCBI Datasets，2026-12-19。**

- taxid 52198 genome `dataset_report` 返回 `{}`。taxonomy 为 `Moloch horridus`。
- *Pogona vitticeps* `GCA_051106095.1` / `GCF_051106095.1`：`Chromosome`，`reference genome`，长度 1752814424，scaffold N50 266210064，染色体 18，组装名 `PviZW2.1`。同种另有染色体数 16 的组装，档案已并列，未合成一个核型。
- *Phrynosoma platyrhinos* `GCA_020142125.1`：`Chromosome`，`reference genome`，长度 1901839624，scaffold N50 273212747，染色体 17，组装名 `MUOH_PhPlat_1.1`。
- *Phrynosoma cornutum* 与 *Phrynocephalus arabicus* 基因组报告均为 `{}`。
- *Chlamydosaurus kingii* `GCA_054924195.1` 为 Scaffold；BioSample `geo_loc_name` 含 `Puerto Rico`。档案未把它列入合格阴性。

**文献身份。** 16 条 NCBI 文献 URL 均 HTTP 200。题名、年份、DOI 与来源表一致，包括 2025 Gigascience 须蜥基因组（PMC12360841）、2026 飞蜥科系统发育（PMC13445634）、2026 PNAS 沙漠角蜥土壤集水（PMC13320694）。PubMed `"Moloch horridus"` 7 条、`AND genome` 1 条，与档案检索记录相同。未发现幻觉论文。

**引文。** JSON 主引文 16 条 PMC/PubMed 句全部 `quote_norm in fulltext_norm`。Markdown 补充逐字句 68 条全部命中。引文字段原始 XML 标签 0。S3 / S5 / S16 的 Europe PMC 记录为非开放全文，档案只引摘要。关键数字 3.19%、59%、0.22%、2.16 y、9.2 mm、186 µm、90 Ma、43.0 Ma、14–41 MYA 均能在对应摘要或全文中找到。S5 摘要写明 *P. vitticeps* `extensive prey processing`，表层「反复加工猎物」有摘要依据。

**范围。** `git diff --name-only -- evo-novel/` 为空。

### Should-fix

1. **`desiccation_tolerance` 只是最接近的受控标签。** `02` §3.7.3 把该标签写成「失水后仍能存活或复苏」。本档证据是干旱区皮肤毛细集水，不是复苏实验。档案已说明不另造标签。词表若要覆盖集水，需先改 `02`。
2. **未挂 `appendage_innovation` 是恰当排除。** 该标签问的是角、鳍改肢、特殊附肢。棘刺是皮肤附属结构，档案第 252 行的排除理由成立。`longevity`、`extreme_metabolism` 因原始寿命论文和代谢率未读到而未挂，也可接受。
3. **对照 JSON 是 Markdown 的缩写，不是逐字同文。** 例如 Pogona 的 `relationship_zh` / `trait_absent_zh` / `difference_zh`，以及三条远缘对照的部分字段。hook、story、earth_context、OTT、6 条 puzzle 问句与策略、28 条来源主引文已同值。M0 长颈鹿样板也有同类缩写。若坚持 `02` §1.4 第 1 条「字段一致」，应把 JSON 对照字段补成与 Markdown 同文。
4. **难题第 4 条 JSON `convergent_ott = 671419`，Markdown 问句未写该对照。** 其余 5 条 puzzle 的 Markdown / JSON 问句与策略一致。
5. **hook「不喝水洼」比正文更满。** S1 写 apparently unable to drink directly；S3 摘要把 puddles 列为可能水源，并写站在水中可灌满毛细系统后再饮水。正文已收回到「作者写成不能直接饮水」。
6. **PMID 37099636 写成「与本种无关」过满。** 题名是饥饿调节胶囊；摘要以 Moloch 皮肤输水为仿生灵感。它仍不是本种基因组或机制论文。
7. **本档 1001 行，是深附录。** `02` §1.5 规定 M1 默认瘦核约 250–400 行。本次任务要的是完整深档，不因此判 FAIL。
8. S14 / S17 / S27 的 `doi_or_url` 是本地路径，不是 `http` 或 `10.` 开头。与 M0 样板处理本地库 / `earth_state.json` 的方式相同。

### 入库类型

按本次打开的证据，`understudied_experiment` 成立：表型有公开描述；NCBI 无宿主组装；已读开放论文停在形态、输水测量和取食运动学；近缘阴性 *Pogona vitticeps* 可指出且已有染色体级组装。`solved_mechanisms` 保持空数组符合 `02` §1.3。

本终审未改任何被审文件。
