# Ch.006 Pipeline Reports — 2026-08-22

## [ROUTE]

```
[ROUTE]
route: next-chapter
reason: state.yaml.next_chapter=ch006; blocked=false
target_chapter: ch006
[/ROUTE]
```

## [PLAN] / [COMPOSER_PACK]

成铁纪同一场 GOE，从被杀死一侧兑现 F-007。伊辛：专性厌氧、无三套解毒酶，退进深沉积/静水。萨尔：兼性，守亮暗夹缝。不写 ATP 倍数，不写大气氧百分比。

来源：OpenStax Microbiology 9.2；Biology 2e 7.5。

## [DRAFT_META]

```
[DRAFT_META]
chapter_id: ch006
file: evo-novel/chapters/final/ch006-oxygen-poison.md
title: 第一卷 · 氧气是毒
char_count: CJK≈2713
section_chars: { science_intro: 115, story: 2280, hook_endnote: 311 }
pov: 伊辛 / 萨尔
claims_made: [GOE/氧革命大灭绝, ROS, 专性厌氧被氧杀死且通常缺三酶, 兼性两边都能长, 海铁先吸收再升大气氧, 发酵/无氧呼吸]
pending: [2.4 Ga 精确年代]
hooks: { recovered: F-007, short_term: 谁占满变色浅滩 }
memory_crystal: 浅滩亮了。亮的地方不能活。
[/DRAFT_META]
```

## [SCIENCE_REPORT]

```
[SCIENCE_REPORT]
chapter_id: ch006
verdict: PASS_WITH_PENDING
claims:
  - claim: 大氧化/氧革命是一次大灭绝；多数细胞扛不住活性氧
    critical: yes
    status: PASS
    source: https://openstax.org/books/microbiology/pages/9-2-oxygen-requirements-for-microbial-growth
    evidence_note: 该页写 Great Oxygenation Event or Oxygen Revolution caused a massive extinction; ROS damage macromolecules
    confidence: high
  - claim: 专性厌氧者被氧气杀死；通常缺少 SOD、过氧化物酶、过氧化氢酶
    critical: yes
    status: PASS
    source: https://openstax.org/books/microbiology/pages/9-2-oxygen-requirements-for-microbial-growth
    evidence_note: obligate anaerobes are killed by oxygen; usually lack all three enzymes
    confidence: high
  - claim: 兼性厌氧者有氧能长，无氧靠发酵或无氧呼吸
    critical: yes
    status: PASS
    source: https://openstax.org/books/microbiology/pages/9-2-oxygen-requirements-for-microbial-growth
    evidence_note: facultative anaerobes thrive with oxygen but also grow in its absence
    confidence: high
  - claim: 蓝细菌放氧后海铁先吸收，随后大气氧上升
    critical: yes
    status: PASS
    source: https://openstax.org/books/microbiology/pages/9-2-oxygen-requirements-for-microbial-growth
    evidence_note: iron capacity exhausted then atmosphere increased
    confidence: high
  - claim: 氧气对专性厌氧者是毒药；发酵与无氧呼吸可再生 NAD+
    critical: yes
    status: PASS
    source: https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen
    evidence_note: Clostridia obligate, oxygen is a poison; fermentation vs anaerobic respiration
    confidence: high
  - claim: 本章锚定约 2.4 Ga
    critical: no
    status: 待确认
    source: 9.2 未给数值；与 ch005/timeline 叙事锚对齐
    confidence: medium
hard_errors: []
pending_registered: [S-019]
endnote_ok: yes
science_dose_ok: yes
[/SCIENCE_REPORT]
```

## [CRAFT_REPORT]

```
[CRAFT_REPORT]
chapter_id: ch006
verdict: PASS_WITH_NOTES
checks:
  - item: 开篇出事 | result: PASS | note: 浅处先亮、膜被刺
  - item: 章末钩子 | result: PASS | note: 变色浅滩 / 蓝藻霸权
  - item: 爽感微爽点 | result: PASS | note: 退进泥底活下来 vs 停在原处裂开
  - item: POV一致 | result: PASS | note: 伊辛 / 萨尔
  - item: trade-off代价 | result: PASS | note: 避难=让出浅滩；夹缝=付慢税
  - item: 记忆晶体 | result: PASS | note: 浅滩亮了。亮的地方不能活。
  - item: 配方字数 | result: PASS | note: CJK≈2713（故事 2280，略低于 2300 软配额）
required_fixes: []
optional_notes: [故事段差约 20 字到 2300 软配额；总字数已在 2500–3000]
[/CRAFT_REPORT]
```

## [POLISH_REPORT]

```
[POLISH_REPORT]
chapter_id: ch006
edits_applied: [删日夜氧脉冲臆造, 夹缝改回亮暗细线]
ai_smell_removed: 目的论与教材口播各一处压住
char_count_after: 2713
science_untouched: true
ready_for_settle: yes
[/POLISH_REPORT]
```
