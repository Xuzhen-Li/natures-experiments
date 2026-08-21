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
| S-009 | ch003 | 现生原核以二分裂增殖，FtsZ 环引导隔膜 | PASS | OpenStax Biology 2e 10.5 https://openstax.org/books/biology-2e/pages/10-5-prokaryotic-cell-division | S | false | evidence_note: 教材描述环状染色体双向复制、FtsZ 环与隔膜；confidence: high |
| S-010 | ch003 | 古太古代细胞已使用与现生相同的 FtsZ 装置 | 待确认 | 无直接化石酶证据；10.5 只写现生 | B | false | 正文已标 [待确认]；confidence: low |
| S-011 | ch003 | 微生物席化石约 3.5 Ga；最初的席或取能于热液化学；叠层石为矿化席 | PASS | OpenStax Biology 2e 22.1 https://openstax.org/books/biology-2e/pages/22-1-prokaryotic-diversity | S | false | evidence_note: 教材写 fossil evidence starting about 3.5 billion years ago；first mats likely hydrothermal chemicals；confidence: high |
| S-012 | ch003 | 化能无机自养：能量来自无机物、碳来自 CO2 | PASS | OpenStax Biology 2e 22.3 https://openstax.org/books/biology-2e/pages/22-3-prokaryotic-metabolism | S | false | evidence_note: Chemolithoautotrophs obtain energy from inorganic compounds and build molecules from carbon dioxide；confidence: high |
| S-013 | ch003 | 光合约 3 Ga 出现于席内部分类群 | 待确认 | OpenStax 22.1 写 about three billion years ago | B | false | 教材时间尺度，先后细节待确认；confidence: medium |
| S-014 | ch004 | 不产氧光合以 H2S 等为电子供体，不放氧；通常一套光系统 | PASS | OpenStax Microbiology 8.6；Biology 2e 8.3 | S | false | evidence_note: 8.6 区分 oxygenic/anoxygenic 与 H2S 供体；8.3 写从一套到两套的转变；confidence: high |
| S-015 | ch004 | 中太古代席外沿已有不产氧光合 | 待确认 | 22.1 写光合约 3 Ga；本纪 2.8 Ga 为叙事锚点 | B | false | 正文已标待确认；confidence: medium |

## 新主张登记规则（自 Ch.003 起）

- `evidence` 必须写 DOI/权威 URL，或教科书书名 + 章/页；笼统书名和模型记忆不算可核验证据。
- 在 `resolution` 中同时记录忠实的 `evidence_note`（来源实际支持什么）和 `confidence: high|medium|low`。
- 关键机制/数字无证据时 `blocking=true`，不得进入 Writer；非关键争议可登记为 `[待确认]`。
- 禁止编造逐字引文；无法核对原文时只能写「转述」。
