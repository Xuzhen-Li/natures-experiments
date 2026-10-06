# Outline v2 — volume writer brief (V03–V10)

Exemplar (format + quality bar, already reviewed): `evo-novel/outline/v2/V02-rhyacian-tonian.md`. Copy its layout exactly.

## Inputs

- `evo-novel/graph/web/data/outline_v2_budget.json` — `slots[]` per-slot chapter counts (OBEY EXACTLY), `volumes[]` primary id ranges.
- `evo-novel/graph/web/data/story_network.json` — lanes, stations, slots, forks, crossings, laterals, `primary.slots` / `primary.switches`.
- `evo-novel/graph/web/data/outline_v2_mapping.json` — old outline rows per slot = idea pool only (old rows are mostly boilerplate; reuse an idea only when it is concrete; then fill `old_id`).
- `evo-novel/graph/web/data/clade_spine.json`, `earth_state.json`, `period_layer_sources.json` — the only in-repo grounding for numbers/sites.
- `evo-novel/bible/bible.md`; plan `.cursor/plans/evo-story-network-v2.md`.

## File

`evo-novel/outline/v2/<VOL>-<first_period>-<last_period>.md`. Header like V02 (volume, periods, counts, primary path one line). One `##` section per slot, time order old→young; within a period primary slot first, then side slots in lane order. Table columns exactly:
`id | scene_ma | pov_clade | 标题 | 科学点 | 故事钩子 | 交汇/侧链 | old_id`. End with `## 本卷待确认`.

## Ids

- Primary: `chNNN`, consecutive across the volume's `primary_id_range`, in path order.
- Side: `nd-<lane>-NNN`. NNN continues the lane's global count: start = 1 + (sum of side budgets for that lane in all EARLIER grid volumes, from `outline_v2_budget.json` slots). Never restart at 001 unless the lane has no earlier side chapters.

## Hard rules (from the V02 review)

1. `scene_ma` inside the period (`from_ma >= x > to_ma`); primary `scene_ma` non-increasing.
2. `pov_clade` is a spine key on that lane; its `origin_ma` (if known) ≥ `scene_ma`.
3. Primary path leads toward humans. Primary POVs = ancestors of Homo sapiens on the current primary lane, or the closest sister groups. Cousins and famous non-ancestors (trilobites, ammonites, dinosaurs, etc.) belong in side lanes.
4. At most 2 "nothing happens / still no X" beats per volume. Every chapter has positive content: an organism doing something, a novelty, an event.
5. Spine ages with `origin_kind = oz_node` are written as `生命树节点估计`, never as fossil first appearance.
6. Numbers, dates, fossil names, formations, sites: allowed without a flag ONLY if present in clade_spine / earth_state / period_layer_sources / ch001–ch006 finals. Otherwise append `[待确认]`. No paper or author attributions. Famous textbook fossils are fine to name, flagged.
7. The same event never appears at two different `scene_ma` in different lanes. A lateral/crossing chapter carries the lateral/crossing id from story_network.json; each crossing in this volume appears at least once on the primary.
8. No near-duplicate rows (title, science point or hook) within the volume or against V02.
9. 标题 ≤ 14 CJK chars, concrete. 科学点 = one idea, ≤ 40 CJK chars (plus flag). 故事钩子 ≤ 50 CJK chars: a named individual (Mode C, new short name each chapter, no name reused inside the volume) in a concrete situation with conflict; not a restatement of the science.
10. The first primary row opens from the end of the previous period; the last primary row is an exit hook into the next volume's first period.

## Do not

- Do not edit any file other than your volume file. If the checker seems wrong, report it; do not patch it.
- Do not commit. Do not touch README.md, chapters/, index.json, the old outline, other volumes.

## Verify

`python3 evo-novel/graph/web/data/check_outline_v2.py` — other volumes may be mid-write by parallel agents; your file must produce zero errors (ignore errors that only name other files).

## Return

1. Path; primary slot sequence with counts; side start numbers used per lane.
2. Grounding table: every number/site/fossil name in 科学点 → file+field/quote, or `[待确认]`.
3. 6 sample rows verbatim (first primary, last primary, 2 crossing rows, 2 side rows).
4. Checker lines that mention your file (or "none").
