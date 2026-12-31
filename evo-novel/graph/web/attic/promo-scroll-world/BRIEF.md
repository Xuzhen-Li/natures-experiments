---
title: "EVO scroll-world promo — 3-scene trial brief"
tags: [evolution-novel, scroll-world, promo, landing]
created: 2026-08-12
updated: 2026-08-12
status: seedling
---

# EVO · scroll-world 三场试片 Brief

> **产品**：EVO 生命之树 / 地球史图集（见 [`../../../../../PRODUCT.md`](../../../../../PRODUCT.md)）
> **形态**：宣传落地页试片（**不是** `app.html` 探索器替代品）  
> **引擎**：本目录 `scrub-engine.js`（来自 oso95/scroll-world）

## Brand kit

| 项 | 取值 |
|----|------|
| Name | **EVO** |
| Pitch | 滚过深时：从分子新手村飞进生命之树，再落到地质纪小地球 |
| Personality | deep-time · phylogenetic · novelistic · cartographic |
| Palette | bg `#0e1218` · ink `#e8e4d9` · soft `#9aa3b5` · accents 见下 |
| Anti | 紫 SaaS、假 ICS 色表、像素当真实古地理、声称 NCBI 全覆盖 |

## Art direction

- **风格**：等距立体模型（isometric diorama），暗色博物馆灯光，纸质/木纹展台，克制金色点缀
- **镜头**：每场 outside → dive into interior → connector 无缝接下场（skill 铁律：帧级无缝）
- **文字**：中英短句；勿堆数据表

## 三场（N=3，省预算）

| # | id | Accent | 画面（给 AI 静帧） | 文案 |
|---|-----|--------|-------------------|------|
| 1 | `molecule` | `#6eb5a0` | 玻璃罩里的「分子新手村」：简单分子积木、RNA 丝、显微镜光 | eyebrow: 入口 · title: 从分子开始 · body: 新手村不是关卡列表，是生命叙事的起点 |
| 2 | `tree` | `#c9a04a` | 展厅中央一棵发光分枝生命树（示意谱系，非真实 NCBI）；小径上有章节图钉 | eyebrow: 生命树 · title: 在树上选线 · body: 缩放、平移、点叶开故事——探索器在应用里等你 |
| 3 | `earth` | `#7a9ec9` | 并列小地球：古地理贴图球 + 时间轴色柱剪影；窗外是深时星空 | eyebrow: 地球史 · title: 换一纪，换一颗行星 · body: 大陆漂移与大气光晕随滑轨变化；打开图集继续 |

**Connectors**：`molecule→tree`、`tree→earth`（2 段）

**Finale CTA**（场 3）：
- primary → `../app.html`「打开 EVO」
- secondary → `../timeline.html`「地球史时间轴」

## 预算闸（生成前必过）

本机 **无** `monid` / `higgsfield` CLI（2026-08-12 检查）。  
官方估算：1080p **N=6 ≈ $27** → **N=3 量级约一半或更少** `[待确认，以 CLI 报价为准]`。

在装好 CLI 并充值前：**只保留 brief + HTML 壳**；不调用付费生成。

## 生成后验收

1. 三静帧风格锁定（同一 art direction）
2. SSIM / 目视接缝无「啪」跳帧
3. 桌面滚动丝滑；手机可先不做竖屏链（省钱）
4. CTA 链到真实 `app.html` / `timeline.html`
