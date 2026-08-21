# Tree time-cursor UX — growth silhouette

> **English Summary:** OneZoom geo theme paints live / past / future relative to the shared deeptime scrub. Past is a muted period-hue skeleton (not extinction); future is nearly invisible. Extinct clades are never drawn.

## Semantics

| State | Meaning | Paint |
|-------|---------|--------|
| live | Undivided lineage at cursor Ma | Full ICS period colour |
| past | Edge already subdivided; live tips are among descendants | Desaturated period hue (α≈0.7) |
| future | Lineage not originated yet | α≈0.02 (nearly invisible) |

Cursor `≤0` (「今」) disables cursor mode → full persistent period colouring.

## Why not warm grey?

Warm grey read as “dead / extinct,” especially next to Big Five red diamonds. The tree is **extant-only**; grey ancestral stems are history of living tips, not missing clades.

## Files

- Theme: `vendor/OZtree/OZprivate/rawJS/OZTreeModule/src/themes/geo_time_theme.js`
- Tests: `…/tests/test_themes_geo_time_theme.js`
- Legend: `evo-novel/graph/web/explore.html` `#legend` (`attic/timeline.html` retired 2026-08-21)
- Wire: `explore.html` → `setTimeCursor(ma)` → `local.html` → `OZ_TIME_CURSOR_MA`

## Rebuild

After theme edits: `cd vendor/OZtree && npm run compile_js` (or `compile_js_dev`).
