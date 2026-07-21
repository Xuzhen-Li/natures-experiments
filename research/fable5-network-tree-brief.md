# Fable 5 Design Brief — EVO Phylogenetic Network Novel

> **Audience:** Claude Fable 5 (design-only). Output ONE implementable design document.
> **Executor:** Auto implements after human review. Do not write full chapter prose.

## Your job

Write a single complete design doc at:

`/Users/lixuzhen/Desktop/script/AI_lib/projects/evolution-novel/research/fable5-network-tree-design.md`

Status must be `COMPLETE` (no TBD placeholders).

## Vision (user intent — design this)

Transform EVO from a **single linear 1000-chapter serial** into a **网状结构 (network / mesh) novel**:

1. **Reader choice:** After finishing a node, the reader can pick a branch and continue along that line.
2. **Newbie village = molecular stage:** RNA world / first cells / HGT / early metabolism = tutorial zone (低门槛、教学选择、短弧).
3. **Navigation = phylogenetic tree:** Progress roughly follows a **系统发育树** (clade splits). Going “down” = deeper into a lineage; lateral edges = gene transfer, endosymbiosis, coevolution, convergent evolution.
4. **Each branch = different POV / RPG-script feel:** Named species/individual POV; 角色扮演感 — like choosing a “class” or “lineage guild” and living its trade-offs.
5. **Interconnected:** Branches share events (mass extinctions, GOE, snowball Earth), items/traits (mitochondria, Hox, eyes), and foreshadow that pays off across clades. Same geologic event can be experienced from multiple POVs.

## Locked constraints (do not reopen)

1. Keep science-popularization depth + dual gates (ScienceQA + craft). Unknown → `[待确认]`.
2. Runtime remains **Cursor-native Markdown** skill pack for writing pipeline; **reader-facing network** may be Markdown + simple index/graph files (Mermaid / JSON / YAML). No heavy web app required in v1 — but design the **data model** so a later web reader can plug in.
3. Existing assets stay: `outline/00-series-outline.md` (~1000章), `final/ch002`, `final/ch005`, agent pipeline. **Reinterpret** linear chapters as nodes on the tree; do not throw away the outline — map it.
4. Mode C hybrid POV remains; “player” is the reader choosing clade, not a time-traveling human insert.
5. Write only under `evolution-novel/`.
6. Cite F&H chapter coverage where relevant; mark speculative branches `[推测]`.

## Mandatory reads

| Path | Why |
|------|-----|
| `evo-novel/outline/00-series-outline.md` | Existing 1000-ch map to remesh |
| `evo-novel/00-master-plan.md` | Volume / recipe |
| `evo-novel/world/evolution-as-system.md` | System rules |
| `evo-novel/arcs/story-arcs.md` | Unit story + extinction beats |
| `evo-novel/characters/species-archetypes.md` | Strategy “classes” |
| `evo-novel/chapters/final/ch002-first-famine.md` | Voice sample |
| `evo-novel/chapters/final/ch005-goe.md` | Multi-POV sample |
| `research/fable5-workflow-design.md` | Existing agent pipeline — extend, don’t replace blindly |
| `research/sources.md` | Prior art |
| `AGENTS.md` | Current iron rules |

## Required sections in the design doc

1. **English Summary** + CN title
2. **Product metaphor:** 新手村 / 分支选线 / 系统发育导航 / RPG 剧本感 — clear UX for readers
3. **Graph data model:** node types, edge types (speciation, HGT, endosymbiosis, coevolution, shared-event), IDs, frontmatter schema for chapter files
4. **Tree topology (v1):** at least molecular tutorial + major clade trunks (Bacteria, Archaea, Eukarya → plants / fungi / animals → key subclades). Show Mermaid diagram of the hub
5. **How linear ~1000 outline remaps** onto graph nodes (mapping table strategy; not every chapter rewritten in the design — give algorithm + examples for vol1–3)
6. **Cross-branch links:** shared-event chapters, “同场不同视角”, trait inheritance edges
7. **Reader UX (Markdown v1):** folder layout, `START.md` / clade hubs, choice blocks at chapter end, backtracking rules
8. **Writer/agent pipeline changes:** which roles/workflows to add (e.g. BranchPlanner, GraphSettler, LinkQA); OUTPUT CONTRACTs for new roles; how `next-chapter` becomes `next-node` on a chosen branch
9. **Science constraints on the tree:** when a split is scientifically contested → `[待确认]` edge; do not invent clades
10. **RPG layer (light):** “build” = trait loadout / trade-offs per lineage; avoid game UI bloat — narrative stats only if they serve story
11. **Worked example:** Molecular newbie village → first branching choice (e.g. stay chemotroph vs invent photosynthesis) → two short sample choice cards + one shared GOE event seen from two clades
12. **Operator checklist for Auto:** files to create in order after approval
13. **Migration plan:** how ch002/ch005 become nodes without renaming chaos

## OUTPUT CONTRACT

End with:

```
[DESIGN_STATUS]
status: COMPLETE | INCOMPLETE
has_graph_model: yes | no
has_mermaid_hub: yes | no
has_remap_strategy: yes | no
has_agent_delta: yes | no
has_worked_example: yes | no
has_operator_checklist: yes | no
[/DESIGN_STATUS]
```

Status must be `COMPLETE`.

## Out of scope

- Implementing the graph files yourself beyond the design doc
- Full 1000-node content rewrite
- Building a web/game engine
- Daily chapter writing
