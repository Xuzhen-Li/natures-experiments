# Fable 5 Design Brief — EVO Workflow Spec

> **Audience:** Claude Fable 5 (design-only). Output ONE implementable design document.
> **Executor:** Auto model will materialize files from your design. Do not invent a Python engine.

## Your job

Write a single file at:

`projects/evolution-novel/research/fable5-workflow-design.md`

That file must be complete and implementable (no TBD / TODO placeholders). Auto will copy prompts into `AGENTS.md`, `workflows/`, `agents/`, `prompts/`, and `evo-novel/truth/*` exactly from your spec.

## Locked decisions (do not reopen)

1. **Runtime:** Cursor-native Markdown skill pack. No Python novel engine in v1.
2. **Protagonist:** Mode **C hybrid** — multi-species POV with named individuals per arc (matches ch001 安努/基什/图拉). Mode A observer only as optional framing, not primary.
3. **Chapter recipe:** 科学概念(~100字) → 故事(~2500字) → 钩子+科学注释(~100字). Target 2500–3000字/章.
4. **Model split:** You design; Auto executes daily writing loop. Writer role prompts are for Auto, not for Fable 5 at runtime.
5. **Science gate:** No `final/` chapter without ScienceQA PASS or explicit human override. Unknown science → `[待确认]`.
6. **v1 success:** Pipeline can produce Ch.002 with PASS gates — not full Vol.1.
7. **Canonical bodies:** Do not duplicate existing world/arcs/characters prose; truth/bible thin-wrap with relative links.
8. **Write only under** `AI_lib/projects/evolution-novel/`.

## Context you must read before designing

| Path | Why |
|------|-----|
| `research/sources.md` | What to borrow/skip |
| `evo-novel/00-master-plan.md` | Volume map + chapter recipe |
| `evo-novel/world/evolution-as-system.md` | System mechanics |
| `evo-novel/arcs/story-arcs.md` | Unit story template |
| `evo-novel/chapters/final/ch005-goe.md` | Actual draft voice (GOE / 安努；原 ch001-hadean) |
| `evo-novel/chapters/chapter-001-blueprint.md` | Blueprint mismatch (Hadean/RNA) — reconcile |
| `analysis/universal-writing-rules.md` | Craft gates |
| `00-strategy.md` | Learning/publish goals |
| `README.md` | Current project entry |

## Required sections in `fable5-workflow-design.md`

1. **English Summary** (short) + CN title
2. **Target directory tree** + **migration map** from current files (keep `world/`, `arcs/`, `characters/`, `notes/`, `analysis/`; add agent layer)
3. **4–5 workflows** with: trigger, step order, stop conditions, fail/retry
   - Suggested: `new-book`, `takeover`, `next-chapter`, `audit-only`, `science-fix`
4. **Full prompt text** for each role + **OUTPUT CONTRACT** (machine-parseable blocks):
   - Router, Planner, Composer, Writer, ScienceQA, Reviewer, Polisher, Settler
   - Prompts may be CN-primary (网文); user-facing headers bilingual where useful
5. **Truth schema** field definitions:
   - `ledger.md`, `foreshadow.md`, `timeline.md`, `science-claims.md`, `state.yaml`
6. **Quality gates** — science / craft / de-AI — PASS/FAIL criteria
7. **ch001 reconcile recommendation** (blueprint = 冥古宙 vs draft = 大氧化)
8. **Worked example** for Chapter 002: mock Composer pack + Writer brief (content, not empty shells)
9. **Operator checklist for Auto** — exact file write order to implement the pack

## OUTPUT CONTRACT for your design doc

End the design doc with:

```
[DESIGN_STATUS]
status: COMPLETE | INCOMPLETE
files_specified: <count>
workflows_specified: <count>
roles_with_full_prompts: <count>
has_ch002_example: yes | no
has_operator_checklist: yes | no
[/DESIGN_STATUS]
```

If anything is incomplete, fix it before finishing. Status must be `COMPLETE`.

## Out of scope

- Writing Ch.002 prose yourself
- Publishing automation
- Cloning upstream novel engines
- Figure/image generation
