# Deeptime ecology & imagery campaign

> **English Summary:** Structured ecology prose (`period_ecology.json`) merges into `earth_state.json`. Timeline chrome shows blurbs; globe panel has an 生态环境 section. Scotese paleomaps use mid-period pick; Cryogenian/Ediacaran fall back to 600 Ma plates. Pixel ICS maps stay retired from product UI.

## Data

| File | Role |
|------|------|
| `evo-novel/graph/web/data/period_ecology.json` | SoT ecology prose: **`detail_zh/en` (≥350 ZH era essay)** + summary / ocean / land / atmosphere / biota |
| `build_period_details.py` | Regenerates long `detail_*` essays into ecology JSON |
| `earth_timeline.json` | ICS ages + short `blurb_*` teasers |
| `gen_earth_state.py` | Merges SCI + ecology + mid-period paleomap → `earth_state.json` |
| `gen_deeptime_maps.py` | Schematic >750 Ma textures (+ optional cryogenian/ediacaran) |

## UI

- `explore.html` sheet — badges + blurb/ecology summary on scrub (`attic/timeline.html` retired 2026-08-21)
- `vendor/ancient-earth/earth-globe.html` — 生态环境 section + biosphere tags
- Story → deeptime: `index.json` `period_id` + `explore-shell.js` `?period=`

## Imagery policy

1. `paleomap_ma = nearest_scotese(mid_ma)` for mid ≤ 750 Ma
2. Else `images/deeptime/<id>.jpg` (schematic; badge warns)
3. `imagery.vignette` reserved (null) — optional side scene later; not PoE/ICS revive
4. Scotese ≠ ecology photo; ecology text carries biomes/biota

## Orphan

`vendor/ancient-earth/js/explain.js` — denser EN ecology, unused by `earth-globe.html`. Do not dual-maintain; mine for copy if needed.
