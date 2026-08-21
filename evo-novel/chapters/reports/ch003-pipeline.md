# Ch.003 Pipeline Reports — 2026-08-21

## [ROUTE]

```
[ROUTE]
route: next-chapter
reason: state.yaml.next_chapter=ch003; blocked=false
next_role: planner
target_chapter: ch003
blocked: false
[/ROUTE]
```

## [PLAN]

```
[PLAN]
chapter_id: ch003
volume: 一 · 起源
era: 古太古代 ~3.5 Ga
pov_name: 乌尔 / 宁
pov_species: 化能自养原核；游动姐妹支
science_concept: 二分裂把个数铺开；微生物席把喷口依赖改成界面依赖
research_status: READY
unit_story:
  status_quo: 恩基后裔钉在热液缝上，靠无机化学与质子差分裂
  crisis: 主裂缝封死，会游的宁冲向新口并在开阔水清场
  choice: 吐胞外基质、粘在新旧口之间的界面，代价是慢、内层饿、外层挨紫外
  climax: 席沿湿岩铺开；矿物纹留下叠层石式记录
  takeaway: 活着从一条缝变成一张湿的皮
hooks:
  recovered: F-003 喷口枯竭
  short_term: 外沿将被光选中
  long_term: F-002 能量自主化（化能→光合）
foreshadow_ops:
  plant: [F-006]
  payoff: [F-003]
science_points:
  - claim: 现生原核二分裂 / FtsZ 隔膜
    critical: yes
    source_ids: [SRC-001]
  - claim: 席化石 ~3.5 Ga，最初或取能热液化学
    critical: yes
    source_ids: [SRC-002]
  - claim: 化能无机自养
    critical: yes
    source_ids: [SRC-003]
  - claim: 古太古代已有 FtsZ
    critical: no
    source_ids: [SRC-001]
sources:
  - id: SRC-001
    citation: OpenStax Biology 2e §10.5 Prokaryotic Cell Division
    locator: https://openstax.org/books/biology-2e/pages/10-5-prokaryotic-cell-division
    supports: [二分裂步骤]
    evidence_note: 环状染色体从原点双向复制；FtsZ 环引导隔膜
  - id: SRC-002
    citation: OpenStax Biology 2e §22.1 Prokaryotic Diversity
    locator: https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity
    supports: [席、叠层石、热液、无氧]
    evidence_note: fossil evidence starting about 3.5 billion years ago；first mats likely hydrothermal
  - id: SRC-003
    citation: OpenStax Biology 2e §22.3 Prokaryotic Metabolism
    locator: https://openstax.org/books/biology-2e/pages/22-3-prokaryotic-metabolism
    supports: [化能无机自养]
    evidence_note: Chemolithoautotrophs: inorganic energy, carbon from CO2
research_gaps: []
continuity_checks: [晚于 ch002 喷口钉死；早于 ch005 GOE；无氧无真核]
[/PLAN]
```

## [COMPOSER_PACK]

```
[COMPOSER_PACK]
chapter_id: ch003
title_working: 扩散 · 乌尔
pov: 乌尔 · 化能自养原核；宁 · 游动姐妹
recipe_budget: { science_intro_chars: 100, story_chars: 2500, hook_endnote_chars: 100, total_range: 2500-3000 }
science_intro_brief: 二分裂 + 3.5 Ga 席 + 热液化学
memory_crystal: 「裂缝封了。席还在。」
hooks: { recovered: F-003, short_term: 外沿见光, long_term: F-002 }
taboos: [产氧、真核、目的论、把 FtsZ 写成 3.5 Ga 定论]
further_reading: [OpenStax 10.5, 22.1]
[/COMPOSER_PACK]
```

## [DRAFT_META]

```
[DRAFT_META]
chapter_id: ch003
file: evo-novel/chapters/final/ch003-diffusion.md
title: 第一卷 · 扩散
char_count: CJK≈2741（配方 2500–3000）
section_chars: { science_intro: 115, story: ~2430, hook_endnote: ~190 }
pov: 乌尔 / 宁
claims_made: [二分裂, 席~3.5Ga, 化能无机自养, 早期无氧]
pending: [FtsZ 是否已在古太古代, 光合约 3 Ga 先后]
hooks: { recovered: F-003, short_term: 外沿将被光选中 }
foreshadow_ops: { plant: [F-006], payoff: [F-003] }
memory_crystal: 裂缝封了。席还在。
[/DRAFT_META]
```

## [SCIENCE_REPORT]

```
[SCIENCE_REPORT]
chapter_id: ch003
verdict: PASS_WITH_PENDING
claims:
  - claim: 现生原核二分裂 / FtsZ 隔膜
    critical: yes
    status: PASS
    source: https://openstax.org/books/biology-2e/pages/10-5-prokaryotic-cell-division
    evidence_note: 教材写双向复制、FtsZ 环、隔膜由外向内
    confidence: high
    fix: none
  - claim: 席化石约 3.5 Ga；最初或取能热液
    critical: yes
    status: PASS
    source: https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity
    evidence_note: fossil evidence starting about 3.5 billion years ago；first mats likely hydrothermal chemicals
    confidence: high
    fix: none
  - claim: 化能无机自养
    critical: yes
    status: PASS
    source: https://openstax.org/books/biology-2e/pages/22-3-prokaryotic-metabolism
    evidence_note: Chemolithoautotrophs obtain energy from inorganic compounds, carbon from CO2
    confidence: high
    fix: none
  - claim: 古太古代已有 FtsZ
    critical: no
    status: 待确认
    source: 10.5 只描述现生
    evidence_note: 无酶化石；正文已标 [待确认]
    confidence: low
    fix: none
  - claim: 光合约 3 Ga
    critical: no
    status: 待确认
    source: https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity
    evidence_note: 教材写 with the evolution of photosynthesis about three billion years ago
    confidence: medium
    fix: none
hard_errors: []
pending_registered: [S-010, S-013]
endnote_ok: yes
science_dose_ok: yes
[/SCIENCE_REPORT]
```

## [CRAFT_REPORT]

```
[CRAFT_REPORT]
chapter_id: ch003
verdict: PASS_WITH_NOTES
checks:
  - item: 开篇出事 | result: PASS | note: 首句裂缝变细变凉
  - item: 章末钩子 | result: PASS | note: 外沿见光 / 安努收据
  - item: 爽感微爽点 | result: PASS | note: 宁清场 vs 席留下
  - item: POV一致 | result: PASS | note: 乌尔与宁双 POV
  - item: trade-off代价 | result: PASS | note: 胶水耗碳、内饿外打、不能游
  - item: 记忆晶体 | result: PASS | note: 裂缝封了。席还在。
  - item: 配方字数 | result: PASS | note: CJK≈2741
required_fixes: []
optional_notes: [注释略长于 100 字配额，科学诚实优先]
[/CRAFT_REPORT]
```

## [POLISH_REPORT]

```
[POLISH_REPORT]
chapter_id: ch003
edits_applied: [删未接地的色素突变句；扩席掀角与停喷纹层]
ai_smell_removed: vis-à-vis；目的论色素金手指
char_count_after: 2741
science_untouched: true
ready_for_settle: yes
[/POLISH_REPORT]
```
