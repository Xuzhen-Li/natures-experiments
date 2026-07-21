# Workflow: new-book — 立项建库

- **触发**：项目首次初始化，或 `truth/state.yaml` 不存在。
- **步骤**：
  1. Router 读取 `evo-novel/00-master-plan.md` 确认卷图与配方。
  2. 落地目录骨架，创建空 `truth/*` 与 `bible/bible.md`（薄封装）。
  3. Settler 初始化 `state.yaml`（`next_chapter`、`current_volume`、`pointer`）。
  4. 从现有正文（blueprint + 迁移的 GOE 定稿）回填 `ledger.md` / `timeline.md` / `foreshadow.md` / `science-claims.md`。
  5. 输出建库报告。
- **停止**：`state.yaml` 写成功且 `truth/*` 四表非空。
- **失败/重试**：canonical 缺失 → 停止并报缺件，不臆造；目录已存在 → 跳过创建，仅回填。
