# Ralph memory

## Decisions

- Emblematic genus scaffold (1–2 / family), not NCBI dump.
- New shell `network.html`; keep `book.html` until cutover.
- Separate localStorage key `evo-net-state`.
- Sync-embed first paint (Glass blank lesson).
- Do not dim taxa from novel `cladeAge`.

## Pitfalls

- Serving from `graph/` alone → chapter 404; serve `evo-novel/`.
- `layers.tree=false` in localStorage → blank stage; coerce product layers.
- Canvas + Chinese fonts → tofu; use SVG/HTML text.
