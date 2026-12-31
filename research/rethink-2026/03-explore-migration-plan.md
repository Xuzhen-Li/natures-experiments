# 03 · 现网探索页演进方案

> 本轮只列改造与归档清单，不改 `evo-novel/`，不移动任何旧文件。  
> 产品主张与三条入口见 [`01-product-and-architecture.md`](01-product-and-architecture.md)。  
> 物种字段以 [`02-species-schema-and-workflow.md`](02-species-schema-and-workflow.md) 为准。页面与构建脚本只使用 02 的字段名。  
> `oz.sqlite` 打开方式、表结构、年代与中文名限制，以 [`00-oz-probe-and-pilots.md`](00-oz-probe-and-pilots.md) 第 1 节实测为准。  
> 难题 Tab 三栏规则与 [`01-product-and-architecture.md`](01-product-and-architecture.md) §3.3 相同。灯塔水母 `intake_type` 为 `emerging_model`。
> 下文凡写函数名、DOM id、JSON 键，均来自本轮实际读过的文件。

现网打开方式不变：

```bash
python3 serve_evo.py --port 8790 --offline
# http://127.0.0.1:8790/evo-novel/graph/web/explore.html
```

---

## 1. 现状代码逐块盘点

盘点范围：[`explore.html`](../../evo-novel/graph/web/explore.html)、[`js/explore-shell.js`](../../evo-novel/graph/web/js/explore-shell.js)、[`js/explore-resolve.js`](../../evo-novel/graph/web/js/explore-resolve.js)、[`js/explore-time.js`](../../evo-novel/graph/web/js/explore-time.js)、[`css/explore.css`](../../evo-novel/graph/web/css/explore.css)、[`data/clade_spine.json`](../../evo-novel/graph/web/data/clade_spine.json)、[`data/earth_state.json`](../../evo-novel/graph/web/data/earth_state.json)、[`data/outline_v2.json`](../../archive/novel-era/evo-novel/graph/web/data/outline_v2.json)、[`graph/index.json`](../../archive/novel-era/evo-novel/graph/index.json)、[`data/story_network.json`](../../archive/novel-era/evo-novel/graph/web/data/story_network.json)、[`data/audit_explore.py`](../../evo-novel/graph/web/data/audit_explore.py)。

页面启动时 `Promise.all` 实际请求 7 份数据（`explore-shell.js`）：

1. `data/earth_state.json`
2. `../index.json`
3. `../../../vendor/OZtree/taxon_intros.json`
4. `data/period_blurbs_thick.json`
5. `data/clade_spine.json`
6. `data/outline_v2.json`
7. `data/story_network.json`

默认视图：`viewMode = "spiral"`。只有 `?view=time` 才切到时间轴。打开后默认 `openSheet("guide")`；`#story` 会尝试打开旁白。

### 1.1 原样保留

这些块已经承担「树 × 地球 × 时间」，新项目继续用，不重做。

| 块 | 证据 | 保留理由 |
|----|------|----------|
| OneZoom 嵌入 | `explore.html`：`<iframe id="paneTree" src="../../../vendor/OZtree/local.html?embed=1">` | 树是舞台。禁止第二套树。 |
| `EvoTree` 接缝 | `wireTree`：`setOzPanel(false)`、`onNodeTap`；`flyNode` 调 `tree.flyTo({ott, pinpoint, name})`；`evo-seams.test.js` 锁这组接口 | 对照飞行继续走同一接缝。 |
| 小地球 | `<iframe id="paneEarth" src="../../../vendor/ancient-earth/earth-globe.html">`；`#earthOrb` 点击放大；`wireEarth` 调 `setChrome({timebar:false, panel:false})` | 地球仍是罗盘。 |
| 27 纪时间条 | `#scrub` `min=0 max=26`；`#icsStrip`；`#prev` `#play` `#now` `#next`；`explore-time.js` 的 `ICS_COLOR`、`createClock`、`buildExtinctionIndex` | 时间仍是相机。 |
| 五次灭绝钉与闪白 | `earth_state.extinction_events` 五条；`#ticks`、`#extFlash`、`#extCallout`；`showExtinction` | 地球史入口需要这些钉。 |
| 螺旋默认视图 | `viewMode = "spiral"`；`#btnView` 在「时 / 树」之间切换；`#paneTime` / `#timeDots` | 默认仍是 OneZoom 螺旋，不改成时间轴首页。 |
| 时间轴视图本身 | `setView("time")`、`renderTimeView`、`timeViewPoints` / `timeViewVisible` | 可留作辅视图。点的集合以后改为已入库物种，算法可留。 |
| 图例 | `#legend`：当时活枝 / 已分化祖先枝 / 尚未出现 / 五次大灭绝钉 | 与树的时间着色一致。 |
| 底部 hook | `#hook`、`flashHook`、`#hookDest` 去往芯片 | 换纪后的短跳转保留；芯片名单改数据源。 |
| API 横幅 | `#apiBanner`；`checkApi` 请求 `/API/node_details.json?leaf_ids=1` | 继续禁止裸 `http.server`。 |
| `earth_state.json` 27 纪 + 灭绝 | `periods[].id` 自 `hadean` 至 `quaternary` 共 27；`extinction_events` 五条 | 入口 B 的地球层。 |
| 纪正文三件套 | `period_blurbs_thick.json`、`period_ecology.json`、`period_layer_sources.json`；`assemblePeriodBlocks`、`layerCluesHtml`、`stripEssayMeta` | 本纪环境文继续用。 |
| `clade_spine.json` 的 OTT 解析 | `loadCladeSpine`、`spineRowFor`、`flyLinkBlocked`；`build_clade_spine.py` 查 `oz.sqlite`，*ott is never invented* | 路牌飞行与未来枝判断继续靠它。现 104 key，20 行 `ott: null`。 |
| 未来枝闸 | `isFutureClade`、`futureCladeMessage`、`showFutureHook` | 寒武纪不能飞到哺乳类，这条继续有效。 |
| 文字导航 | `buildNavCatalog`、`linkifyNav`、`button.navlink`；`onNavClick` 处理 `data-period` / `data-fly-*` | 纪名拨时间、类群名飞树。 |
| 来源渲染 | `formatSourceHtml`、`formatLinkedSources`、`SITE_CAVEAT`、`uniqueUncertainty` | 来源 Tab 的骨架可留。 |
| 视觉令牌 | `explore.css`：`--sheet-w: 480px`、`--gold`、`--bg`、`--panel`、`--ink`；`DESIGN.md` 色板与字体 | 不换皮肤。 |
| 本地服务与 vendor | `serve_evo.py`、`vendor/OZtree/`、`vendor/ancient-earth/`、`oz.sqlite` | 数据层保护：不改 sqlite 内容。新建构建与审计只读打开，URI 必须是 `?mode=ro&immutable=1`（见 §3.3、§3.4）。 |
| `index.html` 跳转 | 刷新到 `explore.html` | 仍是唯一入口。 |
| 现网审计里与壳无关的地球检查 | `check_data` 对 27 纪、厚简介、ecology uncertainty、贴图文件、`sources` 的 FAIL | 地球层不因换内容而放松。 |

`earth_state.json` 的纪对象**没有** `band_color` 字段；色带来自 `explore-time.js` 的 `swatchPeriods` → `icsColor`。迁移时不要误改生成器去「补」这个字段。

### 1.2 升级替换

这些块还在页面上，但职责要从「小说旁白 / 类群短介」换成「物种双层档案 / 难题网」。

| 块 | 现状 | 换成什么 |
|----|------|----------|
| 右侧 Tab 条 | `explore.html`：导读 / 本纪 / 此类群 / 旁白 / 来源。`setTab` 写死 `["guide","period","taxon","aside","src"]` | 导读 / 本纪 / 物种 / 难题 / 来源。详见第 2 节。 |
| `#tab-taxon` + `renderTaxonSheet` | 有 `taxon_intros` 就显示中英短介，否则一句「叶节点/支系」+ OTT + Ma | 有 atlas 档案则渲染双层物种卡；否则降级为现网路牌。Tab 的 `data-tab` 建议改为 `species`，旧 `taxon` 可做一版别名以免测试瞬间全红。 |
| `#tab-period` + `renderPeriodSheet` + `periodProseHtml` | 环境文之后调用 `groupPeriodStories(outlineChapters)`，插入「这一纪的故事」；再 `fillPeriodAsides` 拉取 `index.json` 节点的 Markdown | 环境文保留。故事块换成「本纪已入库奇特物种」。不再 fetch 章节 Markdown。 |
| `#tab-guide` + `renderGuideAtlas` + `assembleAtlasHtml` | 27 纪长文，拼厚简介、ecology、intro、`index.json` 的 `card_zh`；文首写「不要检索，顺着字走。」 | 仍按 27 纪排。每纪保留环境摘要，下面只链已入库物种。删掉小说 `card_zh`。文首改成三条入口的用法，仍不放搜索框。 |
| `#tab-aside` + `renderAsideSheet` + `openMd` + `syncAsideTab` | 按 `period_id` 列出 `index.json` 节点，提供「飞到树上」「读旁白」 | 整 Tab 退役。旁白不再是产品层。 |
| `#tab-src` + `renderSrcSheet` | 本纪 `sources` / `sources_link`、大灭绝来源、ecology uncertainty、当前 intro 的 sources | 保留本纪与灭绝。类群来源改为：当前物种档案 `sources` + 机制引文；无档案时回退 intro sources。 |
| `destinationsForPeriod` | 从 `index.json` 节点和 `intro.period_hint` 收集，脊柱加载后无 OTT 则丢弃；hook 最多 3 个 | 改为从 `species_atlas` 里 `earth_periods` 含本纪且有 `oz_ott` 的物种取。无物种则芯片为空。 |
| `buildNavCatalog` | 纪名 + 已 ready 的 intro + `index.json` 的学名/标题 | 纪名 + 已 ready 的 intro + atlas 的 `common_zh` / `sci_name`。去掉小说标题。 |
| 启动 `Promise.all` | 加载 `index.json`、`outline_v2.json`、`story_network.json` | 改为加载 `species_atlas.json`、`problem_index.json`。旧三份停止请求。 |
| `taxon_intros.json` | 98 条，`introReady` 门禁（中文 ≥80、英文 ≥40 词、来源命中 `PAGE_SRC_RE`） | 降级为未建档节点路牌。门禁保留，避免路牌回潮成记忆填充。 |
| 时间轴点 `timeViewPoints` | 只收 `introReady` 的 intro，起源 Ma 来自脊柱或 `period_hint` | 改为已入库物种；无档案的路牌可以继续作为辅点，但视觉上要能区分「有深度档案」。 |
| `audit_explore.py` 的 `check_chrome` | 断言五个旧 Tab 名必须出现；禁止搜索框 | 切换后改断言新 Tab 名；继续禁止搜索框。 |
| `DESIGN.md` / `PRODUCT.md` 文案 | 仍写旁白、五 Tab、novel-as-aside | 拍板落地时再改。本轮不动。 |

`explore-resolve.js` 里这些函数在切换后失去页面调用方，先留在文件中以免旧测试立刻失败，确认无引用后再删：`crossingNames`、`groupPeriodStories`、`resolveGraphPath`（若不再读章节路径）、`renderSimpleMd`（若不再渲染旁白）。删除属于落地阶段，且须先改测试。

### 1.3 退役归档

页面卸载、文件先留在原路径，等用户同意后再按第 4 节移动。

| 资产 | 现状用途 | 退役原因 |
|------|----------|----------|
| `evo-novel/graph/index.json` | 31 个节点（tutorial/story/hub/event/chapter/aside），旁白与去往 | 小说图层。`schema_version` 0.4，更新于 2026-08-22。 |
| `evo-novel/graph/asides/*.md` | 7 篇 Darwin/Beagle 旁白 | 随 `index.json` 退役。其中可核对的科学事实若要进新档案，必须重新按 02 核源，不直接搬句子。 |
| `outline_v2.json` | 835 章（`ch*` 426 + `nd-*` 409），供「这一纪的故事」 | 连载网格。 |
| `story_network.json` | `lanes` L00–L14、`slots`、`forks`、`crossings`、`laterals`（7 条）、`primary`、`placement` | 车道叙事。其中 `laterals` 的趋同/共生边**思想**可被入口 C 吸收，但边本身绑在 `Lxx@period` 格子上，不直接改造成难题索引。 |
| `build_outline_v2_json.py`、`check_outline_v2.py`、`budget_outline_v2.py` 及其测试、mapping、budget | 生成/检查 835 格 | 随大纲退役。 |
| `build_story_network.py`、`test_story_network.py` | 生成/检查叙事网 | 同上。 |
| `place_chapters.py`、`resolve_story_otts.py` 及其测试 | 把章节钉到 `period_id` + OTT | 新物种用 atlas 自己的 OTT 字段。 |
| `index_tree_hooks.py`、`test_index_tree_hooks.py` | 检查 `index.json` 的树钩 | 随 index 退役。 |
| 旧 pack：`network-pack.js/json`、`canon-pack.js/json`、`graph-pack.js` | `graph/web/README.md` 已标 Legacy (not loaded) | 本就不在现网加载链上。可随旧网页资产一起归档，不必等物种卡。 |
| `js/poe-*.js`、`js/earth-viewer.js`、`js/fractal-tree.js` | README 已标 Legacy (not loaded) | 同上。`attic/` 里已有 2026-08-21 退役页，保持不动。 |
| 像素艺术管线 `data/art/`、`gen_pixel_art.py` 等 | `PRODUCT.md`：legacy pixel assets stay on disk, not the live chrome | 不是新内容源。是否归档另议，不阻塞 M0。 |

### 1.4 容易误判、必须留下的文件

| 文件 | 为什么不能跟小说一起先搬走 |
|------|------------------------------|
| `evo-novel/canon/clade-lanes.md`、`life-history.md` | `build_clade_spine.py` 读这两份取起源与车道。 |
| `evo-novel/canon/earth-history.md` | `earth_state` 的部分 `layer_zh.source` 指向它。 |
| `evo-novel/canon/tree-of-life.md`、`00-canon-index.md` | 科学正典索引，不是小说正文。 |
| `data/earth_timeline.json` | `gen_earth_state.py` 的纪名与年代真源。 |
| `vendor/OZtree/taxon_intros.json` | 未建档节点仍要路牌。 |
| `vendor/OZtree/localdb/zh_names.json` | 树上中文标签，与小说无关。 |
| `research/fable5-science-first-shell.md` 等 explorer 设计 | 现网壳的设计记录，不是连载大纲。 |

---

## 2. 右侧阅读面板与交互重构

### 2.1 Tab 重组

保持 `#sheet`、`--sheet-w: 480px`、从右侧滑入、打开时 `#earthOrb` 左移。只换五个按钮的职责。

| 新 Tab | `data-tab` | 按钮字 | 打开时机 | 内容 |
|--------|------------|--------|----------|------|
| 导读 | `guide` | 导读 | 点顶栏「读」；首次进入 | 三条入口说明（各两三句）+ 27 纪目录。每纪：纪名（拨时间）+ 环境一句 + 已入库物种名（飞树）。无物种的纪只留环境。 |
| 本纪 | `period` | 本纪 | 点纪名、点 hook 标题、换纪后若面板已开 | 现网环境块全留：标题、气候/冰/海徽章、厚简介、ecology、`layer_zh` 线索、大灭绝行。其下新增「本纪奇特物种」列表。删除「这一纪的故事」和 `fillPeriodAsides`。 |
| 物种 | `species`（过渡期可同时认 `taxon`） | 物种 | 点树节点、点物种名、点对照、点去往芯片 | 双层档案或路牌降级。见 2.2。 |
| 难题 | `problem` | 难题 | 点 Tab；或从物种卡上的难题标签跳入 | 封闭标签芯片 + 当前专题的三栏名单。见 2.3。 |
| 来源 | `src` | 来源 | 点 Tab；点物种或换纪时后台刷新 | `SITE_CAVEAT` + 本纪来源 + 当前物种/路牌来源 + 机制引文。 |

顶栏按钮保持：`◀` `▶` `今`、时间条、纪名、`时`、`读`。不增加搜索。`#btnSheet` 仍打开导读。

`audit_explore.py` 现在要求 HTML 含「导读」「本纪」「此类群」「旁白」「来源」。落地改 Tab 的同一提交必须改这条断言，否则审计必红。本轮不改审计。

### 2.2 物种 Tab：双层档案卡

**有档案时的 DOM 顺序：**

1. `h3`：`common_zh` + 斜体 `sci_name`（`display_species`）
2. 一行元数据：`oz_ott`（mono）· 挂靠学名（若 `oz_rank` 不是 `species`）· `oz_age_ma`（`leaf` 必为 null，此时不显示假年代）· `earth_periods[0]`
3. `problem_tags` 按钮（`data-problem`，值必须是 02 的 18 个受控 id 之一）
4. 表层三块：`hook_title`、`documentary_story`（300–500 字）、`earth_context`
5. 对比条：`close_negative_controls` / `distant_convergent_peers`，每条是按钮（`data-fly-ott` 取对照的 `oz_ott`，`data-fly-name` 取对照 `sci_name`，`data-contrast-role`）
6. `<details>`「展开底账」：深层 A/B/C（02 字段）
7. `open_genetic_puzzles[]` 只出现在底账最后一块，并带可见的 `[推测]` 字样

**无档案时：** 走现网 `renderTaxonSheet` 逻辑（intro 或兜底句）。可加一句「尚无深度档案」，避免读者以为短介就是全部。

**点树：** 继续 `onNodeTap` → 渲染物种 Tab → `openSheet("species")`。`postMessage` `evo-tree-tap` 同样处理。

**点对照按钮（核心交互）：**

```
点击对照
  → 读按钮上的 oz_ott / sci_name
  → flyNode(oz_ott, pinpoint, sci_name)
       → 若 futureCladeMessage 非空：只出 hook，不飞（沿用现网）
       → 否则 EvoTree.flyTo
  → 用对照的 oz_ott 查 atlas
       → 有档案：渲染对照的物种卡
       → 无档案：渲染路牌或「对照节点，性状差异见上一张卡」
  → 物种 Tab 顶部保留对比条，写明：
       焦点种 / 对照种 / 角色（阴性或趋同） / 性状差一句 / 来源
  → 不自动改时间条。若对照辐射纪与当前纪不同，对比条给一个「拨到××纪」按钮（data-period）
```

对比条的性状句必须来自档案字段，禁止前端根据两个简介做差。

**从难题页点物种：** 同样 `flyTo` + 打开物种 Tab。若当前在时间轴视图，先 `setView("spiral")` 再飞，避免飞到看不见的树上。

### 2.3 难题 Tab

结构：

1. 芯片行：`problem_index` 的 UI 专题（由 18 个 `problem_tags` 按 01 §3.3 聚合）。点芯片只过滤本 Tab，不改树、不改时间。芯片上的机器 id 不得是物种档案禁用的草案 id（如 `regen_cancer`）；若 UI 要合并展示，芯片记录其聚合的 `problem_tags` 列表。
2. 专题导语：这道题在问什么（来自索引，不来自模型现场发挥）。
3. 名单按 `intake_type` 分成三栏，禁止混排。规则与 01 §3.3 逐字相同：
   1. **`classic_solved`**：已有较清晰比较基因组/实验机制。每条挂物种、机制一句、一手 URL/DOI、逐字引文。机制句不得超出引文。
   2. **`emerging_model`**：有基因组/初步线索但机制未闭合。可列已发表的基因组或初步机制线索，但必须标明机制未闭合；选材句只来自 `open_genetic_puzzles[]` 并带 `[推测]`。灯塔水母进这一栏，不进第三栏。
   3. **`understudied_experiment`**：尚无比较基因组深挖的天然实验候选。表型或生活史有公开描述；`solved_mechanisms[]` 允许为空，但须写明未检索到。选材句一律 `[推测]`，且只来自 `open_genetic_puzzles[]`。`.badge.warn` 只用于这一栏。
4. 每行可附「阴性对照」「趋同对照」小按钮，行为同 2.2。

同一物种只进与其 `intake_type` 对应的那一栏。M0 三个样板覆盖 2 个 `classic_solved` + 1 个 `emerging_model`，第三栏在 M0 可以为空。M1 再补真正的 `understudied_experiment` 物种。空专题（M0 尚未写的标签）不出现在芯片行。禁止先放 10 个空芯片。

### 2.4 本纪 Tab 的物种列表

每条：中文名、学名、「飞到树上」、「读档案」。这是现网 `.aside-item`「标题 + 学名 + 两个动作」的替换，视觉可复用该类名或改成 `.species-item`，但按钮语法保持 `data-fly-*`。

列表过滤：`earth_periods` 含当前 `p.id`。排序：先有完整档案的，再按 `common_zh`。不按小说章号。

去往芯片：同一过滤结果的前 3 个。`flashHook` 仍在换纪时出现。

### 2.5 导读如何继续当文字导航

保留：

- 纪名 `data-period`
- 物种名 `data-fly-ott` / `data-fly-name`
- `linkifyNav` 长词优先
- 脊柱加载后无 OTT 则不做成飞链（`flyLinkBlocked`）

替换：

- `assemblePeriodBlocks` 不再把 `index.json` 的 `card_zh` 拼进去
- `introReady` 的路牌仍可链到树上，但导读里优先列 atlas 物种
- 文首那句「不要检索，顺着字走」改为说明三条入口，并保留「顺着字走」

### 2.6 搜索框与难题过滤

明确决定（建议主控按此写入决定记录）：

- **不复活**顶栏或面板内的自由文本搜索框。`audit_explore.py` 继续把 search box 当 FAIL。
- **采用**难题 Tab 内的封闭标签芯片。芯片不是 `<input type="search">`，审计的 search 正则不应误伤；落地时仍要避免 `role="search"`。
- 不在 M0/M1 做学名模糊查找。树上找种，用 OneZoom 自己的浏览；库内找种，用导读、本纪列表、难题名单。
- 若 M2 物种过百，再单独立项「只匹配已入库中文名/学名的受控查找」，且默认关闭。

### 2.7 视觉与 DESIGN 兼容

落地时只允许这些 CSS 增量：

- 物种卡、对比条、难题芯片、底账 `<details>` 的间距与 16px 正文
- 芯片默认态用现有按钮语法：`#1e2230` 底、`#3a4152` 边、hover 金边
- 继续 `focus-visible` 金环；继续 `prefers-reduced-motion`
- 不恢复 `--lava` `--teal` `--hub`、Cinzel、左侧 ICS 柱、永久 360px 文章条

`DESIGN.md` 的 Tab 名单、Personality 里的 `novel-as-aside`，等用户拍板改页面时一并改文档。本轮 DESIGN 保持原样，避免方案未批先改锁。

### 2.8 哈希与旧链接

`resolveExploreEntry` 仍认 `?period=`、`#period=`、以及遗留 hash：`home story deeptime tree earth overview`。

- `#story` 现在会 `openAside: true`。旁白 Tab 退役后，`#story` 改为打开导读，不 404。
- 可新增 `?species=<species_id>`、`?problem=<problem_tag 或 UI 专题 id>`，便于样板互链。这是查询参数，不是搜索框。M0 三个 `species_id` 建议：`giraffa-camelopardalis`、`welwitschia-mirabilis`、`turritopsis-dohrnii`。
- 旧 `?view=time` 继续有效。

### 2.9 建议的落地顺序（用户说「开始」之后）

1. 新增构建脚本与 JSON，页面仍走旧数据（审计保持旧 PASS）。
2. 加物种/难题渲染函数与单测，Tab 暂不改名。
3. 切换 `Promise.all` 与 Tab，同步改 `audit_explore.py` 的 Tab 断言。
4. 旧三份 JSON 停止加载，文件仍留原处。
5. 用户确认后，再按第 4 节归档。

每一步都要能单独回滚：旧 JSON 还在，旧函数还在，git 可回到切换前。

---

## 3. 数据构建与审计门禁迁移

### 3.1 新文件（落地阶段才创建）

| 文件 | 作用 |
|------|------|
| 物种 Markdown 真源 | 路径以 02 为准；本轮样板在 `research/rethink-2026/pilots/` |
| `evo-novel/graph/web/data/build_species_atlas.py` | 读 Markdown / 旁路 JSON 块，查 `oz.sqlite`，写出 atlas 与 problem_index |
| `evo-novel/graph/web/data/species_atlas.json` | 页面只读 |
| `evo-novel/graph/web/data/problem_index.json` | 页面只读 |
| `evo-novel/graph/web/data/test_species_atlas.py` | 构建与字段测试 |
| `evo-novel/graph/web/data/audit_species_atlas.py` 或并入 `audit_explore.py` | 新门禁 |

`build_species_atlas.py --check` 应做到：重新计算与磁盘 JSON 一致，否则非零退出。对齐现网 `build_outline_v2_json.py --check`、`build_story_network.py --check` 的习惯。脚本打开 sqlite 必须用 `?mode=ro&immutable=1`。

行数不是页面加载门槛。M1 默认接收瘦核档案（约 250–400 行）。M0 三份样板（约 1000 行）只作为可选深附录示范。

### 3.2 `species_atlas.json` 结构（字段名与 02 相同）

页面产物是 02 Schema 对象的数组，不另起一套别名。每个入库对象必须含 02 §3.9 `required` 的全部顶层字段。下面用 M0 长颈鹿叶子钉坐标与入口键；深层对象在此留空壳，空字符串 / 空数组 / 空对象不得当作已发布档案：

```json
{
  "meta": {
    "generator": "build_species_atlas.py",
    "schema_version": "02-2026-12-19",
    "count": 3
  },
  "species": [
    {
      "schema_version": "02-2026-12-19",
      "species_id": "giraffa-camelopardalis",
      "sci_name": "Giraffa camelopardalis",
      "display_species": "Giraffa camelopardalis",
      "common_zh": "长颈鹿",
      "kingdom_or_clade": "Metazoa",
      "oz_ott": 768674,
      "oz_name": "Giraffa camelopardalis",
      "oz_table": "leaf",
      "oz_rank": "species",
      "oz_age_ma": null,
      "origin_ma": null,
      "origin_kind": null,
      "origin_source": null,
      "earth_periods": ["neogene"],
      "habitat_biome": "",
      "retrieved_on": "",
      "authors": [],
      "problem_tags": ["cardiovascular_extreme"],
      "intake_type": "classic_solved",
      "hook_title": "",
      "documentary_story": "",
      "earth_context": "",
      "life_history": {},
      "extreme_traits": [],
      "anatomy_physiology": {},
      "genome_profile": {},
      "experimental_tractability": {},
      "close_negative_controls": [],
      "distant_convergent_peers": [],
      "solved_mechanisms": [],
      "open_genetic_puzzles": [],
      "sources": []
    }
  ]
}
```

说明：

- `oz_ott` 768674、`oz_table` `leaf`、`oz_age_ma` null 来自 00 对 `Giraffa camelopardalis` 的 sqlite 回查（leaf id 886240）。构建脚本仍须当场回读，不得把本文当查库替代。
- `common_zh`「长颈鹿」是通行名，00 写明 sqlite 无中文，不得标成库内字段。
- `earth_periods: ["neogene"]` 只是页面夹具占位：00 给出 `Giraffidae` 节点 age 6.475714，按 `from_ma >= age > to_ma` 落入 `neogene`（23.03–2.58 Ma）。R2 档案若改用文献年代，以档案为准。
- `problem_tags` 示例只用 02 词表里的 `cardiovascular_extreme`，不用 `bp_metabol`。
- 空字符串 / 空数组在此仅表示「完整深层字段由 R2 样板填入」；入库审计仍按 02 必填项检查，空壳不得发布。

M0 另外两个种同样只认 00 的叶子 OTT：`Welwitschia mirabilis` → 47947，`intake_type` 为 `classic_solved`；`Turritopsis dohrnii` → 566397，`intake_type` 为 `emerging_model`。二者 `oz_table` 均为 `leaf`，`oz_age_ma` 均为 null。灯塔水母不得写成 `understudied_experiment`。

`problem_index.json`：物种侧只汇总 `problem_tags`；页面芯片可以是 UI 专题。

```json
{
  "meta": { "generator": "build_species_atlas.py", "schema_version": "02-2026-12-19" },
  "topics": [
    {
      "topic_id": "ui-cardio-metabol",
      "topic_label_zh": "极端心血管与代谢",
      "problem_tags": ["cardiovascular_extreme", "extreme_metabolism"],
      "question_zh": "",
      "classic_solved": [
        { "species_id": "", "claim_zh": "", "doi_or_url": "", "verbatim_quote": "" }
      ],
      "emerging_model": [
        { "species_id": "", "claim_zh": "", "doi_or_url": "", "verbatim_quote": "" }
      ],
      "understudied_experiment": [
        { "species_id": "", "trait_zh": "", "doi_or_url": "", "verbatim_quote": "" }
      ]
    }
  ]
}
```

`topic_id` 与 `topic_label_zh` 只存在于 `problem_index.json`，不是物种档案字段。物种 JSON 只出现 02 的 18 个 `problem_tags`。三栏键名与 `intake_type` 相同：`classic_solved`、`emerging_model`、`understudied_experiment`。同一 `species_id` 在同一专题里只进与其 `intake_type` 对应的那一栏。

### 3.3 构建脚本必须做的核验

#### 3.3.1 `oz.sqlite` 实测约束（00 第 1 节，构建与审计必须遵守）

| 事实 | 对脚本的含义 |
|------|----------------|
| 本机默认 `sqlite3 -readonly` 或仅 `?mode=ro` 会因 WAL/`shm` 报 `disk I/O error` | 新建的 `build_species_atlas.py` 与审计脚本必须用 `file:<绝对路径>?mode=ro&immutable=1`。不得只写 `?mode=ro` |
| `leaf` 2,228,001 行；叶子名全部含空格 | 物种双名法优先查 `leaf`。动物、植物、冷门种都有物种级叶子，不得默认当成「库里只有高级类群」 |
| `node` 2,210,000 行；有名字的节点 131,880 行 | 属以上查 `node`。大量内部节点无 OTT、无名 |
| 属节点经常缺失 | 00 实测 `Giraffa`、`Welwitschia` 等属在 sqlite 无有名 node。叶未命中时向上找科或更高节点，写 `oz_rank` 与 `oz_note`，禁止假装挂到不存在的属 |
| `leaf` 无 `age` 列 | `oz_table=leaf` 时 `oz_age_ma` 必须为 null |
| 年代只在 `node.row[3]`；非空 15,566 / 2,210,000 | 只有挂靠到带 `age` 的 node，才可把该值用作 `oz_age_ma`；`origin_kind=oz_node` 的正文必须写「生命树节点估计」 |
| sqlite 无 `parent` 列 | 脚本不能从 sqlite 推断姐妹种或科名。对照与科级挂靠必须来自档案已核字段，或外接分类来源后再回 sqlite 核对 OTT |
| sqlite 无中文名 | `vern_ott` / `vern_name` 的 CJK 计数为 0。`common_zh` 不得从 sqlite 读取。`zh_names.json` 只有 45 个类群路牌，不能承担物种俗名 |
| 按 `ott` 有索引；按学名要 `json_extract` 全表扫描 | 审计优先 `WHERE ott=?` 回读；按名查找可接受数十秒，但不得因此改用手写 OTT |

查库顺序与 02 §3.3.1 相同：`sci_name` 精确查 `leaf` → 未命中再查 `node` → 再按档案给出的属/科/目/纲向上挂靠 → `WHERE ott=?` 回读核对学名。

#### 3.3.2 逐条核验

对每个入库物种及其对照：

1. **`oz_ott` 存在性：** 用上一小节的只读 URI 打开 `oz.sqlite`。`oz_ott` 必须能在 `leaf` 或 `node` 命中。
2. **学名匹配：** 库中名称与 `oz_name` 一致；`sci_name` 或声明的 `synonyms[]` 须能解释该命中。同名异物必须人工钉 OTT，并写 `oz_note`（先例：脊柱里栉水母 `Ctenophora` 不用昆虫同名节点；00 亦记录 node 表 `Ctenophora` 多名）。
3. **`oz_table` 一致：** 声称 `leaf` 但 ott 只在 `node`，或相反，即失败。
4. **leaf 无年代：** `oz_table=leaf` 但 `oz_age_ma` 非 null，即失败。
5. **挂靠：** 物种叶不在库中时，必须有 `oz_rank` + `display_species` + `oz_note`，且挂靠节点 `oz_ott` 存在。属缺失时不得写 `oz_rank=genus`。
6. **禁止手写未核 OTT：** 输入 Markdown 若带 `oz_ott`，脚本仍要回查 sqlite；不一致则失败。
7. **对照闭环：** `close_negative_controls[].oz_ott` 与 `distant_convergent_peers[].oz_ott` 同样回查。对照可以没有完整档案，但不能没有 `oz_ott`。
8. **难题词表：** `problem_tags` 必须属于 02 的 18 个 id，数量 1–5。出现 `regen_cancer` 一类草案 id 即失败。
9. **引文：** 每条 `solved_mechanisms[]` 必须有 `doi_or_url` 与 `verbatim_quote`（02 V10：引文空或短于 12 字符即失败）。`understudied_experiment` 允许机制数组为空。非常识数值若无本次读过的 URL/DOI + 逐字引文，该处必须显式 `[待确认]`。`[待确认]` 不能代替机制条上的引文。
10. **分层：** `hook_title` / `documentary_story` / `earth_context` 不得含 `[推测]`。`open_genetic_puzzles[]` 每条必须 `speculation: true` 且 `question_zh` 含 `[推测]`。
11. **基因名：** `genes_or_pathways[]` 中的符号必须能在该条 `verbatim_quote` 或同一 `source_id` 的开放文本中找到；找不到则构建失败或改为 `[待确认]`。
12. **字数：** `documentary_story` 按 02 人读验收 300–500 汉字（审查允许 ±10%，即 02 V18 的 270–550）。

脚本不访问付费墙去「补全」引文。引文只来自写作时实际打开的页面。脚本不修改 `oz.sqlite`。

### 3.4 `audit_explore.py` 迁移

**切换前（本轮及 M0 准备期）：** 现网 `audit_explore.py`、`test_clade_spine.py`、`build_clade_spine.py` 一字不改。

本机实测（iCloud/WAL 盘，与本轮 rethink 文档无关）：

```text
$ python3 evo-novel/graph/web/data/audit_explore.py
WARN Wave B unready intros: 45 (do not pad from memory)
FAIL .../test_clade_spine.py failed: ...
sqlite3.OperationalError: disk I/O error
audit FAIL  1 fail / 1 warn
```

失败点是现网 `test_clade_spine.py` 仍用 `file:{SQLITE_PATH}?mode=ro` 打开 `oz.sqlite`。同一库用 `?immutable=1` 或 `?mode=ro&immutable=1` 可以打开。`build_clade_spine.py` 同样仍是 `?mode=ro`。WARN 仍来自 Wave B 未 ready 的 intro。

因此本文不再写「切换前现命令仍返回 PASS」。若要在切换前恢复旧审计 PASS，必须另开一轮、经用户同意后，把 `test_clade_spine.py` 与 `build_clade_spine.py` 的打开 URI 改成 `?mode=ro&immutable=1`。本轮不改这些现网文件。

新建的 `build_species_atlas.py` 与物种审计脚本必须使用 `?mode=ro&immutable=1`，不得复制现网旧测试的 `?mode=ro`。

**切换后必须改的旧断言：**

| 旧断言 | 处理 |
|--------|------|
| HTML 必须含 Tab「此类群」「旁白」 | 改为「物种」「难题」 |
| `index.json` 的 Wave A 学名 ≥18 且 intro ready | 删除或降为 WARN。新门禁改为 atlas 物种数与 OTT |
| `run_tests` 里的 `check_outline_v2.py`、`build_outline_v2_json.py --check`、`test_story_network.py`、`place_chapters.py --check`、`test_outline_period_stories.js` | 页面不再依赖这些产物后，从 explore 审计移除。测试文件本身随归档走，不在切换当天删除 |
| 继续保留 | 禁止 search box、禁止 `maximum-scale`、`--sheet-w: 480px`、44px 触控、禁止 Cinzel/`--lava`、`focus-visible`、`local.html` 的 `EVO_EMBED` 与本地 API、27 纪、贴图、`test_clade_spine.py`、地球层测试、`test_explore_resolve.js`、`explore-shell.test.js`、`evo-seams.test.js` |

**切换后必须新增的 FAIL：**

1. `species_atlas.json`、`problem_index.json` 存在且 `meta.generator` 正确，`schema_version` 为 `02-2026-12-19`。每个物种对象含 02 §3.9 全部必填顶层字段；缺 `common_zh` / `earth_periods` / `problem_tags` / `oz_ott` / `documentary_story` 等，或出现 `label_zh` / `period_ids` / `problem_ids` 等草案名，即 FAIL。
2. `species` 数量 ≥ 当前里程碑下限（M0：3；M1：20）。M0 必须包含 `oz_ott` 768674、47947、566397，且回读学名分别为 `Giraffa camelopardalis`、`Welwitschia mirabilis`、`Turritopsis dohrnii`。三者 `intake_type` 必须分别为 `classic_solved`、`classic_solved`、`emerging_model`。灯塔水母若标成 `understudied_experiment` 即 FAIL。
3. 审计脚本必须用 `file:…/oz.sqlite?mode=ro&immutable=1` 只读打开库。每个物种 `oz_ott` 非空，且在 `leaf` 或 `node` 存在；`oz_name` 与库内名称匹配（或挂靠规则成立）。
4. `oz_table` 与命中表一致；`oz_table=leaf` 时 `oz_age_ma` 为 null。不得用 sqlite 查 parent / 中文名，因为这两类字段不存在。
5. 每个对照 `oz_ott` 同样通过 3–4。
6. 每个 `problem_tags` 属于 02 的 18 词表；`problem_index.topics[].problem_tags` 也必须属于该词表；索引里出现的 `species_id` 都在 atlas 内。物种对象若出现 `problem_ids` / `regen_cancer` / `bp_metabol` 即 FAIL。
7. 每条 `solved_mechanisms[]` 有 `doi_or_url` + `verbatim_quote`。`understudied_experiment` 允许该数组为空。非常识数值无引文则该处必须 `[待确认]`。不得用 `[待确认]` 顶替机制引文。
8. 表层三字段扫描不到 `[推测]`；`open_genetic_puzzles` 每条看得到 `[推测]` 且 `speculation == true`。
9. `explore-shell.js` 不再 `fetch("../index.json")`、`outline_v2.json`、`story_network.json`（切换完成后）。
10. HTML 无 search box（旧规则继续）。
11. 页面加载的 atlas 物种，其 `common_zh` / `sci_name` 能被 `buildNavCatalog` 一类逻辑收进导读（可用 node 测试锁）。

**建议 WARN、不挡发布：**

- 某纪没有任何入库物种（地球史入口允许空纪）。
- 某难题只有 1 个种（M0 允许；M1 对已宣布的专题再升为 FAIL）。
- 对照尚无完整档案（允许，只要 OTT 与性状差在）。

审计继续「FAIL 阻断，WARN  leftover」。不把联网打开每一条 URL 做进 `audit_explore.py`（现网也没做）。URL 存活与引文逐字一致，仍由独立审查人工/工人打开核对，与本轮完成标准第 4、6 条一致。

### 3.5 前端测试迁移

| 现测试 | 处理 |
|--------|------|
| `js/explore-shell.test.js` | 保留时钟、灭绝、本纪徽章等；删或改 `periodStoriesHtml` / `chaptersFromOutline` 用例；新增物种卡、对比条、难题分栏 |
| `data/test_explore_resolve.js` | 保留脊柱、未来枝、linkify；`destinationsForPeriod` 改为 atlas 夹具 |
| `js/evo-seams.test.js` | 原样保留 |
| `data/test_outline_period_stories.js` | 随故事块退役 |

---

## 4. 旧小说资产归档清单（只列，不移动、不删除）

建议归档根：`research/attic/novel-era/`。

现有 [`research/attic/`](../../research/attic/README.md) 已收 v1 大纲、Ralph、旧 fable5 简报等。小说正文与 v2 网格不要拆散塞进旧 attic 子目录，单独建 `novel-era/`，回滚时整树搬回。

**本轮对下列路径的操作限制：只读、只列表。禁止 `mv`、`rm`、覆盖、改名。**

### 4.1 定稿正文与蓝图

| 现路径 | 说明 | 建议归档目标 |
|--------|------|----------------|
| `evo-novel/chapters/final/ch002-first-famine.md` | 定稿 | `research/attic/novel-era/chapters/final/ch002-first-famine.md` |
| `evo-novel/chapters/final/ch003-diffusion.md` | 定稿 | 同上目录 |
| `evo-novel/chapters/final/ch004-photo-prelude.md` | 定稿 | 同上目录 |
| `evo-novel/chapters/final/ch005-goe.md` | 定稿 | 同上目录 |
| `evo-novel/chapters/final/ch006-oxygen-poison.md` | 定稿 | 同上目录 |
| `evo-novel/chapters/chapter-001-blueprint.md` | ch001 蓝图，`status: blueprint_only` | `research/attic/novel-era/chapters/chapter-001-blueprint.md` |
| `evo-novel/chapters/drafts/` | 仅 `README.md` 与 `.gitkeep` | `research/attic/novel-era/chapters/drafts/` |
| `evo-novel/chapters/reports/` | ch002–ch006 的 pipeline / settle，以及 `ch005-science-fix.md` | `research/attic/novel-era/chapters/reports/` |

`truth/state.yaml` 写 `chapters_final: 5`，`nodes_final` 为 ch002–ch006。没有 `ch001` 定稿文件。

### 4.2 大纲、圣经、真相账、总纲

| 现路径 | 说明 | 建议归档目标 |
|--------|------|----------------|
| `evo-novel/outline/` 整树 | `00-series-outline.md`；`v2/V01`–`V10`；`v2/asides/V11-xeno.md`、`V12-frame.md`；`v2/review/*`；`v2/sources/V10-sources.md` | `research/attic/novel-era/outline/` |
| `evo-novel/bible/bible.md` | 薄封装索引，指向大纲/正文/world/arcs/characters | `research/attic/novel-era/bible/bible.md` |
| `evo-novel/truth/state.yaml` | 连载游标，停在 ch007 | `research/attic/novel-era/truth/state.yaml` |
| `evo-novel/truth/ledger.md` | 章节总账 | 同目录 |
| `evo-novel/truth/science-claims.md` | 科学主张账 | 同目录 |
| `evo-novel/truth/foreshadow.md` | 伏笔 | 同目录 |
| `evo-novel/truth/timeline.md` | 故事时间线 | 同目录 |
| `evo-novel/00-master-plan.md` | 文首已写「已被取代」的无限连载总纲 | `research/attic/novel-era/00-master-plan.md` |
| `evo-novel/world/evolution-as-system.md` | bible 所链世界观 | `research/attic/novel-era/world/` |
| `evo-novel/arcs/story-arcs.md` | 故事弧 | `research/attic/novel-era/arcs/` |
| `evo-novel/characters/species-archetypes.md` | 物种原型（小说角色向） | `research/attic/novel-era/characters/` |

### 4.3 网状小说图层（graph 内、非现网地球/脊柱）

| 现路径 | 说明 | 建议归档目标 |
|--------|------|----------------|
| `evo-novel/graph/index.json` | 旁白节点真源；**须等页面停止 fetch 之后再搬** | `research/attic/novel-era/graph/index.json` |
| `evo-novel/graph/asides/` | 7 篇 `as-*.md` | `research/attic/novel-era/graph/asides/` |
| `evo-novel/graph/hubs/` | `hub-luca` `hub-eukarya` `hub-cambrian` `hub-terrestrial` `hub-kpg-survivors` `hub-primate` `hub-amniota` `hub-mammal-radiation` | `research/attic/novel-era/graph/hubs/` |
| `evo-novel/graph/events/` | `ev-goe` `ev-snowball` `ev-ordovician` `ev-devonian` `ev-permian` `ev-triassic` `ev-kpg` `ev-anthropocene` | `research/attic/novel-era/graph/events/` |
| `evo-novel/graph/stubs/nd-bac-014-anaerobe.md` | stub | `research/attic/novel-era/graph/stubs/` |
| `evo-novel/graph/remap/` | `vol01`–`vol11-network.md`、`chapter-attach.md` | `research/attic/novel-era/graph/remap/` |
| `evo-novel/graph/map.md` | 旧地图说明 | `research/attic/novel-era/graph/map.md` |
| `evo-novel/graph/spacetime-map.md` | 旧时空图说明 | `research/attic/novel-era/graph/spacetime-map.md` |
| `evo-novel/graph/web/data/outline_v2.json` | 835 章机器数据；**先停载再搬** | `research/attic/novel-era/graph/web/data/outline_v2.json` |
| `evo-novel/graph/web/data/story_network.json` | 叙事网；**先停载再搬** | 同目录 |
| `evo-novel/graph/web/data/outline_v2_mapping.json` | 大纲映射；`meta.grid_rows` 835，`meta.aside_rows` 165 | 同目录 |
| `evo-novel/graph/web/data/outline_v2_budget.json` | 章数预算 | 同目录 |
| `evo-novel/graph/web/data/test_check_outline_v2.py`、`test_budget_outline_v2.py`、`test_outline_period_stories.js` | 835 格检查 | 同目录；须等 `audit_explore.py` 不再调用之后再搬 |
| `evo-novel/graph/viewer/spacetime-3d.html` | 旧「Time × Space × Clade」时空图。`hubs/*.md` 链到它。现网 `explore.html` 与 `explore-shell.js` 不加载 | `research/attic/novel-era/graph/viewer/spacetime-3d.html` |

`index.json` 里事件节点的科学事实（如大氧化）若仍被地球层需要，以 `earth_state.json` 与 `canon/` 为准，不依赖把 `ev-*.md` 留在 graph 里。搬迁前要再核一次：现网页是否还 fetch 这些 Markdown。本轮读到的壳层只 fetch `index.json` 节点的 `path`（章节/旁白），不直接 fetch `events/`、`hubs/`。

### 4.4 连载工作流与写作资产（建议一并列入，动手前再确认）

这些不是计划正文点名的「5 篇定稿 / 大纲 / truth / bible / remap」，但继续留在根目录会把「写下一章」重新变成默认动作。

| 现路径 | 建议 |
|--------|------|
| `workflows/next-chapter.md`、`workflows/new-book.md`、`workflows/science-fix.md`、`workflows/oa-aside-fill.md`、`workflows/takeover.md`、`workflows/audit-only.md` | 列入 `novel-era/workflows/` |
| `workflows/explore-audit.md`、`workflows/earth-globe.md`、`workflows/taxon-intro-fill.md` | **留下**，现网仍用 |
| `workflows/art-pipeline.md` | 像素遗产，可留可归档，不阻塞 |
| `agents/*.md`（planner、writer、composer、reviewer、science-qa、polisher、settler、router） | 列入 `novel-era/agents/` |
| `prompts/style-card.md`、`craft-gate.md`、`science-gate.md`、`de-ai-checklist.md`、`contracts.md` | 列入 `novel-era/prompts/` |
| `templates/world-building.md`、`character-card.md`、`chapter-outline.md` | 列入 `novel-era/templates/` |
| `notes/01`–`10` 写作技法 | 列入 `novel-era/notes/` |
| `analysis/*breakdown*`、`universal-writing-rules.md` 等 | 列入 `novel-era/analysis/` |
| `00-open-world-strategy.md`、`00-strategy.md` | 文首已标明库存/过时；列入 `novel-era/` |
| `.cursor/plans/outline-v2-review-brief.md`、`outline-v2-writer-brief.md`、`evo-story-network-v2.md` | 列入 `novel-era/plans/` |
| `.cursor/plans/evo-spine-first.md` | **留下。** 这份计划建的是现网脊柱与纪层，文末虽写「再续 ch007」，主体是 explorer 数据，不是连载正文 |
| `evo-novel/web/index.html`、`book.html`、`network.html` | **留下。** 三份都已跳转到 `../graph/web/explore.html`，是旧书页入口的兼容跳转，不是正文 |

`README.md` 现仍把小说管线写成项目状态。归档落地后需要改 README，但那是后一轮，且须用户同意。本轮不改。

仓库根 `AGENTS.md` 在本次工作区快照里已是删除状态（`git status` 显示 `D AGENTS.md`）。归档清单不把它算作仍在磁盘上的小说资产。

### 4.5 明确不进 `novel-era/` 的路径

- `evo-novel/graph/web/explore.html` 及现网 `js/explore-*`、`css/explore.css`、`index.html`
- `earth_state.json`、`gen_earth_state.py`、`earth_timeline.json`、`period_*.json`、`clade_spine.json`、`build_clade_spine.py` 及其测试
- `evo-novel/canon/`（见 1.4）
- `vendor/` 全部
- `serve_evo.py`
- `research/rethink-2026/`
- `research/attic/` 里已经归档的旧文件
- `evo-novel/graph/web/attic/`（2026-08-21 已退役的死页面）
- `references/` 书库与科普站索引（新项目核源仍可能用）
- `evo-novel/art/`（约 1000 个文件，含 `00-art-direction.md`、`art-manifest.json`、`emblems/`）与 `evo-novel/graph/web/img/`（约 1000 个文件）。`PRODUCT.md` 写明这些像素资产留在磁盘、不进现网 chrome。现网 `explore.html` 与小说旁白加载链都不引用它们。是否归档另开一步，不跟第一批小说正文绑在一起
- `fill_wave_a_intros.py`、`fill_wave_b_batch*.py` 及其测试：路牌仍要维护，留下
- `build_period_details.py`、`earth_timeline` 相关生成器：地球层留下

### 4.6 回滚安全说明

归档必须同时满足下面五条，缺一条就不动手：

1. **用户书面同意**移动这些路径。删除和覆盖仍由用户自己处理；执行方只做 `mv` 到尚不存在的目标，目标已存在则停。
2. **先停载、后搬家。** `explore-shell.js` 不再请求 `index.json` / `outline_v2.json` / `story_network.json`，并且新审计通过之后，才移动这三份。否则现网页会空旁白、空故事，旧审计也会红。
3. **整树搬迁，保留相对路径形状。** `chapters/final/ch002-….md` 在 attic 里仍叫这个相对路径，避免以后要核对旧 `index.json` 的 `path` 字段时对不上。
4. **搬迁当日打 git 标签或至少记下 commit。** 回滚 = 从该 commit 把 `novel-era/` 移回原路径。不靠聊天记录回忆原位置。
5. **canon 与脊柱未解耦之前，不搬 `canon/`。** 否则 `python3 evo-novel/graph/web/data/build_clade_spine.py` 与 `test_clade_spine.py` 会断。

回滚验收：

- 原路径文件回到位；
- `python3 evo-novel/graph/web/data/audit_explore.py` 回到搬迁前的同一结果；
- `explore.html` 仍能打开树、地球、时间条。

若只想暂时从产品里拿掉小说、但还没决定永久归档：只做第 2.9 节的「停止 fetch」，文件留在原处。这是更安全的中间态。

### 4.7 归档后旧审计会怎样

当前 `audit_explore.py` 读 `graph/index.json`，并跑 outline / story_network / place_chapters 测试。若在改审计之前就把这些文件搬走，现网完成标准第 5 条会失败。因此顺序只能是：

**方案拍板 → 新数据与页面切换 → 新审计通过 → 再归档。**

本轮停在「方案拍板」之前。

---

## 5. 给主控与用户的取舍（本文范围）

1. **Tab 从「此类群 / 旁白」换成「物种 / 难题」。** 这会改 `DESIGN.md` 已锁定的五 Tab，必须和页面同一轮改，不能只改文档或只改代码。
2. **难题用封闭芯片，不用搜索。** 与现网审计、DESIGN 反参照一致。
3. **`index.json` / `outline_v2.json` / `story_network.json` 先停载、后归档。** 中间态允许文件仍在磁盘上。
4. **`canon/` 与 `clade_spine` 继续服务飞树，不进第一批小说归档。**
5. **本机现网旧审计当前是 `audit FAIL  1 fail / 1 warn`，原因是 `test_clade_spine.py` 仍用 `?mode=ro` 打开 WAL 库。修复旧 URI 须另开一轮并经用户同意。切换后旧 outline 测试从 explore 门禁拿掉，换上 atlas 的 `oz_ott` / `leaf` 无年代 / 18 个 `problem_tags` / 三栏 `intake_type` / 引文 / `[推测]` 隔离。新建构建与审计脚本必须使用 `?mode=ro&immutable=1`。**
