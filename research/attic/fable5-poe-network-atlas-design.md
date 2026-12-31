---
title: "Fable 5 Design — EVO PoE-Style Network Atlas"
tags: [fable5, design-doc, network-atlas, poe, evolution-novel]
created: 2026-07-19
updated: 2026-07-19
status: budding
audience: team
source_quality: A
---

# Fable 5 Design — EVO PoE-Style Network Atlas

> **Role:** Design-only. Grok implements. Does not write chapter prose or rename `chNNN`.  
> **Inputs:** Storm reports in `research/storm/`; prior [`../fable5-network-tree-design.md`](../fable5-network-tree-design.md), [`fable5-evo-spacetime-book-design.md`](fable5-evo-spacetime-book-design.md), [`PRODUCT.md`](../../PRODUCT.md).

## English Summary

Replace the dendrogram-first book shell with a **Path-of-Exile-inspired talent network**: time bands on Y, domain lanes on X, emblematic genus tips, pixel deep-time backdrop, node+era cards, and novel pins. Primary entry becomes `network.html`.

---

## 1. Product metaphor

| PoE pattern | EVO |
|-------------|-----|
| Huge pan/zoom graph | Taxon network (not ECharts tree) |
| Themed clusters | Clade hubs / phylum clusters |
| Attribute wedges | bac / arc / euk lanes |
| Keystones | Story hubs + mass-extinction events |
| Allocation path | Reader novel path (pins), not RPG stats |

Anti: purple SaaS, pixel-canon ledger as product, claiming NCBI-complete genus catalog.

---

## 2. Graph model

### 2.1 Taxon nodes (from `canon-pack` / `network-pack`)

| Field | Meaning |
|-------|---------|
| `id`, `label_zh`, `label_en`, `rank`, `clade`, `color` | existing |
| `appear_ga` | first appearance (Ga BP), approx / `[待确认]` |
| `extinct_ga` | null = still living lineage tip; else last occurrence |
| `band` | eon key from ICS |
| `lane` | `bac` \| `arc` \| `euk` \| `mol` |
| `x`, `y` | baked layout |
| `card_zh`, `card_en` | short blurb (stub OK) |

### 2.2 Story nodes (unchanged `index.json`)

Join via `clade` / optional `taxon_id` / pin `(x,y)` on network.

### 2.3 Edges

- Tree parent edges (solid) from pack `edges` (skip `dash`)
- Lateral novel edges stay in `index.json` only

### 2.4 Status at focus `t_ga`

```
future  if appear_ga < t_ga - eps   # not yet (younger)
alive   if appear_ga >= t_ga - eps and (extinct_ga is null or extinct_ga < t_ga)
extinct if extinct_ga != null and extinct_ga >= t_ga
```

Novel pins use chapter `appeared()` only — **never** grey whole taxa from novel clade ages.

---

## 3. Layout algorithm

1. Assign `lane` from `clade` / domain ancestors.
2. Assign `band` from `appear_ga` → ICS eon (Hadean…Cenozoic).
3. Y = band center + within-band jitter from leaf index.
4. X = lane center + cluster offset (phylum hash) + local index.
5. Bake offline into `network-pack.json` for Glass first paint.
6. Runtime: pan/zoom transform only; optional micro-jitter disabled by default.

Not: SVG dendrogram of `book-tree.js`.

---

## 4. LOD

| Zoom k | Visible ranks |
|--------|----------------|
| < 0.55 | domain, kingdom, phylum (+ hubs) |
| < 0.9 | + class, clade |
| < 1.35 | + order, family |
| ≥ 1.35 | + genus (emblematic) |

Label cull: greedy overlap like book `cullOverlaps`. Canvas OK for tip dots; **CJK in SVG `<text>` or HTML**.

---

## 5. Pixel backdrop

- Plates in `evo-novel/art/maps/map-{eon}.png` + `graph/web/img/maps/`
- Scrub selects nearest eon plate; caption “像素示意”
- Register in `art-manifest.json`

---

## 6. Node + era cards

Inspector shows:

1. Taxon title ZH/EN + rank
2. `card_zh` / `card_en` (or template)
3. Era blurb from current ICS band at `t_ga`
4. Sources list
5. If story pin linked → “打开章节”

---

## 7. File list (Grok)

| Path | Role |
|------|------|
| `evo-novel/graph/web/network.html` | Primary shell |
| `css/network.css` | Stage chrome |
| `js/net-app.js` | State `evo-net-state` |
| `js/net-layout.js` | LOD filter |
| `js/net-render.js` | SVG network |
| `js/net-time.js` | Scrub + backdrop |
| `js/net-cards.js` | Inspector |
| `js/net-novel.js` | Pins |
| `js/net-search.js` | Fly-to |
| `js/net-main.js` | Boot sync-embed |
| `data/build_network_pack.py` | Genus + ages + bake + export |
| `data/network-pack.{json,js}` | Runtime pack |

---

## 8. Acceptance (v1)

1. Sync paint, no blank Glass (~600px)
2. ≥600 taxa, ≥200 genera
3. Scrub toggles future/extinct classes
4. ≥4 pixel plates swap
5. Inspector text for selection + era
6. ch002 md HTTP 200 from `evo-novel/` root
7. README #1 = `network.html`

---

## 9. Cutover

When acceptance passes: update `evo-novel/graph/web/README.md`, `AGENTS.md`, `PRODUCT.md`. Keep `book.html` as legacy dendrogram link.
