# Workflow: science-fix — 科学修复

- **触发**：`science-claims.md` 有 `status: 待确认` 或 `FAIL`；或人工「修科学」。
- **步骤**：
  1. Router 取一条待修主张。
  2. ScienceQA 核实（教科书 + 可信外部源）：确证 / 证伪 / 仍未知。
  3. 若涉正文：Composer 最小改写包 → Writer 局部改 → Polisher 收口。
  4. Settler 更新 `science-claims.md` 与 `ledger.md`。
- **停止**：该主张变为 `PASS` 或明确保留 `待确认`（附理由）。
- **失败/重试**：证据冲突 → 保留 `待确认`；禁止把通识伪装成某论文事实。
