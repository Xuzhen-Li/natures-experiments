---
title: "EVO Deeptime Unify — 废弃 PoE/ICS 顶栏，探索生命史为唯一科学页"
tags: [evolution-novel, design, deeptime, onezoom, product]
created: 2026-07-23
updated: 2026-07-23
status: budding
audience: team
source_quality: A
---

# EVO Deeptime Unify Design

> **English Summary:** Product decision (2026-07-23): drop self-built PoE 883 tree and ICS pixel-earth as primary explorers. Sole science surface = `#deeptime` (OneZoom × Ancient Earth globe × shared timeline). Keep `#home` dual portal and `#story` novel reader. Legacy hashes soft-redirect; PoE/ICS code retained on disk as legacy until explicit delete.
>
> **中文摘要：** 废弃自家 PoE 生命树与 ICS 地球史作为产品入口；科学探索只保留 `#deeptime`。双入口首页与读故事保留。旧 hash 软跳；代码暂留 legacy。

## 1. Decision

用户确认（2026-07-23）：「我们之前自己做的 poe 和地球史不要了」+ 「按这个走」。

| Keep | Drop from product UI |
|------|----------------------|
| `#home` dual portal | `#tree` PoE 883 |
| `#story` + `index.json` reader | `#earth` ICS + pixel planet |
| `#deeptime` → `timeline.html` | `#overview` PoE\|ICS split |

**Not in scope:** porting ICS column or PoE emblems into deeptime. Story pins stay in `#story`; CTA may open `#deeptime`.

## 2. Phases

| Phase | Work | Done when |
|-------|------|-----------|
| **U1** (this ship) | Nav = Home / Story / Deeptime only; soft-redirect `#tree|#earth|#overview` → `#deeptime`; story CTA no longer opens PoE; docs | Old science tabs gone from bar |
| **U2** | Optional: lazy-stop loading poe/earth scripts on cold start; `?legacy=1` escape | Faster home paint |
| **U3** | Delete or archive `poe-*.js` / `earth-viewer.js` / overview DOM after confirm | Disk cleanup |

## 3. Redirect rule

`setView(name)`：若 `name ∈ {tree, earth, overview}` → `deeptime`（除非 `?legacy=1` 且仍保留 DOM 时才进旧视图——U1 不实现 legacy 开关，直接跳 deeptime）。

## 4. Files

- Modify: `evo-novel/graph/web/app.html`, `js/app-shell.js`, `js/app-shell.test.js`, `css/app.css` (home foot), `README.md`, `AGENTS.md`, `product-plan.html` — **retired 2026-08-21 → [`../../evo-novel/graph/web/attic/`](../../evo-novel/graph/web/attic/)**; live page is `explore.html`
- Design: this file
- Workflow touch: `workflows/earth-globe.md` note U1

## 5. Acceptance

- [ ] Top nav has exactly three product entries: 首页 / 读故事 / 探索生命史
- [x] `#tree`, `#earth`, `#overview` land on deeptime iframe
- [x] Story page has no “打开 PoE 生命树”
- [x] `node js/app-shell.test.js` passes
- [x] AGENTS + web README match

**U1 shipped 2026-07-23:** nav trimmed; PoE/ICS DOM+scripts removed from cold start; js/css/data files remain on disk as legacy.
