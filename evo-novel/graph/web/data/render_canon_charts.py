#!/usr/bin/env python3
"""Bake data-driven pixel charts from canon-pack.json → web/img/.

Replaces stale AI posters with charts that match live counts.
ASCII / Latin labels only on bitmap (avoid CJK tofu in PIL default fonts).
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
PACK = ROOT / "canon-pack.json"
IMG = ROOT.parent / "img"
ART = Path(__file__).resolve().parents[3] / "art" / "plates"

W, H = 1024, 1024
BG = (12, 15, 20)
PANEL = (20, 26, 34)
TEXT = (231, 226, 214)
MUTED = (139, 147, 160)
AMBER = (201, 160, 74)
TEAL = (47, 143, 138)
LEAF = (90, 154, 74)
RUST = (163, 75, 58)
EVENT = (217, 74, 74)


def load():
    return json.loads(PACK.read_text(encoding="utf-8"))


def px(draw, box, color, step=4):
    x0, y0, x1, y1 = box
    for y in range(y0, y1, step):
        for x in range(x0, x1, step):
            draw.rectangle([x, y, min(x + step - 1, x1), min(y + step - 1, y1)], fill=color)


def label(draw, xy, text, fill=TEXT):
    draw.text(xy, str(text), fill=fill)


def load_font(size: int):
    from PIL import ImageFont
    for path in (
        "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


FONT_SM = None
FONT_MD = None
FONT_LG = None


def chart_stats(pack: dict) -> Image.Image:
    global FONT_SM, FONT_MD, FONT_LG
    FONT_SM = FONT_SM or load_font(18)
    FONT_MD = FONT_MD or load_font(22)
    FONT_LG = FONT_LG or load_font(64)

    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    c = pack["meta"].get("counts", {})
    d.text((40, 36), "EVO CANON PACK  v" + str(pack["meta"].get("version", "")), fill=AMBER, font=FONT_MD)
    d.text((40, 70), "periods / events / tree  (data-driven)", fill=MUTED, font=FONT_SM)

    cards = [
        ("PERIODS", c.get("periods", len(pack["periods"])), TEAL),
        ("EVENTS", c.get("events", len(pack["events"])), EVENT),
        ("TREE", c.get("tree_nodes", len(pack["tree_nodes"])), LEAF),
        ("EDGES", c.get("tree_edges", len(pack.get("edges", []))), AMBER),
    ]
    for i, (name, n, col) in enumerate(cards):
        x = 40 + (i % 2) * 480
        y = 120 + (i // 2) * 190
        px(d, (x, y, x + 440, y + 160), PANEL)
        d.rectangle([x, y, x + 439, y + 159], outline=col, width=2)
        d.text((x + 24, y + 22), name, fill=MUTED, font=FONT_SM)
        d.text((x + 24, y + 60), str(n), fill=col, font=FONT_LG)

    ranks = Counter(n.get("rank") for n in pack["tree_nodes"])
    top = ranks.most_common(12)
    d.text((40, 530), "TREE RANKS (top by count)", fill=MUTED, font=FONT_SM)
    maxv = max(v for _, v in top) if top else 1
    for i, (rk, v) in enumerate(top):
        y = 560 + i * 34
        bw = int(700 * v / maxv)
        px(d, (220, y, 220 + bw, y + 22), LEAF if i % 2 == 0 else TEAL)
        d.text((40, y + 2), str(rk), fill=TEXT, font=FONT_SM)
        d.text((940, y + 2), str(v), fill=AMBER, font=FONT_SM)

    d.text((40, 990), "Source: canon-pack.json  |  not a fossil photo", fill=MUTED, font=FONT_SM)
    return im


def chart_strata(pack: dict) -> Image.Image:
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    label(d, (40, 30), "DEEP-TIME STRATA  (ICS eons + period density)", AMBER)
    label(d, (40, 52), "split scale: Precambrian 55% / Phanerozoic 45%", MUTED)
    eons = pack.get("eons", [])
    # Linear Ga map crushes Paleozoic–Cenozoic into ~12% height → unreadable pile-up.
    top, bot, x0, x1 = 80, 920, 80, 280
    split = top + int((bot - top) * 0.55)  # Ga=0.5388 boundary
    PC_TOP_GA, PC_BOT_GA = 4.567, 0.5388
    PH_TOP_GA, PH_BOT_GA = 0.5388, 0.0

    def y_of(ga: float) -> int:
        ga = max(PH_BOT_GA, min(PC_TOP_GA, float(ga)))
        if ga >= PC_BOT_GA:
            # Precambrian band (older = higher on chart... wait: NOW at top in ICS UI,
            # but this poster historically put older at top. Keep older-at-top for poster.)
            t = (PC_TOP_GA - ga) / (PC_TOP_GA - PC_BOT_GA)
            return int(top + t * (split - top))
        t = (PC_BOT_GA - ga) / (PC_BOT_GA - PH_BOT_GA)
        return int(split + t * (bot - split))

    for e in eons:
        y1, y0 = y_of(e["from"]), y_of(e["to"])
        col = e.get("color", "#888")
        if col.startswith("#") and len(col) == 7:
            rgb = tuple(int(col[i : i + 2], 16) for i in (1, 3, 5))
        else:
            rgb = TEAL
        ya, yb = min(y0, y1), max(y0, y1)
        if yb - ya < 14:
            yb = ya + 14
        px(d, (x0, ya, x1, yb), rgb)
        mid = (ya + yb) // 2
        lab = e.get("label_en") or e["id"]
        label(d, (x1 + 16, mid - 6), lab[:18], TEXT)

    # divider marker at Cambrian base
    d.line([(x0 - 8, split), (x1 + 120, split)], fill=AMBER, width=2)
    label(d, (x1 + 16, split - 14), "Cambrian base 538.8 Ma", AMBER)

    # period base ticks (density)
    label(d, (520, 80), "PERIOD / STAGE BASES", MUTED)
    periods = sorted(pack["periods"], key=lambda p: -(p.get("base_ma") or 0))
    bins = Counter()
    for p in periods:
        ma = p.get("base_ma")
        if ma is None:
            continue
        if ma > 1000:
            bins[int(ma // 500) * 500] += 1
        else:
            bins[int(ma // 50) * 50] += 1
    items = sorted(bins.items(), reverse=True)[:22]
    maxv = max(v for _, v in items) if items else 1
    for i, (ma, v) in enumerate(items):
        y = 120 + i * 34
        bw = int(360 * v / maxv)
        px(d, (620, y, 620 + bw, y + 18), RUST if ma > 540 else AMBER)
        label(d, (520, y + 1), f"{ma:>5} Ma  n={v}", MUTED)

    label(d, (40, 990), f"n_periods={len(pack['periods'])}  ICS chart ages (approx)", MUTED)
    return im


def chart_tree(pack: dict) -> Image.Image:
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    label(d, (40, 24), "TREE OF LIFE  (layout from canon-pack)", AMBER)
    label(d, (40, 52), f"nodes={len(pack['tree_nodes'])}  edges={len(pack.get('edges', []))}", MUTED)

    nodes = {n["id"]: n for n in pack["tree_nodes"]}
    # draw only up to class for readability on poster
    rank_max = {
        "ancestor": 0, "domain": 1, "supergroup": 2, "kingdom": 2, "superphylum": 3,
        "phylum": 4, "division": 4, "subphylum": 5, "clade": 5, "grade": 5,
        "class": 6, "endosymbiont": 4,
    }
    keep = {
        nid for nid, n in nodes.items()
        if rank_max.get(n.get("rank"), 99) <= 6
    }
    # always keep path to leaves of keep
    edges = [e for e in pack.get("edges", []) if e[0] in nodes and e[1] in nodes]

    def pos(n):
        x = 40 + n["x"] * (W - 80)
        y = 90 + (n["y"] / 5.05) * (H - 140)
        return int(x), int(y)

    for a, b, style, *_ in edges:
        if b not in keep:
            continue
        if a not in keep and a not in nodes:
            continue
        if a not in nodes or b not in nodes:
            continue
        # draw if child kept
        A, B = pos(nodes[a]), pos(nodes[b])
        col = (163, 75, 138) if style == "dash" else (58, 69, 85)
        d.line([A, B], fill=col, width=2 if style == "dash" else 3)

    for nid in keep:
        n = nodes[nid]
        x, y = pos(n)
        col = n.get("color", "#888")
        if col.startswith("#") and len(col) == 7:
            rgb = tuple(int(col[i : i + 2], 16) for i in (1, 3, 5))
        else:
            rgb = LEAF
        r = 5 if rank_max.get(n.get("rank"), 9) > 4 else 8
        d.ellipse([x - r, y - r, x + r, y + r], fill=rgb)
        if rank_max.get(n.get("rank"), 9) <= 4:
            label(d, (x + r + 3, y - 6), (n.get("label_en") or nid)[:16], TEXT)

    n_all = len(pack["tree_nodes"])
    label(d, (40, 990), f"Poster shows domain..class; full {n_all} nodes in pack / book UI", MUTED)
    return im


def main():
    pack = load()
    IMG.mkdir(parents=True, exist_ok=True)
    outs = {
        "chart-stats.png": chart_stats(pack),
        "chart-strata.png": chart_strata(pack),
        "chart-tree.png": chart_tree(pack),
        # replace legacy poster slots with data charts
        "pixel-earth-history.png": chart_strata(pack),
        "pixel-tree-of-life.png": chart_tree(pack),
    }
    for name, im in outs.items():
        path = IMG / name
        im.save(path, "PNG")
        print("wrote", path, im.size)
        # mirror plates for art folder
        if name.startswith("pixel-"):
            ART.mkdir(parents=True, exist_ok=True)
            im.save(ART / name, "PNG")
            print("wrote", ART / name)
    print("OK charts from", pack["meta"].get("counts"))


if __name__ == "__main__":
    main()
