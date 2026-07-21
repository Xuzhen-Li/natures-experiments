# Fable 5 Design Brief — Pixel Canon Enrichment (detail + anti-mojibake + research)

> **Audience:** Claude Fable 5 (`claude-fable-5-thinking-high`) — **design-only**.  
> **Executor:** Auto / Grok will implement after your design. Do **not** rewrite `pixel-canon.html` yourself.  
> **Write only under:** `AI_lib/projects/evolution-novel/`.

## User complaint (locked problem statement)

1. Pixel canon page is **not detailed enough**.
2. Clicking many points shows **乱码 / garbage** (mojibake or tofu).
3. Need to **search / integrate more science knowledge** into the page.
4. **You (Fable 5) must first write a detailed workflow + prompts**; then executor implements.

## Observed technical clue (do not ignore)

- File is UTF-8; Chinese string literals in JS are valid Unicode.
- Likely failure mode: **HTML5 Canvas `fillText` with `monospace` / system fonts that lack CJK glyphs** → boxes / garbage on the canvas and sometimes truncated labels. Inspector HTML may be OK while canvas looks “乱码”.
- Second failure mode: path chips / `innerHTML` concatenation without escaping; rare but fix in prompts.
- Fix direction (you may refine): **Canvas draws English/id/symbols only**; **rich Chinese + sources live in HTML inspector / cards**; load a dedicated JSON knowledge pack; use a CJK-capable webfont only for DOM, not for dense canvas glyphs.

## Research already gathered (cite; mark uncertainty)

| Topic | Fact to integrate | Source | Note |
|-------|-------------------|--------|------|
| Hadean base | GSSA ≈ **4567 Ma** (chart often shows 4,567 Ma) | ICS chart / ICS AnnReport 2023; stratigraphy.org | Round for UI; keep ICS version string |
| Archean base | **4031 ± 3 Ma** (Acasta) | ICS changelog 2023 | Replaces informal ~4.0 Ga |
| Cambrian base | **538.8 ± 0.2 Ma** | ICS ChronostratChart 2023/06–09 | |
| Cryogenian | base ~**720 Ma** | ICS changelog | Marinoan end ~635 Ma |
| GOE | atmospheric O₂ foothold ~**2.3–2.4 Ga**; non-monotonic; possible earlier “whiffs” | Lyons, Reinhard, Planavsky 2014 *Nature* https://doi.org/10.1038/nature13068 | Do not invent exact % PAL as dogma |
| Two-domain | Lokiarchaeota / Asgard support eukaryotes **within** Archaea | Spang et al. 2015 *Nature* https://doi.org/10.1038/nature14447 | Keep **parallel** to Woese 3-domain; `confidence: 待确认` |
| Basal metazoan | Porifera vs Ctenophora | domain contested | Always both + 待确认 |

Also use project canon: `evo-novel/canon/*.md`, `references/biology-sites.md`, `references/oa-library.md`.

## Deliverable

Write ONE design file:

`research/fable5-pixel-canon-enrich-design.md`

### Required sections

1. **English Summary** + CN title  
2. **Root-cause analysis of 乱码** + acceptance tests (how executor verifies Chinese displays correctly)  
3. **Information architecture** for a richer page: what panels exist; what each click shows (title / age / mechanism / contested / sources / graph link / novel chapter link)  
4. **Knowledge pack schema** — design `evo-novel/graph/web/data/canon-pack.json` (or equivalent) fields; list **≥25** event/milestone entries and **≥15** tree nodes with bilingual labels + sources (tables OK; no TBD blockers)  
5. **Detailed executor workflow** (numbered steps, file write order, stop conditions)  
6. **Copy-paste prompts** for the executor (and optional image regen) — full prompt text, not outlines:
   - Prompt A: build/update `canon-pack.json` from canon + research table above  
   - Prompt B: rewrite `pixel-canon.html` UX (anti-mojibake + inspector richness)  
   - Prompt C: sync thin updates into `canon/*.md` only where ages/sources need ICS 2023 alignment  
   - Prompt D (optional): GenerateImage prompts for richer plates if needed  
7. **Out of scope** (no chapter prose, no fake fossil photos as real, no inventing clade ages as exact)  
8. **OUTPUT CONTRACT**:

```
[DESIGN_STATUS]
status: COMPLETE | BLOCKED
executor: auto-or-grok
primary_deliverable: research/fable5-pixel-canon-enrich-design.md
implement_files: [...]
acceptance: [...]
[/DESIGN_STATUS]
```

## Non-goals

- Do not implement HTML/JSON yourself.
- Do not claim Anthropocene is ratified.
- Do not pick only two-domain or only three-domain.
