# 天然实验 · Nature's Experiments

生命树 × 地球史 × 遗传学研究对象选材引擎（深化版动植物世界）。

单页入口把 OneZoom 生命树、可旋转古地球和 27 纪时间条放在一起。表层是大众能读进去的深度自然观察；深层是物种底账、近缘/趋同对照，以及按成熟度筛选的遗传学选材问题。

## 在线演示

GitHub Pages：<https://Xuzhen-Li.github.io/natures-experiments/>

线上是**零后端混合交互**：仓库内预烘焙 JSON（`species_atlas.json`、`problem_index.json`、`oz_static_cache.json`）覆盖已收录物种、对照组与生命树主干；自由探索其余约 220 万物种时，浏览器回源 OneZoom 公开 API（`https://www.onezoom.org/API`）。页面不依赖本机 Python 服务。

本机完整离线（含本地缩略图与 `oz.sqlite`）见下方「本地开发与离线」。

## 已核验物种档案

四份档案均已对照本地 OneZoom 库与开放文献写成。成熟度三档：`classic_solved`（极端表型已有可引用机制论文）、`emerging_model`（基因组已有、机制未闭合）、`understudied_experiment`（表型清楚、比较基因组明显不足）。

| 物种 | 档案 | OTT | 成熟度 | 关键对照 |
|------|------|-----|--------|----------|
| 长颈鹿 *Giraffa camelopardalis* | [`species/giraffe.md`](species/giraffe.md) | 768674 | `classic_solved` | 近缘阴性：霍加狓 *Okapia johnstoni*（207426）；远缘趋同：鸵鸟 *Struthio camelus*（647692） |
| 百岁兰 *Welwitschia mirabilis* | [`species/welwitschia-mirabilis.md`](species/welwitschia-mirabilis.md) | 47947 | `classic_solved` | 近缘阴性：小叶买麻藤 *Gnetum montanum*（673440）、草麻黄 *Ephedra sinica*（332582） |
| 灯塔水母 *Turritopsis dohrnii* | [`species/turritopsis-dohrnii.md`](species/turritopsis-dohrnii.md) | 566397 | `emerging_model` | 近缘对照：*Turritopsis rubra*（975495）；远缘再生对照：水螅 *Hydra vulgaris*（111442） |
| 澳洲棘蜥 *Moloch horridus* | [`species/moloch-horridus.md`](species/moloch-horridus.md) | 116307 | `understudied_experiment` | 近缘阴性：鬃狮蜥 *Pogona vitticeps*（913382）；趋同：角蜥 *Phrynosoma cornutum*（968168） |

编译进页面的机器数据由档案生成：

```bash
python3 evo-novel/graph/web/data/build_species_atlas.py
python3 evo-novel/graph/web/data/audit_explore.py
```

## 本地开发与离线

需要本机已有 OneZoom 本地镜像。`oz.sqlite`（约 561 MB）和缩略图目录 `vendor/OZtree/static/FinalOutputs/img/`（约 517 MB）只留在本机，已由 `.gitignore` 排除，不进 git。重建方法见 [`vendor/OZtree/localdb/README.md`](vendor/OZtree/localdb/README.md)。

```bash
python3 serve_evo.py --port 8790 --offline
# http://127.0.0.1:8790/evo-novel/graph/web/explore.html
```

`--offline` 以只读、`immutable=1` 打开 `oz.sqlite`，不写库、不访问 onezoom.org。不要用裸 `python3 -m http.server` 代替本机离线服务：没有 `/API` 时，本机树拿不到本地元数据。

## 目录

| 路径 | 内容 |
|------|------|
| [`species/`](species/) | 四份已核验物种档案（Markdown 真源） |
| [`evo-novel/graph/web/`](evo-novel/graph/web/) | 现网探索页、编译脚本与预烘焙 JSON |
| [`research/rethink-2026/`](research/rethink-2026/) | 2026 产品重构设计、Schema 与样板过程稿 |
| [`archive/novel-era/`](archive/novel-era/) | 旧小说连载与 v2 大纲封存（零删除迁入） |
| [`vendor/OZtree/`](vendor/OZtree/) | OneZoom 客户端与本地 API 镜像 |
| [`vendor/ancient-earth/`](vendor/ancient-earth/) | 古地球仪 |

根目录 [`index.html`](index.html) 跳转到探索页。

## 归属与许可

本仓库把第三方数据与可视化嵌进探索页，使用范围受原许可约束。

- **OneZoom**（生命树客户端、拓扑与元数据）：见 [`vendor/OZtree/OneZoom_License_V1.pdf`](vendor/OZtree/OneZoom_License_V1.pdf)。许可限定为**非商业 / 科学用途**。公开站点 <https://www.onezoom.org>。
- **IUCN Red List** 受威胁等级：经 OneZoom 元数据进入本地库与页面展示，按 IUCN **非商业**条款使用。来源 <https://www.iucnredlist.org>。
- **Ancient Earth** 古地球仪：© Ian Webster。古地理重建：C.R. Scotese / PALEOMAP。见 [`vendor/ancient-earth/`](vendor/ancient-earth/)。

物种档案中的论文主张以各档引用的开放全文、PubMed 摘要或数据库字段为准；未核对处标 `[待确认]`，开放设想标 `[推测]`。
