# Workflow: takeover — 接管已有草稿

- **触发**：库已存在但有历史章节未纳入 truth 层。
- **步骤**：
  1. Router 扫描 `chapters/` 与 `truth/state.yaml`。
  2. 对每篇既有章节跑 audit-only：命名 POV、科学主张、伏笔、时间锚点。
  3. Settler 并入 `ledger.md` / `foreshadow.md` / `timeline.md` / `science-claims.md`，推进 `state.yaml.next_chapter`。
  4. `[待确认]` 写入 `science-claims.md` 待办队列。
- **停止**：所有既有章节都在 `ledger.md` 有条目，且游标一致。
- **失败/重试**：解析冲突 → 记入 `state.yaml.conflicts[]`，等人工裁决，不自动覆盖。
