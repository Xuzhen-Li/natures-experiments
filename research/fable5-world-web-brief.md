# Fable 5 Design Brief — World Canon + Full Chapter Architecture + Art + Web Atlas

> **Audience:** Claude Fable 5 (`claude-fable-5-thinking-high`) — **design-only**.  
> **Executor:** Grok (`cursor-grok-4.5-high-fast`) will implement files from your design. Do **not** implement HTML/chapters yourself.  
> **Write only under:** `AI_lib/projects/evolution-novel/`.

## User intent (locked)

1. **Research-first canon:** Query / synthesize **Earth history**, **history of life**, and **tree of life** before locking chapter structure.
2. **Design all chapters** on that canon (network + open-world primary; linear outline = inventory / remap substrate).
3. **Illustration strategy** — how images support chapters + the atlas (style, sources, generation vs public-domain, placement rules).
4. **Beautiful web page** that hosts / extends the existing **3D spacetime map** (`evo-novel/graph/viewer/spacetime-3d.html` + `index.json`).
5. Model split: **you design → Grok executes**.

## Product locks (do not reopen)

- Primary product = phylogenetic **network / open-world** selectable novel (`00-open-world-strategy.md`).
- Cursor-native Markdown pipeline; ScienceQA + Reviewer dual gates before `final/`.
- Mode C multi-species named POV; chapter recipe ~2500–3000 字.
- Zero rename of existing `ch002` / `ch005` ids; graph layer remaps.
- No unauthorized commercial ebook mirroring; OA / PD / cite-or-`[待确认]`.
- No MMO; no combat stats; branches must be scientifically legal.
- Contested phylogeny → `[待确认]` + `confidence`, never invent clades.

## Must read before designing

| Path | Why |
|------|-----|
| `00-open-world-strategy.md` | Product lock |
| `research/fable5-network-tree-design.md` | Graph model, hubs, events, remap |
| `research/fable5-workflow-design.md` | Linear roles (keep; extend don't replace) |
| `evo-novel/outline/00-series-outline.md` + `volumes/vol01`–`vol11` | Existing ~1000-ch inventory |
| `evo-novel/graph/index.json` + `START.md` + `viewer/spacetime-3d.html` | Current atlas scaffold |
| `references/oa-library.md` + `biology-sites.md` | Legal sources |
| `evo-novel/00-master-plan.md` | Volume map if present |

## Deliverable (ONE design file)

Write:

`research/fable5-world-web-design.md`

Must be implementable by Grok with **no TBD-as-blocker** (mark scientific uncertainty as `[待确认]`, not empty architecture).

### Required sections

1. **English Summary** + CN title
2. **Research canon blueprint** — Earth eons/eras → key biotic events → ToL backbone (clade lanes). Cite preferred OA/S sources; contested nodes as `[待确认]`. Deliver as **tables + relative-link targets** for Grok to create under `evo-novel/canon/` (or equivalent path you specify).
3. **Full chapter architecture** — how vol01–vol11 + network hubs/events map onto the canon; primary_path vs branch stubs; event nodes (GOE, snowballs, extinctions…). Remap rules for existing ch001/002/005. Operator: what Grok writes into `outline/` vs `graph/`.
4. **Illustration strategy** — art direction; per-node types (era plate / organism / process / map glyph); legal sources (PD, CC, self-gen); naming & folder layout; chapter placement; what **must not** be AI-hallucinated as real fossils.
5. **Web Atlas UX design** — one beautiful landing page hosting the 3D map: information architecture, visual direction (avoid generic AI purple/cream clichés), tech choice (static HTML+CSS+Three.js preferred for v1; no backend), file tree under e.g. `web/` or `evo-novel/graph/web/`, how it loads `index.json`, mobile, accessibility notes.
6. **Phased Grok execution plan** — ordered work packages with exact files to create/edit and acceptance checks. Phase 0 = research canon files; Phase 1 = chapter/outline sync; Phase 2 = art strategy stubs; Phase 3 = web atlas MVP.
7. **Out of scope / anti-scope** for Grok this run
8. **OUTPUT CONTRACT** machine block at end:

```
[DESIGN_STATUS]
status: COMPLETE | BLOCKED
executor: grok
primary_deliverable: research/fable5-world-web-design.md
phase0_files: [...]
phase1_files: [...]
phase2_files: [...]
phase3_files: [...]
acceptance: [...]
[/DESIGN_STATUS]
```

## Explicit non-goals for this design

- Do not write chapter prose.
- Do not implement the webpage yourself.
- Do not invent a Python novel engine.
- Do not claim TimeTree / fossil ages as exact when contested — use ranges + `[待确认]`.
# Fable 5 Design Brief — World Canon + Full Chapter Architecture + Art + Web Atlas

> **Audience:** Claude Fable 5 (`claude-fable-5-thinking-high`) — **design-only**.
> **Executor:** Grok (`cursor-grok-4.5-high-fast`) will implement files from your design. Do **not** implement HTML/chapters yourself.
> **Write only under:** `AI_lib/projects/evolution-novel/`.

## User intent (locked)

1. **Research-first canon:** Query / synthesize **Earth history**, **history of life**, and **tree of life** before locking chapter structure.
2. **Design all chapters** on that canon (network + open-world primary; linear outline = inventory / remap substrate).
3. **Illustration strategy** — how images support chapters + the atlas (style, sources, generation vs public-domain, placement rules).
4. **Beautiful web page** that hosts / extends the existing **3D spacetime map** (`evo-novel/graph/viewer/spacetime-3d.html` + `index.json`).
5. Model split: **you design → Grok executes**.

## Product locks (do not reopen)

- Primary product = phylogenetic **network / open-world** selectable novel (`00-open-world-strategy.md`).
- Cursor-native Markdown pipeline; ScienceQA + Reviewer dual gates before `final/`.
- Mode C multi-species named POV; chapter recipe ~2500–3000 字.
- Zero rename of existing `ch002` / `ch005` ids; graph layer remaps.
- No unauthorized commercial ebook mirroring; OA / PD / cite-or-`[待确认]`.
- No MMO; no combat stats; branches must be scientifically legal.
- Contested phylogeny → `[待确认]` + `confidence`, never invent clades.

## Must read before designing

| Path | Why |
|------|-----|
| `00-open-world-strategy.md` | Product lock |
| `research/fable5-network-tree-design.md` | Graph model, hubs, events, remap |
| `research/fable5-workflow-design.md` | Linear roles (keep; extend don't replace) |
| `evo-novel/outline/00-series-outline.md` + `volumes/vol01`–`vol11` | Existing ~1000-ch inventory |
| `evo-novel/graph/index.json` + `START.md` + `viewer/spacetime-3d.html` | Current atlas scaffold |
| `references/oa-library.md` + `biology-sites.md` | Legal sources |
| `evo-novel/00-master-plan.md` | Volume map if present |

## Deliverable (ONE design file)

Write:

`research/fable5-world-web-design.md`

Must be implementable by Grok with **no TBD-as-blocker** (mark scientific uncertainty as `[待确认]`, not empty architecture).

### Required sections

1. **English Summary** + CN title
2. **Research canon blueprint** — Earth eons/eras → key biotic events → ToL backbone (clade lanes). Cite preferred OA/S sources; contested nodes as `[待确认]`. Deliver as **tables + relative-link targets** for Grok to create under `evo-novel/canon/` (or equivalent path you specify).
3. **Full chapter architecture** — how vol01–vol11 + network hubs/events map onto the canon; primary_path vs branch stubs; event nodes (GOE, snowballs, extinctions…). Remap rules for existing ch001/002/005. Operator: what Grok writes into `outline/` vs `graph/`.
4. **Illustration strategy** — art direction; per-node types (era plate / organism / process / map glyph); legal sources (PD, CC, self-gen); naming & folder layout; chapter placement; what **must not** be AI-hallucinated as real fossils.
5. **Web Atlas UX design** — one beautiful landing page hosting the 3D map: information architecture, visual direction (avoid generic AI purple/cream clichés), tech choice (static HTML+CSS+Three.js preferred for v1; no backend), file tree under e.g. `web/` or `evo-novel/graph/web/`, how it loads `index.json`, mobile, accessibility notes.
6. **Phased Grok execution plan** — ordered work packages with exact files to create/edit and acceptance checks. Phase 0 = research canon files; Phase 1 = chapter/outline sync; Phase 2 = art strategy stubs; Phase 3 = web atlas MVP.
7. **Out of scope / anti-scope** for Grok this run
8. **OUTPUT CONTRACT** machine block at end:

```
[DESIGN_STATUS]
status: COMPLETE | BLOCKED
executor: grok
primary_deliverable: research/fable5-world-web-design.md
phase0_files: [...]
phase1_files: [...]
phase2_files: [...]
phase3_files: [...]
acceptance: [...]
[/DESIGN_STATUS]
```

## Explicit non-goals for this design

- Do not write chapter prose.
- Do not implement the webpage yourself.
- Do not invent a Python novel engine.
- Do not claim TimeTree / fossil ages as exact when contested — use ranges + `[待确认]`.
