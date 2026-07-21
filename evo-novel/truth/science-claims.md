# Science Claims — 科学主张台账

| claim_id | chapter_id | claim | status | evidence | level | blocking | resolution |
|----------|------------|-------|--------|----------|-------|----------|------------|
| S-001 | ch005 | 产氧光合改变大气 O₂ | PASS | F&H; Kasting 1993 Science（章末注释） | A | false | 定稿注释已引用 |
| S-002 | ch005 | 有氧呼吸相对无氧产能数量级优势 | PASS | Lane & Martin 2010 Nature（章末注释） | A | false | 定稿注释已引用 |
| S-003 | ch005 | 线粒体内共生起源 | PASS | Margulis 1970（章末注释） | A | false | 定稿注释已引用 |
| S-004 | ch001 | Miller-Urey → 氨基酸 | PASS | Miller-Urey 1952；蓝图陈述 | A | false | 蓝图阶段 |
| S-005 | ch001 | RNA 世界为早期生命候选 | 待确认 | 假说主流但非定论 | B | false | 注释须诚实标注假说性 |
| S-006 | ch002 | 化能自养严格早于产氧光合 | 待确认 | 领域常见叙述，先后有争议 | B | false | ch002 注释已标 [待确认] |
| S-007 | ch002 | 原始汤有机物会被指数繁殖耗尽 | PASS | Oparin/Haldane; F&H Ch.3 | A | false | ch002 定稿 |
| S-008 | ch002 | 碱性热液喷口质子梯度可驱动原始产能 | PASS | Lane & Martin 2010 Nature | A | false | ch002 定稿 |

## 新主张登记规则（自 Ch.003 起）

- `evidence` 必须写 DOI/权威 URL，或教科书书名 + 章/页；笼统书名和模型记忆不算可核验证据。
- 在 `resolution` 中同时记录忠实的 `evidence_note`（来源实际支持什么）和 `confidence: high|medium|low`。
- 关键机制/数字无证据时 `blocking=true`，不得进入 Writer；非关键争议可登记为 `[待确认]`。
- 禁止编造逐字引文；无法核对原文时只能写「转述」。
