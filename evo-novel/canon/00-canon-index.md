---
title: "EVO Science Canon Index — 世界正典索引"
tags: [evolution-novel, canon, earth-history, tree-of-life, science-qa]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
---

# EVO Science Canon — 世界正典索引

> **English Summary:** Single research-grounded science canon for EVO: Earth history, history of life, tree of life, and clade lanes. Cited by ScienceQA / Planner / chapter notes. Contested science stays `[待确认]` + confidence.

## Canon files

| File | Topic |
|------|-------|
| [earth-history.md](earth-history.md) | 宙/代/纪 + ICS 边界年代 + 地质里程碑 |
| [life-history.md](life-history.md) | 生命史大事件台账（挂钩 `ev-*`） |
| [tree-of-life.md](tree-of-life.md) | 生命之树骨架 + 争议节点 |
| [clade-lanes.md](clade-lanes.md) | clade ↔ 车道号 ↔ 生境/年代 |

## Related (link only, do not copy)

- World rules: [../world/evolution-as-system.md](../../archive/novel-era/evo-novel/world/evolution-as-system.md)
- Graph data: [../graph/index.json](../../archive/novel-era/evo-novel/graph/index.json)
- Open library: [../../references/oa-library.md](../../references/oa-library.md)
- Biology sites: [../../references/biology-sites.md](../../references/biology-sites.md)

## Source policy

| Priority | Source | Grade |
|----------|--------|-------|
| 1 | ICS International Chronostratigraphic Chart | S |
| 2 | OpenStax *Biology 2e* (CC BY-NC-SA) | S/A |
| 3 | Understanding Evolution (UCMP Berkeley) | S |
| 4 | Peer-reviewed reviews (DOI) | A |
| 5 | F&H commercial PDF | local对照 only; never mirror |

Rules:

1. Every boundary age row carries a `source` column (ICS version / OpenStax / UE / DOI).
2. Contested rows: `confidence: 待确认` and state **both** hypotheses.
3. Interval + representative value; never present disputed ages as exact dogma.
4. Do not copy `world/` / `arcs/` / `characters/` body text into canon.

## `[待确认]` registry (entry)

Canonical contested items live in the four tables above. High-priority list:

| Item | Where |
|------|-------|
| Origin-of-life earliest evidence (~4.1–3.5 Ga) | [life-history.md](life-history.md)#origin-of-life |
| LUCA age (~3.5–3.8 Ga) | [life-history.md](life-history.md)#luca |
| Eukaryogenesis / 2-domain vs 3-domain | [tree-of-life.md](tree-of-life.md) |
| Mitochondrial host archaeal lineage | [tree-of-life.md](tree-of-life.md) |
| Sponge vs ctenophore basal metazoan | [tree-of-life.md](tree-of-life.md) |
| Devonian extinction pulses | [life-history.md](life-history.md)#ev-devonian |
| K–Pg impact vs Deccan weight | [life-history.md](life-history.md)#ev-kpg |
| Anthropocene formal status / start | [life-history.md](life-history.md)#ev-anthropocene |
| Moon-forming impact exact age | [earth-history.md](earth-history.md) |

## How other layers use canon

| Layer | Use |
|-------|-----|
| `graph/events/` · `graph/hubs/` | `canon_ref` → section anchors |
| ScienceQA | claim checks against these tables |
| Chapter endnotes | cite canon + external DOI/URL |
| Web atlas | display `[待确认]` flags from graph nodes |
