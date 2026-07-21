---
title: "Researched art prompts — 联网描述驱动的出图提示词库"
tags: [evolution-novel, pixel-art, prompts, research]
created: 2026-07-20
updated: 2026-07-20
status: budding
audience: team
source_quality: A
---

# Researched art prompts

> **English Summary:** Source-grounded blurbs + image prompts for EVO web plates. Data file: [`../evo-novel/graph/web/data/art/prompts/researched-prompts.json`](../evo-novel/graph/web/data/art/prompts/researched-prompts.json). Workflow: search → prompt → `GenerateImage` / `art.cli --backend researched` → wire pack. Illustration only.
>
> **中文摘要：** 带来源的地球史/物种描述 → 出图提示词 → 生图 → 接线。数据见 JSON。

## Pipeline

1. Web research (ROM Burgess, Britannica Jurassic, Wikipedia Hadean/GOE, NatGeo Carboniferous, OpenGeology Snowball, etc.)
2. Write `facts_en` / `facts_zh` + `sources[]` + `image_prompt`
3. Generate PNG → `img/maps/researched/period-*.png` etc.
4. Prefer over procedural when file exists (`art.apply_researched`)

## Honesty

- Prompts say **educational reconstruction / illustration**, never “photo of ancient Earth”
- Contested timing marked `[待确认]` in facts
- Not official ICS paleogeography maps

## Pack fields (2026-07-20)

| Target | Fields | Count |
|--------|--------|------:|
| periods | `blurb_zh` / `blurb_en` / `note` / `sources_research` | 22 |
| taxa family+ | `detail_*` / `card_*` / `sources_research` | 635 |
| curated events | same blurbs | 4 |
| researched plates | maps 7 · events 2 · emblems 3 | 12 |

Apply: `cd evo-novel/graph/web/data && python3 art/apply_researched_descriptions.py`  
URL flat list: [`../evo-novel/graph/web/data/art/prompts/researched-sources.txt`](../evo-novel/graph/web/data/art/prompts/researched-sources.txt)

UI: Earth `show()` + era panel use period blurbs; tree card uses `card_zh` then `detail_en`.
