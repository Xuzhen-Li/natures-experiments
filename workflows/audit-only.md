# Workflow: audit-only — 只审不写

- **触发**：人工「审查/质量检查」；或 next-chapter 前健康检查。
- **步骤**：
  1. 指定范围（单章 / 全卷 / 全库）。
  2. ScienceQA + Reviewer + de-AI 三门禁只读跑一遍，输出 `[AUDIT_REPORT]`。
  3. 对 FAIL 项生成修复工单（不改正文）。
- **停止**：报告产出；科学工单入 `science-claims.md`。
- **失败/重试**：文件读不到 → 标 `SKIPPED:<path>`，不中断整体审计。
