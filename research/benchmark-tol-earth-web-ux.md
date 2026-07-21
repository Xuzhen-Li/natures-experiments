---
title: "Benchmark — How real ToL / Earth-history sites work"
tags: [evolution-novel, research, ux, tree-of-life, earth-history]
created: 2026-07-18
updated: 2026-07-18
status: budding
audience: team
source_quality: A
---

# 正典网页对标：别人怎么做 · 我们差在哪

> **English Summary:** Benchmark of OneZoom, Lifemap, EarthViewer, TimeScale Creator, ICS interactive chart vs EVO pixel-canon. Verdict: mashup of tables + ASCII canvas is the wrong product shape. Split into map-like Tree explorer + ICS-column Earth explorer.

## Reference sites（亲自对过的产品形态）

| 产品 | URL / DOI | 核心交互 | 一句话 |
|------|-----------|----------|--------|
| **OneZoom** | [onezoom.org](https://www.onezoom.org/) · [PLoS Biol 2012](https://doi.org/10.1371/journal.pbio.1001406) | 全屏一棵树 · 滚轮缩放 · 拖拽平移 · 点叶开面板 · 搜索「飞」到节点 | 「生命树的 Google Earth」 |
| **Lifemap** | [lifemap.cnrs.fr](https://lifemap.cnrs.fr/) · [PLoS Biol 2016](https://doi.org/10.1371/journal.pbio.2001624) | 地图瓦片式缩放（Leaflet/OSM 思路）· 搜拉丁名/俗名 · 点节点出描述+外链 | 「用看地图的方式看谱系」 |
| **TimeTree** | [timetree.org](http://www.timetree.org/) | SVG 时间树 · 点节点看出歧时间/置信区间 · 搜两个物种比分歧 | 「分歧时间优先」 |
| **EarthViewer** (HHMI BioInteractive) | [biointeractive.org/…/earthviewer](https://www.biointeractive.org/classroom-resources/earthviewer) | 拖时间轴 · 大陆漂移动画 · 叠大气/温度/生物多样性曲线 | 「深时地球过程」 |
| **TimeScale Creator** | [tsconline.timescalecreator.org](https://tsconline.timescalecreator.org/) | 多列地质年代表 · 生物/磁极/海平面列 · 框选时段出图 | 「专业地层柱」 |
| **ICS interactive chart** | [stratigraphy.org/chart](https://stratigraphy.org/chart) + [interactive GTS](https://github.com/i-c-stratigraphy/interactive-geological-timescale) | 标准色柱 · 点阶看定义 · 老下新上 | 「官方色标就是 UI」 |

## 他们共同的铁律（我们几乎全反了）

1. **单一焦点** — 一屏只做一件事（树 *或* 地层），不是三海报 + 画布 + 台账 + 条形图一起砸。
2. **地图隐喻** — 缩放/平移是一等公民；细节靠 zoom 出现，不靠一次画 436 个点。
3. **矢量优先** — SVG / WebGL / 瓦片；不是位图像素海报冒充交互。
4. **搜索 = 导航** — 输入物种名 → 飞到节点；不是过滤一张 HTML 表。
5. **点一下出故事** — 侧栏/弹层：俗名、图片、外链（Wiki / EOL / NCBI）、文献；不是只显示 id。
6. **诚实不确定性** — OneZoom 用浅色标 polytomy；我们曾经到处刷「待确认」或假装全知道。
7. **时间轴是柱，不是针林** — EarthViewer / TSC：竖向 ICS 色柱 + 少量高亮事件；不是 500 根针叠在 120px 宽条上。

## EVO 现状病灶（直说）

| 我们现在 | 为什么扯淡 |
|----------|------------|
| `pixel-canon.html` 一页塞地层+树+500事件+台账 | 违反「单一焦点」 |
| Canvas ASCII 标签防乱码 | 交互上限极低，不像产品 |
| 数据驱动 PNG「图表」当主角 | 那是报表，不是探索器 |
| 树布局叶子铺满 x∈[0,1] | 深枝糊成一片，无法读关系 |
| 与小说/graph 节点弱连接 | 既拼不过 OneZoom，又没讲好故事 |

## EVO 正确产品切法（不重新发明 OneZoom）

```
Atlas home → Earth Explorer | Tree Explorer → EVO chapter / hub
                 │                    │
          ICS column + zoom    SVG pan/zoom + collapse
          events on column     search flies to node
          deep-link HHMI/ICS   deep-link OneZoom/Lifemap
```

- **借力**：页脚/按钮深链 OneZoom、Lifemap、EarthViewer、ICS chart（合法外链，不镜像）。
- **自建价值**：只做「小说时间×谱系」的轻量探索器 + 章节入口，不做两百万种全树。

## 落地优先级

1. `earth-explorer.html` — ICS 竖柱 · 滚轮改尺度（宙→代→纪→阶）· 精选事件钉 · 点开章节
2. `tree-explorer.html` — SVG · pan/zoom · 折叠 · 搜索飞行 · 点开 hub/章节
3. `pixel-canon.html` 降级为「数据台账 / 调试页」，不再当主秀

## Sources

- Rosindell & Harmon 2012 OneZoom — doi:10.1371/journal.pbio.1001406
- de Vienne 2016 Lifemap — doi:10.1371/journal.pbio.2001624
- HHMI BioInteractive EarthViewer — https://www.biointeractive.org/classroom-resources/earthviewer
- TimeScale Creator — https://timescalecreator.org/
- ICS Chronostratigraphic Chart — https://stratigraphy.org/chart
