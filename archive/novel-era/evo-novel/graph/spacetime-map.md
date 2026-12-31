# 时空地图 — Time × Space × Clade

> 3D 页 spacetime-3d.html 已退役；本表仅作 T×S×C 坐标库存。

> **English Summary:** 3-axis map for the network novel. **T** = time before present (Ga); **S** = habitat / space niche; **C** = phylogenetic lane (clade). Interactive 3D: [viewer/spacetime-3d.html](viewer/spacetime-3d.html). Web shell: [../../../../evo-novel/graph/web/index.html](../../../../evo-novel/graph/web/index.html).

## 坐标约定

| 轴 | 符号 | 范围 | 含义 |
|----|------|------|------|
| 时间 | **T** | 4.6 → 0 Ga | 距今十亿年；数值越大越古老（图中 Z 向上为更早） |
| 空间/生境 | **S** | 0–10 | 0=深海喷口 · 3=浅海 · 5=潮间带 · 7=陆地 · 9=空中/开放洋表 |
| 谱系 | **C** | 枚举→数值 | 见 [../../../../evo-novel/canon/clade-lanes.md](../../../../evo-novel/canon/clade-lanes.md)（mol=0 … xeno=15） |

## 当前已挂网节点

| node_id | 标题 | T (Ga) | S (0–10) | C | type | 文件 |
|---------|------|--------|----------|---|------|------|
| ch001 | 熔岩与第一分子 | 4.0 | 2.5 浅海毒汤 | mol | tutorial | `chapters/chapter-001-blueprint.md` |
| ch002 | 饥荒 · 恩基 | 3.75 | 0.8 喷口 | bac | story | `final/ch002-first-famine.md` |
| hub-luca | LUCA 分岔口 | 3.8 | 1.5 | mol→bac | hub | `hubs/hub-luca.md` |
| ch003 | 扩散 · 乌尔 | 3.5 | 3.0 浅海开阔 | bac | final | `../chapters/final/ch003-diffusion.md` |
| ch004 | 光合前奏 · 安努 | 2.8 | 3.5 透光带 | bac | final | `../chapters/final/ch004-photo-prelude.md` |
| ch005 | 氧气是毒药 · 图拉 | 2.4 | 3.8 浅海透光 | bac | story | `final/ch005-goe.md` |
| ch006 | 氧气是毒 · 伊辛 | 2.4 | 0.8 深水/沉积 | bac | final | `../chapters/final/ch006-oxygen-poison.md` |
| nd-bac-014 | 厌氧避难（stub→ch006） | 2.4 | 0.8 深水/沉积 | bac | stub | `stubs/nd-bac-014-anaerobe.md` |
| ev-goe | 大氧化事件 | 2.4 | 5.0 全球海洋大气 | bac | event | `events/ev-goe.md` |
| ch006-euk | 真核枢纽（预留） | 2.0 | 4.0 | euk | planned | — |
| hub-eukarya | 真核辐射 | 1.8 | 4.0 | euk | hub | `hubs/hub-eukarya.md` |
| ev-snowball | 雪球地球 | 0.68 | 5.0 | euk | event | `events/ev-snowball.md` |
| hub-cambrian | 寒武大爆发 | 0.538 | 4.0 | metazoa | hub | `hubs/hub-cambrian.md` |
| ev-ordovician | 奥陶末灭绝 | 0.444 | 4.0 | metazoa | event | `events/ev-ordovician.md` |
| hub-terrestrial | 征服陆地 | 0.45 | 7.0 | tetrapoda | hub | `hubs/hub-terrestrial.md` |
| ev-devonian | 泥盆晚期灭绝 | 0.372 | 5.0 | chordata | event | `events/ev-devonian.md` |
| hub-amniota | 羊膜辐射 | 0.32 | 7.0 | amniota | hub | `hubs/hub-amniota.md` |
| ev-permian | 二叠末大灭绝 | 0.252 | 5.0 | amniota | event | `events/ev-permian.md` |
| ev-triassic | 三叠末灭绝 | 0.201 | 6.0 | dinosauria | event | `events/ev-triassic.md` |
| ev-kpg | K–Pg 灭绝 | 0.066 | 7.0 | dinosauria | event | `events/ev-kpg.md` |
| hub-kpg-survivors | K–Pg 幸存者 | 0.066 | 7.0 | mammalia | hub | `hubs/hub-kpg-survivors.md` |
| hub-mammal-radiation | 哺乳大辐射 | 0.06 | 7.0 | mammalia | hub | `hubs/hub-mammal-radiation.md` |
| hub-primate | 灵长→人 | 0.02 | 7.0 | primates | hub | `hubs/hub-primate.md` |
| ev-anthropocene | 人类世 `[待确认]` | 0.0 | 7.0 | anthropocene | event | `events/ev-anthropocene.md` |

> 坐标以各章 frontmatter `spacetime` 为准，与 [`index.json`](index.json) 同步；3D viewer 直接读取 `index.json`。

## 示意（T 横轴 · S 纵轴 · 颜色=谱系）

```
S 生境
10 |
 7 |                    hub-terrestrial · hub-amniota · hub-primate · ev-kpg
 5 |          ★ev-goe          ★ev-snowball    ★ev-permian
 4 |    ch004·····ch005 · hub-eukarya · hub-cambrian
 3 |  ch003····
 2 |ch001
 1 |   hub-luca    ch006 / nd-bac-014
 0 |________|________|________|________|________|__→ 更近今
     4.0Ga   2.4Ga    1.8      0.54     0.066     T
```

同一 **T=2.4** 上，`ch005` 与 `nd-bac-014` 同场不同 **S**——开放世界「同事件多视角」。

交互 3D：[`viewer/spacetime-3d.html`](viewer/spacetime-3d.html) · Web atlas：[`../../../../evo-novel/graph/web/index.html`](../../../../evo-novel/graph/web/index.html)。

## 扩展规则

新节点写入 frontmatter 时必须填：

```yaml
spacetime:
  t_ga: 2.4          # 距今 Ga
  s_niche: 3.8       # 0–10
  c_lane: bac        # clade id
```

然后更新本表 + `index.json` + viewer FALLBACK。车道词典见 [../../../../evo-novel/canon/clade-lanes.md](../../../../evo-novel/canon/clade-lanes.md)。
