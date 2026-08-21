# Product

## Register
product

## Name
EVO · 生命树 × 地球史（science explorer）

## Users & Purpose
Readers use **one page** [`evo-novel/graph/web/explore.html`](evo-novel/graph/web/explore.html):

1. **生命树** — vendored OneZoom (local topology + `/API` metadata). Full stage.
2. **小地球** — period globe (Scotese / deeptime textures), docked as a compass orb.
3. **时间条** — 27-period scrub; extinctions as ticks. Essays open on demand.
4. **旁白** — `graph/index.json` chapters appear in a sheet when a period/taxon matches. Not a second app.

Open with [`serve_evo.py`](serve_evo.py) (`:8790`, static + `/API`). Structure: [`research/fable5-science-first-shell.md`](research/fable5-science-first-shell.md). Visual lock: [`DESIGN.md`](DESIGN.md).

## Personality
deep-time · phylogenetic · cartographic · novel-as-aside

## References
- OneZoom / Lifemap ([doi:10.1371/journal.pbio.1001406](https://doi.org/10.1371/journal.pbio.1001406), [doi:10.1371/journal.pbio.2001624](https://doi.org/10.1371/journal.pbio.2001624))
- ICS ages + HHMI EarthViewer / Scotese PALEOMAP (textures, not our UI)

## Anti-references
- Dual portal 「读故事 / 探索」as the product
- Self-built PoE 883 / ICS pixel Earth as the live explorer
- Claiming NCBI-complete catalog
- Pixel plates as real paleogeography
- Bare `python3 -m http.server` as the way to open the tree

## Art pipeline
Legacy pixel assets (period / event / emblem) stay on disk: [`research/fable5-web-art-pipeline-design.md`](research/fable5-web-art-pipeline-design.md). Not the live chrome.

## Strategic principles
1. Stage is the tree; chrome is thin; Earth is a compass.
2. Own engine seams (`EvoTree` / `EvoEarth`); do not rewrite OZ projection.
3. Story is an aside (`period_id` + `ott`), not a mode.
4. **Only entry:** `explore.html` via `serve_evo.py`.
