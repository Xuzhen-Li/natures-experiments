---
title: "EVO Web Art Pipeline Design — 网状阅读壳程序像素图完整设计"
tags: [evolution-novel, design, pixel-art, emblems, earth-history, fable5]
created: 2026-07-20
updated: 2026-07-20
status: budding
audience: team
source_quality: A
mode: implemented
updated: 2026-07-20
---

# EVO Web Art Pipeline · 程序像素图完整设计

> **English Summary:** Canonical design for all procedural illustrations originally hosted on [`attic/app.html`](../evo-novel/graph/web/attic/app.html) (retired 2026-08-21; live page is [`explore.html`](../evo-novel/graph/web/explore.html)): **period dioramas**, **event vignettes**, and **tree emblems**. Locks visual grammar, asset schema, generator architecture (split modules), uniqueness rules, pack wiring, rebuild CLI, and acceptance tests. Illustration only — never paleogeography / fossil photos. Workflow: [`../workflows/art-pipeline.md`](../workflows/art-pipeline.md).
>
> **中文摘要：** 规定程序插图的视觉语法与生成架构（原 `app.html`，2026-08-21 退役）。工作流见 [`../workflows/art-pipeline.md`](../workflows/art-pipeline.md)。

**Status:** implemented (Phase A–C, `ART_VER=2.0.0`).  
**Code:** `evo-novel/graph/web/data/art/` · CLI `python3 -m art.cli` · wrapper `gen_pixel_art.py`.

---

## 0. Problem statement（现状问题）

| Pain | Cause |
|------|--------|
| 「难看 / 没美术素养」 | 6 宙复用 + 低信息剪影 |
| 「分不出特征」 | 同 clade 共用一种 silhouette；色相绑 clade 而非 id |
| 单体脚本难维护 | 绘制/主题/接线/IO 全在一个文件 |
| 科学诚实风险 | 易被当成古地理或物种写真 |

**Goal:** 每个资产在 **缩略尺寸** 下仍可辨：看图能答「这是哪一类生命 / 哪一纪 / 哪类事件」，且同 clade 兄弟节点互不撞脸。

---

## 1. Scope & non-goals

### In scope

1. **纪 diorama** — ICS `rank=period`（22）全屏大气层底图  
2. **事件 vignette** — `network-pack.events` 全部（当前 80）  
3. **树徽章 emblem** — `tree_nodes` 全部（当前 883）  
4. 生成器、测试、pack 字段、`app.html` / `earth-viewer` / `poe-render` 接线  
5. 可选：宙 eon 粗底图（6）作 period 缺失时的 fallback  

### Out of scope（本设计不承诺）

- Wikimedia / AI 商用出图批量替换（可作 **Phase D 可选插件**，默认关闭）  
- 阶 stage / 世 epoch 各一张（体量再 ×5；需要时另开设计）  
- 手绘美术资源入库  
- 声称「真实古地理 / 化石照片」  

### Constraints（铁律）

1. 只写 `evolution-novel/`  
2. 确定性：`seed = md5("evo-art-<ver>:" + asset_key)` → 同输入同像素  
3. UTF-8；图内标注仅 **ASCII id / Latin mono**（避免 canvas/像素字体 CJK tofu）；中文只在 DOM  
4. 每张图保留产品文案：「像素示意 · 非古地理 / 非化石照」  
5. OA / 自绘程序像素；禁止盗用商业素材  

---

## 2. Product roles of each asset

```
┌──────────── app.html ────────────┐
│  #earth                          │
│   scrub → period diorama (bg)    │
│   click event → event vignette   │
│  #tree                           │
│   node thumb → emblem (PoE gem)  │
│  #overview                       │
│   both, smaller                  │
└──────────────────────────────────┘
```

| Tier | When shown | Job | Size (paint → export) |
|------|------------|-----|------------------------|
| **Period** | scrub / click 纪色带 | 时代氛围 + 标志生物/景观 | 200×150 → 800×600 |
| **Event** | click 事件钉 / rail | 单叙事母题（撞击/氧/冰…） | 160×120 → 480×360 |
| **Emblem** | 树节点 + 侧栏 | 分类身份徽章（可区分） | 64×64 → 128×128 |
| **Eon fallback** | period 无法解析时 | 粗粒度气氛 | same as period |

---

## 3. Visual grammar（美术宪法）

### 3.1 Shared palette system

| Token | Role | Rule |
|-------|------|------|
| `icsAccent` | 纪/宙色带呼应 | 来自 ICS 习惯色近似（非官方导出声明） |
| `cladeAccent` | 徽章外环 | 固定 clade→色表（域/界级稳定） |
| `idHue` | 徽章主体 / 事件强调色 | `hue = hash(id) % 360`，**按节点唯一** |
| `ink` / `paper` | 描边与底 | 深墨底 `#120e0a` + 金边 `#d4b06a`（PoE 壳一致） |
| `warnGold` | `[待确认]` 事件钉 | 与 UI pending 色一致 |

**禁止：** 灰泥糊对比、全屏同一绿、无焦点的随机噪点堆叠。

### 3.2 Composition rules（三档共用）

1. **一层故事焦点**：每张图只有一个主剪影或主地标（火山 / 叠层石 / 蜥脚类 / 徽章中心体）  
2. **前景 / 中景 / 天空** 分层（diorama/vignette）；徽章则是 **框 → 底纹 → 剪影 → 字母码**  
3. **轮廓优先于纹理**：缩到 32px 仍认得出类别  
4. **文字仅 ASCII**：纪/事件底栏 stamp `CAMBRIAN` / `MOONIMP`；徽章 3 字母码  

### 3.3 Emblem grammar（可区分性核心）

每个徽章 = 5 个正交信号（任丢 2 个仍可辨）：

| Signal | Source | Notes |
|--------|--------|-------|
| **Rank frame** | `rank` | domain/kingdom→六边形；phylum/class/clade→圆角方；order/family→菱形；genus→圆 |
| **Clade chip** | `clade` | 外环/角标色（稳定） |
| **Id body hue** | `hash(id)` | 主体填充色（兄弟节点必不同） |
| **Silhouette kind + variant** | taxonomy keywords + `hash%4` | 见 §4.3 词表；同 kind 仍有 4 变体 |
| **Trigram** | id 首字母 + hash 两字母 | 883 内冲突目标 &lt; 5%；冲突时靠 hue+variant |

**Keyword matching 铁律：**

- 英文 / id 匹配优先；短词（≤3）必须 **token 边界**（禁止 `plantae`⊃`ant`）  
- 中文只用整词（`真菌`/`恐龙`/`昆虫`），**禁止**单字 `菌`（会误伤 `细菌`）  
- 硬别名：`luca|bac|arc|euk|fungi|plantae`  

### 3.4 Period grammar

每纪一张 **主题卡**：

| Field | Example (Jurassic) |
|-------|-------------------|
| sky / ground palette | 暖昼蓝 + 蕨绿 |
| landmark | 针叶/蕨林天际 |
| biota cast | sauropod + small theropod + pterosaur dots |
| stamp | `JURASSIC` |

元古宙诸纪（成铁→埃迪卡拉）用 **无机/微生物母题** 拉开，不得复用同一「绿草地恐龙」。

### 3.5 Event grammar

事件按 **motif 桶** 选主画面（撞击 / 熔岩 / 海洋 / 氧气泡 / 冰室 / 叠层石 / 生命细胞 / 光合 / 灭绝灰烬 / 花 / 恐龙 / 哺乳 / 人类 / 礁 / 森林 / 鱼 / generic）。  
桶由 id+英文 label 关键词决定；`t_ga` 仅作兜底。  
点选事件时：**大气层 + 侧栏** 都切到该 vignette（不得被 eon scrub 重绘盖掉）。

---

## 4. Generator architecture（落地结构）

### 4.1 Target module split（替换当前 monolith）

```
evo-novel/graph/web/data/art/
  __init__.py          # version ART_VER = "2.0.0"
  primitives.py        # put/blend/ellipse/sky/stars/stamp/font3
  sprites.py           # life sprites (cell…human) + draw_sil(kind, variant)
  motifs_period.py     # PERIOD_THEME[id] → scene_period
  motifs_event.py      # event_motif + scene_event
  motifs_emblem.py     # emblem_kind, rank_frame, scene_emblem, mono_letters
  pipeline.py          # load pack → render all → write png → patch pack
  cli.py               # python -m art.cli [--only emblems|periods|events]
tests: data/test_art_*.py
```

兼容入口：`data/gen_pixel_art.py` → `from art.pipeline import main`（或 thin wrapper）。

### 4.2 Theme tables（数据驱动，少硬编码分支）

**`PERIOD_THEME[id]`** 示例字段：

```yaml
jurassic:
  sky: [90, 160, 210]
  ground: [70, 120, 55]
  sun: true
  landmark: fern_forest
  cast: [sauropod, dino_small, bird]
  stamp: JURASSIC
```

**`EVENT_MOTIF_RULES`**: 有序列表 `(keys[], motif_id)`，先匹配先生效。

**`EMBLEM_KIND_RULES`**: 同上 + clade 默认表 + 硬别名。

新增纪/事件时：**先加表，再生成**；禁止在 `scene_*` 里无限 `if id ==`。

### 4.3 Silhouette catalog（emblem kinds）

Minimum locked kinds:

`cell, mushroom, leaf, grass, fern, flower, tree, blob, sponge, jelly, bug, spider, crab, shell, fish, whale, bat, snake, frog, trilobite, quad, dino, bird, mammal, primate, human, dot`

Each kind implements **variant ∈ {0,1,2,3}**（体态/附件差异）。

### 4.4 File layout on disk

| Asset | Web path | Art mirror |
|-------|----------|------------|
| period | `img/maps/period-{id}.png` | `art/maps/` |
| eon | `img/maps/map-{eon}.png` | `art/maps/` |
| event | `img/events/ev-{id}.png` | `art/events/` |
| emblem | `img/emblems/{safe_id}.png` | `art/emblems/` |
| QA sheet | `img/emblems/_contact-sheet.png` | optional |

`safe_id` = `[A-Za-z0-9_-]` only.

### 4.5 Pack schema（`network-pack`）

```json
{
  "meta": {
    "art": {
      "version": "2.0.0",
      "generator": "art.pipeline",
      "periods": 22,
      "events": 80,
      "emblems": 883,
      "note": "procedural pixel; not paleogeography"
    }
  },
  "maps": [
    {"band": "hadean", "rank": "eon", "file": "img/maps/map-hadean.png"},
    {"band": "jurassic", "rank": "period", "file": "img/maps/period-jurassic.png"}
  ],
  "events": [{"id": "moon-impact", "art": "img/events/ev-moon-impact.png"}],
  "tree_nodes": [{"id": "bac", "thumb": "img/emblems/bac.png", "thumb_src": "pixel-emblem"}]
}
```

`build_network_pack.py`：**若本地 emblem/event 文件存在则优先于 Wikimedia**。

### 4.6 Runtime wiring

| Surface | Behavior |
|---------|----------|
| `earth-viewer.atmosphere(ga)` | 优先 `selected` 事件 `art` → 其次 selected period → 再 `periodAt(ga)` → eon fallback |
| `earth-viewer.show(payload)` | 侧栏显示 `art` 缩略图 |
| `poe-render` | 有 `thumb` 则各 tier 显示（small 需 zoom）；`image-rendering: pixelated` |
| cache bust | `app.html` `?v=` 在艺术大版本升级时递增 |

---

## 5. Pipeline CLI

```bash
cd evo-novel/graph/web/data
python3 -m art.cli                 # all tiers + patch pack + contact sheet
python3 -m art.cli --only emblems
python3 -m art.cli --only periods,events
python3 -m unittest discover -s . -p 'test_art*.py'
```

**Outputs always:** web `img/**` + mirror `art/**` + patched `network-pack.{json,js}`.

**Contact sheet：** 每 clade 抽 ≤4 + 硬别名节点，写入 `_contact-sheet.png`，供内置浏览器目视验收。

---

## 6. Uniqueness & QA acceptance

### Automated

| ID | Test |
|----|------|
| AT-seed | same key → identical PNG bytes |
| AT-period-count | period png == 22 |
| AT-event-count | event png == len(events) |
| AT-emblem-count | emblem png == len(tree_nodes) |
| AT-emblem-diff | same clade 两 genus 像素不完全相同 |
| AT-mono-unique | trigram 冲突率 &lt; 8% |
| AT-kind-trap | `plantae`≠bug；`细菌`≠mushroom；`luca`=cell |
| AT-pack | every node.thumb / event.art file exists |

### Manual（内置浏览器）

1. `#earth` scrub 跨寒武→侏罗→第四纪，主图与 stamp 变化  
2. 点 `moon-impact`，大气层 = 事件图且不被 redraw 盖掉  
3. `#tree` 放大后徽章有字母码且相邻植物属颜色不同  
4. 打开 `_contact-sheet.png` 目视无「整行同色同形」  

---

## 7. Phased delivery

| Phase | Deliverable | Exit |
|-------|-------------|------|
| **A** | 拆 `art/` 模块 + 主题表；行为与现网等价 | 单测绿；视觉无回退 |
| **B** | Emblem grammar 2.0（本设计 §3.3）+ contact sheet | AT-* 全过；用户认可可区分 |
| **C** | Period/Event 主题表补全 + stamp + atmosphere 优先级 | Earth 手测通过 |
| **D（可选）** | 插件：`--backend=ai` 仅补「keystone」节点；默认关闭 | 版权/费用评审后再开 |

**推荐默认停在 C。** D 不阻塞产品。

---

## 8. Relation to other docs

| Doc | Relation |
|-----|----------|
| [`PRODUCT.md`](../PRODUCT.md) | 产品入口 `app.html`；本设计服务其视觉层 |
| [`fable5-poe-network-atlas-design.md`](attic/fable5-poe-network-atlas-design.md) | 阅读壳交互；本设计只负责像素资产 |
| [`fable5-pixel-canon-enrich-design.md`](attic/fable5-pixel-canon-enrich-design.md) | 旧台账页；**不**再作为主阅读壳美术规范 |
| `data/gen_pixel_art.py` | 现状实现；Phase A 起降级为 wrapper |

---

## 9. Open decisions（需你拍板）

1. **阶/世是否出图？** 默认 **否**（只做 纪）。若要，体量 +110，另开里程碑。  
2. **徽章是否显示中文一字？** 默认 **否**（ASCII trigram）；中文只在 DOM 卡片。  
3. **Phase D AI 出图？** 默认 **不做**。  

---

## 10. Approval gate

回复其一即可：

- **`OK 落地`** — 按 Phase A→C 重构生成器并重生资产  
- **`OK 但只要 B`** — 只强化徽章可区分性，不拆模块  
- **`改：…`** — 指出要改的条款（阶出图 / 要中文一字 / 要 AI…）

**未收到 OK 前不改代码。**
