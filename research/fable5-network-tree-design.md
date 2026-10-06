---
title: "Fable 5 Network-Tree Design — EVO 进化史诗网状（系统发育）连载设计 / EVO Phylogenetic Network-Novel Design"
tags: [novel-workflow, network-novel, phylogenetic-tree, graph-model, agents, evolution-novel, design-doc]
created: 2026-07-17
updated: 2026-08-13
status: budding
audience: team
source_quality: A
---

> 拓扑已由 [fable5-story-network-v2.md](fable5-story-network-v2.md) 取代。

# Fable 5 Network-Tree Design — EVO 系统发育网状连载

> **CN 标题**：EVO 进化史诗 · 系统发育树网状（网文式选线）连载设计
> **角色**：本文件是 *设计文档*（design-only）。Auto 模型据此落地 `graph/`、章节 frontmatter、新增角色/工作流。**本文件不实现任何图文件、不写章节正文**（只在 §11 给短选择卡样例）。不改 `research/attic/fable5-network-tree-brief.md`。
> **关系**：本文件 **扩展** [`fable5-workflow-design.md`](fable5-workflow-design.md)（下称"线性设计"）。线性设计的 8 角色 + 5 工作流 + truth 五表 + 双门禁 **全部保留**；本文件只叠加"图层（graph layer）"：数据模型、拓扑、remap、3 个新角色、next-node 循环。冲突时以本文件的图层规则为准，其余以线性设计为准。

---

## 1. English Summary + CN 标题

**English Summary:** This design turns EVO from a single linear 1000-chapter serial into a **phylogenetic network novel (网状选线小说)** while reusing the existing Markdown skill-pack pipeline unchanged. The reader enters a **molecular "newbie village" (新手村)** — RNA world → first cells → LUCA, a low-branching tutorial that teaches the reading UX and the science-gate honesty rules — then navigates a **tree that mostly branches downward (speciation/radiation) plus typed lateral edges** (HGT, endosymbiosis, coevolution, convergence, shared-event, trait-inheritance). Each branch is a different named-species POV ("class"/lineage guild) with a light RPG **trait loadout + trade-off** layer that is narrative-only. The core move is **non-destructive**: every existing linear chapter `chNNN` becomes a **graph node keyed by its own id**, with graph topology carried in per-file YAML frontmatter plus one machine-readable `graph/index.json`; nothing is renamed. Mass extinctions / GOE / snowball become **event nodes** that multiple lanes flow through and that host "同场不同视角" (one event, many clade POVs). Three new roles extend the pipeline — **BranchPlanner** (topology & branch options), **GraphSettler** (writes frontmatter edges, hub pages, `index.json`, choice blocks), **LinkQA** (a third gate: graph integrity + scientifically-legal edges) — and `next-chapter` gains a graph-aware sibling `next-node` driven by an `active_node` cursor in `state.yaml`. Contested splits (eukaryote 2-domain vs 3-domain, sponge-vs-ctenophore basal metazoan) become `[待确认]` edges with a `confidence` field; the pipeline never invents clades. The data model is Markdown-first for v1 but shaped so a later web reader can consume `graph/index.json` directly. `ch002-first-famine` (chemoautotroph, 恩基) and `ch005-goe` (oxygenic photosynthesis, 图拉) are re-cast as the first two post-tutorial branch nodes plus a shared GOE event node, with **zero renames**.

**核心约束（锁定，继承 brief + 线性设计）**：Cursor 原生 Markdown，无 Python 引擎；多物种命名 POV（Mode C，"玩家"=选支线的读者，不是穿越人物）；科学门禁保留（无 PASS 不进 `final/`）；未知科学标 `[待确认]`，禁止把领域通识伪装成某论文事实；只在 `evolution-novel/` 下写；世界观/弧线/角色正文只薄封装（相对链接），不复制；不砍 ~1000 大纲，只**重映射（remap）**；reader 网络可用 Markdown + Mermaid/JSON/YAML，无需 web app（但 `index.json` 预留 web 接口）。

---

## 2. 产品隐喻 / Product Metaphor — 新手村 · 分支选线 · 系统发育导航 · RPG 剧本感

面向读者的四个隐喻（这是 UX 骨架，后面所有数据/角色都服务它）：

| 隐喻 | 进化对应 | 读者体验 | 落地物 |
|------|---------|---------|--------|
| **新手村（molecular 教学区）** | RNA 世界 → 原始汤 → 第一个细胞 → LUCA | 低门槛、短弧、教学式二选一，学会"读章→做选择→看代价"和"[待确认] 是诚实不是 bug" | `graph/START.md` + 3–5 个 `tutorial` 节点 |
| **分支选线（choose-a-lineage）** | 物种形成 / 适应辐射 = 一分多 | 读完一个节点，在章末"🧭 选择下一步"里挑一条谱系继续；像选职业/开新地图 | `clade-hub` 节点 + 章末 choice block |
| **系统发育导航（tree map）** | 系统发育树（F&H Ch.4） | 一张可点的树状总图；"向下"=进入某谱系更深处，"横线"=偷师/结盟/军备竞赛 | `graph/map.md`（Mermaid）+ `hubs/` |
| **RPG 剧本感（lineage guild）** | 能量/繁殖/防御/智力策略（species-archetypes） | 每条支线=一个"流派"，带 trait loadout 与 trade-off；活成这条路线的取舍 | 章 frontmatter `loadout` + 轻数值面板（点缀） |

**一句话产品定义**：EVO = 一棵可以"选着读"的生命之树。你从分子新手村出生，沿系统发育树往下走，每到一个岔口选一条谱系当主角；横向的偷师（HGT）、结盟（内共生/共生）、军备竞赛（协同进化）把不同支线织成网；大灭绝是所有支线共用的"世界事件"，同一场灾难你能换视角重看。

**与线性版并存**：老读者可继续按 `chNNN` 顺序线性读（`children` 里永远有一个 `primary` 主干后继）；新读者可在任意 hub 跳线。两种读法共用同一批章节文件。

---

## 3. 图数据模型 / Graph Data Model

> 设计目标：① 复用现有 `chNNN` 编号做主键，**零重命名**；② 拓扑既能被人读（frontmatter + Mermaid）又能被机器读（`index.json`）；③ 科学不确定性是一等公民（`confidence` + `[待确认]`）。

### 3.1 节点类型 / Node types

| `node_type` | 含义 | 分叉度 | 例 |
|-------------|------|--------|-----|
| `tutorial` | 新手村分子节点（唯一起点区） | 低（多为线性 + 1 处教学岔口） | RNA世界 / 原始汤 / 第一个细胞 / LUCA |
| `story` | 常规谱系 POV 章（一次关键选择） | 1→1 主干后继 + 可选支线 | ch002 恩基（化能自养） |
| `clade-hub` | 分叉枢纽=物种形成/适应辐射点，读者在此选支线 | 1→N | LUCA、真核枢纽、寒武纪爆发、哺乳辐射 |
| `event` | 跨谱系共用地质事件（大灭绝/GOE/雪球） | N→N（多进多出） | ch005-GOE、雪球、二叠纪末、KPg |

约定：`clade-hub` 只是"分叉度高、且承担选择菜单"的 `story`/`tutorial` 特例；实现上用 `node_type: clade-hub` 标记即可，不需要独立文件夹。`event` 节点可以既是一章正文，也可以是纯枢纽页（无正文，只有多视角链接与注释）。

### 3.2 边类型 / Edge types

主干"向下"用 `descent`；其余是横向科学关系。每条边是有向的（除注明双向），带可选 `confidence` 与 `note`。

| `type` | 语义 | 方向 | 科学锚（F&H） | 备注 |
|--------|------|------|---------------|------|
| `descent` | 世系继承 / 物种形成（树往下） | parent → child | Ch.16 物种形成、Ch.4 树 | 每个非起点节点 **必须** 有 ≥1 条 `descent` 入边 |
| `radiation` | 适应辐射（一祖爆发多支） | hub → children[] | Ch.16、Ch.18 | 语法糖：= 一个 `clade-hub` 拥有多条 `descent` 出边；`radiation` 边只用于标注"这是一次辐射事件"的语义标签 |
| `endosymbiosis` | 内共生融合（两谱系并成一支） | two parents → child | Ch.5、Ch.17 | **合并节点**：child 有 2 条入边（宿主 + 内共生体）。线粒体、质体 |
| `hgt` | 水平基因转移（偷师功法） | donor → acceptor | Ch.4（树与网）、Ch.15 | 横向，不改主干世系 |
| `coevolution` | 协同进化 / 军备竞赛 / 互利 | A ↔ B（双向） | Ch.10、Ch.11、Ch.12 | 捕食-被捕食、宿主-寄生、传粉者-花 |
| `convergence` | 趋同进化（异源同功） | A ~ B（无祖裔，注释性） | Ch.10、Ch.4 | 眼睛、飞行、流线体型；**不是**祖先关系 |
| `shared-event` | 谱系节点 ↔ 事件节点 | node ↔ event | Ch.17、Ch.18 | "同场不同视角"的挂钩边 |
| `trait-inheritance` | 性状/金手指的传承来源 | trait-origin → later nodes | 贯穿 | 追踪 mitochondria/Hox/eyes 的"物品谱系"，供伏笔回收 |

### 3.3 ID 规范 / ID scheme

- **主键 `node_id`**：映射自现有大纲的节点 **直接用 `chNNN`**（ch001–ch1000），**不改名**。这是 Occam 选择——复用既有编号，避免全库重排。
- **网络新增节点**（原 1000 大纲里没有、纯为选线补的支线/枢纽，多为 `[推测]` 支线）：用命名空间前缀 `nd-<clade>-<seq>`，如 `nd-fungi-003`。这样一眼可分"大纲章"vs"网络补节点"，且不与 `chNNN` 撞号。
- **事件节点**：`ev-<slug>`，如 `ev-goe`、`ev-snowball`、`ev-permian`、`ev-kpg`。一个事件节点可同时**别名**某个已定稿章（如 `ev-goe` alias `ch005`）。
- **clade 谱系车道 ID**：`clade` 字段取受控词表（见 §4.3），如 `mol`（分子）、`bac`、`arc`、`euk`、`plantae`、`fungi`、`metazoa`、`arthropoda`、`chordata`、`tetrapoda`、`amniota`、`dinosauria`、`mammalia`、`primates`、`homo`。
- **边 ID**（`index.json` 内）：`<from>__<type>__<to>`，如 `ch005__shared-event__ev-goe`。

### 3.4 章节文件 frontmatter schema（叠加在现有章上）

现有章是纯 Markdown 正文；本设计要求 GraphSettler 在文件顶部写入 YAML frontmatter（正文不动）。Schema：

```yaml
---
node_id: ch005                 # 主键；大纲章=chNNN，网络补节点=nd-<clade>-<seq>
node_type: story               # tutorial | story | clade-hub | event
title: 第一卷 · 大氧化
clade: bac                     # 受控词表（§4.3）；euk 起源节点可双 clade
era: 太古宙晚期                 # 人读地质代
time_bp: "2.4e9"               # 距今年数（科学计数法字符串，供排序/单调校验）
pov_name: 图拉                  # Mode C 命名 POV
pov_species: 产氧蓝藻谱系
parents:                       # descent/endosymbiosis 入边来源 node_id
  - ch004
children:                      # descent 出边（主干 + 支线）；primary=线性默认后继
  - {to: ch006, kind: primary}
  - {to: nd-bac-014, kind: branch, teaser: "留在厌氧避难所，赌氧气退潮"}
edges:                         # 横向/事件边
  - {to: ev-goe, type: shared-event, note: "本章即 GOE 的蓝藻视角"}
  - {to: nd-arc-002, type: hgt, confidence: A, note: "抗氧酶基因横传"}
traits_gained: [oxygenic-photosynthesis]   # 本节点解锁的金手指
traits_carried: [proton-gradient-atp, chemoautotrophy]  # 继承的 loadout
loadout:                       # RPG 轻层（§10）——叙事用，非游戏 UI
  strategy: 光合自养
  tradeoff: "产氧=自我中毒；绑定光照层"
  panel: {繁殖力: 高, 存活率: 高, 世代时间: 8-10h, 环境适应性: 中, 突变潜力: 中}
event_refs: [ev-goe]
science_claims: [S-011, S-012]  # 指向 truth/science-claims.md
foreshadow: {plant: [F-004-endosymbiosis-preview], payoff: []}
gates: {science: PASS, craft: PASS, link: PASS}  # 三门禁快照
confidence: A                   # 本节点在树上的定位置信（争议节点=待确认）
status: final                   # draft | final
---
```

约束：`parents`/`children` 必须与对方节点**互为镜像**（child 的 parents 里要有本节点；否则 LinkQA FAIL，见 §8.4）。`time_bp` 沿 `descent` 边**单调不倒流**（回溯叙事需显式 `flashback: true`）。

### 3.5 机器可读图 / `graph/index.json`（为 web reader 预留）

单一事实源之外的**派生**索引（由 GraphSettler 从各章 frontmatter 生成，不手写）：

```json
{
  "version": 1,
  "updated": "2026-07-17",
  "nodes": [
    {"id": "ch002", "type": "story", "clade": "bac", "era_bp": 3.8e9,
     "pov": "恩基", "title": "第一卷 · 饥荒", "path": "evo-novel/chapters/final/ch002-first-famine.md",
     "traits": ["chemoautotrophy"]},
    {"id": "ch005", "type": "story", "clade": "bac", "era_bp": 2.4e9,
     "pov": "图拉", "title": "第一卷 · 大氧化", "path": "evo-novel/chapters/final/ch005-goe.md",
     "traits": ["oxygenic-photosynthesis"]},
    {"id": "ev-goe", "type": "event", "era_bp": 2.4e9, "title": "大氧化事件"}
  ],
  "edges": [
    {"id": "ch002__descent__ch005", "from": "ch002", "to": "ch005", "type": "descent"},
    {"id": "ch005__shared-event__ev-goe", "from": "ch005", "to": "ev-goe", "type": "shared-event"}
  ]
}
```

> `index.json` 是**派生产物**：canonical 是各章 frontmatter；`index.json` 可随时由 frontmatter 重建。web reader 只需读这一个文件即可画图 + 路由。

---

## 4. v1 树拓扑 / Tree Topology

### 4.1 中枢 Mermaid 图（hub overview）

> 落地到 `graph/map.md`。实线=`descent`/`radiation`（树往下）；虚线=横向边。这是 v1 骨架，非全 1000 节点。

```mermaid
graph TD
    %% ===== 新手村：分子教学区 =====
    RNA[tutorial: RNA世界]:::tut --> PROTO[tutorial: 原始汤/protocell]:::tut
    PROTO --> CELL[tutorial: 第一个细胞]:::tut
    CELL --> LUCA{{clade-hub: LUCA<br/>第一次选线}}:::hub

    %% ===== 三域主干 =====
    LUCA -->|descent| BAC[bac 车道<br/>细菌]:::story
    LUCA -->|descent| ARC[arc 车道<br/>古菌]:::story

    %% 新手村第一个真正岔口（§11 worked example）
    BAC --> CHEMO[ch002 恩基<br/>化能自养]:::story
    CHEMO -->|primary descent| PHOTO[ch005 图拉<br/>产氧光合]:::story
    CHEMO -.->|branch| ANAER[nd-bac-014<br/>留守厌氧避难所]:::story

    %% ===== 共用事件：大氧化 =====
    PHOTO -.->|shared-event| GOE[[ev-goe 大氧化]]:::event
    ANAER -.->|shared-event| GOE
    ARC -.->|shared-event| GOE

    %% ===== 真核枢纽：内共生融合（两父） =====
    ARC ==>|host| EUKN[euk 起源<br/>真核枢纽]:::hub
    PHOTO ==>|endosymbiont 线粒体/质体| EUKN
    EUKN:::pending
    EUKN --> EUK{{clade-hub: 真核辐射}}:::hub

    %% ===== 真核三大支 =====
    EUK -->|descent| PLA[plantae 植物]:::story
    EUK -->|descent| FUN[fungi 真菌]:::story
    EUK -->|descent| MET[metazoa 动物]:::story

    %% ===== 动物往下 =====
    MET --> CAMB{{clade-hub: 寒武大爆发}}:::hub
    CAMB -->|descent| ART[arthropoda 节肢]:::story
    CAMB -->|descent| CHO[chordata 脊索]:::story
    CHO --> TET[tetrapoda 四足]:::story
    TET --> AMN{{clade-hub: 羊膜辐射}}:::hub
    AMN -->|descent| DIN[dinosauria 恐龙→鸟]:::story
    AMN -->|descent| MAM[mammalia 哺乳]:::story
    MAM --> PRI[primates 灵长]:::story
    PRI --> HOM[homo 人属]:::story

    %% ===== 横向边示例 =====
    BAC -.->|hgt| ARC
    PLA -.->|coevolution 传粉| ART
    CHO -.->|convergence 眼睛| ART

    %% ===== 共用大灭绝事件 =====
    AMN -.->|shared-event| PERM[[ev-permian 二叠末]]:::event
    DIN -.->|shared-event| KPG[[ev-kpg 白垩末]]:::event
    MAM -.->|shared-event| KPG

    classDef tut fill:#eef7ff,stroke:#4a90d9;
    classDef hub fill:#fff3cd,stroke:#d9a441,stroke-width:2px;
    classDef story fill:#eafbea,stroke:#4caf50;
    classDef event fill:#fde2e2,stroke:#d94a4a,stroke-width:2px;
    classDef pending stroke-dasharray: 5 5,stroke:#999;
```

### 4.2 主干（trunks）v1 清单

| 车道 `clade` | 内容 | 对应大纲卷 | F&H | 备注 |
|---|---|---|---|---|
| `mol` | RNA世界→原始汤→第一个细胞→LUCA | vol1 前段 (ch001–00x) | 17 | = 新手村 |
| `bac` | 细菌：化能自养→产氧光合→GOE | vol1 (ch002/ch005 所在) | 3,17 | 已有两定稿 |
| `arc` | 古菌：极端环境→（真核宿主谱系） | vol1–2 | 17,4 | Asgard 争议 → 待确认 |
| `euk` | 真核起源（内共生合并枢纽）→有性→群体遗传 | vol2 (ch066–155) | 5–9,17 | 双父合并节点 |
| `plantae` / `fungi` / `metazoa` | 真核三大支 | vol2 末→vol3 起 | 6–9,18 | 第二次大选线 |
| `arthropoda` / `chordata` | 寒武辐射两大支 | vol3 (ch156–265) | 18,19,10,15 | clade-hub=寒武爆发 |
| `tetrapoda` | 登陆→四足 | vol4 (ch266–355) | 18,16,12 | |
| `amniota` | 羊膜辐射（→恐龙/哺乳） | vol5–6 | 10–13,16 | clade-hub |
| `dinosauria` | 中生代→鸟 | vol6 (ch426–555) | 18,11,16 | KPg 幸存=鸟 |
| `mammalia` | 哺乳辐射 | vol7 (ch556–665) | 10–13,15 | |
| `primates`/`homo` | 灵长→人属→文明 | vol8 (ch666–755) | 20,14 | |
| （扩展） | 人类世/他星/框架收束 | vol9–11 | 14,1–4,19 | `[推测]` 支线多 |

### 4.3 受控词表 / clade vocabulary（禁止即兴造 clade）

只有下列 `clade` 值可用（新增须人工加词表 + LinkQA 放行）：
`mol, bac, arc, euk, plantae, fungi, metazoa, porifera, ctenophora, cnidaria, arthropoda, chordata, tetrapoda, amniota, dinosauria, aves, mammalia, primates, homo, anthropocene, xeno`（`xeno`=他星/硅基，全为 `[推测]`）。

---

## 5. 线性 ~1000 大纲 → 图节点 remap

> 原则：**不重写、不改号、不删大纲**。remap = 给每个 `chNNN` 补一层图元数据。这是把线性大纲"投影"到树上，而非另起炉灶。

### 5.1 Remap 算法（Auto 可执行）

对 [00-series-outline-v1.md](attic/outline-v1/00-series-outline-v1.md) 的每一卷、每一章块：

1. **定车道（clade）**：按该章 F&H 主轴 + 地质代，从 §4.3 词表选一个 `clade`。卷↔车道大致映射见 §4.2 表（vol1→mol/bac/arc，vol2→euk，vol3→metazoa/arthropoda/chordata，…）。
2. **连主干 `descent`**：同车道内，`chN` 的 `parents = [chN-1 的同车道前驱]`；`children` 加 `{to: chN+1, kind: primary}`。→ 保证线性可读性（老读者顺着 primary 走 = 原线性小说）。
3. **标 `clade-hub`**：卷首/适应辐射点/门类爆发点的那一章设 `node_type: clade-hub`，给它 **多条 `descent` 出边**（primary + ≥1 branch），branch 指向下一车道的首章或网络补节点 `nd-*`。→ 这就是"分支选线"。
4. **抽 `event` 节点**：大灭绝/GOE/雪球章 → 建/连 `ev-*` 事件节点，相关车道章挂 `shared-event` 边。→ 跨支线复用。
5. **加横向边**：扫大纲文字，凡出现"内共生/水平基因转移/协同进化/趋同/传粉/军备竞赛"→ 加对应 `endosymbiosis|hgt|coevolution|convergence` 边（有争议标 `confidence: 待确认`）。
6. **挂 `trait-inheritance`**：跨卷伏笔表（story-arcs.md：线粒体内共生/有性生殖/Hox/眼睛/鸟）→ 在"起源节点"与"回收节点"之间连 `trait-inheritance` 边，`truth/foreshadow.md` 同步。

> 算法产物：每章一段 frontmatter + 全局 `index.json`。**不产生新正文**（新 `nd-*` 支线节点先建"占位 stub"，等 next-node 循环再补写正文）。

### 5.2 remap 示例（vol1–3，节选）

| chNNN | clade | node_type | parents | children (primary/branch) | 横向/事件边 | 备注 |
|-------|-------|-----------|---------|---------------------------|-------------|------|
| ch001 | mol | tutorial | — (起点) | ch002(primary) | — | 新手村首节点（生命起源蓝图） |
| ch002 | bac | story | ch001 | ch005(primary), nd-bac-014(branch) | shared-event→(无) | 恩基·化能自养（已定稿） |
| ch005 | bac | story | ch002/ch004 | ch006(primary), nd-euk-001(branch=内共生入口) | shared-event→ev-goe; endosymbiosis→euk枢纽 | 图拉·GOE（已定稿）|
| ch066 | euk | clade-hub | ch0xx(bac), ch0yy(arc) | ch067(primary), nd-fungi-001, nd-plantae-001 | endosymbiosis(两父); confidence:待确认 | 真核起源=双父合并枢纽 |
| ch076–100 | euk | story | 链式 | 链式 primary | — | 群体遗传（F&H 6–9），低分叉教学段 |
| ch156 | metazoa | clade-hub | ch155 | ch157(primary=chordata), nd-arthropoda-001(branch) | radiation | 寒武爆发=第三次大选线 |
| ch185–205 | metazoa | story | 链式 | 链式 | convergence→(眼睛，多支) | 系统发育/发育（F&H 4,15,19） |
| ch206–225 | metazoa | story | 链式 | 链式 | trait-inheritance←Hox | Evo-Devo（Hox 回收） |
| ch265 | chordata/metazoa | clade-hub | ch264 | ch266(primary=tetrapoda登陆) | shared-event→ev-ordovician | 卷末物种形成/灭绝 |

> 说明：`ch003/ch004` 是线性设计里"待补的一卷中段"（第一个细胞→代谢竞争→光合前奏），remap 时先建 stub（`status: draft`, 无正文），保证 `ch002→ch005` 的 descent 链不断裂。

### 5.3 remap 覆盖策略（不逐章列 1000 行）

- **批处理，非人工逐章**：Auto 按 §5.1 算法遍历 11 个卷表，每卷输出一张 remap 表（如 §5.2）。全量 remap 表落在 `graph/remap/vol-NN.md`，不塞进本设计文档。
- **优先级**：先 remap vol1–3（已有定稿 + 新手村所在），再随 next-node 推进逐卷补。
- **stub 规则**：未写正文的大纲章只建 frontmatter stub（`status: draft`），可入图、可导航到但正文显示"🚧 待连载"。

---

## 6. 跨支线连接 / Cross-branch Links

三种把"树"织成"网"的机制：

### 6.1 共用事件节点（shared-event）
大灭绝/GOE/雪球 = `ev-*` 节点。多条车道用 `shared-event` 边挂上去。事件节点本身可以是一页 hub（列出"从哪些视角看这场灾难"），也可以 alias 一章正文。清单（v1）：`ev-goe`(ch005), `ev-snowball`, `ev-ordovician`, `ev-permian`, `ev-kpg`, `ev-anthropocene`。

### 6.2 同场不同视角（one event, many POV）
一个 `event` 节点聚合 ≥2 个 `story` 节点，每个是不同 clade 对同一事件的体验。例：`ev-goe` 聚合
- `ch005`（蓝藻图拉视角：氧气=胜利/杠杆）
- `nd-bac-014`（厌氧菌视角：氧气=毒气/末世）
读者在 `ev-goe` 页可横跳这两个 POV。→ 实现"同一场大氧化，赢家与受害者两副面孔"。写作规则：多视角节点**科学事实必须一致**（同一 `time_bp`、同一 `science_claims`），只有 POV/情绪不同（LinkQA 校验，§8.4）。

### 6.3 性状传承边（trait-inheritance）= 金手指的"物品谱系"
把 story-arcs.md 的跨卷伏笔做成可追踪的边。每个金手指有一个 `trait_id` 与"起源节点→后续节点"的传承链：

| trait_id | 起源节点 | 传承到 | truth 挂钩 |
|----------|---------|--------|-----------|
| `oxygenic-photosynthesis` | ch005 | 全 euk 光合支 | S-011 / F-004 |
| `mitochondrion-endosymbiosis` | euk 枢纽(ch066) | 全 euk 车道 | F-001 |
| `sexual-reproduction` | vol2 某节点 | 全 euk 车道 | F-002 |
| `hox-toolkit` | vol3 (ch206–225) | 全 bilateria | F-003 |
| `image-forming-eye` | 寒武多支 | convergence 边连独立起源支 | — |
| `bird-survivorship` | vol6 KPg | 贯穿后卷 | story-arcs 表 |

`trait-inheritance` 边与 `truth/foreshadow.md` 双向一致（plant 在起源节点，payoff 在传承节点）。眼睛/飞行等**多次独立起源**用 `convergence` 边（非祖裔）而不是 `trait-inheritance`。

---

## 7. 读者 UX（Markdown v1）/ Reader UX

### 7.1 目录布局（★=本设计新增；不动现有章文件位置）

```
evo-novel/
├── chapters/
│   ├── final/chNNN-<slug>.md         现有：定稿章 = 图节点（加 frontmatter + 章末 choice block）
│   └── drafts/                        现有：在制品
├── graph/                            ★ 读者网络层（Markdown + 派生 JSON）
│   ├── START.md                      ★ 新手村入口（读者第一页）
│   ├── map.md                        ★ 全树 Mermaid 总图（§4.1）
│   ├── index.json                    ★ 机器可读图（派生，web reader 入口）
│   ├── hubs/                         ★ clade-hub 选择菜单页
│   │   ├── hub-luca.md               ★ 第一次选线
│   │   ├── hub-eukarya.md            ★
│   │   ├── hub-cambrian.md           ★
│   │   └── ...                       （每个 clade-hub 一页）
│   ├── events/                       ★ 共用事件"同场不同视角"页
│   │   ├── ev-goe.md                 ★
│   │   └── ...
│   └── remap/                        ★ 逐卷 remap 表（§5.3）
│       └── vol-01.md ...
```

### 7.2 `START.md`（新手村入口）
内容：一句世界观 kicker + "你是一段还没有名字的化学反应" + 教学说明（怎么读、怎么选、[待确认] 是什么）+ 指向第一个 `tutorial` 节点的单一"开始"链接。**新手村只给最小选择**（多为"继续"），到 `hub-luca` 才出现第一次真正的多选。

### 7.3 clade-hub 页（选择菜单）
每个 hub 页固定结构：① 本枢纽科学背景（≤100字，如"这是一次适应辐射"）；② 选项卡列表（每条 = 一条支线 = 一个 `descent` child），每卡含：谱系名 / POV 流派 / 一句 teaser / trade-off 预告 / 链接；③ "回上层"链接。

### 7.4 章末选择块（choice block）
每个 `final/chNNN` 正文末尾追加统一区块（GraphSettler 生成，读 frontmatter `children`+`edges`）：

```markdown
## 🧭 选择下一步
- ➡️ **主线**：[chNNN+1 标题](../final/chXXX-slug.md) — 一句 teaser
- 🌿 **支线**：[nd-clade-seq 标题](...) — teaser（trade-off 预告）
- 🔀 **横向**：偷师/结盟 → [目标节点](...)（hgt/coevolution，注明关系）
- 🌋 **同场**：本章也是 [ev-goe](../events/ev-goe.md) 的一个视角
- ↩️ **返回**：[本谱系枢纽](../hubs/hub-xxx.md) ｜ [全树地图](../map.md)
```

### 7.5 回溯规则（backtracking）
- 每个节点 frontmatter 有 `parents`，choice block 底部恒有"返回枢纽/返回地图"。→ 读者永不迷路。
- **枢纽是稳定路标**：hub 页是可反复回到的存档点；读者可从任一 hub 换选另一条没读过的支线。
- **无死路**：`clade-hub` 之外的普通 story 节点至少有一条 `primary` 出边；车道末端（如某支灭绝）必须 `shared-event` 回到一个 `event` 节点或指回最近 hub，不留悬空。
- **线性兜底**：只想顺着读的读者，一路点 `➡️ 主线` 即可读到接近原线性小说的序列。

---

## 8. 写作/agent 流水线变更 / Pipeline Changes

> **保留线性设计的 8 角色 + truth 五表 + 双门禁**。本设计**新增 3 角色 + 1 门禁 + 1 工作流**，并让 `next-chapter` 升级为图感知的 `next-node`。图相关机读区块沿用 `[TAG]...[/TAG]` 规范。

### 8.1 角色增量总览

| 角色 | 状态 | 职责变化 |
|------|------|---------|
| Router | 改 | 读 `state.yaml.active_node` + reader choice；可 route 到 `next-node` |
| Planner | 改 | 在 `[PLAN]` 追加 `clade`/`parents`/建议 `children` 分支候选 |
| Composer | 沿用 | 施工包不变；额外把 `traits_carried` 塞进禁忌/连续性 |
| Writer | 沿用 | 正文不变；**不写 frontmatter/choice block**（交 GraphSettler） |
| ScienceQA | 沿用 | 科学门禁不变 |
| Reviewer | 沿用 | 技法门禁不变 |
| Polisher | 沿用 | 去 AI 味不变 |
| Settler | 改 | 落账时**调用 GraphSettler**处理图层，再更新 truth |
| **BranchPlanner** | ★新 | 决定节点在树上的拓扑：clade、父、子分支选项、横向边 |
| **GraphSettler** | ★新 | 写章 frontmatter、hub 页、choice block、`index.json` |
| **LinkQA** | ★新 | 第三门禁：图完整性 + 科学合法边 |

### 8.2 BranchPlanner — `agents/branch-planner.md`（OUTPUT CONTRACT）
在 Planner 之后、Composer 之前运行；把"下一章写什么"落到"这一章在树上是哪个节点、连哪些边"。

```
# 角色：BranchPlanner（拓扑规划）
必读：上游 [PLAN]、graph/index.json、目标车道所在 remap/vol-NN.md、evolution-as-system.md（六法则）、§4.3 clade 词表
规则：
- clade 只能取受控词表；越表即造 clade → 停并报错。
- 每个非起点节点必须给 ≥1 条 descent 入边（parents）。
- time_bp 沿 descent 单调不倒流；违背需 flashback:true 并说明。
- 横向边（hgt/endosymbiosis/coevolution/convergence）须科学可成立，争议标 confidence:待确认。
- clade-hub 至少给 1 primary + 1 branch child（branch 可指向新 nd-* stub）。

## OUTPUT CONTRACT
[BRANCH_PLAN]
node_id: chNNN | nd-<clade>-<seq>
node_type: tutorial | story | clade-hub | event
clade: <受控词表值>
time_bp: <科学计数法>
parents: [<node_id>...]
children:
  - {to: <node_id>, kind: primary}
  - {to: <node_id>, kind: branch, teaser: <一句>}
lateral_edges:
  - {to: <node_id>, type: hgt|endosymbiosis|coevolution|convergence, confidence: S|A|B|待确认, note: <>}
event_edges: [{to: ev-<slug>, type: shared-event, note: <>}]
traits_gained: [<trait_id>...]
traits_carried: [<trait_id>...]
new_stub_nodes: [<为 branch 目标新建的 nd-* 占位，含最小 title/clade/time_bp>]
topology_checks: [<声明满足的约束：单调时间/父子镜像/词表内>]
[/BRANCH_PLAN]
```

### 8.3 GraphSettler — `agents/graph-settler.md`（OUTPUT CONTRACT）
在门禁全 PASS 后、由 Settler 调用。**唯一被授权写 frontmatter / hub / choice block / index.json 的角色**。

```
# 角色：GraphSettler（图层落账）
前置：science∈{PASS,PASS_WITH_PENDING} ∧ craft∈{PASS,PASS_WITH_NOTES} ∧ link=PASS
必读：[BRANCH_PLAN]、[DRAFT_META]、既有 graph/index.json、目标章正文
动作顺序：
1. 在 final/chNNN 正文顶部写/更新 YAML frontmatter（§3.4 schema）。
2. 追加/更新章末"🧭 选择下一步"choice block（§7.4），链接来自 children+edges。
3. 对每个 new_stub_nodes 建占位文件（frontmatter + "🚧 待连载"）。
4. 更新受影响的 hub 页（新增/调整选项卡）与 events 页（同场视角新增链接）。
5. 从全库 frontmatter 重建 graph/index.json（派生，非手写）。
6. 校验父子镜像：给每个 child/parent 补反向引用。

## OUTPUT CONTRACT
[GRAPH_SETTLE]
node_id: chNNN
frontmatter_written: true
choice_block_written: true
stubs_created: [<nd-*>...]
hubs_updated: [<hub-*.md>...]
events_updated: [<ev-*.md>...]
index_json_rebuilt: true
back_refs_fixed: [<对方节点补的反向边>...]
[/GRAPH_SETTLE]
```

### 8.4 LinkQA — `agents/link-qa.md`（第三门禁 · OUTPUT CONTRACT）
与 ScienceQA/Reviewer 并列的图门禁。**进 `final/` 需三门禁齐 PASS**（在原双门禁基础上加 Link）。

```
# 角色：LinkQA（图完整性 + 科学合法边门禁）
必读：[BRANCH_PLAN]、目标章 frontmatter、graph/index.json、§3.2 边类型表、§4.3 词表
判定清单：
- 无悬空边：每条边两端节点都存在（或已建 stub）。
- 父子镜像：parents/children 与对方互指。
- 时间单调：time_bp 沿 descent 不倒流（除非 flashback:true）。
- clade 合法：clade ∈ 受控词表。
- 边科学合法：endosymbiosis=双父合并；hgt 不改主干世系；convergence 无祖裔关系；争议边有 confidence:待确认。
- 同场一致：shared-event 聚合的多 POV 节点，science_claims/time_bp 一致。
- 无孤岛/死路：非 hub 节点有 primary 出边；末端指回 event 或 hub。

## PASS/FAIL：
- 悬空边 / 父子不镜像 / 时间倒流(无 flashback) / 越词表造 clade / 编造祖裔关系 → FAIL。
- 争议但已标 confidence:待确认 → PASS_WITH_PENDING。

## OUTPUT CONTRACT
[LINK_REPORT]
node_id: chNNN
verdict: PASS | PASS_WITH_PENDING | FAIL
checks:
  - item: 无悬空边 | result: PASS|FAIL | note: <>
  - item: 父子镜像 | result: PASS|FAIL | note: <>
  - item: 时间单调 | result: PASS|FAIL | note: <>
  - item: clade合法 | result: PASS|FAIL | note: <>
  - item: 边科学合法 | result: PASS|PASS_WITH_PENDING|FAIL | note: <>
  - item: 同场一致 | result: PASS|FAIL|NA | note: <>
  - item: 无孤岛死路 | result: PASS|FAIL | note: <>
required_fixes: [<导致 FAIL 的必改；无则空>]
pending_edges: [<confidence:待确认 的边，逐条>]
[/LINK_REPORT]
```

### 8.5 `next-chapter` → `next-node`（工作流升级）
新增 `workflows/next-node.md`（`next-chapter` 保留为其"主线特例"）。接力顺序：

1. **Router** 读 `state.yaml.active_node` + `reader_choice`（若有）→ 判定要写的目标节点，输出 `[ROUTE]`（新增 `active_node`, `chosen_edge`）。
2. **Planner** → `[PLAN]`（含 clade/分支候选）。
3. **BranchPlanner** → `[BRANCH_PLAN]`（拓扑 + 边 + stub）。
4. **Composer** → `[COMPOSER_PACK]`（追加 traits_carried 连续性/禁忌）。
5. **Writer** → 写 `drafts/`，`[DRAFT_META]`（**不写 frontmatter/choice block**）。
6. **ScienceQA** → `[SCIENCE_REPORT]`；7. **Reviewer** → `[CRAFT_REPORT]`；8. **LinkQA** → `[LINK_REPORT]`。
9. **门禁判定**：三门禁齐 PASS → 10；否则回对应修复（science→5 循环 / craft→writer 重写 / link→BranchPlanner 修拓扑），沿用线性设计的"最多重试 2 轮"熔断。
10. **Polisher** → 去 AI 味。
11. **Settler → 调 GraphSettler**：先 GraphSettler 落图层（frontmatter/choice/hub/index.json），再 Settler 更新 truth 五表 + `state.yaml`（`active_node` 前移；若来自 reader_choice 则记录路径）。

**`state.yaml` 图层增量字段**：

```yaml
active_node: ch005          # 当前游标节点
reader_choice: none         # 读者选的下一条边(node_id) 或 none(=走 primary)
frontier: [nd-bac-014, nd-euk-001]  # 已建 stub、待补正文的分支前沿
graph_version: 1
```

> Auto 默认策略：无 `reader_choice` 时沿 `primary` 深度优先推进主干（≈线性）；有 reader_choice 时切到该支线并把原主干后继压入 `frontier` 待办。

### 8.6 工作流其余变更
- `takeover.md`：接管既有章时，额外跑一遍 remap（§5.1）为老章补 frontmatter + 建 `index.json`。
- `audit-only.md`：三门禁（+LinkQA）只读跑；新增"图健康检查"（悬空边/孤岛/时间倒流统计）。
- `new-book.md`：骨架多建 `graph/` 目录 + `START.md` + 空 `index.json`。
- `science-fix.md`：不变（科学修复不碰拓扑）。

---

## 9. 树上的科学约束 / Science Constraints on the Tree

铁律：**不即兴造分支，不把争议画成定论**。树拓扑本身要过科学门禁。

1. **只用受控 clade 词表（§4.3）**：越表即 FAIL。新增 clade 需人工确认有 F&H/权威系统学支持。
2. **争议分裂 → `[待确认]` 边 + `confidence` 字段**（不删、不假装确定）：
   - **真核起源**：三域（Woese）vs 二域（Asgard 古菌内嵌，Eukarya 源自古菌）之争 → `arc→euk` 的 `descent`/`endosymbiosis` 边标 `confidence: 待确认`，注释诚实并列两说。[待确认]
   - **基础后生动物分裂**：海绵（Porifera）vs 栉水母（Ctenophora）谁是姐妹群 → `metazoa` 枢纽下该 `descent` 边标 `confidence: 待确认`。[待确认]
   - **线粒体宿主身份**（何种古菌谱系）→ `endosymbiosis` 边 note 标不确定。[待确认]
3. **横向边须机制成立**：`endosymbiosis` 必须双父合并（宿主+内共生体，如线粒体=α-变形菌、质体=蓝藻）；`hgt` 只转基因不改主干世系；`convergence` 严禁写成祖裔（眼睛/飞行是异源同功）。
4. **时间单调**：`descent` 边 `time_bp` 不倒流；事件节点 `time_bp` 必须与相连车道章一致（如 `ev-goe`≈24亿年前）。
5. **同场事实一致**：一个 `event` 的多 POV 节点，科学主张与年代必须一致，只有视角不同（§6.2）。
6. **证据链沿用线性设计**：每条 `science_claim` 挂 `evidence`（DOI/F&H 章/URL）；无源→`[待确认]`，关键机制不得静默定论（承 sources.md Round-2 D 条）。
7. **推测支线显式标 `[推测]`**：vol10 他星/硅基（`clade: xeno`）整支为 `[推测]`，frontmatter `confidence: 推测`，choice block 注明"这是外推，非地球史实"。

---

## 10. RPG 轻层 / Light RPG Layer

原则：**叙事服务优先，拒绝游戏 UI 膨胀**。"build"=谱系的 trait loadout + trade-off，只在需要时点缀，不做血条/技能树界面。

### 10.1 Trait loadout（frontmatter `loadout` + `traits_*`）
每个节点携带：
- `traits_carried`：从祖先继承的金手指（受控 `trait_id` 表：`chemoautotrophy / oxygenic-photosynthesis / mitochondrion-endosymbiosis / sexual-reproduction / hox-toolkit / image-forming-eye / amniotic-egg / endothermy / powered-flight / big-brain` …）。
- `traits_gained`：本节点新解锁的金手指（同时是 `trait-inheritance` 边的起点 + `foreshadow.md` plant）。
- `loadout.tradeoff`：**每个金手指必须写代价**（承世界法则三 trade-off；也是技法门禁项）。例：光合→自我氧中毒；大脑→难产+高能耗；飞行→骨骼脆弱。

### 10.2 轻数值面板（point-in, not always-on）
沿用 `evolution-as-system.md` 的 5 维（繁殖力/存活率/世代时间/环境适应性/突变潜力），放 frontmatter `loadout.panel`，供 hub 选项卡做"流派对比"，**正文里偶尔出现即可，不喧宾夺主**（world 已锁定此约束）。

### 10.3 流派=species-archetypes
hub 选项卡的"流派"直接引 `characters/species-archetypes.md` 的能量/繁殖/防御/智力四类策略（光合=躺赢流、捕食=战斗流、共生=组队流、寄生=老六流…），**相对链接引用不复制**。读者"选支线"≈"选流派"。

### 10.4 硬边界（禁止项）
- 不做血条/经验值/等级数字的正文弹窗（除 world 允许的克制面板）。
- 不引入"玩家操作"叙事（读者是选线者，不是穿越角色，承 brief 约束 4）。
- 数值不得凌驾科学：面板是科普隐喻，冲突时以科学为准。

---

## 11. Worked Example — 新手村 → 第一次分岔 → GOE 同场双视角

> 只给短选择卡与结构示意（brief 允许的唯一 prose），不写整章。

### 11.1 新手村流 → 第一个真岔口
路径：`START.md` →（教学，几乎无选择）→ `ch001` 生命起源 → `ch002` 恩基·化能自养 → 到达 **第一次分支选择**：进入光合，还是留守厌氧？

`ch002` 章末 choice block（示意）：

```markdown
## 🧭 选择下一步
- ➡️ **主线**：[ch005 · 大氧化 → 学会用光造能量](../final/ch005-goe.md)
  — 图拉的谱系把太阳变成粮仓。代价：它们即将毒死自己脚下的整个世界。
- 🌿 **支线**：[nd-bac-014 · 留守厌氧避难所](../final/nd-bac-014-refuge.md)
  — 不赌光合，钻进无氧的深泥与热液。代价：把整颗行星的地表让给别人。
- ↩️ **返回**：[LUCA 枢纽](../hubs/hub-luca.md) ｜ [全树地图](../map.md)
```

### 11.2 两张选择卡（短样例）

**选择卡 A — 光合支（→ ch005 图拉）**
```
🌿 支线：产氧光合（Oxygenic Photosynthesis）
POV：图拉 · 蓝藻谱系 ｜ 流派：光合躺赢流
金手指：oxygenic-photosynthesis —— 用光子撬动质子梯度，自造能量
Trade-off：产生的氧气会氧化自己的酶与膜（自我中毒）；被绑定在有光的浅层
科学锚：F&H Ch.3/17；GOE ≈24亿年前（Kasting 1993）
你将读到：一个复制错误如何点燃一颗行星，也如何埋下第一次全球中毒
```

**选择卡 B — 厌氧留守支（→ nd-bac-014）**
```
🌿 支线：厌氧避难所（Anaerobic Refugia）
POV：恩基后裔（未命名谱系）｜ 流派：小众独门/化能流
金手指：无新增；深化 chemoautotrophy（热液/硫代谢）
Trade-off：放弃地表与阳光红利；世代扩张慢，但对即将到来的"氧气末世"免疫
科学锚：F&H Ch.17；碱性热液喷口（Lane & Martin 2010）
你将读到：当别人赌上光合，有一支选择躲进黑暗——并因此在大氧化里活了下来
```

### 11.3 同场事件 `ev-goe`（一场大氧化，两副面孔）
`graph/events/ev-goe.md` 结构（示意，非正文）：

```markdown
# 🌋 事件：大氧化（GOE ≈ 24 亿年前）
科学：大气 O₂ 从 <0.001% 升至 1–2%（BIF 为证）。对不同谱系是天堂或地狱。[F&H Ch.3,17; Kasting 1993]

## 从两个视角重看这场灾难
- 🟢 **赢家视角**：[ch005 · 图拉](../final/ch005-goe.md) — 效率成为武器，36:2 的能量杠杆碾压全场。
- 🔴 **受害者视角**：[nd-bac-014 · 厌氧留守者](../final/nd-bac-014-refuge.md) — 同样的氧气，是渗进避难所的毒气；末世从天堂那边吹来。

⚠️ 一致性：两节点共享 time_bp=2.4e9 与同一批 science_claims；仅 POV/情绪不同（LinkQA 校验）。
↩️ [返回全树地图](../map.md)
```

> 说明：`ch005` 与 `nd-bac-014` 通过各自的 `shared-event` 边挂到 `ev-goe`；`ch005` 另有 `endosymbiosis` 出边指向真核枢纽（其光合/呼吸后来成为质体/线粒体的伏笔 `trait-inheritance`）。这就完成了"树往下（ch002→ch005）+ 横向选择（→nd-bac-014）+ 事件聚合（ev-goe 双视角）+ 性状传承（→真核）"的最小闭环。

---

## 12. Operator Checklist for Auto — 落地写文件顺序

> 前置：本设计经人工 review。先建线性设计的 27 文件骨架（若尚未建），再叠加图层。顺序求"先规则、后角色/门禁、再数据、最后跑一节点"。

**阶段 A：图层规则与入口**
1. 建目录：`graph/ graph/hubs/ graph/events/ graph/remap/`
2. 更新 `AGENTS.md`：角色索引加 BranchPlanner/GraphSettler/LinkQA；工作流加 `next-node`；铁律"双门禁"改"三门禁（+LinkQA）"。
3. 写 `graph/map.md`（§4.1 Mermaid）、`graph/START.md`（§7.2）、空 `graph/index.json`（`{"version":1,"nodes":[],"edges":[]}`）。

**阶段 B：新角色 prompt（agents/）**
4. `agents/branch-planner.md`（§8.2）  5. `agents/graph-settler.md`（§8.3）  6. `agents/link-qa.md`（§8.4）
7. 更新 `agents/router.md`（读 active_node/reader_choice）、`agents/planner.md`（追加 clade/分支候选）、`agents/settler.md`（调 GraphSettler）。
8. 更新 `prompts/contracts.md`：汇总三个新 OUTPUT CONTRACT + `state.yaml` 图层字段。

**阶段 C：工作流（workflows/）**
9. `workflows/next-node.md`（§8.5）  10. 更新 `takeover.md`（跑 remap）、`audit-only.md`（+图健康检查）、`new-book.md`（建 graph/）。

**阶段 D：remap 现有资产（不改号/不改正文）**
11. 跑 §5.1 算法 remap vol1–3 → `graph/remap/vol-01..03.md`。
12. GraphSettler 给 `ch001`(blueprint stub)、`ch002`、`ch005` 写 frontmatter（§13 迁移表）。
13. 建 stub：`ch003`/`ch004`（补链）、`nd-bac-014`（厌氧支）、真核枢纽占位。
14. 建 hub 页：`hubs/hub-luca.md`；建事件页：`events/ev-goe.md`（§11.3）。
15. 从 frontmatter 重建 `graph/index.json`。

**阶段 E：state 与自检**
16. `state.yaml` 加图层字段（active_node=ch005, reader_choice=none, frontier=[nd-bac-014,…], graph_version=1）。
17. 跑 `audit-only`（+LinkQA）：确认无悬空边/孤岛/时间倒流。

**阶段 F：跑首个 next-node 验证**
18. 触发 `next-node`（默认走 primary，或指定 reader_choice=nd-bac-014）→ 产 draft → 三门禁 → Polisher → GraphSettler+Settler → final。
19. 确认：新节点 frontmatter/choice block 齐全、`index.json` 含新节点、`state.yaml.active_node` 前移。
20. 更新项目 `README.md`（追加"网状选线"指针段）与 AI_lib `0-deploy-log.md`。

---

## 13. 迁移计划 / Migration Plan（ch002 / ch005 无重命名入图）

**目标**：把两篇已定稿章变成图节点，**零重命名、零改正文**，只加 frontmatter + 章末 choice block。

| 现文件 | 动作 | node_id | node_type | clade | time_bp | parents | children | 横向/事件边 | traits |
|--------|------|---------|-----------|-------|---------|---------|----------|-------------|--------|
| `final/ch002-first-famine.md` | 加 frontmatter+choice block | `ch002` | story | bac | 3.8e9 | ch001 | ch005(primary), nd-bac-014(branch) | — | gained: chemoautotrophy |
| `final/ch005-goe.md` | 加 frontmatter+choice block | `ch005` | story | bac | 2.4e9 | ch002/ch004 | ch006(primary), nd-euk-001(branch) | shared-event→ev-goe; endosymbiosis→真核枢纽; hgt→arc | gained: oxygenic-photosynthesis; carried: chemoautotrophy |
| `chapters/chapter-001-blueprint.md` | 保留为 ch001 蓝图；建 ch001 stub 或直接 frontmatter | `ch001` | tutorial | mol | 3.9e9 | — | ch002(primary) | — | — |

迁移规则：
1. **文件名不变**：node_id 内嵌在 frontmatter，导航靠 `index.json` 的 `path` 字段，与文件名解耦——即使将来改 slug 也不裂库。
2. **ch005 双重身份**：既是 `bac` 车道的 story 节点，又通过 `shared-event` 边 alias 事件 `ev-goe`。`events/ev-goe.md` 只链接它，不复制正文。
3. **补链 stub**：`ch003`/`ch004`（第一个细胞→代谢竞争→光合前奏）建 draft stub，保证 `ch002→ch005` 的 descent 连续（承线性设计 §7）。
4. **承接线性设计的 ch001 调解**：线性设计曾把旧 `ch001-hadean` 迁为 `ch005-goe`（已完成，现 `final/ch005-goe.md` 存在）。本设计**不再动这一步**，只在其上加图层——避免"修错误的错误"（Occam）。
5. **回填 truth**：GraphSettler 落图层后，Settler 照旧更新 `ledger/timeline/foreshadow/science-claims`，新增 `trait-inheritance`/事件挂钩同步进 `foreshadow.md`。

---

## 14. 落地后校验（给 Auto 的自检）

- [ ] 每个 `final/` 节点有 frontmatter（node_id/clade/parents/children/edges/gates）+ 章末 choice block。
- [ ] `graph/index.json` 由 frontmatter 派生、可重建；节点数 = final+stub 数。
- [ ] 三门禁齐 PASS 才进 final（ScienceQA ∧ Reviewer ∧ LinkQA）。
- [ ] 无悬空边 / 父子皆镜像 / `descent` 时间单调 / clade 全在词表。
- [ ] 争议分裂（真核起源、基础后生动物）边标 `confidence:待确认` 并在注释诚实并列。
- [ ] `[推测]` 支线（xeno 等）frontmatter `confidence:推测` 且 choice block 注明外推。
- [ ] canonical 正文（world/arcs/characters）无被复制进 graph/truth，只有相对链接。
- [ ] 线性兜底可用：一路点 `➡️ 主线` 能读到接近原线性序列。

---

## 15. 见闻对照（2026-08-13，不改本设计）

收藏夹 bimelona「AI 全自动无限游戏地图」([BV1ydjC6rEUj](https://www.bilibili.com/video/BV1ydjC6rEUj)) 对照见闻卡：[ai-use-note/tools/godot-idle-pixel-workflow.md](../../../ai-use-note/tools/godot-idle-pixel-workflow.md) §7.1。

- **可对齐：** tile47 邻居规则 ↔ 本文件的 `node_type` + 边类型；碰撞层 ↔ LinkQA / 科学门禁。  
- **不对齐：** 一图外扩、Godot/FrameRonin、用模型无限自动写章。本文件仍禁止发明谱系。  
- **视觉总览**用已有 `graph/map.md` / `index.json` / OneZoom 镜像，不引入像素地砖引擎。

---

```
[DESIGN_STATUS]
status: COMPLETE
has_graph_model: yes
has_mermaid_hub: yes
has_remap_strategy: yes
has_agent_delta: yes
has_worked_example: yes
has_operator_checklist: yes
[/DESIGN_STATUS]
```
