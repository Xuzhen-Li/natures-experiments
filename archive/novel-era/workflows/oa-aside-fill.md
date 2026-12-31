---
title: "OA aside fill — 从公版/OA 书拆场面补旁白"
tags: [evolution-novel, workflow, aside, oa]
created: 2026-08-20
updated: 2026-08-20
status: budding
---

# OA aside fill

> **English Summary:** Split public-domain / OA evolution books into short explorer asides (scene from the book, science from modern sources). Do not paste whole books into `index.json`.
>
> 触发：「拆书补旁白」

## 0. Trigger

| 用户说 | 执行 |
|--------|------|
| 拆书补旁白 | 本工作流 |
| 挂章节到探索页 | 仍走 [`evo-novel/graph/remap/chapter-attach.md`](../evo-novel/graph/remap/chapter-attach.md) |

长章（2500–3000 字）走 [`next-chapter.md`](next-chapter.md)。探索 sheet 只用短旁白。

## 1. Rules

- **书出场面，教材出科学。** Darwin 1859 / Beagle 只提供场景与声线，不当现代系统发育或年代事实。
- 科学主张：[`references/oa-library.md`](../../../references/oa-library.md)、[`references/biology-sites.md`](../../../references/biology-sites.md)（OpenStax、Understanding Evolution、ICS）。商业教材只对照、不镜像。
- 禁止整书粘进节点。公版短句可引用并归因。
- 未知标 `[待确认]`。禁止假 DOI。
- 一批一书；第一波只用磁盘上已有 Gutenberg 文本。

## 2. Card → file → hook

Each scene:

```
period_id: neogene
scientific_name: Cnidaria
source_book: darwin-voyage-of-beagle.txt (CHAPTER XX Keeling)
modern_claim: + URL
pov: named species
```

Then:

1. Write `evo-novel/graph/asides/<id>.md`（约 800–1500 字）。frontmatter：`source_book`、`period_id`、`scientific_name`。
2. Add a node to [`evo-novel/graph/index.json`](../evo-novel/graph/index.json)：`kind: aside`，`path: asides/<id>.md`，`status: draft` until you choose to promote.
3. `python3 evo-novel/graph/web/data/resolve_story_otts.py` → `ott` / `oz_pinpoint`，失败则 `unresolved` + 原因。
4. New scientific names only: [`../../../workflows/taxon-intro-fill.md`](../../../workflows/taxon-intro-fill.md).
5. Check: `node evo-novel/graph/web/js/explore-shell.test.js` and `python3 -m unittest evo-novel.graph.web.data.test_index_tree_hooks`.

## 3. Aside template

```markdown
---
title: …
source_book: references/oa-books/…
period_id: …
scientific_name: …
---

（POV 场面）

## 注释

- 场面改写自 …（Gutenberg / OpenStax 归因）
- 现代主张：… URL
```

## 4. Do not

- Dump Gutenberg into a node.
- Write 1859 phylogeny into `earth_state.json`.
- Batch-load the ~1000-chapter outline.
