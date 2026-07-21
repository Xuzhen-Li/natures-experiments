---
title: "Storm — How real Tree-of-Life sites are drawn"
tags: [storm, tol, visualization, onezoom, lifemap, itol]
created: 2026-07-20
updated: 2026-07-20
status: budding
source_quality: A
---

# Storm: 人家生命树怎么画的

> **English Summary:** Survey of production ToL UIs. Three winning geometries: (1) OneZoom filled fractal branches + deep zoom; (2) Lifemap nested half-circles as map tiles; (3) iTOL/phylotree classic rectangular/circular phylograms with collapse. EVO’s thin SVG cladogram matches none of these visually.

## 三家主流画法（网上能核到的）

### 1. OneZoom — 有体积的分形枝

| 要素 | 做法 |
|------|------|
| 隐喻 | 一页地图，**缩放**露出细节（不是一次画满） |
| 几何 | 分形/L-system 启发：沿枝前进时几何略压缩，远处自然变小 |
| 笔画 | **枝是有宽度的填充形状**，不是细线；枝内可嵌图片/文字 |
| 默认观 | 常为 spiral / polytomy 等视图；项目本身 ≠ 某一种螺旋 |

- 站：https://www.onezoom.org/
- 论文：Rosindell & Harmon 2012 — https://doi.org/10.1371/journal.pbio.1001406  
- 续作：Wong & Rosindell 2021 — https://doi.org/10.1111/2041-210X.13766  
- 关于「不是只有螺旋」：https://www.onezoom.org/work_with_us  

### 2. Lifemap — 嵌套半圆（地图瓦片）

| 要素 | 做法 |
|------|------|
| 隐喻 | OpenStreetMap：平移 + 缩放 |
| 几何 | Treemap 变体：每个类群 = **半圆**，面积 ∝ √(后裔数) |
| 枝 | 半圆之间留出空间画不交叉的枝 |
| 实现 | HTML/CSS/JS + **Leaflet** 瓦片思路 |

- 站：https://lifemap.cnrs.fr/
- 论文：de Vienne 2016 — https://doi.org/10.1371/journal.pbio.2001624  

### 3. iTOL / phylotree.js — 经典系统发育图

| 要素 | 做法 |
|------|------|
| 几何 | 直角 / 圆环 / 无根；枝长可按进化距离 |
| 交互 | **折叠 clade**、重根、ladderize、注释带 |
| 用途 | 论文图 + 中等规模树（非百万种探索器） |

- iTOL：https://itol.embl.de/  
- phylotree.js：https://github.com/veg/phylotree.js  

## 他们共同的「看起来像树」条件

1. **填充面积** — 枝或类群占屏幕面积（OneZoom 粗枝 / Lifemap 半圆），不是 1px 线。  
2. **缩放即导航** — 细节靠 zoom 长出来，总览不画 800 条发丝。  
3. **折叠 / LOD** — 大树必须 collapse 或分形压缩。  
4. **点开有内容** — 图、俗名、外链（Wiki/EoL），不是只有 id。  
5. **拓扑决定形状** — 父子关系驱动几何；不是时间×车道撒点。

## EVO 现状对照

| 人家 | EVO `network.html` 现状 |
|------|-------------------------|
| 粗填充枝 / 半圆 | 细 SVG stroke cladogram |
| 分形或瓦片缩放 | 均匀 scale + 参数拧间距 |
| 折叠 / 仅骨干总览 | LOD 藏标签，坐标仍是全叶展开 |
| 权威全树 | 应深链 OneZoom/Lifemap，不自建百万种 |

## 对 EVO 可执行的收敛（不做第二套 OneZoom）

**推荐路径（Occam）：**

1. **总览**：只布局 `rank_w ≤ 3~4` 的折叠骨干，枝画成**楔形/管道填充**（parent 粗 → child 细）。  
2. **点击展开**：展开一个 clade 再局部 tidy-layout（像 phylotree collapse）。  
3. **权威**：顶栏死链 OneZoom / Lifemap；我们只做「教材骨架 + 小说钉」。  
4. **不做**：自研百万种分形引擎；像素「古地理」当地图。

## Sources

1. https://www.onezoom.org/about.html  
2. https://doi.org/10.1371/journal.pbio.1001406  
3. https://doi.org/10.1111/2041-210X.13766  
4. https://lifemap.cnrs.fr/  
5. https://doi.org/10.1371/journal.pbio.2001624  
6. https://itol.embl.de/  
7. https://github.com/veg/phylotree.js  
