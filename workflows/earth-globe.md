---
title: "Earth Globe Workflow — 地球史小地球工作流 + 提示词"
tags: [evolution-novel, workflow, earth-history, globe, prompts]
created: 2026-07-22
updated: 2026-07-22
status: budding
audience: team
source_quality: A
---

# Earth Globe Workflow · 地球史小地球工作流

> **English Summary:** Executable workflow to build the period-by-period "small Earth" that runs **beside the untouched OneZoom tree**. Spec: [`../research/fable5-earth-globe-design.md`](../research/fable5-earth-globe-design.md). Trigger: 「小地球 / 地球史分区 / earth globe」.
>
> **中文摘要：** 造随地质纪变化的小地球（与树并行）。规格见设计文档。触发语见上。

## 0. Trigger

| 用户说 | 执行 |
|--------|------|
| 小地球 / 地球史分区 / earth globe | 本工作流全文 |
| 重算地球状态数据 | Step 2（`gen_earth_state.py`） |
| 只接大气/生物层 | Phase B |

## 1. Spec lock（先读）

1. [`research/fable5-earth-globe-design.md`](../research/fable5-earth-globe-design.md) — 路线 A/B/C、贴图断点 600 Ma、拍板项。
2. [`research/benchmark-tol-earth-web-ux.md`](../research/benchmark-tol-earth-web-ux.md) — 单一焦点/地图隐喻/时间轴是柱铁律。
3. 铁律：不动 OneZoom 树渲染；小地球=状态示意；`[待确认]` 诚实标注。

## 2. Data（查全资料 → 落盘）

```bash
cd evo-novel/graph/web/data
python3 gen_earth_state.py          # earth_timeline.json + 科学层 → earth_state.json（含 texture 字段）
python3 gen_deeptime_maps.py        # 13 个 >600Ma 单元 → vendor/ancient-earth/images/deeptime/<id>.jpg
# 校验：27 单元（冥古宙 4567Ma→今）、14 真贴图 / 13 自制贴图、含 sources/confidence/pending
python3 -c "import json;d=json.load(open('earth_state.json'));print(len(d['periods']),'periods')"
```

> **决定（2026-07-22）：深时 >600Ma 用「自制 Scotese 风格贴图」**（`gen_deeptime_maps.py`，
> numpy 分形噪声 + 深海/陆架/陆地高程配色，按超大陆格局与冰盖参数化，per-id 确定性）。
> 贴图球统一读 `earth_state.json` 的 `texture` 字段；深时贴图标「自制示意·非古地理」。

数据字段与来源见设计 §3–§4。改科学值：编辑 `gen_earth_state.py` 的 `SCI` 表并附 `src`，重跑。

## 3. Reference（能抄的，已落盘）

| 路径 | 内容 | 许可 |
|------|------|------|
| `vendor/ancient-earth/` | three.js 贴图地球 + 26 张 Scotese 古地理贴图（0–600Ma） | MIT（保留 `LICENSE` + 署名） |
| `vendor/ancient-earth/js/main.js` | 时间→贴图→贴球（221 行，薄，好改） | — |
| `vendor/ancient-earth/images/scrape/*Marect.jpg` | 等距柱状古地理贴图 | Scotese/PALEOMAP 署名 |

## 4. Build（按 Phase，见设计 §6）

### Phase A — 抄球跑起来
- 复制 Ancient Earth 球核心（three.js + `loadTexture(scrape/{Ma}Marect.jpg)`）到 `evo-novel/graph/web/js/earth-globe.js`。
- 时间轴滑块 + 上/下一纪 → 选最近 `paleomap_ma` 贴图。
- 静态服打开验收：拖时间轴看到大陆漂移。

### Phase B — 叠数据层（读 `earth_state.json`）
- 大气光晕：`atmosphere_rgb` + O₂/CO₂/气候 → 球外发光环颜色/雾度。
- 生物 cast 图例：`cast` token → 球边小图标（复用像素 sprites 或简形）。
- 状态面板：气候/冰盖/海平面/O₂/CO₂/超大陆/环境描述/来源。

### Phase C — 深时回退 + 并行布局
- `paleomap_ma==null`（8 纪）→ 程序化风格球（`land_rgb`/`ocean_rgb`/大陆度）。
- 与 OneZoom 树**并行分栏**（设计 §5，推荐并入 `vendor/OZtree/local.html`）。

### Phase D（可选）
- ICS 竖色柱联动（复用 `js/earth-viewer.js`）、事件钉、章节深链。

### Phase E — 合并时间轴（已完成，2026-07-22）
用户诉求：「把生命树和这个地球结合在一起，用一个时间轴来控制」。方案：**外层壳 + 双 iframe**，
不改树/球各自的独立可用性（各自仍可单独打开）：

- 新页面 [`evo-novel/graph/web/attic/timeline.html`](../evo-novel/graph/web/attic/timeline.html)（retired 2026-08-21；现网入口 `explore.html`）：顶部一条共享滑轨
  （27 格，来自 `earth_state.json`），左 iframe = `vendor/OZtree/local.html`（树），右 iframe =
  `vendor/ancient-earth/earth-globe.html`（球）。两者同源（同一静态服务根），故可直接
  `iframe.contentWindow.xxx()` 互调，无需 postMessage。
- 树侧新增 `window.setTimeCursor(ma)`（`local.html`，调用前已缓冲，不怕加载时序）；球侧新增
  `window.EarthGlobe.gotoIndex(i)`（`earth-globe.html`，同样缓冲）。
- **树的“时间切片”着色**（`OZprivate/rawJS/OZTreeModule/src/themes/geo_time_theme.js` 新增
  `is_live_at_cursor()`）：`window.OZ_TIME_CURSOR_MA` 未设置或 ≤0 时，**完全不变**（原有持久配色）；
  设置后，只有「在该时刻仍是单一未分化谱系」的枝（`node.lengthbr`(own) ≤ cursor ≤
  `node.upnode.lengthbr`(parent)）保留纪配色，其余（尚未出现 / 已进一步分化）淡为灰色——即
  "tree grows through time" 的直读效果。拖到最新一格（今）自动传 `ma=0`，退回满配色，作为动画终点。
- Hadean/Archean 5 个新纪已同步补进树侧 `geo_time.js`（27 纪，`localdb/gen_geo_time.py` 重跑）与新增
  ICS 配色（`hadean…neoarchean`），树引擎已 `npm run compile_js` 重打包（新 hash 见 `local.html`）。
- 单测：`tests/test_themes_geo_time_theme.js`（cursor 开/关/淡出/常亮判定）、
  `tests/test_factory_geo_time.js`（27 纪覆盖、色彩唯一性）—— 均 `npm test` 相关文件通过。
- **验收方式变化**：「树渲染未被改动」→「树默认渲染（无 cursor）完全不变；新增的 cursor 淡出效果
  仅由外层壳（现 `explore.html`）主动驱动，默认关闭」。

### Phase F — 对比度三态 + 大灭绝证据层（已完成，2026-07-22）
- `geo_time_theme.js` 淡出拆成 future / past / live 三态；单测通过。
- `earth_state.json#extinction_events` Big Five + 时间条红◆/闪光/弹窗（现 `explore.html`）。
- 树面板标注：现存谱系树画不出已灭绝支系。

### Phase U1 — 产品收口：废弃 PoE/ICS 顶栏（已完成，2026-07-23）
设计：[`research/attic/fable5-deeptime-unify-design.md`](../research/attic/fable5-deeptime-unify-design.md)。
`app.html`（现 [`attic/app.html`](../evo-novel/graph/web/attic/app.html)）顶栏只留 首页 / 读故事 / 探索生命史；`#tree|#earth|#overview` 软跳 `#deeptime`；
冷启动不再加载 `poe-*.js` / `earth-viewer.js`（文件仍留盘作 legacy）。

### Phase G — 文字密度 + 生态 + 生长剪影（已完成，2026-07-23）
设计：[`research/fable5-deeptime-ecology-campaign.md`](../research/fable5-deeptime-ecology-campaign.md)、
[`research/fable5-tree-time-cursor-ux.md`](../research/fable5-tree-time-cursor-ux.md)。
- 时间条底部 readout 展示 blurb / ecology（现 `explore.html` sheet）；成冰纪/埃迪卡拉贴图改走 Scotese 600Ma。
- `period_ecology.json` → `gen_earth_state.py`（mid-period paleomap）；球面板「生态环境」。
- 树 cursor：future α≈0；past = 降饱和纪色骨架（非灭绝暖灰）；引擎重打包 `OZentry.c32dc32d…`。
- 故事节点 `period_id` + `?period=` 深链。

## 5. Applicable skills（按需 Read 后执行）

| 场景 | Skill |
|------|-------|
| 深时数据补全 / 带来源综述 | `~/.cursor/skills/storm-research/SKILL.md` |
| 程序化球/图元美术 | `~/.cursor/skills/algorithmic-art/SKILL.md` |
| 前端 Web 组件搭建 | `~/.cursor/skills/web-artifacts-builder/SKILL.md` |
| 浏览器验收 | `~/.cursor/skills-cursor/webapp-testing`（内置浏览器可用时） |
| 外科手术式改动约束 | `~/.cursor/skills/karpathy-guidelines/SKILL.md` |
| 改前先写小测试 | `~/.cursor/skills/test-driven-development/SKILL.md` |

## 6. Acceptance（AT）

- [ ] `gen_earth_state.py` 退出码 0；`earth_state.json` 27 单元（冥古宙→今）、字段齐、含 sources。
- [ ] 拖时间轴：0–600Ma 大陆漂移可见；>600Ma 自制深时贴图不报错。
- [ ] 任一纪一眼可答：陆/海比例、主生物、气候、O₂/CO₂ 量级。
- [ ] OneZoom 树**默认渲染**（无 cursor）未被改动；新增的时间切片淡出效果默认关闭，仅
      `explore.html` 主动调用 `setTimeCursor()` 时生效。
- [ ] 贴图球标「古地理近似」；自制深时贴图标「自制示意·非古地理」；`[待确认]` 保留。
- [ ] `evo-novel/graph/web/explore.html`：拖一条滑轨，树的淡出/常亮枝与球的纪同步切换。
- [ ] 淡出为三态（future α≈0 / past 降饱和纪色骨架 / live 饱和色），互不相同；past ≠ 灭绝。
- [ ] `explore.html` 导读/本纪随滑轨更新 blurb/ecology；球面板有「生态环境」。
- [ ] Cryogenian/Ediacaran 贴图文件存在（Scotese 或 deeptime）；27 步 scrub 无空白球。
- [ ] `earth_state.json#extinction_events` 5 条（显生宙 Big Five），日期对齐纪边界，含区间数据+来源。
- [ ] 滑轨越过灭绝边界触发闪光+弹窗；弹窗含双语名称/损失区间/成因/来源，可关闭。
- [ ] 树面板标注「仅含现存物种谱系，画不出已灭绝支系」，不暗示树能显示灭绝。

## 7. Copy-paste prompt（给执行 Agent）

```
按 evolution-novel/workflows/earth-globe.md + research/fable5-earth-globe-design.md 落地路线 C：
1) 确认 earth_state.json（跑 gen_earth_state.py）
2) Phase A：抄 vendor/ancient-earth 的 three.js 贴图球到 js/earth-globe.js，时间轴切贴图
3) Phase B：读 earth_state.json 叠大气光晕 + 生物 cast + 状态面板
4) Phase C：>600Ma 程序化回退球；与 OneZoom local.html 并行分栏
不动 OneZoom 树渲染。保留 MIT LICENSE + Scotese 署名。[待确认] 诚实标注。
完成后中英双语汇报 AT 与打开 URL。
```

## 8. Done criteria

- [ ] 路线 C（A→B→C）跑通，浏览器可拖时间轴看小地球随纪变化
- [ ] 设计文 `status` design→implemented
- [ ] `evo-novel/graph/web/README.md` 记录重建命令
