---
title: "Art Pipeline Workflow — 程序像素图工作流 + 提示词"
tags: [evolution-novel, workflow, pixel-art, prompts]
created: 2026-07-20
updated: 2026-07-20
status: budding
audience: team
source_quality: A
---

# Art Pipeline Workflow · 程序像素图工作流

> **English Summary:** Executable workflow + copy-paste prompts to build/maintain EVO web pixel art (periods / events / emblems). Spec: [`../research/fable5-web-art-pipeline-design.md`](../research/fable5-web-art-pipeline-design.md). Trigger: 「重生像素图」/「艺术管线」/「art pipeline」.
>
> **中文摘要：** 可执行工作流 + 可复制提示词；规格见设计文档。触发语：「重生像素图」等。

## 0. Trigger

| 用户说 | 执行 |
|--------|------|
| 重生像素图 / art pipeline / 跑艺术管线 | 本工作流全文 |
| 只重生徽章 | `--only emblems` |
| 艺术验收 | §4 验收 |

## 1. Spec lock（先读）

1. [`research/fable5-web-art-pipeline-design.md`](../research/fable5-web-art-pipeline-design.md)  
2. [`PRODUCT.md`](../PRODUCT.md) Anti-references（非古地理）  
3. 默认：**不做** 阶/世出图、徽章中文一字、AI Phase D  

## 2. Steps（执行者按序）

### Step 1 — 环境

```bash
cd evo-novel/graph/web/data
python3 -c "from PIL import Image; print(Image.__version__)"
```

### Step 2 — 单测（红→绿）

```bash
python3 -m unittest discover -s . -p 'test_art*.py' -v
python3 -m unittest test_gen_pixel_art.py -v   # 兼容旧入口
```

### Step 3 — 生成

```bash
python3 -m art.cli                 # 全量
# 或
python3 -m art.cli --only emblems
python3 gen_pixel_art.py           # thin wrapper → 同 pipeline
```

Researched blurbs/prompts (no full art regen): `art/prompts/researched-prompts.json` → apply with `python3 art/apply_researched_descriptions.py` (see [`research/fable5-researched-art-prompts.md`](../research/fable5-researched-art-prompts.md)).

产出：

- `img/maps/period-*.png` + `map-*.png`  
- `img/events/ev-*.png`  
- `img/emblems/*.png` + `_contact-sheet.png`  
- 镜像 `evo-novel/art/{maps,events,emblems}/`  
- 更新 `network-pack.{json,js}`（`meta.art` / `maps` / `event.art` / `node.thumb`）  

### Step 4 — 缓存与静态服

```bash
# bump explore.html cache query when art major changes
# from repo root:
# python3 serve_evo.py --port 8790
# http://127.0.0.1:8790/evo-novel/graph/web/explore.html
# http://127.0.0.1:8790/evo-novel/graph/web/img/emblems/_contact-sheet.png
# retired 2026-08-21: attic/app.html was the old art host
```

### Step 5 — 手测清单

- [ ] scrub 寒武→侏罗→第四纪，stamp/主图变  
- [ ] 点 moon-impact，大气层 = 事件图且不闪回 eon  
- [ ] 树放大后徽章有三字母码，同 clade 颜色不同  
- [ ] contact sheet 无整行同色同形  

### Step 6 — 文档

- 更新设计文 `status` / `updated`  
- `graph/web/README.md` 重建命令指向 `python3 -m art.cli`  

## 3. Module map

| Path | Role |
|------|------|
| `data/art/__init__.py` | `ART_VER` |
| `data/art/primitives.py` | 像素原语 / 字体 / seed |
| `data/art/sprites.py` | 生物剪影 |
| `data/art/motifs_period.py` | 纪 / 宙场景 |
| `data/art/motifs_event.py` | 事件 vignette |
| `data/art/motifs_emblem.py` | 徽章 |
| `data/art/pipeline.py` | IO + pack patch |
| `data/art/cli.py` | CLI |
| `data/gen_pixel_art.py` | 兼容入口 |

## 4. Acceptance (AT)

见设计 §6。最低：

```bash
python3 - <<'PY'
import json
from pathlib import Path
web = Path('evo-novel/graph/web')
pack = json.loads((web/'data/network-pack.json').read_text())
assert pack['meta']['art']['emblems'] == len(pack['tree_nodes'])
assert all(Path(web/n['thumb']).exists() for n in pack['tree_nodes'])
assert all(Path(web/e['art']).exists() for e in pack['events'] if e.get('art'))
print('AT-pack OK', pack['meta']['art'])
PY
```

## 5. Copy-paste prompts

### Prompt A — 全量执行（给 Agent）

```
按 evolution-novel/workflows/art-pipeline.md 与 research/fable5-web-art-pipeline-design.md
执行 Phase A→C：
1) 确保 data/art/ 模块齐全；gen_pixel_art.py 为 thin wrapper
2) 跑 unittest（test_art*.py + test_gen_pixel_art.py）
3) python3 -m art.cli 重生 22 纪 + 全部事件 + 883 徽章并 patch network-pack
4) bump explore.html cache query if art major changes
5) 内置浏览器验收 #earth / #tree / _contact-sheet.png
只写 evolution-novel/。不要 AI 出图。不要阶/世出图。
完成后用中英双语汇报 AT 结果与打开 URL。
```

### Prompt B — 只修徽章可区分性

```
只跑艺术管线徽章层：
- 读 research/fable5-web-art-pipeline-design.md §3.3
- 修 emblem_kind 陷阱（细菌≠真菌，plantae≠ant）
- python3 -m art.cli --only emblems
- 更新 contact sheet；unittest 含 AT-emblem-diff / AT-kind-trap
内置浏览器打开 _contact-sheet.png 验收。
```

### Prompt C — 只修地球史接线

```
只修地球史艺术接线（不重生全部图）：
- earth-viewer：selected 事件 art > period > eon
- scrub 用 periodAt(ga) 切 period-*.png
- 点事件后 redraw 不得盖掉 vignette
- bump ?v=；内置浏览器 #earth 手测 moon-impact + 侏罗纪
```

### Prompt D — 新增一纪主题

```
在 data/art/motifs_period.py 的 PERIOD_THEME 为 id=<PERIOD_ID> 补主题卡
（sky/ground/landmark/cast/stamp），然后：
python3 -m art.cli --only periods
勿改徽章逻辑。验收：stamp 与主生物可见。
```

## 6. Done criteria

- [ ] `python3 -m art.cli` 退出码 0  
- [ ] AT-pack / unittest 绿  
- [ ] 设计文标注 implemented（非 design-only）  
- [ ] 用户可用内置浏览器看到变化  
