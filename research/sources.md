# Research Sources — AI Long-Form Novel Workflows

> Curated for EVO evolution-novel redesign. Borrow concepts only; do not vendor full codebases.
> **English Summary:** Index of GitHub repos and tutorials for filesystem-as-memory multi-agent novel writing.

| Resource | URL | Borrow | Skip |
|----------|-----|--------|------|
| novel-pro | https://github.com/lgz-star/novel-pro | workflow 分流 + agent 单步 + 真相系统（总账/快照） | 全量 skill 包依赖 |
| writeAgent | https://github.com/Ddhjx-code/writeAgent | planner→writer→reviewer→polisher；文件读写权限边界 | Claude Code 专属脚手架 |
| inkflow | https://github.com/real-Elysia886/inkflow | Plan→Compose→Write→Edit→Observe；去 AI 味 | 重型引擎 / 风格蒸馏全家桶 |
| ainovel-cli | https://github.com/voocel/ainovel-cli | harness 门禁、断点恢复、滚动大纲 | Go CLI 运行时 |
| Novel-OS | https://github.com/mrigankad/Novel-OS | Architect/Scribe/Editor/Guardian/Curator；OUTPUT CONTRACT | 独立 Python 框架 |
| novel-studio-copilot-cli | https://github.com/tiny-flowlab/novel-studio-copilot-cli | AGENTS.md 入口 + 场景型写手拆分 | Copilot CLI 绑定 |
| deep-novel-system | https://github.com/ALBEDO-TABAI/deep-novel-system | Claude Skill 形态、state/memory | 整仓 skill 复制 |
| story-foundry | https://github.com/mmunro3318/story-foundry | Capture→Distillation→Production | VS Code slash 全家桶 |
| oh-story-claudecode | https://dudarik.com/en/blog/oh-story-claudecode/ | 拆书→文风文件→写作门禁 | 平台爬虫依赖 |
| Filesystem memory | https://dev.to/benji_banwart/building-persistent-memory-for-claude-code-agents-3b5m | Markdown 脑文件 + 启动读取 | 通用 agent 脑，非小说专用 |
| Claude writing agent | https://medium.com/@pa_sherman/how-i-built-my-personal-ai-writing-agent-with-claude-code-and-you-can-too-4f3ae29019d2 | 文件系统即数据库、instructions/standards 分离 | 多服务编排 |
| Hermes autonovel / avoid-ai-writing | AI_lib `hermes/skills/` | 可选润色参考 | 不强制安装 |

## Related project indexes (2026-07-17)

| Doc | Path |
|-----|------|
| 合法书库 | [references/oa-library.md](../references/oa-library.md) |
| 科普网站 | [references/biology-sites.md](../references/biology-sites.md) |
| 开放世界策略 | [00-open-world-strategy.md](../00-open-world-strategy.md) |
| 网状设计 | [fable5-network-tree-design.md](fable5-network-tree-design.md) |

## Round 2 — 科普深度 / 硬科幻邻近（2026-07-17）

> 目标：故事带科普、主张可追溯、研究与正文分层。纯爽文流水线降权。

### A. 写作系统里「研究与正文分离」（最贴 EVO）

| Resource | URL | 对 EVO 的价值 | Borrow | Skip |
|----------|-----|---------------|--------|------|
| Spec Kit · Fiction Book Writing | https://github.com/github/spec-kit/discussions/2211 · issue #2822 | `speckit.research`：研究笔记独立成 `research.md`（来源/摘录/场景用法），防止把教科书塞进对白 | research 文件 schema；任务在 research 未就绪时 `[BLOCKED]`；`speckit.continuity` | Spec Kit 整套 CLI |
| oh-story-claudecode | https://github.com/worldwonderer/oh-story-claudecode | **story-researcher** 多源交叉验证 + 结构化参考文件；consistency-checker 分级报告 | Researcher 角色；参考文件落盘后再写 | 起点/番茄爬虫、封面生成 |
| AuthorClaw | https://github.com/Ckokoski/authorclaw | `/research`（Wikipedia + Google Books）；Book Bible 阶段含 continuity | 「先研究再写章」阶段门 | KDP 上架全家桶、6 阶段全自动 |
| InkOS | https://github.com/Narcooo/inkos | Sci-Fi 类型档：`era research` + tech consistency；真相文件 + 审计 | 科幻「时代研究」门禁维度 | Studio/Play 互动线、趋势 Radar |

### B. 科学主张门禁（给 ScienceQA 加深度）

| Resource | URL | 对 EVO 的价值 | Borrow | Skip |
|----------|-----|---------------|--------|------|
| science-agent | https://github.com/andyed/science-agent | 引用校验（DOI/CrossRef）、claim 与 notebook/正文一致性 | `claim → source` 审计模式；`[待确认]` 升级为「无 DOI/无摘录则 FAIL」 | 整仓 CLI 依赖 |
| verified-science-agent | https://github.com/fraware/verified-science-agent | retrieval→evidence→claims；禁止模型编造 source 字段 | ScienceQA OUTPUT：claims 必须挂 evidence 引用 | REST/SLSA 基建 |
| med-fact-check | https://github.com/davidedm26/med-fact-check | 生物医学 claim → Europe PMC / UniProt 多 agent 核实 | 进化/细胞章的「文献检索」子步骤设计 | LangGraph + 医疗领域特化 |
| scientific-agent-skills | https://github.com/K-Dense-AI/scientific-agent-skills | 148 科研 skill（生物/化学等）可按需挂到 ScienceQA | 按章主题临时加载 1–2 个科学 skill | 整库 148 个全装 |

### C. 深度长篇工程（连贯 + 深度，非纯水文）

| Resource | URL | 对 EVO 的价值 | Borrow | Skip |
|----------|-----|---------------|--------|------|
| fiction-forge | https://github.com/geobond13/fiction-forge | MCP 实时读 story bible；24 类 AI 文风扫描；286k 字实战 lessons | prose scanner 维度；bible MCP 思路 | EPUB/图像生成 |
| awesome-novel-studio | https://github.com/MJbae/awesome-novel-studio | 18 agent；continuity-bridge（读近 2 章时间线/伏笔）；16 轴 polish | continuity-bridge；深度 polish 轴（VOICE/ALIVE） | 韩语平台 /propose 全家桶 |
| novelpilot | https://github.com/dorakingx/novelpilot | Continuity Detective：severity + evidence + fix；Foreshadowing Tracker | 问题报告带「证据句」 | Gemma 4 / UI demo |
| Novel-OS（加深用） | https://github.com/mrigankad/Novel-OS | Guardian 法医式事实核查 + 确定性连续性引擎（LLM 前先跑规则） | 先规则后 LLM 的双层 Science/Continuity | Python 框架本体 |
| deep-novel-system | https://github.com/ALBEDO-TABAI/deep-novel-system | 复杂叙事 + YAML memory + feedback 归档 | 深度叙事记忆块 | 整仓 skill 复制 |

### D. 建议直接改 EVO 的三刀（科普向）

1. **Research gate 前置**：Planner 输出必须含 `science_concept` + `sources[]`；Composer 打包时若 `science-claims.md` 无对应条目 → Writer `[BLOCKED]`（学 Spec Kit）。
2. **ScienceQA 证据链**：每条科学主张 → `claim / source / quote_or_paraphrase / confidence`；无来源标 `[待确认]`，关键机制不得静默写成定论（学 VSA + science-agent）。
3. **科普剂量控制**：章首科学概念 ≤~100 字；正文靠 POV 体验；章末注释给深度（已有配方）+ 可选「延伸阅读」1–2 条 DOI/教科书页（学 AuthorClaw research + Spec Kit research 分层）。

## Related watchlist（B 站见闻；≠ 本仓）

| Doc | Path |
|-----|------|
| 汽水猫自研 helper 测试片（无公开仓；勿 vendor） | [ai-use-note/tools/soda-cat-ai-novel-helper.md](../../../ai-use-note/tools/soda-cat-ai-novel-helper.md) |
| 姚武酒番茄/飞卢副业实验（已不在默认收藏夹） | [ai-use-note/tools/yao-wujiu-ai-webnovel.md](../../../ai-use-note/tools/yao-wujiu-ai-webnovel.md) |

## Policy

- Read upstream READMEs for patterns; **do not clone/vendor** into this project unless explicitly asked.
- Runtime for EVO: Cursor-native Markdown skill pack only (no Python novel engine in v1).

## Local IP inputs (canonical)

- `../evo-novel/00-master-plan.md`
- `../evo-novel/world/evolution-as-system.md`
- `../evo-novel/arcs/story-arcs.md`
- `../evo-novel/chapters/chapter-001-blueprint.md`
- `../evo-novel/chapters/final/ch005-goe.md`（旧 ch001-hadean）
- `../analysis/universal-writing-rules.md`
- `../00-strategy.md`
