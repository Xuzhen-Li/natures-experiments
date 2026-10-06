# Outline v2 — cross-review brief

You are a REVIEWER. You do not edit volume files. You write one review file per volume:
`evo-novel/outline/v2/review/<VOL>-review.md`.

Read first: `.cursor/plans/outline-v2-writer-brief.md` (the rules the writers followed), the exemplar `evo-novel/outline/v2/V02-rhyacian-tonian.md`, and the grounding files it lists.

## What to check (rule numbers refer to the writer brief)

1. Rule 3: primary POV off the human ancestry path (e.g. bats, chimps, trilobites on primary). Fix = change POV to an on-path clade on the same lane, keep the event via the hook.
2. Rule 4: "nothing happens" or meta chapters (titles/science points about tree-node dating itself, e.g. 节点落在…/节点不是化石). Max 2 per volume; propose positive content.
3. Science accuracy: a claim that is wrong or misleading even if quoted (e.g. "银杏类是最早的裸子植物": seed plants are older). A named fossil group whose scene_ma is far from its textbook age (e.g. stegosaurs at 188 Ma). Numbers not grounded and not flagged `[待确认]`. Paper/author attributions.
4. Monotony: runs of 3+ consecutive primary rows with the same kind of science point (e.g. environment numbers like 氧约x% / CO₂ x ppm) or the same hook shape; repeated crossing rows (e.g. 15 end-Permian rows) that read alike — each must show a different consequence for that lineage.
5. Near-duplicates: titles, science points, hooks within the volume and against neighbouring volumes.
6. Hooks: no conflict, or restating the science; names reused within the volume.
7. Seams: first primary row continues the previous volume's last primary row; last primary row hands off to the next volume.

## Output format (per volume)

```
# <VOL> review
verdict: PASS | PASS_WITH_NOTES | REVISE
## must-fix
| id | rule | problem | concrete fix (new 标题/科学点/钩子/pov/scene_ma if needed) |
## should-fix
| id | rule | problem | concrete fix |
```

Cap: 25 must-fix + 15 should-fix per volume, most important first. Every fix must stay inside the slot budget, period bounds and spine rules; flag ungrounded specifics `[待确认]`. Do not commit.
