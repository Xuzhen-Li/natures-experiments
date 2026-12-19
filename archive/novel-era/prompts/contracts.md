# OUTPUT CONTRACT 样板汇总

所有机读区块用 `[TAG] ... [/TAG]`，键值 `key: value`，列表 `- `。

## 标签一览

| 标签 | 产出角色 |
|------|----------|
| `[ROUTE]` | Router |
| `[PLAN]` | Planner |
| `[COMPOSER_PACK]` | Composer |
| `[DRAFT_META]` | Writer |
| `[SCIENCE_REPORT]` | ScienceQA |
| `[CRAFT_REPORT]` | Reviewer |
| `[POLISH_REPORT]` | Polisher |
| `[SETTLE_REPORT]` | Settler |
| `[AUDIT_REPORT]` | audit-only 合并 |

完整字段定义见各 `agents/*.md` 与 `research/fable5-workflow-design.md` §4。
