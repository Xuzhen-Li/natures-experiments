# 数据与图片授权红线（商用版）

> **English Summary:** This project will be commercialized, so every external
> dataset and image must be commercial-use-safe. Tree topology/taxonomy comes
> from Open Tree of Life (CC0 — unrestricted). Images may only be CC0 / CC-BY /
> CC-BY-SA (attribution required for the latter two). Never ingest CC-BY-NC,
> CC-BY-ND, "all rights reserved", or IUCN Red List category data. Our own pixel
> emblems are the always-safe fallback. OneZoom's own code is NOT used (its
> license forbids commercial use); we reimplement the published fractal method.

## 1. 为什么有这份红线

产品**会商业发行/变现**。因此不能沿用 OneZoom 的代码（其 *OneZoom 非营利源码可见许可* 明确禁止商业用途），也不能不加过滤地搬运物种图片。我们的做法：

- **交互与布局**：照 OneZoom 公开论文（Rosindell & Harmon 2012, PLoS Biol；Rosindell et al. 2020, bioRxiv）的**分形算法思想**自建（`js/fractal-tree.js`）。思想/算法不受版权保护，代码全部原创。
- **树拓扑 + 分类名**：用 **Open Tree of Life**。
- **图片**：只用商用安全授权。

## 2. 数据来源与授权

| 来源 | 内容 | 授权 | 商用 | 义务 |
|------|------|------|------|------|
| Open Tree of Life（合成树 + OTT 分类） | 拓扑、分类名、rank、OTT id | **CC0** | ✅ 无限制 | 建议注明来源（礼节，非强制） |
| Wikimedia Commons / Wikidata 图片 | 物种照片/插画 | 逐图查：**仅 CC0 / CC-BY / CC-BY-SA** | ✅ | CC-BY / CC-BY-SA 必须署名 + 链接许可 + 注明改动 |
| 我们自制像素 emblem | 883 节点徽章 | 本项目自有 | ✅ | 无 |

### 禁止清单（一律不得入库）

- **CC-BY-NC / CC-BY-NC-SA / CC-BY-NC-ND**：非商业限制。iNaturalist 默认就是 CC-BY-NC，占其图库多数 → **默认全部排除**，除非该图作者单独改了 CC-BY/CC0。
- **CC-BY-ND**：禁止改动（我们要裁剪/缩放 → 违约）。
- **© All rights reserved / 未标授权**。
- **IUCN Red List 濒危等级数据/配色**：IUCN 数据有独立使用条款，商用需授权。**我们不复制 OneZoom 的红绿濒危配色方案**，改用自有的分类/时代配色。

## 3. 落地规则（写进 ingestion 脚本）

1. 每张外部图片入库时**必须**带 `license`、`author`、`source_url` 三字段；缺任一 → 拒收，回退到像素 emblem。
2. ingestion 脚本设**授权白名单** `{CC0, CC-BY, CC-BY-SA}`（含版本号 3.0/4.0）。非白名单直接跳过。
3. 前端信息面板对 CC-BY/CC-BY-SA 图片**显示署名行**（作者 + 许可 + 链接），满足署名义务。
4. 生成 `data/image-credits.json` 汇总所有外部图片署名，页面底部/关于页可一次性展示。
5. Open Tree 数据文件头保留一行来源注释（CC0，礼节性 attribution）。

## 4. 参考

- Open Tree of Life 数据权利（CC0）：https://tree.opentreeoflife.org/about/licenses
- Wikimedia Commons 只接受 CC0/CC-BY/CC-BY-SA：Wikidata iNaturalist 默认许可讨论页
- OneZoom 开发者/许可说明：https://www.onezoom.org/developer ；许可 FAQ（非商业限制、组织解散后转 MIT）
- 分形方法论文：OneZoom: A Fractal Explorer for the Tree of Life. PLoS Biol 10(10): e1001406 (2012)
