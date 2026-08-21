---
title: "Taxon intro fill — 旗舰类群介绍工作流"
tags: [evolution-novel, workflow, taxon, onezoom]
created: 2026-08-18
updated: 2026-08-20
status: budding
---

# Taxon intro fill

> **English Summary:** Fill curated intros in `vendor/OZtree/taxon_intros.json` for story scientific names, then signpost clades. Never hand-write 2.2M leaves.
>
> 触发：「补类群介绍」

## 0. Trigger

| 用户说 | 执行 |
|--------|------|
| 补类群介绍 | 本工作流 |
| 只补故事学名 | Wave A（`index.json` 的 `scientific_name`） |
| 补路标 | Wave B（域/界/门/关键纲） |

## 1. Spec

File: [`vendor/OZtree/taxon_intros.json`](../vendor/OZtree/taxon_intros.json)

Each `by_name[lowercase scientific_name]`:

```json
{
  "zh": "80–220 字",
  "en": "40–120 words",
  "label_zh": "蓝细菌",
  "period_hint": "cambrian",
  "uncertainty": ["根部分支仍有讨论"],
  "sources": ["https://..."]
}
```

- Sources: [`references/oa-library.md`](../references/oa-library.md), [`references/biology-sites.md`](../references/biology-sites.md)
- Unknown → `[待确认]` in prose or `uncertainty[]`
- Do not invent paper facts / fake DOIs
- Extant-tree caveat: extinct side-branches are not drawn

## 2. Batches

1. Wave A: every distinct `scientific_name` in `evo-novel/graph/index.json` — **filled 2026-08-20** (`taxon_intros.json` v1.2.0; storm notes [`research/fable5-explorer-text-data.md`](../research/fable5-explorer-text-data.md); script [`evo-novel/graph/web/data/fill_wave_a_intros.py`](../evo-novel/graph/web/data/fill_wave_a_intros.py))
2. Wave B: remaining signposts (Arthropoda, …) still short; do not invent paper facts to pad them

## 3. Check

```bash
python3 evo-novel/graph/web/data/audit_explore.py
```

`intro_gaps()` must be empty after Wave A. Wave A `zh` 80–220 汉字; `en` 40–120 words; sources are page URLs, not homepages.
