# Design System — EVO Spacetime Book

## Visual theme
Deep-time cartography: molten orange / Archaean teal / Proterozoic rust / Phanerozoic amber on near-black void. Full-bleed map stage; floating minimal HUD; inspector as slide-over panel.

## Color (OKLCH-leaning tokens → hex for static CSS)
| Token | Hex | Role |
|-------|-----|------|
| `--bg` | `#07090d` | void stage |
| `--panel` | `#10161f` | HUD / inspector |
| `--ink` | `#e6e2d6` | primary text |
| `--muted` | `#9aa3b0` | secondary |
| `--accent` | `#c9a04a` | path / focus |
| `--lava` | `#c45a28` | Hadean / CTA |
| `--teal` | `#2f8f8a` | Archaean / links |
| `--event` | `#d94a4a` | event pins |
| `--hub` | `#d9a441` | hub rings |

No purple gradients. No cream paper body.

## Typography
- Display (brand only): Fraunces
- UI / SVG labels: Source Sans 3 + Noto Sans SC
- Mono ids: ui-monospace
- Product scale: fixed rem; display reserved for brand wordmark

## Layout
- `100dvh` grid: thin top chrome → 1fr stage → optional mini rail
- Stage: full viewport SVG; ICS column pinned left (~88–110px); tree+pins pan/zoom in remaining space
- Inspector: 320px drawer overlay (not permanent column on desktop ≥1100px can dock); mobile bottom sheet
- First viewport = brand whisper + map. No card walls.

## Components
- Floating search + fly
- Layer menu collapsed under one “层” control
- Scrub as vertical/edge control tied to ICS
- Novel glyphs: diamond / disk / ring / triangle / hollow
- LOD: labels fade below zoom threshold; dots remain

## Motion
150–280ms ease-out on fly-to; pulse only near-focus events; all suppressed under `prefers-reduced-motion`.
