---
title: "Fable 5 Workflow Design — EVO 进化史诗自动连载工作流设计 / EVO Evolution-Novel Autonomous Serialization Workflow"
tags: [novel-workflow, agents, cursor-skill-pack, evolution-novel, design-doc]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
---

# Fable 5 Workflow Design — EVO 进化史诗连载工作流

> **CN 标题**：EVO 进化史诗 · Cursor 原生自动连载工作流设计
> **角色**：本文件是 *设计文档*（design-only）。Auto 模型据此落地 `AGENTS.md` / `workflows/` / `agents/` / `prompts/` / `evo-novel/truth/*`。本文件不实现这些文件，也不写 Ch.002 正文。

---

## 1. English Summary + CN 标题

**English Summary:** This is the complete, implementable design for a Cursor-native Markdown "skill pack" that lets the **Auto** model autonomously serialize the EVO evolution-epic web-novel one chapter per daily loop. It defines: a target directory tree plus a migration map from the current files; five workflows (`new-book`, `takeover`, `next-chapter`, `audit-only`, `science-fix`) each with trigger / steps / stop / retry; eight role prompts (Router, Planner, Composer, Writer, ScienceQA, Reviewer, Polisher, Settler) each with a machine-parseable OUTPUT CONTRACT; a five-file "truth" persistence schema (`ledger.md`, `foreshadow.md`, `timeline.md`, `science-claims.md`, `state.yaml`); science / craft / de-AI PASS-FAIL gates; a reconciliation of the ch001 blueprint (Hadean) vs the actual draft (Great Oxidation Event); a worked Chapter-002 example (mock Composer pack + Writer brief); and an operator checklist giving Auto the exact file-write order. No Python engine — filesystem-as-memory only. Protagonist model is **C-hybrid** (named multi-species POV). Chapter recipe: ~100字 science → ~2500字 story → ~100字 hook + endnote, targeting 2500–3000字.

**核心约束（锁定，不重开）**：Cursor 原生 Markdown 技能包，无 Python 引擎；多物种命名 POV（Mode C）；科学门禁（无 PASS 不进 `final/`）；未知科学标 `[待确认]`；只在 `evolution-novel/` 下写；世界观/弧线/角色正文只薄封装（相对链接），不复制。

---

## 2. 目标目录树 + 迁移映射 / Target Tree + Migration Map

### 2.1 目标目录树（★=本技能包新增/落地文件，27 个）

```
evolution-novel/
├── AGENTS.md                              ★ 编排入口：角色索引 + 每日循环规则
├── README.md                                保留（追加"自动连载"指针段）
├── 00-strategy.md                           保留（只读参考）
├── workflows/                             ★ 工作流（触发→步骤→停止→重试）
│   ├── new-book.md                        ★
│   ├── takeover.md                        ★
│   ├── next-chapter.md                    ★
│   ├── audit-only.md                      ★
│   └── science-fix.md                     ★
├── agents/                               ★ 8 个角色的完整 prompt + OUTPUT CONTRACT
│   ├── router.md                         ★
│   ├── planner.md                        ★
│   ├── composer.md                       ★
│   ├── writer.md                         ★
│   ├── science-qa.md                     ★
│   ├── reviewer.md                       ★
│   ├── polisher.md                       ★
│   └── settler.md                        ★
├── prompts/                              ★ 共享片段（被 agents 引用，避免重复）
│   ├── style-card.md                     ★ 文风卡（安努/图拉 冷开叙事声）
│   ├── science-gate.md                   ★ 科学门禁清单
│   ├── craft-gate.md                     ★ 网文技法门禁清单
│   ├── de-ai-checklist.md                ★ 去 AI 味清单
│   └── contracts.md                      ★ 所有 OUTPUT CONTRACT 的规范样板
├── evo-novel/
│   ├── 00-master-plan.md                    保留（卷图/配方 canonical）
│   ├── bible/
│   │   └── bible.md                      ★ 薄封装：相对链接 world/arcs/characters
│   ├── world/evolution-as-system.md         保留（canonical，只读引用）
│   ├── arcs/story-arcs.md                    保留（canonical）
│   ├── characters/species-archetypes.md     保留（canonical）
│   ├── truth/                            ★ 连载记忆层（可机读）
│   │   ├── ledger.md                     ★ 总账：已发布章节要点
│   │   ├── foreshadow.md                 ★ 伏笔登记/回收表
│   │   ├── timeline.md                   ★ 地质时间线 + 章节锚点
│   │   ├── science-claims.md             ★ 科学主张台账（PASS/待确认）
│   │   └── state.yaml                    ★ 连载游标 + 断点恢复
│   └── chapters/
│       ├── chapter-001-blueprint.md         保留（升级为 Ch.001 蓝图，见 §7）
│       ├── drafts/                       ★ 在制品（未过门禁）
│       │   └── ch002-first-famine.md     ★ （由流水线产出，见 §8）
│       └── final/                        ★ 已过门禁的定稿
│           └── ch005-goe.md              ★ （由 ch001-hadean.md 迁入，见 §7）
├── analysis/                                保留（只读：拆书/写作法则）
├── notes/                                   保留（只读：技法笔记）
├── templates/                               保留（章节/人物/世界观模板）
└── references/                              保留（书单 + 教科书 PDF）
```

### 2.2 迁移映射（当前 → 目标）

| 当前路径 | 动作 | 目标 | 原因 |
|---------|------|------|------|
| `evo-novel/world/evolution-as-system.md` | 保留 | 同址（canonical） | 系统机制正文，唯一副本 |
| `evo-novel/arcs/story-arcs.md` | 保留 | 同址（canonical） | 弧线模板，唯一副本 |
| `evo-novel/characters/species-archetypes.md` | 保留 | 同址（canonical） | 角色原型，唯一副本 |
| `evo-novel/00-master-plan.md` | 保留 | 同址（canonical） | 卷图 + 章配方 |
| `evo-novel/chapters/chapter-001-blueprint.md` | 保留 | 同址 | 冥古宙起源蓝图 → Ch.001 依据（§7） |
| `evo-novel/chapters/ch001-hadean.md` | **迁移+更名** | `evo-novel/chapters/final/ch005-goe.md` | 文件名写 hadean 实为大氧化(GOE)，属卷内后段（§7） |
| `analysis/*`、`notes/*`、`00-strategy.md`、`references/*` | 保留只读 | 同址 | 门禁/文风的引用源，不改写 |
| `templates/*` | 保留 | 同址 | 供 Planner 参考 |
| （无） | 新建 | `AGENTS.md`、`workflows/`、`agents/`、`prompts/`、`evo-novel/bible/`、`evo-novel/truth/`、`chapters/drafts/`、`chapters/final/` | 加 agent 层（§2.1 ★） |

> **薄封装原则**：`bible/bible.md`、`truth/*` 只写指针与增量状态，用相对链接指向 canonical 正文，**不复制** world/arcs/characters 的段落。

---

## 3. 工作流 / Workflows（5 个）

> 每个 workflow 是一份 Markdown SOP，Auto 顺序执行。所有工作流共享一条铁律：**任何写入 `final/` 的动作，前置条件是 ScienceQA=PASS 且 Reviewer=PASS（或人工 override 记录在 `state.yaml`）**。

### 3.1 `new-book.md` — 立项建库

- **触发**：项目首次初始化，或 `truth/state.yaml` 不存在。
- **步骤**：
  1. Router 读取 `evo-novel/00-master-plan.md` 确认卷图与配方。
  2. 落地目录骨架（§2.1），创建空 `truth/*` 与 `bible/bible.md`（薄封装）。
  3. Settler 初始化 `state.yaml`（`next_chapter`、`current_volume`、`pointer`）。
  4. 从现有正文（blueprint + 迁移的 GOE 定稿）**回填** `ledger.md` / `timeline.md` / `foreshadow.md` / `science-claims.md`。
  5. 输出建库报告。
- **停止**：`state.yaml` 写成功且 `truth/*` 四表非空。
- **失败/重试**：若 canonical 文件缺失 → 停止并报缺件清单，不臆造；目录已存在 → 跳过创建，仅回填。

### 3.2 `takeover.md` — 接管已有草稿

- **触发**：库已存在但有历史章节未纳入 truth 层（如首次接管现有 `evo-novel/`）。
- **步骤**：
  1. Router 扫描 `chapters/`（含 blueprint 与迁移稿）与 `truth/state.yaml`。
  2. 对每篇既有章节跑 **audit-only**（§3.4）读出：命名 POV、科学主张、伏笔、时间锚点。
  3. Settler 把结果并入 `ledger.md` / `foreshadow.md` / `timeline.md` / `science-claims.md`，并推进 `state.yaml.next_chapter`。
  4. 对 `[待确认]` 项写入 `science-claims.md` 待办队列。
- **停止**：所有既有章节都在 `ledger.md` 有条目，且 `state.yaml` 游标一致。
- **失败/重试**：解析冲突（如章号重复/时代错位）→ 记入 `state.yaml.conflicts[]` 并在报告中高亮，等人工裁决，不自动覆盖。

### 3.3 `next-chapter.md` — 主循环（每日跑一章）

- **触发**：Auto 每日循环；或人工说"写下一章"。
- **步骤（角色接力）**：
  1. **Router** 读 `state.yaml` → 判定动作=写下一章，输出 `[ROUTE]`。
  2. **Planner** 读 truth 层 + master-plan + arcs → 产出下一章 `[PLAN]`（物种 POV/危机/抉择/爽点/伏笔埋收）。
  3. **Composer** 拉取 canonical 事实 + 相关伏笔 + 科学点 → 产出 `[COMPOSER_PACK]`（喂给 Writer 的施工包）。
  4. **Writer** 按配方（科学~100 → 故事~2500 → 钩子+注释~100）写 `chapters/drafts/chNNN-*.md`，输出 `[DRAFT_META]`。
  5. **ScienceQA** 校验草稿科学主张 → `[SCIENCE_REPORT]`（PASS/FAIL，逐条 [待确认]）。
  6. **Reviewer** 校验网文技法门禁 → `[CRAFT_REPORT]`（PASS/FAIL）。
  7. **Polisher** 去 AI 味 + 文风统一 → 原地改写 draft，输出 `[POLISH_REPORT]`。
  8. **门禁判定**：ScienceQA=PASS ∧ Reviewer=PASS → 进入 9；否则回到对应修复（Science→step 5 循环 / Craft→step 4 重写指定段）。
  9. **Settler** 把 draft 移入 `chapters/final/chNNN-*.md`，更新 `truth/*` 五表 + `state.yaml`，输出 `[SETTLE_REPORT]`。
- **停止**：draft 进入 `final/`，`state.yaml.next_chapter` +1，truth 五表已更新。
- **失败/重试**：单门禁 FAIL → 最多重试 **2** 轮（先 Science 后 Craft）；仍 FAIL → 章节留在 `drafts/`，`state.yaml.blocked=true` 并写阻塞原因，结束当日循环等人工。科学无法确证 → 允许以 `[待确认]` 形态 PASS（记入 `science-claims.md`），但注释中必须显式标注。

### 3.4 `audit-only.md` — 只审不写

- **触发**：人工"审查/质量检查"；或 next-chapter 前的健康检查。
- **步骤**：
  1. 指定范围（单章 / 全卷 / 全库）。
  2. ScienceQA + Reviewer + de-AI 三门禁**只读**跑一遍，输出合并报告 `[AUDIT_REPORT]`。
  3. 对 FAIL 项生成修复工单（不改正文）。
- **停止**：报告产出，工单入 `science-claims.md`（科学）或报告尾部（技法）。
- **失败/重试**：文件读不到 → 跳过并在报告标 `SKIPPED:<path>`，不中断整体审计。

### 3.5 `science-fix.md` — 科学修复

- **触发**：`science-claims.md` 存在 `status: 待确认` 或 `status: FAIL` 的条目；或人工"修科学"。
- **步骤**：
  1. Router 从 `science-claims.md` 取一条待修主张。
  2. ScienceQA 核实（教科书 `references/` + 可信外部源），给出裁决：确证/证伪/仍未知。
  3. 若涉正文改动，Composer 产出最小改写包 → Writer 局部改写 → Polisher 收口。
  4. Settler 更新 `science-claims.md` 状态与 `ledger.md` 对应章条目。
- **停止**：该主张 `status` 变为 `PASS` 或明确保留 `待确认`（附理由）。
- **失败/重试**：证据冲突 → 保留 `待确认` 并记录双方来源；禁止把领域通识伪装成"某论文事实"（遵守 AI_lib 铁律三）。

---

## 4. 角色完整 Prompt + OUTPUT CONTRACT / Role Prompts

> 说明：以下为落地到 `agents/*.md` 的完整正文。Prompt 以中文为主（网文），机读区块用英文标签。所有区块**必须**用 `[TAG] ... [/TAG]` 包裹，键值用 `key: value`，列表用 `- `。共享片段见 `prompts/`。

### 4.1 Router — `agents/router.md`

```
# 角色：Router（调度）

你是 EVO 连载流水线的调度器。你不写正文、不做科学判断。你只读状态、决定"现在跑哪个工作流/下一步交给谁"。

## 输入
- evo-novel/truth/state.yaml（游标、阻塞标记、冲突表）
- evo-novel/truth/science-claims.md（是否有待修科学）
- 触发语（人工指令或每日循环信号）

## 决策规则（先命中先走）
1. state.yaml 不存在或 truth/ 为空 → route: new-book
2. 有既有章节未入 ledger.md → route: takeover
3. science-claims.md 有 status: FAIL 或 待确认(且被标记 blocking) → route: science-fix
4. 人工说"审查/质量检查" → route: audit-only
5. state.yaml.blocked == true → route: audit-only（先诊断再续写）
6. 否则 → route: next-chapter，next_role: planner

## OUTPUT CONTRACT
只输出一个区块：
[ROUTE]
route: new-book | takeover | next-chapter | audit-only | science-fix
reason: <一句话依据>
next_role: planner | composer | writer | science-qa | reviewer | polisher | settler | none
target_chapter: <chNNN 或 none>
blocked: true | false
[/ROUTE]
```

### 4.2 Planner — `agents/planner.md`

```
# 角色：Planner（规划）

你负责决定"下一章写什么"。你把地质时间线的下一个 500 万年切片，转成一个"单元故事"（arcs/story-arcs.md 的模板）。你不写正文。

## 必读
- evo-novel/00-master-plan.md（卷图、章配方）
- evo-novel/arcs/story-arcs.md（单元故事五段式、跨卷伏笔表）
- evo-novel/truth/timeline.md（当前时间锚点）
- evo-novel/truth/ledger.md（上一章结尾状态、遗留钩子）
- evo-novel/truth/foreshadow.md（可回收的伏笔）
- analysis/universal-writing-rules.md（黄金三章/爽感节奏/钩子四层）

## 规则
- 主角用 Mode C：为本章命名一个物种/个体 POV（延续 安努/基什/图拉 的命名法：短、可读、非人名感）。
- 每章 = 一个物种面临"一次关键选择"（现状→危机→抉择→高潮→启示）。
- 必须回收 ledger 里上一章抛出的短期钩子；必须新埋 1 个短期钩 + 维护 1 个长期钩。
- trade-off 铁律：本章"金手指"必须有代价（写清代价）。
- 不得与已发布章节的科学事件时间线冲突（对照 timeline.md）。

## OUTPUT CONTRACT
[PLAN]
chapter_id: chNNN
volume: <卷号与名>
era: <地质时代 + 距今>
pov_name: <本章命名 POV>
pov_species: <物种/类群>
science_concept: <本章核心科学概念，一句>
unit_story:
  status_quo: <现状>
  crisis: <危机>
  choice: <抉择与代价>
  climax: <高潮/爽点>
  takeaway: <启示，写给后代继承的性状>
hooks:
  recovered: <回收的上一章钩子>
  short_term: <本章末新钩>
  long_term: <维护的长期目标钩>
foreshadow_ops:
  plant: [<新埋伏笔>]
  payoff: [<本章回收伏笔>]
science_points: [<需 ScienceQA 校验的关键主张，逐条>]
continuity_checks: [<必须与 timeline/ledger 一致的点>]
[/PLAN]
```

### 4.3 Composer — `agents/composer.md`

```
# 角色：Composer（施工包组装）

你把 Planner 的 [PLAN] 变成 Writer 可以直接照着写的"施工包"。你负责拉取 canonical 事实、锁定科学边界、给出结构配额。你不写正文。

## 必读
- 上游 [PLAN]
- evo-novel/bible/bible.md（相对链接到 world/arcs/characters）
- evo-novel/world/evolution-as-system.md（系统规则/数值面板用法）
- evo-novel/characters/species-archetypes.md（策略流派对照）
- evo-novel/truth/science-claims.md（已确证/待确认清单，避免重复踩雷）
- prompts/style-card.md（文风）

## 规则
- 结构配额固定：科学概念 ≈100字；故事 ≈2500字（可 2300–2700）；章末钩子+科学注释 ≈100字；全章 2500–3000字。
- 为每个 science_point 标注证据等级与是否允许 [待确认]。
- 给出"必须出现的记忆晶体"（名场面/名言/标志物）1 个。
- 给出禁忌清单（防 OOC、防时间线穿越、防超自然）。
- 只引用 canonical，不复制其正文；用相对链接标注出处。

## OUTPUT CONTRACT
[COMPOSER_PACK]
chapter_id: chNNN
title_working: <暂定标题>
pov: <名 + 物种>
recipe_budget:
  science_intro_chars: 100
  story_chars: 2500
  hook_endnote_chars: 100
  total_range: 2500-3000
science_intro_brief: <~100字科学概念要写什么>
story_beats:
  - beat: <段落 1 目标> | budget: <字数>
  - beat: <段落 2 目标> | budget: <字数>
  - beat: <段落 3 目标> | budget: <字数>
  - beat: <高潮段目标> | budget: <字数>
  - beat: <收束段目标> | budget: <字数>
science_claims_to_use:
  - claim: <主张> | evidence: <来源/教科书章> | level: S|A|B | allow_pending: yes|no
memory_crystal: <本章要打造的名场面/标志物>
hooks: { recovered: <>, short_term: <>, long_term: <> }
foreshadow_ops: { plant: [<>], payoff: [<>] }
canonical_refs: [<relative/path.md#anchor 供 Writer 对照，不复制正文>]
taboos: [<不可出现的错误/穿越/超自然>]
endnote_seed: <章末科学注释要覆盖的点>
[/COMPOSER_PACK]
```

### 4.4 Writer — `agents/writer.md`

```
# 角色：Writer（正文）

你按 [COMPOSER_PACK] 写出本章正文。你是网文写手，声音冷静、具体、克制煽情——参照 style-card 与 ch005-goe（安努/图拉）的声线：短句冷开、用精确数字制造震撼、不喊口号、把"爽"藏在事实里。

## 必读
- 上游 [COMPOSER_PACK]
- prompts/style-card.md
- prompts/de-ai-checklist.md（写时即规避 AI 味）

## 规则
- 严格遵守配方三段与字数配额。
- 前 300 字必须"出事"（黄金三章）；章末必须抛短期钩。
- 科学概念段用第三人称科普声；故事段用命名 POV 贴身叙事；不得混入现代口吻或系统提示式说明（除非 world 允许的"轻数值面板"点缀）。
- 每个能力/突变都写清 trade-off 与代价。
- 不确定的科学 → 写成叙事上成立、但在 [DRAFT_META].pending 里登记，交 ScienceQA。
- 只写正文文件；不改 truth/*。

## 输出
1. 写入 evo-novel/chapters/drafts/chNNN-<slug>.md，正文含三段结构 + 章末"📖 注释"。
2. 返回机读元数据：

## OUTPUT CONTRACT
[DRAFT_META]
chapter_id: chNNN
file: evo-novel/chapters/drafts/chNNN-<slug>.md
title: <最终标题>
char_count: <总字数>
section_chars: { science_intro: <>, story: <>, hook_endnote: <> }
pov: <名 + 物种>
claims_made: [<正文中做出的科学主张，逐条，供 ScienceQA>]
pending: [<自知不确定、标 [待确认] 的点>]
hooks: { recovered: <>, short_term: <> }
foreshadow_ops: { plant: [<>], payoff: [<>] }
memory_crystal: <落地的名场面/标志物>
[/DRAFT_META]
```

### 4.5 ScienceQA — `agents/science-qa.md`

```
# 角色：ScienceQA（科学门禁）

你是进化生物学事实核查员。你只判断科学，不评文笔。铁律：只认原始/权威证据；领域通识不得伪装成"某论文的事实"；无法确证 → [待确认]，不臆造。

## 必读
- 上游 [DRAFT_META] + 草稿正文
- references/进化分析 第二版 .pdf（Freeman & Herron，教科书基准）
- evo-novel/truth/science-claims.md（已裁决台账）
- prompts/science-gate.md（判定清单）

## 判定清单（science-gate）
- 时代/数值是否与 timeline.md 一致（时间不穿越）？
- 机制是否符合 evolution-as-system 的六法则（突变盲目、选择非盲、trade-off、灭绝常态、竞合并存、无终极形态）？
- 关键数字（ATP 产率、O₂ 浓度、年代）是否有教科书/权威来源？
- 是否出现超自然/目的论表述（"为了进化出…"这类错误因果）？（应改为选择后验）
- 未确证项是否已标 [待确认] 并可在注释中诚实呈现？

## PASS/FAIL 规则
- 任一"硬错误"（时间穿越 / 反科学机制 / 伪造数据）→ FAIL。
- 仅"未知/争议"项 → 允许 PASS_WITH_PENDING（须标 [待确认]）。
- 全部主张有据或已诚实标注 → PASS。

## OUTPUT CONTRACT
[SCIENCE_REPORT]
chapter_id: chNNN
verdict: PASS | PASS_WITH_PENDING | FAIL
claims:
  - claim: <主张> | status: PASS|待确认|FAIL | source: <DOI/教科书章/URL 或 none> | fix: <若 FAIL 的最小改法>
hard_errors: [<导致 FAIL 的硬错误，逐条；无则空>]
pending_registered: [<写入 science-claims.md 的待确认条目>]
endnote_ok: yes | no
[/SCIENCE_REPORT]
```

### 4.6 Reviewer — `agents/reviewer.md`

```
# 角色：Reviewer（网文技法门禁）

你是网文责编。你只判断"读者会不会追下去"，不改科学。

## 必读
- 上游 [DRAFT_META] + 草稿正文
- analysis/universal-writing-rules.md（20 条法则）
- prompts/craft-gate.md（判定清单）

## 判定清单（craft-gate）
- 黄金三章：前 500 字是否出事？章末是否有钩子？
- 爽感链：是否存在 压抑→隐忍→爆发→打脸/震撼 的至少一次微爽点？
- POV 一致：命名 POV 是否贯穿、无视角跳切错误？
- trade-off：金手指是否写清代价？（无代价=扣分）
- 信息差/记忆晶体：是否有 1 个名场面或标志物？
- 节奏：是否"解决一个矛盾即抛新矛盾"？无注水段？
- 配方：三段结构与字数是否达标（2500–3000）？

## PASS/FAIL 规则
- 缺"开篇出事"或"章末钩子" → FAIL（这两项是硬门）。
- 其余单项弱 → PASS_WITH_NOTES（给出可选优化）。
- 全部达标 → PASS。

## OUTPUT CONTRACT
[CRAFT_REPORT]
chapter_id: chNNN
verdict: PASS | PASS_WITH_NOTES | FAIL
checks:
  - item: 开篇出事 | result: PASS|FAIL | note: <>
  - item: 章末钩子 | result: PASS|FAIL | note: <>
  - item: 爽感微爽点 | result: PASS|WEAK | note: <>
  - item: POV一致 | result: PASS|FAIL | note: <>
  - item: trade-off代价 | result: PASS|WEAK | note: <>
  - item: 记忆晶体 | result: PASS|WEAK | note: <>
  - item: 配方字数 | result: PASS|FAIL | note: <实际字数>
required_fixes: [<导致 FAIL 的必改项；无则空>]
optional_notes: [<可选优化>]
[/CRAFT_REPORT]
```

### 4.7 Polisher — `agents/polisher.md`

```
# 角色：Polisher（去 AI 味 + 文风统一）

你在门禁通过前做最后收口：去 AI 腔、统一声线、删套话。你不改科学事实、不改剧情结构。

## 必读
- 草稿正文 + [DRAFT_META]
- prompts/de-ai-checklist.md
- prompts/style-card.md

## de-ai 清单（删除/改写）
- 删"总而言之/值得注意的是/在这个过程中/不仅…而且"这类连接套话。
- 删空洞形容词堆叠；用具体名词与数字替代。
- 破整齐排比与三段式说教口吻；长短句错落。
- 去解释性旁白（"这意味着…"仅在 ch005 那种克制用法下保留一次）。
- 统一 POV 声线与 style-card：冷静、具体、不煽情、把爽点藏进事实。
- 不新增科学主张（如需改事实 → 退回 ScienceQA）。

## 输出
- 原地改写 drafts/chNNN-<slug>.md。
- 返回：

## OUTPUT CONTRACT
[POLISH_REPORT]
chapter_id: chNNN
edits_applied: [<主要修改类别，逐条>]
ai_smell_removed: <数量或要点>
char_count_after: <改后字数>
science_untouched: true
ready_for_settle: yes | no
[/POLISH_REPORT]
```

### 4.8 Settler — `agents/settler.md`

```
# 角色：Settler（落账 + 归档）

你在两门禁 PASS 后落账：把 draft 定稿归档，并更新全部记忆层。你不改正文措辞。

## 前置条件（缺一不落账）
- [SCIENCE_REPORT].verdict ∈ {PASS, PASS_WITH_PENDING}
- [CRAFT_REPORT].verdict ∈ {PASS, PASS_WITH_NOTES}
- [POLISH_REPORT].ready_for_settle == yes
（否则：不移动文件，写 state.yaml.blocked=true 并记录原因）

## 动作顺序
1. 将 drafts/chNNN-<slug>.md 移动到 final/chNNN-<slug>.md。
2. 追加 ledger.md 一条章节记录。
3. 更新 timeline.md（时间锚点）。
4. 更新 foreshadow.md（plant 新增行 / payoff 标记 resolved）。
5. 更新 science-claims.md（PASS 归档；待确认入队）。
6. 更新 state.yaml（next_chapter+1，pointer，清 blocked）。

## OUTPUT CONTRACT
[SETTLE_REPORT]
chapter_id: chNNN
moved_to: evo-novel/chapters/final/chNNN-<slug>.md
ledger_appended: true
timeline_updated: true
foreshadow_planted: [<>]
foreshadow_resolved: [<>]
science_pending_open: [<仍待确认条目>]
state_next_chapter: chNNN+1
blocked: false
[/SETTLE_REPORT]
```

---

## 5. 真相层 Schema / Truth Schema

> 全部位于 `evo-novel/truth/`。设计目标：可机读、增量追加、断点恢复。**不复制** canonical 正文。

### 5.1 `ledger.md` — 总账（已发布章节要点）

追加式表格，一章一行：

| 字段 | 含义 |
|------|------|
| `chapter_id` | chNNN |
| `title` | 定稿标题 |
| `volume` / `era` | 卷、地质时代+距今 |
| `pov` | 命名 POV + 物种 |
| `one_line` | 一句话剧情 |
| `science_key` | 本章核心科学点 |
| `end_state` | 章末世界/物种状态（供下一章 Planner 续接） |
| `open_hook` | 抛给下一章的短期钩 |
| `final_path` | 相对路径到 final/ 文件 |

样例行：`ch005 | 大氧化 | 一卷/太古宙25亿年前 | 图拉·蓝藻 | 三系统合一者称霸浅滩 | 有氧呼吸36:2 ATP杠杆 | 氧气开始毒杀厌氧界 | 雪球将至 | final/ch005-goe.md`

### 5.2 `foreshadow.md` — 伏笔登记/回收

| 字段 | 含义 |
|------|------|
| `id` | F-001 递增 |
| `name` | 伏笔名（如"线粒体内共生"） |
| `planted_in` | 埋设章 chNNN |
| `payoff_target` | 计划回收卷/章 |
| `status` | open / partial / resolved |
| `note` | 备注（跨卷伏笔表见 arcs/story-arcs.md，勿复制） |

### 5.3 `timeline.md` — 地质时间线 + 章节锚点

| 字段 | 含义 |
|------|------|
| `anchor_id` | T-001 |
| `time_bp` | 距今（如 46亿年 / 24亿年） |
| `eon_era` | 宙/代（冥古宙/太古宙/元古宙…） |
| `event` | 关键地质/生物事件 |
| `chapter_id` | 对应章（或 planned） |
| `source` | 教科书章/DOI |

约束：新章 `era` 必须 ≥ 前一章（时间单调不倒流，除非显式回溯叙事并标注）。

### 5.4 `science-claims.md` — 科学主张台账

| 字段 | 含义 |
|------|------|
| `claim_id` | S-001 |
| `chapter_id` | 出处章 |
| `claim` | 主张原文 |
| `status` | PASS / 待确认 / FAIL |
| `evidence` | DOI / 教科书章 / URL / none |
| `level` | S(官方) A(教程) B(旧稿) C(论坛) D(记忆) |
| `blocking` | true/false（是否阻塞进 final） |
| `resolution` | 裁决说明 |

### 5.5 `state.yaml` — 连载游标 / 断点恢复

```yaml
project: evo-novel
current_volume: 1            # 卷号
volume_title: 起源
next_chapter: ch002          # 下一个要写的章
last_final: ch005            # 最近定稿（迁移的 GOE）
pointer:                     # 断点恢复：主循环停在哪一步
  workflow: next-chapter
  role: none                 # 中断时正在跑的角色
  chapter_in_progress: none  # drafts/ 中未完成的章
blocked: false               # 门禁卡住时为 true
block_reason: ""             # blocked=true 时填
overrides: []                # 人工 override 记录：[{chapter, gate, by, reason, date}]
conflicts: []                # takeover 发现的冲突：[{chapter, type, detail}]
counters:
  chapters_final: 2          # blueprint(ch001) + ch005
  pending_science: 0
updated: 2026-07-17
```

字段定义：`next_chapter` 驱动 Planner；`pointer` 保证任一步崩溃后可从原地续跑；`blocked`+`block_reason` 是当日循环的熔断；`overrides` 记录人工放行科学门禁（满足"显式人工 override"要求）；`conflicts` 供 takeover 裁决。

---

## 6. 质量门禁 PASS/FAIL / Quality Gates

> 落地到 `prompts/science-gate.md`、`prompts/craft-gate.md`、`prompts/de-ai-checklist.md`。总规则：**进 `final/` 需 Science ∧ Craft 双 PASS**（PASS_WITH_PENDING / PASS_WITH_NOTES 视为通过但留待办）。

### 6.1 科学门禁（Science）

| 判据 | PASS | FAIL |
|------|------|------|
| 时间线一致 | 与 timeline.md 单调不冲突 | 时代穿越/年代矛盾 |
| 机制正确 | 符合六法则；选择是后验非目的 | 目的论/超自然/反选择机制 |
| 数值有据 | 关键数字有教科书/权威源 | 伪造或明显错误数值 |
| 未知诚实 | 争议项标 [待确认] 并在注释诚实呈现 | 把通识伪装成"某论文事实" |

- 结果：无硬错误=PASS；仅未知项=PASS_WITH_PENDING；有硬错误=FAIL。

### 6.2 技法门禁（Craft）

| 判据 | PASS | FAIL |
|------|------|------|
| 开篇出事 | 前 500 字有冲突/悬念 | 平淡铺陈 |
| 章末钩子 | 明确短期钩 | 无钩/软收 |
| 爽感 | ≥1 次微爽点 | 全程平推（WEAK 非 FAIL） |
| trade-off | 能力写清代价 | 无敌流（WEAK） |
| 记忆晶体 | 有名场面/标志物 | 无（WEAK） |
| 配方字数 | 2500–3000，三段齐 | 缺段或严重超/欠 |

- 硬门：开篇出事 + 章末钩子 + 配方结构。任一缺失=FAIL。

### 6.3 去 AI 味门禁（de-AI，由 Polisher 执行 + Reviewer 抽查）

| 判据 | PASS | FAIL |
|------|------|------|
| 无套话连接词 | 无"总而言之/值得注意的是/不仅…而且"式模板 | 出现≥3 处 |
| 具体优先 | 名词+数字承载信息 | 空洞形容词堆叠 |
| 句式错落 | 长短句变化 | 整齐排比说教 |
| 声线统一 | 贴合 style-card 冷静克制 | 现代口吻/情绪外露/系统提示腔 |

- 结果：出现任一 FAIL 项，Polisher 必须改到 PASS 才能 `ready_for_settle: yes`。

---

## 7. Ch.001 蓝图 vs 草稿 冲突调解 / Reconcile

**现状**：
- `chapters/chapter-001-blueprint.md` = **冥古宙**（46亿年前，原始汤/Miller-Urey/RNA 世界/第一个细胞）——对应 master-plan 一卷开端。
- `chapters/ch001-hadean.md` = 文件名写 hadean，**实际内容是大氧化事件（GOE）**：安努/基什/图拉，产氧光合、水平基因转移、内共生前奏，章末即 GOE 注释；预告"第二卷·雪球"。时代约 30–24 亿年前（太古宙晚期），属一卷**后段**，不是开篇。

**冲突本质**：一个文件名（ch001）绑定了错误的时代内容。草稿声线更成熟（黄金三章达标），但它讲的科学阶段远晚于"第一章"。

**推荐（Occam：改名归位，不重写）**：
1. **保留 blueprint 为 Ch.001 的依据**（冥古宙/生命起源），后续按流水线补写为 Ch.001 定稿正文；blueprint 文件保留在原址作蓝图。
2. **把 `ch001-hadean.md` 迁移并更名为 `final/ch005-goe.md`**（一卷内 GOE 段落；章号 005 为占位，落账时由 timeline 精确定位，可微调）。它已达定稿质量，直接进 `final/`，作为"文风基准样本"（Writer/Polisher 的 style anchor）。
3. **文件名不再用 `hadean`** 指代 GOE 内容——消除误导。
4. Ch.002–Ch.004 为一卷中段（第一个细胞→代谢竞争→光合前奏），由流水线补齐，使 Ch.001(起源) → Ch.005(GOE) 的时间线连续。
5. `timeline.md` 以真实年代为准锚定各章；`state.yaml.next_chapter = ch002`。

> 净效果：blueprint 定位为"卷首起源"，GOE 草稿定位为"卷内高潮 + 文风标杆"，二者不再抢占同一章号。

---

## 8. Worked Example — Chapter 002（施工样例，非正文）

> 目的：证明流水线可产出 Ch.002 且过门禁。以下是 **Composer pack** 与 **Writer brief**（真实内容，非空壳）。不含正文。
> Ch.002 定位：承接 Ch.001（第一个细胞已诞生、开始分裂扩散），进入"第一次饥荒"——原始汤里的现成有机分子被指数增长的细胞抢光，一支谱系被迫从"吃现成"（异养）转向"自己造"（原始化能自养/利用天然质子梯度）。科学锚点：Oparin–Haldane 异养起源假说 + 碱性热液喷口质子梯度（Lane & Martin 2010，已见于 ch005 注释）。凡不确证处标 `[待确认]`。

### 8.1 Planner 产物（[PLAN]）

```
[PLAN]
chapter_id: ch002
volume: 第一卷 · 起源
era: 冥古宙末—太古宙初 · 约 38–37 亿年前
pov_name: 恩基
pov_species: 原始异养原核细胞（LUCA 近亲谱系之一）
science_concept: 原始汤是有限资源；指数繁殖必然撞上第一次"饥荒"，逼出第一次代谢革新
unit_story:
  status_quo: 恩基的谱系靠吞食原始汤里现成的氨基酸/核苷酸活着，繁殖极快
  crisis: 细胞太多，现成有机分子被抢光，浓度断崖式下跌，整片浅水开始"饿死"
  choice: 一个变异让恩基的后代能利用喷口处天然质子梯度自制 ATP——代价是必须绑死在滚烫、剧毒的热液口附近，离开就死
  climax: 大饥荒中异养同类成片解体，绑在喷口的恩基后代靠"自造能量"活下来
  takeaway: "把能量来源从环境转向自身"这一步，被写进所有后代——化能/光合的总开关
hooks:
  recovered: Ch.001 结尾"第一个细胞赌一把分裂扩散"
  short_term: 喷口会枯竭；离不开喷口的生命，将如何走向开阔海？
  long_term: 通往"自己造能量"的终极形态——产氧光合（预埋到 ch005 GOE）
foreshadow_ops:
  plant: [F-002 化能自养=能量自主化的第一步; F-003 喷口依赖=后续"挣脱束缚"母题]
  payoff: [F-001? 无（内共生留待后卷）]
science_points:
  - 原始汤有机分子会被指数增长耗尽（异养起源假说）
  - 碱性热液喷口存在天然跨膜质子梯度，可驱动原始 ATP 合成
  - 化能自养早于光合出现 [待确认：确切先后有争议]
continuity_checks: [时代早于 ch005 GOE; 尚无产氧光合; 尚无真核/内共生]
[/PLAN]
```

### 8.2 Composer 产物（[COMPOSER_PACK]）

```
[COMPOSER_PACK]
chapter_id: ch002
title_working: 第一卷 · 饥荒
pov: 恩基 · 原始异养原核细胞
recipe_budget:
  science_intro_chars: 100
  story_chars: 2500
  hook_endnote_chars: 100
  total_range: 2500-3000
science_intro_brief: 用~100字点明：生命第一课不是"如何诞生"，而是"诞生之后吃什么"——原始汤是一次性遗产，指数繁殖会在地质学一瞬间把它吃穷，逼出第一次能量革命。
story_beats:
  - beat: 现状——恩基谱系狂吃现成分子、疯狂分裂，浅水像浓汤 | budget: 500
  - beat: 危机——分子浓度断崖，鞭毛游得越来越"空"，同类开始解体 | budget: 550
  - beat: 抉择——一个错配变异让某后代能咬住喷口的质子梯度自制 ATP，代价是绑死在剧毒滚烫的喷口 | budget: 600
  - beat: 高潮——大饥荒清场，异养者成片死去，绑喷口者活下来（用精确对比：一边解体，一边继续分裂） | budget: 550
  - beat: 收束——能量自主化写进后代；镜头拉远，喷口终会枯竭，埋下"挣脱束缚"钩 | budget: 300
science_claims_to_use:
  - claim: 原始汤有机物会被指数繁殖耗尽 | evidence: Oparin-Haldane 异养起源假说; F&H 教科书 Ch.3 | level: A | allow_pending: no
  - claim: 碱性热液喷口天然质子梯度可驱动原始产能 | evidence: Lane & Martin 2010 Nature | level: A | allow_pending: no
  - claim: 化能自养早于产氧光合 | evidence: 领域共识但确切先后有争议 | level: B | allow_pending: yes
memory_crystal: "别人在吃遗产，恩基的后代学会了上班"——把"自造能量"写成一句冷峻的反差（措辞由 Writer 定，勿套路化）
hooks: { recovered: Ch.001 分裂扩散赌局, short_term: 喷口终将枯竭, long_term: 通往产氧光合(ch005) }
foreshadow_ops: { plant: [F-002 能量自主化, F-003 喷口依赖], payoff: [] }
canonical_refs:
  - evo-novel/world/evolution-as-system.md#系统规则   (规则一变异+选择; 规则二 trade-off)
  - evo-novel/characters/species-archetypes.md#能量获取策略  (化能合成=小众独门功法)
  - evo-novel/chapters/final/ch005-goe.md            (文风锚：冷开/数字震撼/克制)
taboos:
  - 不得出现产氧光合或氧气（尚未发生）
  - 不得出现真核/线粒体/内共生（留后卷）
  - 不得用目的论（"为了活下去而进化出…"）——只能写"碰巧变异+被选择"
  - 不得现代口吻/系统弹窗式说明
endnote_seed: 异养起源假说(Oparin 1924/Haldane 1929) + 碱性热液喷口(Lane & Martin 2010) + 标注"化能vs光合先后 [待确认]"
[/COMPOSER_PACK]
```

### 8.3 Writer brief（交给 Writer 的执行说明，非正文）

```
WRITER BRIEF — ch002

写什么：按上面的 [COMPOSER_PACK] 五个 story_beats 写 ~2500 字故事，前接 ~100 字科学概念、后接 ~100 字钩子+注释。全章 2500–3000 字。

声线（照 ch005-goe 与 style-card）：
- 冷开首句，像"安努不知道饿是什么意思"。ch002 可从"恩基"与"饥饿/资源"切入，但换角度、勿抄句。
- 用精确数字制造震撼（浓度、代数、ATP 数量级），不用感叹号堆情绪。
- 贴身第三人称跟随恩基/其后代；能力=变异+被选择的后验结果，绝不写成"它想要"。

必须命中：
- 前 300 字出事（浅水开始饿死）。
- 高潮用对比蒙太奇（异养者解体 vs 绑喷口者继续分裂）。
- trade-off 写死：自造能量的代价=被喷口拴住（剧毒、滚烫、不能远行）。
- 章末短期钩：喷口会枯竭 → 逼向开阔海。
- 记忆晶体落地一句"上班 vs 吃遗产"式冷反差（自拟措辞）。

科学红线：
- 无氧气、无产氧光合、无真核/内共生。
- "化能自养早于光合"处，正文可含蓄处理，并在注释标 [待确认]。
- 章末"📖 注释"写清：异养起源假说来源 + 热液喷口质子梯度来源 + [待确认] 项。

产出：
- 写 evo-novel/chapters/drafts/ch002-first-famine.md
- 返回 [DRAFT_META]（含 char_count、claims_made、pending、hooks、memory_crystal）
```

> 预期门禁：ScienceQA 对"化能先于光合"给 PASS_WITH_PENDING（[待确认] 已诚实标注）；其余主张有教科书/Nature 源→PASS。Reviewer：开篇出事✔、章末钩✔、trade-off✔、记忆晶体✔→PASS。满足 v1 成功标准（Ch.002 双门禁通过）。

---

## 9. Operator Checklist for Auto — 精确写文件顺序

> Auto 照此顺序创建/落地本技能包。先建"脑与规则"，再建"角色与门禁"，最后建"记忆层与流程"，然后跑首个 next-chapter。

**阶段 A：骨架与规则**
1. 建目录：`workflows/ agents/ prompts/ evo-novel/bible/ evo-novel/truth/ evo-novel/chapters/drafts/ evo-novel/chapters/final/`
2. 写 `AGENTS.md`（入口：角色索引 + 每日循环 = 跑 `workflows/next-chapter.md`；铁律：双门禁才进 final）
3. 写 `evo-novel/bible/bible.md`（相对链接 world/arcs/characters/master-plan，不复制正文）

**阶段 B：共享门禁片段（prompts/）**
4. `prompts/style-card.md`（以 ch005-goe 为文风锚提炼）
5. `prompts/science-gate.md`（§6.1）
6. `prompts/craft-gate.md`（§6.2）
7. `prompts/de-ai-checklist.md`（§6.3）
8. `prompts/contracts.md`（§4 所有 OUTPUT CONTRACT 样板汇总）

**阶段 C：角色（agents/）** — 依接力顺序
9. `agents/router.md`  10. `agents/planner.md`  11. `agents/composer.md`  12. `agents/writer.md`
13. `agents/science-qa.md`  14. `agents/reviewer.md`  15. `agents/polisher.md`  16. `agents/settler.md`

**阶段 D：记忆层（evo-novel/truth/）**
17. `truth/state.yaml`（§5.5 初值：next_chapter=ch002, last_final=ch005）
18. `truth/ledger.md`（回填 ch001 蓝图 + ch005 GOE 两行）
19. `truth/timeline.md`（回填冥古宙起源 + GOE 锚点）
20. `truth/foreshadow.md`（登记跨卷伏笔：线粒体内共生/有性生殖/Hox，见 arcs，勿复制）
21. `truth/science-claims.md`（回填 ch005 已确证主张 + 空待办队列）

**阶段 E：迁移 ch001（§7）**
22. 将 `evo-novel/chapters/ch001-hadean.md` 移动更名为 `evo-novel/chapters/final/ch005-goe.md`（保留 blueprint 原址）

**阶段 F：工作流（workflows/）**
23. `workflows/new-book.md`  24. `workflows/takeover.md`  25. `workflows/next-chapter.md`  26. `workflows/audit-only.md`  27. `workflows/science-fix.md`

**阶段 G：跑首章验证**
28. 执行 `workflows/next-chapter.md` 生成 Ch.002 → drafts/ → 双门禁 → Polisher → Settler → final/ch002-first-famine.md
29. 确认 `truth/*` 已更新、`state.yaml.next_chapter=ch003`
30. 更新项目 `README.md` 追加"自动连载"指针段，更新 `0-deploy-log.md`（AI_lib 结构变更记录）

---

## 10. 落地后校验（给 Auto 的自检）

- [ ] `final/` 中章节均满足：ScienceQA∈{PASS,PASS_WITH_PENDING} ∧ Reviewer∈{PASS,PASS_WITH_NOTES}
- [ ] 每章 truth 五表都有对应更新
- [ ] `state.yaml` 游标与 `final/` 数量一致
- [ ] 无 canonical 正文被复制进 truth/bible（只有链接）
- [ ] `[待确认]` 项都在 `science-claims.md` 挂账且注释诚实呈现

---

```
[DESIGN_STATUS]
status: COMPLETE
files_specified: 27
workflows_specified: 5
roles_with_full_prompts: 8
has_ch002_example: yes
has_operator_checklist: yes
[/DESIGN_STATUS]
```
