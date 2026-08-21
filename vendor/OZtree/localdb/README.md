# OneZoom 本地全量镜像 — 开发日志 / Local OneZoom Mirror — Dev Log

> 把 [OneZoom](https://www.onezoom.org) 的分形生命树（客户端 + 拓扑 + 全量元数据 + 缩略图）搬到本地，可**完全离线**运行，并作为后续大改的基座。
> **English Summary:** A fully offline local replica of OneZoom's fractal Tree of Life — client engine, topology, the complete metadata database (2.21M nodes + 2.23M leaves), and all 77,777 thumbnails — served by two tiny local servers. Rebuildable from scripts; large binaries kept out of git.

---

## 1. 这是什么 / What

OneZoom 官方是「静态拓扑文件 + 按需元数据 API + 客户端分形渲染引擎」三段式架构。我们把这三段都本地化：

| 段 | OneZoom 官方 | 我们的本地实现 |
|----|-------------|---------------|
| 拓扑 | `completetree_*.js`（一次性加载全树结构） | 本地静态服务 `:8799` 直接供 `completetree_29194525.js` |
| 元数据 | `/API/node_details`（名称/图片/俗名/IUCN 按需返回） | `oz_local_api.py`（`:8800`）从本地 SQLite 复刻同结构响应 |
| 渲染 | Webpack 打包的 `OZentry.js` / `OZui.js` | 同一份客户端，本地构建产物 `OZprivate/.../dist/` |
| 图片 | onezoom.org CDN 上的缩略图 jpg | 全部下载到 `static/FinalOutputs/img/`，由 `:8799` 供图 |

**入口页**：`vendor/OZtree/local.html`（数据与图片全部指向 `127.0.0.1`）。

---

## 2. 一键运行 / Run

```bash
cd vendor/OZtree/localdb

# 起服务（静态 :8799 + DB API :8800）+ 若需要则抓取。数据库已抓满时用 CRAWL=0 跳过。
CRAWL=0 bash start_local.sh

# 看进度 / 状态（服务、爬虫、DB 计数、图片计数）
bash status.sh

# 全部停止
bash start_local.sh stop
```

打开：<http://127.0.0.1:8799/local.html>

**开关（环境变量）**：`SHARDS`（爬虫分片数，默认 4）· `BATCH` · `SLEEP` · `CRAWL=0`（不抓数据）· `IMAGES=0`（不下图）· `IMG_WORKERS`（图片并发，默认 64）。

> ⚠️ 通过 agent/工具会话起的后台进程会在对话回合间被系统回收；要长时间跑（如全量抓取），必须在**你自己的终端**里执行上面的命令。

### 完全离线模式

数据库已 100% 完整，正常模式也永不触网（无 cache miss）。若要**硬性禁止外连**：
```bash
bash start_local.sh stop
pkill -f oz_local_api.py
nohup python3 oz_local_api.py --port 8800 --offline > /dev/null 2>&1 &
```

---

## 3. 文件清单 / Files（本目录）

| 文件 | 作用 |
|------|------|
| `oz_local_api.py` | SQLite 支撑的 `/API/node_details` 复刻服务（含 pinpoints/search/image_details 透传缓存）。`--offline` 只读本地库。 |
| `test_local_api.py` | 单元测试：本地拼装的响应与 onezoom 上游逐字段一致（列头/node/leaf/俗名/IUCN/图片）。**9/9 通过**。 |
| `crawl.py` | 4 分片、可断点续传的元数据爬虫（驱动本地 API 写库，保证单写者）。进度存 `crawl_progress.s*of4.json`。 |
| `crawl_images.py` | 缩略图下载（64 并发、跳过已存在、可续），落到 `../static/FinalOutputs/img/`。 |
| `start_local.sh` / `status.sh` | 一键起停 / 状态快照。 |
| `oz.sqlite` | 全量元数据库（**~560MB，git 忽略**）。 |
| `backups/` | 压缩快照（**git 忽略**）：`oz_YYYYMMDD.sqlite.gz` + `img_YYYYMMDD.tar.gz`。 |

---

## 4. 数据库 / Database

`oz.sqlite`（SQLite，WAL 模式）。按 OneZoom `node_details` 返回结构分表：

| 表 | 行数 | 说明 |
|----|------|------|
| `node` | 2,210,000 | 内部节点行（`colnames_nodes`，22 列） |
| `leaf` | 2,228,001 | 叶子/物种行（`colnames_leaves`，6 列） |
| `vern_ott` | 125,612 | 俗名（一个 ott 可多名，复合主键保序） |
| `iucn` | 132,025 | IUCN 濒危等级 |
| `pic` | 77,777 | 图片记录（`colnames_images`，4 列；指向 75,241 个唯一 jpg，2,536 条为共享引用） |
| `reservation` | 1,142 | 赞助信息 |
| `tours` | 28 | 导览 |

- **覆盖率 100%**：node/leaf 的 `id` 连续无缺口（`max id == count`）。
- **id 编号**：OneZoom 用连续整数 metacode，叶子 1–2,228,001、节点 1–2,210,000。
- **许可**：拓扑与生物数据源自 OneZoom / Open Tree of Life（开放数据）；IUCN 等级为非商业用途，若做商业化需剔除或替换。

### 备份 / 恢复

```bash
# 生成一致性快照（VACUUM INTO，运行中也安全）
python3 -c "import sqlite3;sqlite3.connect('oz.sqlite').execute(\"VACUUM INTO 'backups/oz_new.sqlite'\")"
gzip backups/oz_new.sqlite
tar -czf backups/img_new.tar.gz -C ../static/FinalOutputs img

# 恢复
gunzip -c backups/oz_YYYYMMDD.sqlite.gz > oz.sqlite
tar -xzf backups/img_YYYYMMDD.tar.gz -C ../static/FinalOutputs/
```

---

## 5. 时间线 / Changelog

- **2026-07-21** 拉取 OZtree 仓库（tar 走 ghfast.top）、本地构建客户端、下载 `completetree_29194525`、修好 `OZstrings` 缺失与 URL history 报错，树能渲染。
- **2026-07-21** 建 `oz_local_api.py` + 单测（9/9），接线 `local.html` 指向本地 API。
- **2026-07-22** 4 分片全量抓取完成：2.21M 节点 + 2.228M 叶子，连续无缺口，560MB。
- **2026-07-22** 缩略图全量下载：77,777 张 / 0.53GB，`local.html` 图片切本地 → **完全离线**。
- **2026-07-22** git 存档点 `03eff0c`；生成压缩备份；清理垃圾（日志、探针 fixture、Finder 副本、141→6 个历史 tree 版本，data/ 159M→7.7M）。
- **2026-07-22** 地球史整合（第一层：地质纪配色 + 信息面板）：
  - `gen_geo_time.py`：从 `earth_timeline.json` 生成 `src/factory/geo_time.js`（ES 模块，供引擎/主题）+ `../geo_time.global.js`（浏览器全局，供 `local.html` 信息面板）。22 纪各配唯一 ICS 近似色。
  - `src/themes/geo_time_theme.js` + `themes/index.js` 注册 `geo`/`geo_CBF`：按节点分化年代（`node.lengthbr` Ma → 纪）给枝/叶/折叠簇上色；末端枝继承父节点年代。`local.html` 默认开启，HUD 有「🌍 地质纪配色」开关（geo↔natural）。
  - `button_manager.js`：`openLinkouts` 增传第三参 `node`（本地扩展，上游 web2py UI 忽略），使独立构建能直接读分化年代/名称。
  - `local.html` 信息面板：点击类群 → 显示所属地质纪（色块+中英名）、起源年代→今、跨纪数（长寿支系，如 400 Ma 支跨 9 纪）、该纪环境复原图（`evo-art/` 软链到 `evo-novel/graph/web/img`）+ 中英环境描述。
  - 单测：`test_factory_geo_time.js`（17）+ `test_themes_geo_time_theme.js`（7）+ 回归 `test_themes_color_theme.js`（5）= 29/29 通过。引擎二次构建 `OZentry.432858a0…`。
- **2026-07-22** 地球史整合（第二层：深时补齐 + 树×球共享时间轴）：
  - `earth_timeline.json` 补 5 个深时单元（冥古宙 Hadean + 始/古/中/新太古代），覆盖到「地球诞生→生命起源」（4567 Ma）；`gen_geo_time.py` 同步重跑 → `geo_time.js`/`geo_time.global.js` 变为 **27 纪**（新增 5 个 ICS 近似色 `hadean…neoarchean`）。
  - `geo_time_theme.js` 新增**时间切片（cursor）模式**：`window.OZ_TIME_CURSOR_MA` 未设置/≤0 时行为完全不变（原有持久配色）；设置为某 Ma 值后，只有「在该时刻仍未分化」的枝（`ownMa ≤ cursor ≤ parentMa`，`is_live_at_cursor()`）保留纪配色，其余淡为灰——即"树随时间生长"的直读动画。单测新增 5 例（开关/淡出/常亮判定），共 33/33 通过。引擎三次构建 `OZentry.e6491733…`。
  - `local.html` 新增 `window.setTimeCursor(ma)`（调用即缓冲，不怕加载时序），供外层壳驱动。
  - `vendor/ancient-earth/earth-globe.html` 同样新增 `window.EarthGlobe.gotoIndex(i)`（同样缓冲）。
  - 新页面 `evo-novel/graph/web/timeline.html`（**retired 2026-08-21 → `attic/timeline.html`**；现网 `explore.html`）：外层壳 + 双 iframe（同源，直接 `contentWindow` 互调），一条共享滑轨（27 格）联动树的淡出/常亮枝与球的贴图/状态面板；「今」强制 cursor=0 回到满配色，作为动画终点。详见 `workflows/earth-globe.md` §Phase E。
- **2026-07-22** 用户反馈"看不出来树的变化，颜色/灭绝证据有没有搜集"→ 第三层修复（对比度 + 灭绝证据 + 诚实标注）：
  - **`geo_time_theme.js` 淡出改三态**：原来"非当下"一律同一种浅灰，现在拆成 `future`（尚未分化出——近乎背景色的极浅灰 `rgb(225,223,219)`，几乎"看不见"=还没发生）与 `past`（已进一步分化——明显的暖灰 `rgb(150,138,122)`，区别于 `live` 的饱和纪配色），三态视觉上互不相同。拖动滑轨时能看到"live 亮色"像一道波前扫过 future(隐)→live(亮)→past(灰) 三态，而不是单一淡出。单测改 2 例、增 1 例（future/past 互斥），33→34/34 通过。引擎四次构建 `OZentry.2870d7f7…`。
  - **显生宙五次大灭绝**（`gen_earth_state.py` 新增 `EXTINCTIONS`→`earth_state.json#extinction_events`，5 条，日期精确对齐已有纪边界 `to_ma`：443.8/358.9/251.902/201.4/66.0 Ma）：奥陶纪末、晚泥盆纪、二叠纪末（大灭绝之王）、三叠纪末、白垩纪末（K–Pg）。每条含属/种损失区间（不给假精度的单点数字）+ 成因简述（中英）+ 引用（Wikipedia "Extinction event" 汇编 Stanley 2016 PNAS / NPS / Our World in Data / Bentley et al. Historical Geology）。**寒武纪前的灭绝不列**——化石记录太稀疏，无法量化（Our World in Data 原文即如此声明），避免假装有证据。
  - 时间条（当时 `timeline.html`，现 `explore.html`）：滑轨下叠 5 个红色◆刻度（可点击直跳、hover 提示名称+年代），越过灭绝边界时全屏红色脉冲闪光 + 弹窗卡片（灭绝名/双语/属种损失区间/成因/来源，可关闭）。树面板左下角新增诚实标注"🦴 生命树仅含现存物种谱系，无法直接画出已灭绝支系——灭绝以红色标记＋弹窗数据呈现"，说明为什么树本身画不出灭绝（OneZoom 是现存种谱系树，架构性限制，不是没做）。
  - 浏览器验证：冥古宙(idx0)大部分主干为 live 洋红；播放到白垩纪末(idx24)触发弹窗（K–Pg，40–47%属/76%种，引用齐全）；同一时刻树上明显可见 live 洋红收缩为几个小点、past 暖灰扩大到大半主干——对比冥古宙截图，"随时间演变"这次是真的看得出来了。"今"按钮仍正确回到满配色无淡出。

---

## 6. 清理记录 / Cleanup

已删除（可重建或纯噪声）：`*.log`、`fix_batch.json`/`fix_headers.json`（探针 fixture）、`completetree_29194525 2.js`（Finder 副本）、`.DS_Store`、`static/FinalOutputs/data/` 下未使用的历史 tree 版本（只保留在用的 `_29194525`）。

`.gitignore` 排除的大文件（在盘上、不进 git，用脚本重建）：`oz.sqlite*`、`static/FinalOutputs/img/`、`node_modules/`、`localdb/backups/`、`crawl_progress.*`、`*.log`。
