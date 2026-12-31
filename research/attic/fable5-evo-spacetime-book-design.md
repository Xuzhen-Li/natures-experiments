---
title: "Fable 5 Design — EVO Spacetime Evolution Book / 时空演化书探索器"
tags: [evolution-novel, fable5, design-doc, spacetime-book, onezoom, earthviewer, open-world, grok]
created: 2026-07-18
updated: 2026-07-18
status: budding
audience: team
source_quality: A
---

# Fable 5 Design — EVO Spacetime Evolution Book（时空演化书）

> **CN 标题**：EVO 进化史诗 · 时空演化书（生命树缩放 × 深时推进 × 网状小说）产品设计  
> **模型分工**：**Fable 5** design-only（本文件）；**Grok 4.5**（`cursor-grok-4.5-high-fast`）按 §11–§13 落地。本文件**不写**章节正文、不改 `ch001/ch002/ch005` 文件名。  
> **关系**：扩展 [`../fable5-network-tree-design.md`](../fable5-network-tree-design.md)（图模型）+ [`fable5-world-web-design.md`](fable5-world-web-design.md)（正典/网页）+ [`00-open-world-strategy.md`](../../archive/novel-era/00-open-world-strategy.md)。UX 对标笔记：[`../benchmark-tol-earth-web-ux.md`](../benchmark-tol-earth-web-ux.md)。冲突时：**产品壳以本文件为准**；科学门禁 / 节点 ID 以网状设计为准。
> **写入范围**：仅 `evolution-novel/`。

---

## 1. English Summary

**English Summary:** Build EVO’s primary reader shell — the **Spacetime Evolution Book** — a single full-bleed web app where deep time (ICS column / EarthViewer scrub) and the tree of life (OneZoom/Lifemap-style pan-zoom + progressive disclosure) are one continuous stage, and every story node (`tutorial` / `story` / `clade-hub` / `event`) is a place you can fly to. The novel’s thousand-chapter inventory and branching side quests are not a separate TOC: they are **pins and paths on T×C spacetime**. External OneZoom / Lifemap / EarthViewer / ICS Chart remain linked as authority supplements; EVO still owns its own explorer because the product is a **selectable phylogenetic novel**, not a textbook applet. Data plane = `graph/index.json` + `web/data/canon-pack.json` + chapter frontmatter; view plane = SVG/CSS (tree) + SVG ICS column (time) + shared inspector; interaction plane = zoom/pan, search-fly, time-scrub, choice cards that write `active_node` for `next-node`. Grok implements in four phases: shell → time+tree fused viewport → novel graph overlay → polish/gates. `pixel-canon.html` stays a ledger; explorers become the book.

**一句话**：读者不是在「读目录」，而是在**时间里走动、在树上选路**——演化书本身就是地图。

---

## 2. 产品定义（锁定）

### 2.1 是什么

| 维度 | 定义 |
|------|------|
| 品类 | **时空演化书** = 开放世界网状小说的默认阅读器 |
| 舞台 | 二维：竖轴 **T（Ga，老下新上或 ICS 习惯任选一种并全局统一）** × 横轴/缩放维 **C（谱系，可折叠展开）** |
| 角色 | 读者 = 选支线的「玩家」；POV = 命名物种（Mode C） |
| 进度 | `active_node` + 已解锁边；非 RPG 数值战 |
| 规模理由 | 支线越多，越需要 OneZoom 式「一页装下整棵树、靠缩放读细」——**必须自建**，外链只能补全两百万种，补不全「小说钉」 |

### 2.2 不是什么

- 不是再做一个 `pixel-canon` 报表墙  
- 不是 MMO / 实时多人  
- 不是无限随机生成支线（边必须科学合法 + LinkQA）  
- 不是宣称取代 OneZoom 的物种全库（我们钉的是 **小说节点 + 教材级支架树**；全物种外链）

### 2.3 体验承诺（验收故事）

读者在 **15 分钟内** 能完成：

1. 从新手村（`START` / ch001 区）进入；  
2. **拖时间**看到 GOE / 寒武 / K–Pg 色带与事件钉；  
3. **缩放树**从 LUCA → 细菌/古菌/真核 → 点开一条支线；  
4. 在 hub 做一次选择，进入一章正文（或 stub）；  
5. 在同一 `ev-*` 上看到「换视角」入口。

---

## 3. 对标 → EVO 映射

| 对标产品 | 学什么 | EVO 落点 |
|----------|--------|----------|
| OneZoom | 一页、缩放出细节、搜索飞行、点叶开面板 | Tree layer + search-fly + inspector |
| Lifemap | 地图感平移、节点可点、路线感 | Pan + 「读法路径」高亮 |
| EarthViewer | 时间 scrub、层可开关 | Time scrub + layers: strata / O₂ later / novel pins |
| ICS / TSC | 官方色柱是 UI | ICS column 永远在侧或可钉住 |
| TimeTree | 点节点看出歧时间 | Inspector 显示 `t_ga` + 信源 |

**融合规则（铁律）**：

1. **单一焦点舞台**：默认一个全屏 viewport（可分栏，但不是五块海报+表）。  
2. **矢量优先**：树与色柱用 SVG；中文只在 DOM inspector（延续防乱码铁律）。  
3. **缩放 = 细节**：默认只渲染展开支系；折叠其余（已有 `tree-explorer` 原型可吸收）。  
4. **时间 = 滤镜 + 导航**：scrub 年代 → 灰掉未出现谱系 / 高亮当代事件与可读章节。  
5. **小说钉一等公民**：`ch*` / `hub-*` / `ev-*` 在图上有独特 glyph，点击进章或 choice。

---

## 4. 信息架构

```
evo-novel/graph/web/
  book.html                 ← 主壳「时空演化书」（Grok 新建，产品默认首页入口）
  css/explorer.css          ← 已有，扩展 book 主题变量
  css/book.css              ← 新建：全屏舞台、HUD、时间条
  js/book-app.js            ← 新建：状态机 + 渲染调度
  js/book-time.js           ← ICS 柱 + scrub
  js/book-tree.js           ← SVG 树 pan/zoom/collapse
  js/book-novel.js          ← 叠加 graph/index.json 小说钉与路径
  js/book-search.js         ← 搜索飞行（树节点 + 章节 + 事件）
  data/canon-pack.json      ← 已有（地层/树支架）
  ../index.json             ← 已有（小说图）
  earth-explorer.html       ← 保留为「仅地层」专注模式（从 book 可深链）
  tree-explorer.html        ← 保留为「仅树」专注模式
  pixel-canon.html          ← 台账/调试，导航降级
  index.html                ← Atlas：主 CTA → book.html
```

### 4.1 `book.html` 布局（一屏）

```
┌─ HUD: 书名 | 当前年代 | 当前谱系 | 搜索 | 层开关 | 外链 ─┐
├──────────── viewport (SVG world) ───────────┬─ inspector ─┤
│  [ICS 窄柱]     [可缩放树 + 小说钉]          │ 标题/年代   │
│     ↑scrub              ↖路径高亮            │ 机制/争议   │
│                                             │ 选择卡      │
│                                             │ 打开章节    │
└─────────────────────────────────────────────┴─────────────┘
┌─ 迷你读法轨 primary_path（可折叠） ─────────────────────┘
```

手机：inspector 变底栏抽屉；ICS 柱可隐藏为顶部 scrub。

---

## 5. 状态模型（给 Grok 的 JS 契约）

```js
// window.EVO_BOOK_STATE (单例)
{
  t_ga: number,              // 当前时间焦点（Ga BP）
  t_window: { min, max },    // 可见时间窗
  tree: {
    expanded: Set<string>,   // 展开的 clade/节点 id
    transform: { x, y, k },
    focus_id: string|null
  },
  novel: {
    active_node: string|null,  // 与 state.yaml 同步意图（v1 仅 localStorage）
    visited: string[],
    path_highlight: string[]   // primary_path 或当前 choice 链
  },
  layers: {
    strata: true,
    tree: true,
    events: true,
    chapters: true,
    contested_dash: true
  },
  lang: "zh"|"en"|"bi"
}
```

持久化 v1：`localStorage['evo-book-state']`。v2（另任务）再写回 `evo-novel/truth/state.yaml` 需 Settler 角色，本设计不强迫 Grok 改 YAML 写权限流程。

---

## 6. 数据契约

### 6.1 必读

| 源 | 用途 |
|----|------|
| `web/data/canon-pack.json` | periods / eons / tree_nodes / edges / curated events |
| `graph/index.json` | novel nodes, primary_path, clade_lane |
| 章节 frontmatter | `t_ga`, `clade`, `node_type`, `children`, `choice`（若缺则钉为 stub） |

### 6.2 小说钉 glyph（视觉语法）

| kind | 形状 | 色 |
|------|------|-----|
| tutorial | 菱形 | 琥珀 |
| story / final | 实心圆 | 谱系色 |
| clade-hub | 双环圆 | 金 |
| event | 三角 / 竖钉 | 红 |
| stub / planned | 空心圆 | 灰 |

### 6.3 时间过滤规则

节点 `t_ga`（缺省用 canon 首现粗值）满足  
`t_ga <= state.t_ga + ε` 才「已出现」；大于则：树节点降透明度 0.25，章节钉不显示或锁图标。  
ε 默认 0.02 Ga。事件钉在 `|t_event - t_ga| < window` 时脉冲。

---

## 7. 交互规格（必须实现）

| 输入 | 行为 |
|------|------|
| 滚轮在树区 | 缩放（焦点在光标） |
| 拖拽空白 | 平移 |
| 单击树节点 | 展开/折叠；inspector 更新 |
| 双击树节点 / 点「深入」 | 若有 novel 边 → 飞到子 hub |
| 滚轮在 ICS 柱 / 拖 scrub | 改 `t_ga`，触发时间过滤 |
| 点事件钉 | inspector + 「多视角」列表（shared-event 邻居） |
| 点章节钉 | inspector +「打开章节」+ 若有 choice 渲染按钮 |
| 搜索 | 匹配 label_zh/en、id、章标题 → flyTo + 展开祖先链 |
| 选择卡按钮 | 更新 `active_node`、path_highlight、飞向目标（正文链接可新开 md） |

中文：**禁止** SVG/`canvas` `fillText` 画汉字；标签用 SVG `<text>` 时可加载 Noto Sans SC（DOM/SVG 均可），或树标签英文 id + inspector 中文（二选一，推荐 **SVG 用中文 webfont**，比 canvas 安全）。

---

## 8. 与小说框架的接合（这就是「为什么能造」）

```
outline ~1000 章 ──remap──► graph/index.json 节点
                                │
canon-pack 树支架 ──────────────┤
                                ▼
                     Spacetime Book viewport
                                │
                    读者选择 = 走 descent / hub 边
                                │
                         next-node 工作流
```

- **复杂支线** = 更多 `nd-*` / hub 边 + 在树上可发现，而不是隐藏在卷目录。  
- **大事件重玩** = 同一 `ev-*` 多进多出，Book 上一个钉、inspector 多 POV。  
- **线性兜底** = `primary_path` 迷你轨始终可点。

Grok **本阶段不批量写新章**；只把已有 `index.json` 节点钉上去。缺坐标的节点：用 `t_ga` + `clade_lane` 投影到近似位置（公式见 §9）。

---

## 9. 布局算法（可测）

### 9.1 树（继承并强化 `tree-explorer`）

- 可见集 = 根 `luca` + `expanded` 子树。  
- 深度 × 160px → x；叶子均匀 → y；父 y = 子中点。  
- 小说钉：若 `index.json` 节点 `clade` 匹配某 tree_node.clade，锚到该 tree 节点旁偏移；否则按 lane 号映射到平行「故事泳道」y′ = lane × constant。

### 9.2 时间柱

- 与 `earth-explorer` 相同：老下新上；zoom rank ∈ {eon, era, period, stage}。  
- Book 中柱宽 72–96px；完整标签在 inspector。

### 9.3 投影小说节点到舞台

```
x = tree_anchor_x + 24
y = tree_anchor_y + lane_jitter
opacity = (node.t_ga <= t_ga + ε) ? 1 : 0.2
```

---

## 10. 视觉方向（避免「AI 垃圾皮肤」）

- 深时地质色：熔岩橙 / 太古青 / 元古锈 / 显生琥珀——**禁止**紫渐变、奶油衬线 Terracotta 套装、霓虹描边。  
- 字体：显示用 Fraunces 或同类；正文 Source Sans 3 + Noto Sans SC。  
- 动效：缩放/飞行 200–350ms ease；尊重 `prefers-reduced-motion`。  
- 第一屏：品牌「EVO」弱标 + 舞台占满；不要仪表盘卡片墙。

---

## 11. Grok 实施阶段（按序，每阶段可验收）

### Phase 0 — 冻结与入口（0.5h）

- [ ] 读本文件 + brief + benchmark + `index.json` schema  
- [ ] `index.html` 主 CTA → `book.html`（Earth/Tree 专注模式保留二级入口）  
- [ ] `AGENTS.md` 触发语加：「打开演化书 / spacetime book」→ `book.html`

**验收**：冷启动只看到书入口，不再把 pixel-canon 当主秀。

### Phase 1 — Book 壳 + 状态机（2–4h）

- [ ] 新建 `book.html` + `css/book.css` + `js/book-app.js`  
- [ ] 加载 `canon-pack.json`（fetch + `__CANON_PACK__` 回退）与 `../index.json`  
- [ ] HUD + inspector 空态 + localStorage 状态  
- [ ] 层开关（strata/tree/events/chapters）

**验收**：无报错；刷新保持 `t_ga` / `expanded`。

### Phase 2 — 融合舞台：时间 + 树（4–8h）

- [ ] 移植并整理 `earth-explorer` 柱逻辑 → `book-time.js`（修老下新上）  
- [ ] 移植并整理 `tree-explorer` → `book-tree.js`（pan/zoom/collapse/search）  
- [ ] 两层同 viewport 坐标；滚轮分区（柱 vs 树）或 Alt+滚轮改时间  
- [ ] 时间过滤灰显未出现支系

**验收**：手动剧本 §2.3 的 1–3 步可完成；无 canvas 汉字乱码。

### Phase 3 — 小说钉与路径（4–8h）

- [ ] `book-novel.js`：渲染 `index.json` nodes glyph  
- [ ] `primary_path` 高亮 + 底轨  
- [ ] 点击钉 → inspector 出章节链（resolve 相对路径如 atlas.js）  
- [ ] hub/event：列出 outgoing choice / shared-event 邻居（有则按钮）  
- [ ] `active_node` 写入 localStorage

**验收**：从 START 相关钉走到 ch002/ch005（若在 index 中）不迷路；stub 显示锁/灰。

### Phase 4 — 质感与门禁（2–4h）

- [ ] 外链芯片：OneZoom / Lifemap / EarthViewer / ICS（新标签页）  
- [ ] `prefers-reduced-motion`；窄屏抽屉 inspector  
- [ ] README：`graph/web/README.md` 更新主入口为 book  
- [ ] 截图验收清单写入 `research/fable5-evo-spacetime-book-验收.md`（短）  
- [ ] 不进 `final/`、不改章节正文；科学表述沿用 canon

**验收**：头less 截图 + 手测搜索「GOE」「Primates」「恩基」能飞到。

---

## 12. Copy-paste prompts for Grok 4.5

### Prompt A — Phase 0–1 shell

```
你是 Grok 4.5，执行 EVO Spacetime Book Phase 0–1。
只写 evolution-novel/ 下文件。
必读：research/fable5-evo-spacetime-book-design.md §4–§5、§11 Phase 0–1。
任务：创建 book.html + css/book.css + js/book-app.js；Atlas index.html 主 CTA 指向 book.html；
加载 canon-pack 与 graph/index.json；HUD+inspector+localStorage 状态机+层开关。
禁止：改章节正文、扩 pixel-canon、引入后端、紫渐变皮肤。
验收：刷新保持状态；控制台无错。完成后列出写入文件路径。
```

### Prompt B — Phase 2 fused viewport

```
你是 Grok 4.5，执行 Phase 2。
必读：fable5-evo-spacetime-book-design.md §7–§9、现有 earth-explorer.html / tree-explorer.html。
把 ICS 柱与 SVG 树融进 book 同一 viewport；老下新上；时间过滤；防中文 canvas 乱码。
复用逻辑可拆 js/book-time.js + book-tree.js。
验收：滚轮缩放树、scrub 时间、灰显未来支系。不要做小说钉（Phase 3）。
```

### Prompt C — Phase 3 novel overlay

```
你是 Grok 4.5，执行 Phase 3。
必读：design §6.2–§8、graph/index.json、atlas.js 的路径 resolve。
叠加 novel glyphs、primary_path、choice/多视角入口、active_node。
零重命名 ch001/ch002/ch005。缺正文的 stub 要可见但标明 stub。
验收：§2.3 体验承诺 1–5 步。
```

### Prompt D — Phase 4 polish

```
你是 Grok 4.5，执行 Phase 4。
外链、无障碍、README、短验收 md、mobile 抽屉。
跑 python3 -m http.server 手测+可选 headless 截图。
输出 [GROK_STATUS] COMPLETE/BLOCKED + 文件列表。
```

---

## 13. 测试计划（Grok 自测）

| # | 操作 | 期望 |
|---|------|------|
| T1 | 打开 book.html（http） | 舞台+HUD，无白屏 |
| T2 | 搜索 `LUCA` | 飞行展开，inspector 中文可读 |
| T3 | scrub 到 ~2.4 Ga | GOE 相关钉/事件高亮，古生代章灰色 |
| T4 | 展开 metazoa→chordata | 子节点出现，性能可接受（<436 全展开同时可） |
| T5 | 点 hub/event | 多视角或 choice 非空则按钮可点 |
| T6 | 外链 OneZoom | 新标签，本页不跳死 |
| T7 | 禁动效系统偏好 | 无长动画卡顿 |

单元级（可选）：`book-tree` 展开/折叠纯函数用 node 断言；不强制框架。

---

## 14. Out of scope（本设计轮）

- 新写 100 章支线正文  
- 真·瓦片服务器 / WebGL 地球  
- 同步写 `state.yaml` 的 Settler 自动化（可列为下一 Fable 设计）  
- 替换 Three.js 3D（3D 仍是平行入口，Book 是 2D 主书）

---

## 15. 风险与缓解

| 风险 | 缓解 |
|------|------|
| 436 树节点一次全展开卡顿 | 默认折叠；「展开到门」封顶；虚拟化留 v2 |
| index.json 缺 t_ga | 用 canon 同 clade 首现；标 `confidence` |
| 与 3D 地图双源真相 | T/C 语义与 spacetime-map 一致；不复制年代表 |
| 范围膨胀回报表 | Phase 门禁：未完成 Phase 2 禁止美化海报 |

---

## 16. OUTPUT CONTRACT（Fable 5）

```
[DESIGN_STATUS]
status: COMPLETE
executor: cursor-grok-4.5-high-fast
primary_deliverable: research/fable5-evo-spacetime-book-design.md
brief: research/fable5-evo-spacetime-book-brief.md
product_shell: evo-novel/graph/web/book.html
phases: 0–4
do_not: expand pixel-canon as product; invent clade dogma; rename ch001/002/005
```

---

## 17. 变更记录

```
2026-07-18 初版：用户锁定「要自建超级小说框架探索器；Fable5 计划 / Grok4.5 实现；
  风格=演化书+时间推进；对标 OneZoom/Lifemap/EarthViewer/ICS」。
```
