# Workflow: new-book — 立项建库

- **触发**：项目首次初始化，或 `truth/state.yaml` 不存在。
- **步骤**：
  1. Router 读取 `evo-novel/outline/00-series-outline.md` 确认卷图与章表（仅 Mode C）。
  2. 落地目录骨架，创建空 `truth/*` 与 `bible/bible.md`（薄封装）。
  3. Settler 初始化 `state.yaml`（`next_chapter`、`current_volume`、`pointer`）。
  4. 从现有正文（ch001 蓝图 + 定稿 ch002–ch006）回填 `ledger.md` / `timeline.md` / `foreshadow.md` / `science-claims.md`。
  5. 输出建库报告。
- **停止**：`state.yaml` 写成功且 `truth/*` 四表非空。
- **失败/重试**：canonical 缺失 → 停止并报缺件，不臆造；目录已存在 → 跳过创建，仅回填。
