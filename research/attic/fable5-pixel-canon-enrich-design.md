---
title: "Pixel Canon Enrichment Design — 像素正典增强设计（防乱码 + 富化 + 科学整合）"
tags: [evolution-novel, design, pixel-canon, mojibake, canon-pack, fable5]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
mode: design-only
---

# 像素正典增强设计 · Pixel Canon Enrichment (Design-Only)

> **English Summary:** Design-only spec (by Claude Fable 5) for enriching `evo-novel/graph/web/pixel-canon.html`. It (1) diagnoses the “乱码 / mojibake / tofu” failure with a decision tree + executor-runnable acceptance tests, (2) proposes a richer information architecture where the **canvas draws only ASCII (ids / ages / symbols)** and **all Chinese + sources live in the DOM inspector/cards fed by a JSON knowledge pack**, (3) defines the `canon-pack.json` schema and populates ≥36 event entries + ≥21 tree nodes (bilingual + sources, no TBD blockers), (4) gives a numbered executor workflow with file write order and stop conditions, and (5) supplies full copy-paste Prompts A/B/C/D. The executor (Auto / Grok) implements; this document changes no HTML/JSON.
>
> **中文摘要：** 本文件为 Fable 5 的**纯设计**产物，用于增强 `pixel-canon.html`：先给出「乱码」的**根因决策树 + 可执行验收测试**；再给出更丰富的信息架构——**画布只画 ASCII（id / 年代 / 符号）**，**中文与信源全部走 DOM 检查器/卡片并由 JSON 知识包驱动**；随后定义 `canon-pack.json` 结构并填充 ≥36 条事件 + ≥21 个树节点（中英双语 + 信源，无 TBD 阻塞）；给出带写入顺序与停止条件的编号执行流；最后附上可直接复制的提示词 A/B/C/D。执行者（Auto / Grok）负责实现，本文件不改动任何 HTML/JSON。

**Primary deliverable:** this file — `research/fable5-pixel-canon-enrich-design.md`.
**Copy-paste prompts location:** [§6 Copy-paste prompts](#6-copy-paste-prompts-full-text) below (Prompt A / B / C / D are complete, paste-ready blocks).

---

## 1. Scope & constraints

- **Design only.** Do not implement HTML/JSON in this pass. All build work happens via the prompts in §6.
- **Write only under** `AI_lib/projects/evolution-novel/`.
- **Canon is authority.** Ages/topology come from `evo-novel/canon/{earth-history,life-history,tree-of-life,clade-lanes}.md` + the brief’s research table. Do not invent clade ids (controlled vocab in `tree-of-life.md`).
- **Uncertainty is first-class.** Contested nodes keep **both** hypotheses + `confidence: 待确认`. Never present two-domain-only or three-domain-only; never ratify Anthropocene; never state exact clade ages as dogma.

---

## 2. Root-cause analysis of 乱码 + acceptance tests

### 2.1 What the user sees

“Clicking many points shows 乱码 / garbage.” Two visually distinct failure classes hide under one word:

| Class | Look | Where | Typical cause |
|-------|------|-------|---------------|
| **Tofu (□ / ▯)** | empty boxes, missing glyphs | on the **canvas** near points | rasterizer font lacks CJK glyphs |
| **Mojibake (ä½ å¥½ / 浣犲ソ)** | wrong Latin/CJK bytes | in **DOM** inspector/cards | encoding mismatch (file saved non-UTF-8, or served with wrong charset, or bytes double-decoded) |

### 2.2 Candidate root causes (ranked) and fixes

**RC-1 — Canvas `fillText` CJK tofu (primary, highest risk on enrichment).**
HTML5 Canvas `ctx.fillText(...)` rasterizes with whatever the `ctx.font` stack resolves to. The current code uses `"9px monospace"` / `"10px monospace"` / `"11px monospace"`. `monospace` on macOS/Windows commonly resolves to a Latin-only face (Menlo / Consolas) whose CJK coverage is absent → **any Chinese drawn on canvas becomes □**. Today the canvas only draws ASCII (ids like `goe`, node labels like `LUCA`, `NOW`, `4.57 Ga`), so it is *currently* safe — but the moment enrichment adds Chinese labels to the canvas, tofu appears. This is the failure mode the brief flags.
**Fix (locked):** the **canvas MUST draw ASCII only** — node ids, English short labels, numeric ages, tick symbols. **Never** call `fillText` with a string containing CJK. All Chinese moves to the DOM inspector/cards. This makes canvas rendering font-independent.

**RC-2 — Encoding mismatch on data / markup (primary for DOM mojibake).**
If `canon-pack.json` or the HTML is saved as GBK/GB18030 (common on zh Windows editors) but declared UTF-8, or served by a dev server that stamps a wrong `Content-Type; charset`, bytes are decoded twice → `ä½ å¥½`. `fetch().then(r => r.json())` decodes as UTF-8 by default (per Fetch spec) **only if** the bytes really are UTF-8.
**Fix (locked):** author **every** file as **UTF-8 without BOM**; keep `<meta charset="utf-8">` first in `<head>`; when a JSON pack is added, ensure it is UTF-8; if a static server is used for testing, prefer `python3 -m http.server` (serves `.json` as UTF-8) and verify with the tests in §2.3.

**RC-3 — DOM font stack without CJK fallback (secondary).**
Body font is `"IBM Plex Sans", "Segoe UI", system-ui, sans-serif`. If a Latin-only webfont with a restricted `unicode-range` is ever applied to CJK text and no CJK fallback follows, DOM Chinese tofus even though bytes are correct.
**Fix (locked):** append an explicit CJK fallback chain to every DOM text rule, e.g. `... , "Noto Sans SC", "PingFang SC", "Microsoft YaHei", "Songti SC", sans-serif`. Do **not** attach a CJK webfont to the `<canvas>` context.

**RC-4 — `innerHTML` concatenation of unescaped strings (minor / robustness).**
The current `show()` and chip builders concatenate raw strings into `innerHTML`. Not a mojibake cause, but `<`, `&`, quotes in future data could break markup or inject.
**Fix (locked):** route all data-derived text through `textContent` / an `escapeHtml()` helper; build cards via `document.createElement` (already done for event cards — extend everywhere).

### 2.3 Acceptance tests (executor MUST run and paste results)

Encoding / integrity (shell, from repo root):

```bash
cd evo-novel/graph/web
# AT-1  files are UTF-8, no BOM
file data/canon-pack.json pixel-canon.html            # expect "UTF-8 Unicode text" (no BOM)
head -c 3 data/canon-pack.json | xxd                  # must NOT start with ef bb bf (BOM)
# AT-2  JSON is valid and re-serializes with real CJK (not \uXXXX-broken / not mojibake)
python3 -m json.tool data/canon-pack.json > /dev/null && echo "JSON OK"
python3 - <<'PY'
import json
d=json.load(open('data/canon-pack.json',encoding='utf-8'))
assert any('\u4e00'<=c<='\u9fff' for c in json.dumps(d,ensure_ascii=False)), 'no CJK found'
print('CJK present:', d['events'][0]['label_zh'])
PY
# AT-3  canvas never draws CJK: no fillText call whose literal contains CJK
grep -nP 'fillText\([^)]*[\x{4e00}-\x{9fff}]' pixel-canon.html && echo 'FAIL: CJK on canvas' || echo 'PASS: canvas ASCII-only'
# AT-4  meta charset present and first
grep -n 'meta charset' pixel-canon.html
```

Data completeness (same python session or a quick script):

- **AT-5** every `events[]` and `tree_nodes[]` entry has non-empty `label_zh`, `label_en`, and `sources` length ≥ 1.
- **AT-6** every entry with `confidence: "待确认"` or `pending: true` renders the `[待确认]` badge in the inspector.
- **AT-7** `events[]` length ≥ 25 and `tree_nodes[]` length ≥ 15 (this design ships 36 / 21).

Browser / visual (manual, record pass/fail per browser):

- **AT-8** Open via `file://` **and** via `python3 -m http.server` in Chrome + Safari + Firefox. Click, in order: the **GOE pin**, the **Cambrian strata band**, the **LUCA tree node**, and one **event card**. Inspector shows correct Chinese (`大氧化事件`, `寒武大爆发`, `最后共同祖先`), **not** `□` and **not** `ä½`.
- **AT-9** Visually scan the canvas: zero tofu boxes anywhere (confirms RC-1 fix).
- **AT-10** DevTools console: no errors; `canon-pack.json` either loads (badge shows ✓) or the graceful fallback message shows and the page still renders every panel.
- **AT-11** Click every “打开节点 / 正典 →” link on a sample of 6 entries: no 404 (paths resolve relative to `graph/web/`).

**Definition of done:** AT-1…AT-7 pass in shell/script; AT-8…AT-11 pass in ≥2 browsers with results pasted back.

---

## 3. Information architecture (richer page)

Layout top→bottom. New/changed pieces marked **[new]**.

1. **Header** — title, subtitle, `data-src` badge (shows whether `canon-pack.json` loaded).
2. **Control bar** **[new]** — time-scale toggle (`深时 Deep` / `显生宙 Phanerozoic`); layer toggles (`地层 Strata` / `事件 Events` / `生命树 Tree`); **search box** (filters cards + highlights matching canvas hit); **language toggle** (`中文` / `EN` / `双语`) that only re-renders DOM (never canvas).
3. **Poster row** — two AI posters (unchanged), each keeps `AI · 非化石照片 / 非发表系统树` badge.
4. **Main stage** — left `<canvas>` (ASCII-only render), right **sticky inspector**.
5. **Event ledger** — filterable cards (sorted by age), red `[待确认]` marker.
6. **Contested panel** — both-hypotheses blocks (data-driven from `contested[]`).
7. **Phanerozoic period table** — ICS ages.
8. **Clade-lanes table** — bridges 3D map C-axis.
9. **Graph chips** — from `graph/index.json` (kept), fallback to pack.
10. **Footer** — source list + AI-art disclaimer.

### 3.1 Inspector contract — what each click shows

On any click, `show(payload)` renders these fields **in this order**, hiding empties:

| Field | Source key | Notes |
|-------|-----------|-------|
| id (mono) | `id` | ASCII |
| kind badge | `kind` | milestone / event / hub / tree-node / strata |
| title | `label_zh` / `label_en` per language toggle; 双语 shows both | |
| `[待确认]` banner | `pending` / `confidence` | red, only when uncertain |
| 年代 Age | `t_label_zh` / `t_label_en` | textbook interval |
| 置信 Confidence | `confidence` | `A` / `待确认` / `推测` |
| 宙/代 Eon/Era | `eon`, `era` | events only |
| 机制 Mechanism | `mechanism_zh` / `mechanism_en` | the “science” payload |
| 争议 Contested | `contested.{a,b,note}` | both hypotheses when present |
| clade | `clade` | controlled vocab |
| 信源 Sources | `sources[]` → resolved via `sources{}` map | rendered as links (DOI/URL) |
| 图节点 Graph node | `graph_path` | link into `graph/…` |
| 章节 Chapter | `chapter_path` | link to novel node if mapped |
| 相关 Related | `related[]` | ids, click-to-jump |

### 3.2 Clickable elements → behavior

| Element | On click |
|---------|----------|
| Strata band (eon) | inspector: eon age range + geological note + source |
| Event pin | inspector: full event payload (mechanism, contested, sources, graph, chapter) |
| Tree node | inspector: node detail + contested (if any) + first-appearance + sources |
| Event card | same as its event pin |
| Contested block | inspector: both hypotheses + `待确认` + sources |
| Graph chip | inspector + follow link to graph node page |
| Search hit | scroll+highlight card, flash matching canvas hit |

---

## 4. Knowledge-pack schema — `evo-novel/graph/web/data/canon-pack.json`

### 4.1 Top-level shape

```json
{
  "meta": {
    "version": "1.0.0",
    "generated": "2026-07-17",
    "ics_chart_version": "ICS Chronostratigraphic Chart v2023/09 (or newer)",
    "sources_note": "Textbook-level ages; not single-paper dogma. Round for UI; keep ICS version string.",
    "art_note": "Posters are AI artist's impression, not fossil photos or published trees."
  },
  "sources": {
    "ics":        { "label": "ICS Chronostratigraphic Chart", "url": "https://stratigraphy.org/chart", "type": "chart" },
    "openstax":   { "label": "OpenStax Biology 2e", "url": "https://openstax.org/details/books/biology-2e", "type": "textbook" },
    "ue":         { "label": "Understanding Evolution (UC Berkeley)", "url": "https://evolution.berkeley.edu/", "type": "site" },
    "lyons2014":  { "label": "Lyons, Reinhard & Planavsky 2014, Nature", "doi": "10.1038/nature13068", "type": "paper" },
    "spang2015":  { "label": "Spang et al. 2015, Nature (Lokiarchaeota)", "doi": "10.1038/nature14447", "type": "paper" },
    "alvarez1980":{ "label": "Alvarez et al. 1980, Science (K–Pg impact)", "doi": "10.1126/science.208.4448.1095", "type": "paper" },
    "kasting1993":{ "label": "Kasting 1993, Science (early atmosphere)", "type": "paper" },
    "fh":         { "label": "Freeman & Herron, Evolutionary Analysis", "type": "textbook" }
  },
  "eons":       [ /* see §4.2 */ ],
  "periods":    [ /* ICS period bases, from earth-history.md */ ],
  "events":     [ /* ≥25; this design ships 36, §4.3 */ ],
  "tree_nodes": [ /* ≥15; this design ships 21, §4.4 */ ],
  "edges":      [ /* [a, b, "solid|dash", note_en] */ ],
  "lanes":      [ /* from clade-lanes.md */ ],
  "contested":  [ /* both-hypotheses blocks, §4.5 */ ]
}
```

### 4.2 Entry field dictionaries

**`events[]` fields** (bilingual, source-linked):

| Field | Type | Meaning |
|-------|------|---------|
| `id` | string (ASCII) | stable id; matches `ev-*` / anchor in `life-history.md` where applicable |
| `kind` | enum | `milestone` / `event` / `hub` |
| `label_zh`, `label_en` | string | title in both languages |
| `t_ga` | number | age in Ga for canvas y-position (single value; use interval midpoint) |
| `t_label_zh`, `t_label_en` | string | display interval (e.g. `~2.4–2.3 Ga`) |
| `eon`, `era` | string | context |
| `confidence` | enum | `A` / `待确认` / `推测` |
| `pending` | bool | true → `[待确认]` badge |
| `mechanism_zh`, `mechanism_en` | string | the science explanation |
| `contested` | object? | `{ a_zh, a_en, b_zh, b_en, note_zh, note_en }` when applicable |
| `sources` | string[] | keys into `sources{}` |
| `clade` | string? | controlled vocab id |
| `graph_path` | string? | relative to `graph/web/` (e.g. `../events/ev-goe.md`) |
| `chapter_path` | string? | novel node if mapped, else omit |
| `related` | string[]? | related ids |

**`tree_nodes[]` fields:** `id`, `label_zh`, `label_en`, `x` (0–1), `y` (layer), `color`, `pending` (bool), `confidence`, `detail_zh`, `detail_en`, `first_zh`/`first_en` (first appearance), `contested` (same object shape), `sources` (string[]), `clade`, `graph_path?`.

### 4.3 `events[]` — 36 entries (≥25 required)

All ages textbook-level; intervals + `待确认` where contested. `src` = keys into `sources{}`.

| id | zh | en | t_ga | interval | conf | src |
|----|----|----|------|----------|------|-----|
| `earth-formation` | 地球形成 | Earth formation | 4.54 | ~4.54 Ga | A | ics, openstax |
| `moon-impact` | 月球形成（大碰撞） | Moon-forming giant impact | 4.50 | ~4.5 Ga `[待确认]`精确值 | 待确认 | openstax |
| `late-heavy-bombardment` | 后期重轰击 | Late heavy bombardment | 3.95 | ~4.1–3.8 Ga `[待确认]` | 待确认 | openstax |
| `first-oceans` | 原始海洋出现 | First oceans (zircon evidence) | 4.35 | ~4.4–4.3 Ga `[待确认]` | 待确认 | openstax |
| `origin-of-life` | 生命起源（最早证据） | Origin of life (earliest evidence) | 3.80 | ~4.1–3.5 Ga `[待确认]` | 待确认 | ue |
| `luca` | 最后共同祖先 LUCA | Last universal common ancestor | 3.70 | ~3.8–3.5 Ga `[待确认]` | 待确认 | ue, fh |
| `stromatolites` | 叠层石 / 最早生物沉积 | Stromatolites | 3.50 | ~3.5 Ga | A | openstax |
| `anoxygenic-photosynthesis` | 不产氧光合作用 | Anoxygenic photosynthesis | 3.40 | ~3.4 Ga `[待确认]` | 待确认 | openstax |
| `oxygenic-photosynthesis` | 蓝藻产氧光合 | Oxygenic photosynthesis (cyanobacteria) | 2.60 | ~2.7–2.4 Ga `[待确认]` | 待确认 | openstax, lyons2014 |
| `ev-goe` | 大氧化事件 GOE | Great Oxidation Event | 2.35 | ~2.4–2.3 Ga | A | lyons2014, kasting1993, openstax |
| `bif-peak` | 条带状铁建造峰期 | Banded iron formation peak | 2.10 | ~2.4–1.8 Ga | A | openstax, lyons2014 |
| `eukaryogenesis` | 真核起源 / 内共生 | Eukaryogenesis / endosymbiosis | 1.85 | ~2.1–1.6 Ga `[待确认]` | 待确认 | spang2015, fh |
| `boring-billion` | “无聊的十亿年”（相对稳定期） | The "Boring Billion" (relative stasis) | 1.30 | ~1.8–0.8 Ga `[待确认]`命名 | 待确认 | openstax |
| `multicellularity` | 多细胞化（多次独立起源） | Multicellularity (multiple origins) | 1.00 | ~1.5–0.6 Ga `[待确认]` | 待确认 | ue, openstax |
| `ev-snowball-sturtian` | 斯图特雪球地球 | Sturtian snowball Earth | 0.717 | ~717 Ma | A | ics |
| `ev-snowball-marinoan` | 马里诺雪球地球 | Marinoan snowball Earth | 0.645 | ~650–635 Ma | A | ics |
| `ediacaran` | 埃迪卡拉生物群 | Ediacaran biota | 0.58 | ~635–538.8 Ma | A | ics |
| `hub-cambrian` | 寒武大爆发 | Cambrian explosion | 0.5388 | 起 ~538.8 Ma | A | ics, fh |
| `gobe` | 奥陶纪生物大辐射 GOBE | Great Ordovician Biodiversification | 0.47 | ~485–460 Ma `[待确认]`命名 | 待确认 | openstax |
| `land-plants` | 早期陆地植物 | Early land plants | 0.47 | ~470 Ma `[待确认]`维管细节 | A | openstax |
| `ev-ordovician` | 奥陶纪末大灭绝 | End-Ordovician extinction | 0.444 | ~445–443 Ma | A | ics |
| `arthropod-land` | 节肢动物登陆 | Arthropod terrestrialization | 0.425 | ~430–420 Ma `[待确认]` | 待确认 | openstax |
| `tetrapod-land` | 四足动物登陆 | Tetrapod terrestrialization | 0.368 | ~375–360 Ma | A | openstax |
| `ev-devonian` | 泥盆纪晚期灭绝 | Late Devonian extinction | 0.372 | ~372 Ma (F–F) `[待确认]`分幕 | 待确认 | ics |
| `amniote-egg` | 羊膜卵 / 羊膜类起源 | Amniote egg origin | 0.320 | ~320 Ma | A | openstax |
| `ev-permian` | 二叠纪末大灭绝 | End-Permian extinction | 0.2519 | ~251.9 Ma | A | ics |
| `dinosaur-origin` | 恐龙起源 | Origin of dinosaurs | 0.230 | ~230 Ma | A | ics |
| `ev-triassic` | 三叠纪末灭绝 | End-Triassic extinction | 0.2014 | ~201.4 Ma | A | ics |
| `first-birds` | 鸟类起源 | Origin of birds | 0.150 | ~150 Ma | A | openstax |
| `flowering-plants` | 被子植物辐射 | Angiosperm radiation | 0.115 | ~130–100 Ma `[待确认]` | 待确认 | openstax |
| `ev-kpg` | 白垩纪末 K–Pg 灭绝 | K–Pg extinction | 0.066 | ~66.0 Ma | A | ics, alvarez1980 |
| `mammal-radiation` | 哺乳动物大辐射 | Mammalian radiation | 0.060 | ~66 Ma 之后 | A | openstax |
| `primate-origin` | 灵长类起源 | Origin of primates | 0.058 | ~66–55 Ma `[待确认]` | 待确认 | openstax |
| `homo-origin` | 人属 Homo 起源 | Origin of genus Homo | 0.0028 | ~2.8 Ma | A | openstax |
| `h-sapiens` | 智人 H. sapiens | Homo sapiens | 0.0003 | ~300 ka | A | openstax |
| `ev-anthropocene` | 人类世（非正式 / 争议） | Anthropocene (informal / contested) | 0.0 | 起点未定 `[待确认]` | 待确认 | ics |

**Contested payloads to attach** (`contested` object):
- `ev-goe`: A = 单调上升；B = 非单调，含更早“氧气微息(whiffs)”（Lyons 2014）；note: 勿把精确 %PAL 当教条。
- `eukaryogenesis`: A = Woese 三域并列真核；B = 真核嵌于 Asgard 古菌（Spang 2015）；宿主谱系 `待确认`；线粒体祖先 α-变形菌 (A)。
- `ev-devonian`: 多幕（Kellwasser 等）分幕 `待确认`。
- `ev-kpg`: 撞击（Alvarez 1980）+ 德干火山；相对权重 `待确认`。
- `ev-anthropocene`: 地层学未正式批准为“世”；起点未定；保留但不写成定论。

### 4.4 `tree_nodes[]` — 21 entries (≥15 required)

| id | zh | en | pending | detail (zh) | src |
|----|----|----|---------|-------------|-----|
| `luca` | 最后共同祖先 | LUCA | yes | 年代与形态均待确认 · hub-luca | ue, fh |
| `bac` | 细菌域 | Bacteria | no | 光合/化能等策略 · vol1 主线 | openstax |
| `arc` | 古菌域 | Archaea | no | 极端生境 · 真核宿主候选 | spang2015 |
| `euk` | 真核域 | Eukarya | yes | 三域 vs 二域(Asgard)并列 · hub-eukarya | spang2015, fh |
| `mito` | 线粒体（内共生） | Mitochondrion (endosymbiont) | yes | α-变形菌 → 真核 · 虚线合并 | fh |
| `plastid` | 质体（内共生） | Plastid (endosymbiont) | yes | 蓝藻初级内共生 + 次级/三级 | fh |
| `plantae` | 植物界 | Plantae | no | 质体内共生 · 登陆 ~470 Ma | openstax |
| `fungi` | 真菌界 | Fungi | no | 首现年代区间 `待确认` | openstax |
| `metazoa` | 后生动物 | Metazoa | yes | 基底：海绵 vs 栉水母 待确认 · hub-cambrian | fh |
| `porifera` | 海绵动物 | Porifera | yes | 后生动物基底候选 A | fh |
| `ctenophora` | 栉水母 | Ctenophora | yes | 后生动物基底候选 B | fh |
| `cnidaria` | 刺胞动物 | Cnidaria | no | 辐射对称 · 早期分支 | openstax |
| `arthropoda` | 节肢动物 | Arthropoda | no | 寒武起辐射 | openstax |
| `chordata` | 脊索动物 | Chordata | no | → 有颌 → 四足 | openstax |
| `tetrapoda` | 四足动物 | Tetrapoda | no | ~375–360 Ma 登陆 | openstax |
| `amniota` | 羊膜动物 | Amniota | no | 羊膜卵 · hub-amniota | openstax |
| `dinosauria` | 恐龙 | Dinosauria | no | 中生代 · → aves 嵌套 | openstax |
| `aves` | 鸟类 | Aves | no | 嵌于兽脚类恐龙 | openstax |
| `mammalia` | 哺乳动物 | Mammalia | no | K–Pg 后大辐射 | openstax |
| `primates` | 灵长类 | Primates | no | hub-primate | openstax |
| `homo` | 人属 | Homo | no | ~2.8 Ma; H. sapiens ~300 ka | openstax |

`edges[]` keeps the current topology (`luca→bac/arc/euk` solid; `arc→euk`, `bac→mito`, `mito→euk`, `plastid→plantae` dash=endosymbiosis/contested; then descent chain), extended for `porifera`/`ctenophora`/`cnidaria`/`plastid`/`aves` with `note_en` describing edge type.

### 4.5 `contested[]` — data-driven Contested panel

Each: `{ id, title_zh, title_en, a_zh, a_en, b_zh, b_en, note_zh, note_en, sources }`. Seed with: 二域 vs 三域真核起源; 线粒体宿主谱系; 后生动物基底(海绵 vs 栉水母); 人类世; K–Pg 主因权重. These mirror the existing `.contested` blocks but are now sourced from the pack so the panel and inspector stay in sync.

---

## 5. Executor workflow (numbered, with write order + stop conditions)

1. **Read** this design + the four canon files + current `pixel-canon.html`. Do not start coding until the ≥36/≥21 tables here are understood.
2. **Create** `evo-novel/graph/web/data/` if missing.
3. **Write `data/canon-pack.json`** (Prompt A) as **UTF-8 no BOM**. Populate `sources`, `eons`, `periods`, all 36 `events`, all 21 `tree_nodes`, `edges`, `lanes`, `contested`. **Stop condition:** `python3 -m json.tool` passes and AT-5/AT-7 pass. If any entry lacks a source, fix before proceeding.
4. **Rewrite `pixel-canon.html`** (Prompt B): fetch `data/canon-pack.json`; keep embedded copy as fallback; enforce **canvas ASCII-only**; add CJK DOM font fallback; add control bar (scale/layers/search/language); render inspector per §3.1 contract; escape all data text. **Stop condition:** AT-3/AT-4/AT-8/AT-9/AT-10 pass in ≥2 browsers.
5. **Sync canon markdown** (Prompt C) **only** where ages/sources need ICS-2023 alignment (e.g. Archean base `4031 ± 3 Ma (Acasta)`, Cambrian `538.8 ± 0.2 Ma`, Cryogenian base `~720 Ma`). Thin edits only; no prose rewrites. **Stop condition:** diffs limited to age/source cells; canon links still valid.
6. **(Optional) Regenerate posters** (Prompt D) only if art is stale; keep AI-art disclaimer badges.
7. **Run all acceptance tests** (§2.3), paste shell output + per-browser results.
8. **Update** `art/art-manifest.json` / any web index if new files were added; do not touch chapter prose.

**Global stop conditions:** stop and report if (a) any canon age conflicts between this design and a canon file without an ICS source to resolve it, (b) a required source key is missing, or (c) AT-3 (“canvas ASCII-only”) cannot be satisfied because a feature needs CJK on canvas — in that case escalate; do not ship CJK on canvas.

**File write order:** `data/canon-pack.json` → `pixel-canon.html` → canon `*.md` (thin) → manifest. Never edit canon before the pack exists.

---

## 6. Copy-paste prompts (full text)

> Paste each block verbatim to the executor (Auto / Grok). They are self-contained.

### Prompt A — build `canon-pack.json`

```
You are implementing (not designing). Write ONE file:
evo-novel/graph/web/data/canon-pack.json  (UTF-8, NO BOM).

Authority order: research/fable5-pixel-canon-enrich-design.md §4 > evo-novel/canon/*.md > brief research table. Do not invent clade ids (use the controlled vocab in canon/tree-of-life.md). Ages are textbook-level; keep intervals and [待确认] exactly as given.

Build the JSON with this top-level shape: meta, sources, eons, periods, events, tree_nodes, edges, lanes, contested (see design §4.1).

- sources: use the 8 source objects in design §4.1 (ics, openstax, ue, lyons2014, spang2015, alvarez1980, kasting1993, fh) with their url/doi.
- eons: 6 entries (hadean..cenozoic) with from/to Ga, color, note_zh, note_en, sources — copy colors from current pixel-canon.html EONS.
- periods: 12 ICS period bases from canon/earth-history.md (name_zh, name_en, base, note, source=ics).
- events: ALL 36 rows from design §4.3. Each entry MUST have: id, kind, label_zh, label_en, t_ga, t_label_zh, t_label_en, confidence, pending (true if confidence is 待确认 or the interval carries [待确认]), mechanism_zh, mechanism_en, sources[] (keys), and where the design lists them: contested{a_zh,a_en,b_zh,b_en,note_zh,note_en}, clade, graph_path (relative to graph/web/, e.g. ../events/ev-goe.md for ids that exist in life-history.md graph hooks), chapter_path (omit if none). Write mechanism_en as a faithful English rendering of mechanism_zh; keep it factual, no new claims.
- tree_nodes: ALL 21 rows from design §4.4 with id, label_zh, label_en, x (0-1), y (layer number), color, pending, confidence, detail_zh, detail_en, first_zh, first_en, sources[], clade, and contested{} for euk/metazoa/porifera/ctenophora. Reuse x/y/color from current pixel-canon.html TREE where the id already exists; place new nodes (plastid, porifera, ctenophora, cnidaria, aves) sensibly near their parents without overlapping.
- edges: keep current EDGES topology; add plastid->plantae (dash), metazoa->porifera (solid), metazoa->ctenophora (solid), metazoa->cnidaria (solid), dinosauria->aves (solid). Format [a,b,"solid|dash",note_en].
- lanes: copy the 18 lane rows from canon/clade-lanes.md (clade, c, s, first, vol).
- contested: 5 blocks from design §4.5 (id,title_zh,title_en,a_zh,a_en,b_zh,b_en,note_zh,note_en,sources).

Hard rules: never state exact clade ages as dogma; keep both hypotheses for every contested node; do not ratify Anthropocene. Every events[] and tree_nodes[] entry MUST have sources.length>=1.

Verify before finishing:
  python3 -m json.tool evo-novel/graph/web/data/canon-pack.json
  python3 -c "import json;d=json.load(open('evo-novel/graph/web/data/canon-pack.json',encoding='utf-8'));print(len(d['events']),len(d['tree_nodes']));assert len(d['events'])>=25 and len(d['tree_nodes'])>=15;assert all(e.get('label_zh') and e.get('label_en') and e.get('sources') for e in d['events']+d['tree_nodes'])"
Paste the output. Do not edit any other file in this prompt.
```

### Prompt B — rewrite `pixel-canon.html` (anti-mojibake + richer inspector)

```
You are implementing (not designing). Rewrite evo-novel/graph/web/pixel-canon.html. Save UTF-8, NO BOM. Keep the visual style/colors. Follow research/fable5-pixel-canon-enrich-design.md §2 and §3.

DATA LOADING
- fetch('data/canon-pack.json', {cache:'no-store'}); on success use it, update the data-src badge to "canon-pack.json ✓". On failure (file://), fall back to an embedded copy of the same data and show "内置正典表". The page MUST fully render either way.

ANTI-MOJIBAKE (mandatory)
- RC-1: The <canvas> must draw ASCII ONLY via ctx.fillText — node ids, short English labels, numeric ages (e.g. "LUCA", "goe", "66.0 Ma", "NOW"). NEVER pass a string containing any CJK character to fillText. All Chinese lives in the DOM.
- RC-2: Keep <meta charset="utf-8"> first in <head>. Author the file as UTF-8 no BOM.
- RC-3: Add a CJK fallback to every DOM text rule, e.g. append: "Noto Sans SC","PingFang SC","Microsoft YaHei","Songti SC",sans-serif . Do NOT attach any font to the canvas 2d context beyond the existing monospace-for-ASCII usage.
- RC-4: Route ALL data-derived text through textContent or an escapeHtml() helper; build DOM via createElement. No raw string concatenation of pack data into innerHTML.

INSPECTOR (design §3.1) — on any click render, in order, hiding empties: id (mono), kind badge, title (per language toggle; 双语 shows zh + en), [待确认] banner when pending/confidence=待确认, 年代/Age, 置信/Confidence, 宙代/Eon-Era, 机制/Mechanism, 争议/Contested (both hypotheses a & b + note), clade, 信源/Sources (resolve keys via pack.sources to clickable DOI/URL links), 图节点/Graph link, 章节/Chapter link, 相关/Related ids.

CONTROL BAR (design §3) — time-scale toggle (deep/phanerozoic, keep current behavior), layer toggles (strata/events/tree show-hide), a search box that filters the event cards and highlights the matching canvas hit, and a language toggle (中文/EN/双语) that ONLY re-renders DOM text (never the canvas).

CLICK TARGETS (design §3.2): strata bands, event pins, tree nodes, event cards, contested blocks, graph chips all populate the inspector. Contested panel and event cards are rendered from the pack (not hard-coded) so they stay in sync.

VERIFY before finishing:
  grep -nP 'fillText\([^)]*[\x{4e00}-\x{9fff}]' evo-novel/graph/web/pixel-canon.html   # must find NOTHING
  grep -n 'meta charset' evo-novel/graph/web/pixel-canon.html
Then open the page in Chrome + Safari (or Firefox) via file:// AND via `python3 -m http.server` from evo-novel/graph/web, click the GOE pin, Cambrian band, LUCA node, and one card, and confirm Chinese shows correctly (not □, not ä½) with no console errors. Paste grep output + per-browser pass/fail. Do not edit canon/*.md in this prompt.
```

### Prompt C — thin ICS-2023 sync into `canon/*.md`

```
You are implementing (not designing). Make MINIMAL edits to align ages/sources with ICS 2023 in these files ONLY:
  evo-novel/canon/earth-history.md
  evo-novel/canon/life-history.md

Allowed edits (thin, cell-level only; do NOT rewrite prose or restructure tables):
- Archean base: express as 4031 ± 3 Ma (Acasta) and note it replaces informal ~4.0 Ga. Source: ICS changelog 2023.
- Cambrian base: 538.8 ± 0.2 Ma (source: ICS ChronostratChart 2023).
- Cryogenian base: ~720 Ma; Marinoan end ~635 Ma (source: ICS changelog).
- Hadean base / GSSA: ~4567 Ma (keep ICS version string; round to 4,567 Ma for readability where a UI value is quoted).
- Where GOE is mentioned, ensure it reads ~2.3–2.4 Ga, non-monotonic, possible earlier "whiffs"; cite Lyons et al. 2014 Nature https://doi.org/10.1038/nature13068. Do NOT invent exact %PAL as dogma.
- Where eukaryogenesis/two-domain is mentioned, ensure Woese three-domain and Asgard two-domain (Spang et al. 2015 Nature https://doi.org/10.1038/nature14447) are BOTH present with confidence: 待确认. Do not pick one.

Rules: keep [待确认] markers; keep every relative link working; do not add chapter prose; do not touch tree-of-life.md or clade-lanes.md unless a wrong age is present (report first if so). Show a minimal diff of exactly which cells changed. If a canon value already matches, leave it untouched.
```

### Prompt D — (optional) poster regeneration

```
Only run if the two posters are stale or missing. Regenerate pixel-art posters for evo-novel/graph/web/img/ and keep the existing filenames (pixel-earth-history.png, pixel-tree-of-life.png), 1024x1024, image-rendering:pixelated friendly.

Image prompt 1 (earth history): "Retro pixel-art vertical deep-time strata poster of Earth history: Hadean lava crust -> Archean teal oceans -> Proterozoic rust with a banded-iron / Great Oxidation band and a white Snowball-Earth stripe -> Paleozoic amber -> Mesozoic brown -> Cenozoic slate blue, clean horizontal color bands, limited 16-color palette, dark background #0c0f14, no text, no real fossil photography, artist's impression only."

Image prompt 2 (tree of life): "Retro pixel-art phylogenetic tree poster: a single root LUCA branching into three trunks (Bacteria, Archaea, Eukarya) with dashed endosymbiosis lines merging a mitochondrion and a plastid into the eukaryote branch, then radiating to plants, fungi, and animals up to vertebrates, limited 16-color palette, dark background #0c0f14, no text, schematic not a published cladogram, artist's impression only."

After generating, update art/art-manifest.json entries and keep the "AI · 非化石照片 / 非发表系统树" badges on the page. Do not present output as real fossils or a published tree.
```

---

## 7. Out of scope

- No chapter prose / no novel writing.
- No fake fossil photos presented as real; posters stay flagged as AI artist's impression.
- No inventing clade first-appearance ages as exact; keep intervals + `[待确认]`.
- Do not claim Anthropocene is a ratified epoch.
- Do not resolve two-domain vs three-domain (or basal-metazoan) to a single answer.
- No new clade ids beyond the controlled vocab in `tree-of-life.md`.
- Executor does not redesign the 3D viewer or `graph/index.json` schema in this pass.

---

## 8. OUTPUT CONTRACT

```
[DESIGN_STATUS]
status: COMPLETE
executor: auto-or-grok
primary_deliverable: research/fable5-pixel-canon-enrich-design.md
implement_files:
  - evo-novel/graph/web/data/canon-pack.json        # NEW (Prompt A)
  - evo-novel/graph/web/pixel-canon.html            # REWRITE (Prompt B)
  - evo-novel/canon/earth-history.md                # THIN sync (Prompt C)
  - evo-novel/canon/life-history.md                 # THIN sync (Prompt C)
  - evo-novel/graph/web/img/pixel-earth-history.png # OPTIONAL (Prompt D)
  - evo-novel/graph/web/img/pixel-tree-of-life.png  # OPTIONAL (Prompt D)
  - evo-novel/art/art-manifest.json                 # OPTIONAL, only if posters regen
acceptance:
  - AT-1..AT-4: UTF-8 no BOM; valid JSON with real CJK; canvas ASCII-only (grep finds no CJK in fillText); meta charset present
  - AT-5..AT-7: every event/tree_node has label_zh + label_en + >=1 source; pending => [待确认] badge; events>=25 (ships 36), tree_nodes>=15 (ships 21)
  - AT-8..AT-11: Chinese renders correctly (not tofu/mojibake) in >=2 browsers via file:// and http.server; no canvas tofu; no console errors; graph links resolve
prompts_location: "research/fable5-pixel-canon-enrich-design.md §6 (Prompt A/B/C/D, full copy-paste text)"
[/DESIGN_STATUS]
```
