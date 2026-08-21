---
title: "EVO OneZoom / Earth seams — 引擎接口"
tags: [evolution-novel, onezoom, earth-globe, api]
created: 2026-08-18
updated: 2026-08-18
status: budding
audience: team
source_quality: A
---

# EVO OneZoom × Earth seams

> **English Summary:** Parent page talks to iframes via `window.EvoTree` and `window.EvoEarth`. Do not touch OneZoom midnode or Three.js sphere geometry.
>
> **中文摘要：** 父页只走宿主 API。不改 midnode，不改球体几何。

Product lock: [`fable5-science-first-shell.md`](fable5-science-first-shell.md).

## EvoTree — `vendor/OZtree/local.html`

| Method | What |
|--------|------|
| `flyTo({ ott, pinpoint, name })` | `controller.default_move_to` (`@=ott` / `@name` / raw pinpoint). Buffers until tree loaded. |
| `setTimeCursor(ma)` | Alias of existing `window.setTimeCursor` (geo theme + live edge). |
| `onNodeTap(cb)` | `cb({ sci, ott, ma, isLeaf })` from `openLinkouts`. Also `postMessage` `{type:'evo-tree-tap'}`. |
| `setOzPanel(false)` | Hide `#info-panel`; parent sheet owns taxon copy. |

**Do not change:** completetree topology, midnode memory, projection.

## EvoEarth — `vendor/ancient-earth/earth-globe.html`

| Method | What |
|--------|------|
| `gotoIndex(i)` | Alias of `EarthGlobe.gotoIndex` (period texture + warp). Buffers until data load. |
| `setChrome({ timebar, panel })` | Show/hide `#timebar` and `#panel`. Embed sets both `false`. |
| `onReady(cb)` | Fires after first `boot()` (globe + periods ready). Immediate if already ready. |

**Do not change:** Three.js mesh construction, texture files.

## Host smoke

```js
// after iframe load
tree.contentWindow.EvoTree.setOzPanel(false);
tree.contentWindow.EvoTree.onNodeTap(function (p) { /* p.sci */ });
earth.contentWindow.EvoEarth.setChrome({ timebar: false, panel: false });
earth.contentWindow.EvoEarth.gotoIndex(3);
```

Node contract test: `evo-novel/graph/web/js/evo-seams.test.js`.
