---
title: "Explore audit — 探索页审核门禁"
tags: [evolution-novel, workflow, explore, qa]
created: 2026-08-20
updated: 2026-08-20
status: budding
---

# Explore audit

> **English Summary:** One command gates the live explorer. FAIL blocks; WARN is leftover Wave B copy. Do not pad intros from memory.
>
> 触发：「审核探索页」

```bash
python3 evo-novel/graph/web/data/audit_explore.py
```

| 级 | 含义 |
|----|------|
| FAIL | 壳锁破了、Wave A 未接地、27 纪/贴图/厚导语缺、单测红 |
| WARN | 其余介绍仍短；只走 [`taxon-intro-fill.md`](taxon-intro-fill.md)，禁止用通识注水 |

PASS 仍可有 WARN。Wave B 未补完不是产品事故。
