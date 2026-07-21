---
title: "EVO Art Placement Rules — 摆放与反幻觉红线"
tags: [evolution-novel, art, placement, anti-hallucination]
created: 2026-07-17
updated: 2026-07-17
status: budding
audience: team
source_quality: A
---

# Placement & Anti-hallucination — 摆放与红线

> **English Summary:** Max 2 images per chapter; captions mandatory; AI images must never masquerade as real fossils/specimens.

## Placement

| Node kind | Placement |
|-----------|-----------|
| `story` | Top: 1 organism **or** era plate; optional 1 process inline |
| `tutorial` | 1 process diagram preferred |
| `event` / `hub` | Top: era plate or compass glyph |
| 3D / 2D map | map glyph only |

- ≤ **2** images per chapter — never drown prose
- Every image: `alt` + source + license
- AI extras: artist's impression label (see [sources.md](sources.md))

## Must not (red lines)

1. AI images **never** presented as real fossil photos, real specimens, or evidence-grade restorations of a specific known species.
2. Do not invent a "known body plan" for taxa with uncertain morphology — mark `[待确认]` or use neutral silhouette.
3. Do not strip attribution from CC BY-NC-SA works; do not commercial-overreach.
4. Contested morphologies (e.g. Ediacaran affinities) must match canon `[待确认]` wording.

## Manifest

Register every slot in [art-manifest.json](art-manifest.json) before shipping binaries. This phase leaves `file: null` empty slots only.
