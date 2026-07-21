# Workflow: next-chapter — 主循环（每日跑一章）

- **触发**：Auto 每日循环；或人工说「写下一章」。
- **铁律**：进 `final/` 需 ScienceQA ∈ {PASS, PASS_WITH_PENDING} ∧ Reviewer ∈ {PASS, PASS_WITH_NOTES}。

## 步骤（角色接力）

1. **Router** 读 `state.yaml` → `[ROUTE]`
2. **Planner** → `[PLAN]`；每条关键科学主张绑定 DOI/权威 URL/教科书章页。证据不足则 `research_status: BLOCKED`，停止并补研究
3. **Composer** → `[COMPOSER_PACK]`；缺证据则 `[COMPOSER_BLOCKED]`，不得调用 Writer
4. **Writer** → `chapters/drafts/chNNN-*.md` + `[DRAFT_META]`
5. **ScienceQA** → `[SCIENCE_REPORT]`
6. **Reviewer** → `[CRAFT_REPORT]`
7. **Polisher** → 改写 draft + `[POLISH_REPORT]`
8. 门禁判定：双 PASS → 步骤 9；否则 Science FAIL 回修 / Craft FAIL 重写指定段（最多 2 轮）
9. **Settler** → 移入 `final/`，更新 `truth/*` + `state.yaml`，`[SETTLE_REPORT]`

## 停止

draft 进入 `final/`，`next_chapter` +1，truth 五表已更新。

## 失败/重试

研究未就绪 → 不创建 draft，`blocked=true`，记录缺失来源后结束。仍 FAIL → 章留 `drafts/`，`blocked=true`，结束当日循环。非关键争议项无法确证 → 允许 PASS_WITH_PENDING（注释须标 `[待确认]`）；关键机制/数字无证据 → FAIL。
