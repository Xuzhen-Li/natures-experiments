---
title: "EVO Spacetime Book — 验收清单"
tags: [evolution-novel, spacetime-book, acceptance, grok]
created: 2026-07-18
updated: 2026-07-18
status: budding
audience: team
source_quality: A
---

# EVO Spacetime Book — 验收（§13）

> **English Summary:** Short gate checklist for `evo-novel/graph/web/book.html` against `fable5-evo-spacetime-book-design.md` §13. No chapter prose changes; `ch001`/`ch002`/`ch005` IDs untouched.

## 打开

```bash
cd evo-novel && python3 -m http.server 8765
# http://127.0.0.1:8765/graph/web/book.html
```

## T1–T7

| ID | 步骤 | 期望 | 结果 |
|----|------|------|------|
| T1 | 打开 book.html（http） | 舞台+HUD，无白屏 | ✅ 2026-07-19 CDP：384 tnodes / 14 bands / sync-embed |
| T2 | 搜索 `LUCA` | 飞行展开，inspector 中文可读 | ✅ → hub-luca；恩基→ch002；Primates→primates |
| T3 | scrub ~2.4 Ga | GOE 钉/事件近焦高亮；更年轻**章钉**灰色 | ✅ pinFut=15/23 treeFut=0 pulse=2（树本体不灰） |
| T4 | 展开 / 缩放 | 子节点可逛 | ✅ visualLod class≈384；窄屏「展开到科」在「更多」内 |
| T5 | 点 hub / ev-goe | 选线或多视角按钮可点 | ✅ ev-goe 多视角 ×2 |
| T6 | 外链 OneZoom | 新标签，本页不跳死 | ✅ `target=_blank` |
| T7 | `prefers-reduced-motion` | 无长动画卡顿（CSS 已禁 pulse） | ✅ CSS gate |
| T8 | ch002 章节链接 | http 200 | ✅ `/chapters/final/ch002-first-famine.md` |
| T9 | HUD 角标重叠 | mass-badge ∥ 读法轨 | ✅ overlap=false |

注：时间过滤只作用于**小说钉/事件钉**（`appeared(t_ga)`）；树分类群保持全亮（用小说支系年龄或 pack-y 灰整树会导致 3.8 Ga 空树）。

## 额外手测

- 搜索 `GOE` / `恩基` / `Primates` 能飞到
- Atlas `index.html` 主 CTA → `book.html`
- `pixel-canon.html` 仅台账，非主秀

## 逻辑自测

```bash
cd evo-novel/graph/web && node js/book-logic.test.js
```

## 禁区（本轮）

- 未改章节正文；未重命名 ch001/ch002/ch005
- 无紫渐变皮肤；无后端
- pixel-canon 未升为主入口
