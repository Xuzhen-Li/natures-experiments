"""Recognizable taxon silhouettes for tree emblems.

Each drawer paints a small (~28px) pixel silhouette centered on (cx, cy) whose
shape reads at a glance for that group (cat ears, elephant trunk, beetle seam,
starfish arms, fan-shaped ginkgo leaf, …). Style matches art.motifs_emblem so
the two silhouette sets are interchangeable via draw_sil().

Signature: fn(px, cx, cy, color, v, w, h) -> None
  px  Pillow pixel access;  color RGB tuple;  v small int variant;  w,h canvas.
Keep every shape inside roughly (cx±14, cy±14).
"""
from __future__ import annotations

import math

from art.primitives import put, fill_ellipse, fill_rect, blend


def _dk(c, t=0.32):
    return blend(c, (25, 18, 12), t)


def _lt(c, t=0.4):
    return blend(c, (255, 255, 255), t)


def _line(px, x0, y0, x1, y1, c, w, h, thick=1):
    dx, dy = x1 - x0, y1 - y0
    n = max(abs(dx), abs(dy)) or 1
    for i in range(n + 1):
        x = round(x0 + dx * i / n)
        y = round(y0 + dy * i / n)
        for t in range(thick):
            put(px, x, y + t, c, w, h)


def _legs(px, cx, cy, color, w, h, pairs=2, span=5, top=4, length=7):
    for i in range(pairs):
        x = cx - span + i * (2 * span // max(1, pairs - 1)) if pairs > 1 else cx
        fill_rect(px, x, cy + top, x + 2, cy + top + length, _dk(color), w, h)


# ── Microbes / protists / algae ──────────────────────────────────────────
def rod(px, cx, cy, color, v, w, h):
    for i, (dx, dy) in enumerate(((-6, -3), (4, 1), (-2, 6))):
        fill_ellipse(px, cx + dx, cy + dy, 5, 2, color, w, h)
        fill_ellipse(px, cx + dx, cy + dy, 4, 1, _lt(color, 0.3), w, h)


def spiral(px, cx, cy, color, v, w, h):
    for i in range(-12, 13):
        x = cx + i
        y = cy + int(math.sin(i * 0.7) * 6)
        put(px, x, y, color, w, h)
        put(px, x, y + 1, _dk(color), w, h)


def coccus(px, cx, cy, color, v, w, h):
    for dx, dy in ((-4, -4), (4, -3), (-3, 4), (5, 4), (0, 0)):
        fill_ellipse(px, cx + dx, cy + dy, 4, 4, color, w, h)
        put(px, cx + dx - 1, cy + dy - 1, _lt(color), w, h)


def diatom(px, cx, cy, color, v, w, h):
    for y in range(-9, 10):
        half = int(6 * (1 - (y / 9) ** 2) ** 0.5)
        fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, color, w, h)
    for gx in range(-6, 7, 3):
        _line(px, cx + gx, cy - 8, cx + gx, cy + 8, _dk(color, 0.4), w, h)


def amoeba(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 9, 8, color, w, h)
    for dx, dy in ((-11, -3), (10, -5), (7, 8), (-9, 6), (2, -10)):
        fill_ellipse(px, cx + dx, cy + dy, 3, 3, color, w, h)
    fill_ellipse(px, cx + 2, cy, 3, 3, _dk(color, 0.4), w, h)


def redalga(px, cx, cy, color, v, w, h):
    for br in (-6, 0, 6):
        _line(px, cx + br, cy + 10, cx + br // 2, cy - 10, color, w, h, 2)
        for k in range(-8, 9, 3):
            put(px, cx + br // 2 + (k // 3), cy + k, _lt(color, 0.25), w, h)


def greenalga(px, cx, cy, color, v, w, h):
    for i in range(-8, 9, 3):
        _line(px, cx + i, cy + 10, cx + i, cy - 10, color, w, h)
        put(px, cx + i, cy - 10, _lt(color), w, h)


# ── Fungi ────────────────────────────────────────────────────────────────
def yeast(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 7, 7, color, w, h)
    fill_ellipse(px, cx + 7, cy - 5, 4, 4, color, w, h)   # budding cell
    put(px, cx - 2, cy - 2, _lt(color), w, h)


def lichen(px, cx, cy, color, v, w, h):
    for r in (11, 8, 5):
        fill_ellipse(px, cx, cy, r, r - 2, blend(color, (200, 210, 180), 0.15 * (11 - r)), w, h)
    for a in range(0, 360, 45):
        put(px, cx + int(math.cos(math.radians(a)) * 10),
            cy + int(math.sin(math.radians(a)) * 8), _dk(color), w, h)


# ── Plants ────────────────────────────────────────────────────────────────
def moss(px, cx, cy, color, v, w, h):
    for i in range(-8, 9, 4):
        _line(px, cx + i, cy + 9, cx + i, cy - 6, color, w, h)
        fill_ellipse(px, cx + i, cy - 8, 2, 3, _dk(color, 0.3), w, h)   # capsule


def clubmoss(px, cx, cy, color, v, w, h):
    _line(px, cx, cy + 10, cx, cy - 10, color, w, h, 2)
    for k in range(-9, 9, 2):
        put(px, cx - 3, cy + k, color, w, h)
        put(px, cx + 3, cy + k + 1, color, w, h)


def horsetail(px, cx, cy, color, v, w, h):
    _line(px, cx, cy + 11, cx, cy - 11, color, w, h, 2)
    for k in range(-8, 10, 4):
        for s in (-6, -3, 3, 6):
            put(px, cx + s, cy + k, color, w, h)


def cycad(px, cx, cy, color, v, w, h):
    fill_rect(px, cx - 2, cy, cx + 3, cy + 11, _dk((120, 90, 55), 0.1), w, h)
    for a in range(-70, 71, 20):
        r = math.radians(a - 90)
        _line(px, cx, cy - 1, cx + int(math.cos(r) * 12), cy + int(math.sin(r) * 12), color, w, h, 2)


def ginkgo(px, cx, cy, color, v, w, h):
    for y in range(0, 11):
        half = int(y * 1.1)
        fill_rect(px, cx - half, cy - y + 4, cx + half + 1, cy - y + 5, color, w, h)
    _line(px, cx, cy + 4, cx, cy + 12, _dk(color), w, h)           # petiole
    put(px, cx, cy - 6, _dk(color, 0.4), w, h)                      # fan notch


def conifer(px, cx, cy, color, v, w, h):
    fill_rect(px, cx - 1, cy + 6, cx + 2, cy + 12, (90, 60, 35), w, h)
    for i in range(3):
        halfw = 9 - i * 2
        top = cy - 10 + i * 6
        for y in range(7):
            hh = int(halfw * (y / 6))
            fill_rect(px, cx - hh, top + y, cx + hh + 1, top + y + 1, color, w, h)


def palm(px, cx, cy, color, v, w, h):
    fill_rect(px, cx - 1, cy - 2, cx + 2, cy + 12, (120, 90, 55), w, h)
    for a in (-60, -30, 0, 30, 60):
        r = math.radians(a - 90)
        _line(px, cx, cy - 2, cx + int(math.cos(r) * 13), cy - 2 + int(math.sin(r) * 13), color, w, h, 2)


def orchid(px, cx, cy, color, v, w, h):
    for a in range(0, 360, 72):
        r = math.radians(a)
        fill_ellipse(px, cx + int(math.cos(r) * 7), cy + int(math.sin(r) * 7), 4, 3, color, w, h)
    fill_ellipse(px, cx, cy + 3, 3, 4, _lt(color, 0.5), w, h)       # labellum
    fill_ellipse(px, cx, cy, 2, 2, (250, 220, 90), w, h)


def cactus(px, cx, cy, color, v, w, h):
    fill_rect(px, cx - 3, cy - 10, cx + 4, cy + 12, color, w, h)
    fill_rect(px, cx - 9, cy - 2, cx - 3, cy + 1, color, w, h)      # left arm
    fill_rect(px, cx - 9, cy - 8, cx - 6, cy + 1, color, w, h)
    fill_rect(px, cx + 4, cy - 4, cx + 10, cy - 1, color, w, h)     # right arm
    fill_rect(px, cx + 7, cy - 10, cx + 10, cy - 1, color, w, h)
    for yy in range(-9, 11, 3):
        put(px, cx, cy + yy, _dk(color, 0.5), w, h)


def waterlily(px, cx, cy, color, v, w, h):
    _line(px, cx - 13, cy + 6, cx + 13, cy + 6, blend((90, 130, 170), (255, 255, 255), 0.2), w, h)
    fill_ellipse(px, cx - 5, cy + 4, 7, 3, _dk(color, 0.2), w, h)   # pad
    put(px, cx - 5, cy + 4, blend(color, (0, 0, 0), 0.5), w, h)
    for a in range(0, 360, 60):
        r = math.radians(a)
        fill_ellipse(px, cx + 5 + int(math.cos(r) * 4), cy - 3 + int(math.sin(r) * 4), 3, 2, _lt(color, 0.4), w, h)


def seed(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 6, 9, color, w, h)
    fill_ellipse(px, cx, cy - 2, 4, 5, _lt(color, 0.3), w, h)
    _line(px, cx, cy - 8, cx, cy + 8, _dk(color, 0.4), w, h)


# ── Cnidaria ────────────────────────────────────────────────────────────
def coral(px, cx, cy, color, v, w, h):
    fill_rect(px, cx - 2, cy + 4, cx + 3, cy + 11, color, w, h)
    for a in (-55, -20, 20, 55):
        r = math.radians(a - 90)
        _line(px, cx, cy + 4, cx + int(math.cos(r) * 11), cy + 4 + int(math.sin(r) * 11), color, w, h, 2)
    for dx in (-10, -3, 4, 10):
        fill_ellipse(px, cx + dx, cy - 6, 2, 2, _lt(color, 0.4), w, h)


def anemone(px, cx, cy, color, v, w, h):
    fill_rect(px, cx - 5, cy + 2, cx + 6, cy + 12, _dk(color, 0.2), w, h)
    for a in range(0, 180, 22):
        r = math.radians(a)
        _line(px, cx, cy + 2, cx - 11 + int(math.cos(r) * 22), cy + 2 - int(math.sin(r) * 11), color, w, h)


# ── Echinoderms ────────────────────────────────────────────────────────
def starfish(px, cx, cy, color, v, w, h):
    for a in range(0, 360, 72):
        r = math.radians(a - 90)
        _line(px, cx, cy, cx + int(math.cos(r) * 12), cy + int(math.sin(r) * 12), color, w, h, 3)
    fill_ellipse(px, cx, cy, 5, 5, _lt(color, 0.3), w, h)


def urchin(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 7, 7, color, w, h)
    for a in range(0, 360, 30):
        r = math.radians(a)
        _line(px, cx + int(math.cos(r) * 6), cy + int(math.sin(r) * 6),
              cx + int(math.cos(r) * 13), cy + int(math.sin(r) * 13), _dk(color, 0.3), w, h)


def crinoid(px, cx, cy, color, v, w, h):
    _line(px, cx, cy + 12, cx, cy - 3, _dk(color, 0.2), w, h, 2)
    for a in range(-70, 71, 28):
        r = math.radians(a - 90)
        _line(px, cx, cy - 3, cx + int(math.cos(r) * 11), cy - 3 + int(math.sin(r) * 11), color, w, h)
        put(px, cx + int(math.cos(r) * 11), cy - 3 + int(math.sin(r) * 11), _lt(color), w, h)


def seacucumber(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 13, 5, color, w, h)
    for dx in range(-11, 12, 3):
        put(px, cx + dx, cy - 4, _dk(color, 0.3), w, h)
    for a in range(-40, 41, 20):
        r = math.radians(a)
        put(px, cx - 13 + int(math.cos(r + math.pi) * 3), cy + int(math.sin(r) * 3), color, w, h)


# ── Molluscs ────────────────────────────────────────────────────────────
def snail(px, cx, cy, color, v, w, h):
    body = _dk(color, 0.25)
    fill_ellipse(px, cx - 2, cy + 4, 10, 3, body, w, h)            # foot
    fill_ellipse(px, cx + 8, cy + 1, 4, 3, body, w, h)            # head
    put(px, cx + 11, cy - 4, body, w, h)                          # eye stalk
    put(px, cx + 11, cy - 5, body, w, h)
    for i in range(11):                                            # coiled shell
        ang = i * 0.9
        rad = 9 - i * 0.7
        fill_ellipse(px, cx - 2 + int(math.cos(ang) * rad * 0.4),
                     cy - 3 + int(math.sin(ang) * rad * 0.4), max(1, int(rad)), max(1, int(rad)),
                     color if i % 2 else _lt(color, 0.25), w, h)


def clam(px, cx, cy, color, v, w, h):
    for s in (-1, 1):
        for y in range(0, 10):
            half = int(11 * (1 - y / 10) ** 0.6)
            fill_rect(px, cx - half, cy + s * y, cx + half + 1, cy + s * y + 1, color, w, h)
    _line(px, cx - 11, cy, cx + 11, cy, _dk(color, 0.4), w, h)     # hinge line
    for rx in range(-8, 9, 4):
        _line(px, cx, cy, cx + rx, cy - 9, _dk(color, 0.25), w, h)


def octopus(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy - 4, 8, 9, color, w, h)               # mantle/head
    put(px, cx - 3, cy - 5, (255, 255, 255), w, h)
    put(px, cx + 3, cy - 5, (255, 255, 255), w, h)
    for a in range(-60, 61, 24):
        r = math.radians(a + 90)
        _line(px, cx, cy + 4, cx + int(math.cos(r) * 12), cy + 4 + int(math.sin(r) * 12), color, w, h, 2)


def chiton(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 11, 6, color, w, h)
    for gx in range(-8, 9, 3):
        _line(px, cx + gx, cy - 5, cx + gx, cy + 5, _dk(color, 0.4), w, h)


# ── Worms ────────────────────────────────────────────────────────────────
def worm(px, cx, cy, color, v, w, h):
    for i in range(-13, 14):
        y = cy + int(math.sin(i * 0.5) * 5)
        put(px, cx + i, y, color, w, h)
        put(px, cx + i, y + 1, _dk(color, 0.3), w, h)


def earthworm(px, cx, cy, color, v, w, h):
    for i in range(-13, 14):
        y = cy + int(math.sin(i * 0.4) * 3)
        put(px, cx + i, y, color, w, h)
        put(px, cx + i, y + 1, color, w, h)
        if i % 3 == 0:
            put(px, cx + i, y, _dk(color, 0.4), w, h)             # segment rings


def leech(px, cx, cy, color, v, w, h):
    for i in range(-12, 13):
        half = int(4 * (1 - (i / 12) ** 2))
        fill_rect(px, cx + i, cy - half, cx + i + 1, cy + half + 1, color, w, h)


def flatworm(px, cx, cy, color, v, w, h):
    for y in range(-11, 12):
        half = int(7 * (1 - abs(y) / 13))
        fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, color, w, h)
    put(px, cx - 2, cy - 9, (30, 20, 15), w, h)                   # eyespots
    put(px, cx + 2, cy - 9, (30, 20, 15), w, h)


# ── Arthropods ────────────────────────────────────────────────────────────
def beetle(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy + 1, 8, 10, color, w, h)
    _line(px, cx, cy - 7, cx, cy + 10, _dk(color, 0.5), w, h)     # elytra seam
    fill_ellipse(px, cx, cy - 9, 4, 3, _dk(color, 0.3), w, h)     # head
    put(px, cx - 3, cy - 12, _dk(color), w, h)
    put(px, cx + 3, cy - 12, _dk(color), w, h)
    _legs(px, cx, cy, color, w, h, pairs=3, span=8, top=6, length=4)


def butterfly(px, cx, cy, color, v, w, h):
    for s in (-1, 1):
        fill_ellipse(px, cx + s * 7, cy - 4, 6, 5, color, w, h)
        fill_ellipse(px, cx + s * 6, cy + 5, 5, 5, _lt(color, 0.25), w, h)
        put(px, cx + s * 8, cy - 4, _dk(color, 0.5), w, h)
    fill_rect(px, cx - 1, cy - 8, cx + 2, cy + 9, _dk(color, 0.4), w, h)


def ant(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 7, cy, 4, 3, color, w, h)               # abdomen
    fill_ellipse(px, cx, cy, 3, 3, color, w, h)                   # thorax
    fill_ellipse(px, cx + 6, cy, 3, 3, color, w, h)               # head
    put(px, cx + 9, cy - 3, _dk(color), w, h)
    put(px, cx + 9, cy - 4, _dk(color), w, h)
    _legs(px, cx, cy, color, w, h, pairs=3, span=5, top=3, length=4)


def bee(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 8, 5, color, w, h)
    for gx in range(-5, 6, 3):
        _line(px, cx + gx, cy - 4, cx + gx, cy + 4, (40, 30, 15), w, h)   # stripes
    fill_ellipse(px, cx + 8, cy - 1, 3, 3, (40, 30, 15), w, h)
    for s in (-1, 1):
        fill_ellipse(px, cx - 1, cy - 6 + s, 5, 3, _lt(color, 0.6), w, h)  # wings


def fly(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 6, 4, color, w, h)
    fill_ellipse(px, cx + 6, cy - 1, 3, 3, color, w, h)
    put(px, cx + 7, cy - 2, (180, 40, 40), w, h)                  # red eye
    for s in (-1, 1):
        fill_ellipse(px, cx - 1, cy - 5, 7, 2, _lt(color, 0.6), w, h)


def dragonfly(px, cx, cy, color, v, w, h):
    _line(px, cx - 11, cy + 3, cx + 9, cy - 3, color, w, h, 2)    # long abdomen
    fill_ellipse(px, cx + 10, cy - 4, 3, 3, color, w, h)         # head+big eyes
    for s in (-1, 1):
        for dx in (0, 4):
            _line(px, cx + dx, cy, cx + dx + s * 10, cy + s * 6, _lt(color, 0.55), w, h)


def grasshopper(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 8, 4, color, w, h)
    fill_ellipse(px, cx + 8, cy - 1, 3, 3, color, w, h)
    _line(px, cx - 6, cy + 2, cx - 10, cy + 9, _dk(color, 0.2), w, h, 2)   # femur
    _line(px, cx - 10, cy + 9, cx - 4, cy + 11, _dk(color, 0.2), w, h)     # tibia
    put(px, cx + 11, cy - 3, color, w, h)


def mantis(px, cx, cy, color, v, w, h):
    _line(px, cx - 2, cy + 10, cx + 2, cy - 6, color, w, h, 2)    # upright body
    fill_ellipse(px, cx + 2, cy - 8, 3, 3, color, w, h)          # head
    _line(px, cx + 2, cy - 3, cx + 9, cy - 6, color, w, h)        # raptorial arm
    _line(px, cx + 9, cy - 6, cx + 6, cy - 10, color, w, h)


def roach(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 9, 6, color, w, h)
    fill_ellipse(px, cx, cy - 5, 5, 3, _dk(color, 0.3), w, h)     # pronotum
    _line(px, cx + 4, cy - 7, cx + 11, cy - 12, _dk(color), w, h)
    _line(px, cx - 4, cy - 7, cx - 11, cy - 12, _dk(color), w, h)


def cicada(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 5, 8, color, w, h)
    fill_ellipse(px, cx, cy - 7, 5, 3, _dk(color, 0.3), w, h)
    for s in (-1, 1):
        for k in range(9):
            put(px, cx + s * (3 + k), cy - 5 + k, _lt(color, 0.5), w, h)   # tent wings


def scorpion(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 2, cy + 2, 6, 4, color, w, h)          # body
    fill_ellipse(px, cx - 9, cy, 3, 2, color, w, h)             # left pincer
    fill_ellipse(px, cx - 4, cy, 3, 2, color, w, h)
    tail = [(4, 0), (8, -2), (10, -6), (9, -10), (5, -12)]        # curled tail
    for dx, dy in tail:
        put(px, cx + dx, cy + dy, color, w, h)
    put(px, cx + 4, cy - 13, (240, 220, 120), w, h)              # sting


def shrimp(px, cx, cy, color, v, w, h):
    for i in range(-8, 9):
        y = cy - int((i / 8) ** 2 * 5) + 2
        fill_rect(px, cx + i, y - 3, cx + i + 1, y + 3, color, w, h)
        if i % 2 == 0:
            put(px, cx + i, y - 3, _dk(color, 0.35), w, h)
    put(px, cx + 9, cy - 2, (255, 255, 255), w, h)


def centipede(px, cx, cy, color, v, w, h):
    for i in range(-13, 14, 3):
        fill_ellipse(px, cx + i, cy, 2, 3, color, w, h)
        put(px, cx + i, cy - 5, _dk(color), w, h)
        put(px, cx + i, cy + 5, _dk(color), w, h)


def millipede(px, cx, cy, color, v, w, h):
    for i in range(20):
        ang = i * 0.55
        rad = 3 + i * 0.5
        put(px, cx + int(math.cos(ang) * rad), cy + int(math.sin(ang) * rad), color, w, h)
        put(px, cx + int(math.cos(ang) * (rad + 1)), cy + int(math.sin(ang) * (rad + 1)), _dk(color), w, h)


def tardigrade(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 10, 7, color, w, h)
    for dx in (-7, -2, 3, 8):
        fill_rect(px, cx + dx, cy + 5, cx + dx + 2, cy + 10, _dk(color, 0.2), w, h)
    put(px, cx - 8, cy - 3, _lt(color), w, h)


# ── Fish / early chordates ────────────────────────────────────────────────
def shark(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 12, 5, color, w, h)
    _line(px, cx, cy - 5, cx + 3, cy - 12, color, w, h, 2)        # dorsal fin
    fill_rect(px, cx - 2, cy - 12, cx + 4, cy - 5, color, w, h)
    for i in range(5):                                            # tail
        put(px, cx - 12 - i, cy - i, color, w, h)
        put(px, cx - 12 - i, cy + i - 1, color, w, h)
    put(px, cx + 9, cy - 1, (255, 255, 255), w, h)


def ray(px, cx, cy, color, v, w, h):
    for y in range(-8, 9):
        half = int(12 * (1 - abs(y) / 10)) if abs(y) < 10 else 0
        fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, color, w, h)
    _line(px, cx, cy + 8, cx, cy + 14, _dk(color, 0.3), w, h)     # tail


def lamprey(px, cx, cy, color, v, w, h):
    for i in range(-13, 12):
        y = cy + int(math.sin(i * 0.4) * 3)
        fill_rect(px, cx + i, y - 2, cx + i + 1, y + 2, color, w, h)
    fill_ellipse(px, cx + 11, cy, 3, 3, _dk(color, 0.3), w, h)    # sucker mouth
    put(px, cx + 12, cy, _lt(color), w, h)


def coelacanth(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 11, 6, color, w, h)
    for dx, dy in ((-4, 8), (3, 8), (-2, -8), (6, -7)):           # lobed fins
        fill_ellipse(px, cx + dx, cy + dy, 3, 3, color, w, h)
        _line(px, cx + dx, cy, cx + dx, cy + dy, _dk(color, 0.2), w, h)
    for i in range(4):
        put(px, cx - 12 - i, cy + (i % 2) - 1, color, w, h)
    put(px, cx + 8, cy - 1, (255, 255, 255), w, h)


# ── Amphibians / reptiles ───────────────────────────────────────────────
def salamander(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 2, cy, 9, 3, color, w, h)              # body
    fill_ellipse(px, cx + 8, cy - 1, 3, 2, color, w, h)         # head
    for i in range(6):
        put(px, cx - 10 - i, cy + int(math.sin(i) * 2), color, w, h)   # tail
    for dx, dy in ((-6, 3), (2, 3), (-6, -3), (2, -3)):
        _line(px, cx + dx, cy, cx + dx + (2 if dx > 0 else -2), cy + dy, _dk(color, 0.2), w, h)


def lizard(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 1, cy, 8, 3, color, w, h)
    fill_ellipse(px, cx + 8, cy - 1, 3, 2, color, w, h)
    for i in range(7):
        put(px, cx - 9 - i, cy + int(math.sin(i * 0.6) * 3), color, w, h)  # long tail
    for dx, dy in ((-5, 4), (3, 4), (-5, -4), (3, -4)):          # splayed legs
        _line(px, cx + dx, cy, cx + dx + (dx // abs(dx)) * 3, cy + dy, _dk(color, 0.2), w, h)


def turtle(px, cx, cy, color, v, w, h):
    for y in range(-8, 1):
        half = int(11 * (1 - (y / 9) ** 2) ** 0.5)
        fill_rect(px, cx - half, cy + y, cx + half + 1, cy + y + 1, color, w, h)   # dome shell
    for gx in range(-7, 8, 4):
        _line(px, cx + gx, cy - 8, cx + gx, cy, _dk(color, 0.4), w, h)
    fill_ellipse(px, cx + 11, cy - 1, 3, 2, _dk(color, 0.2), w, h)  # head
    fill_rect(px, cx - 9, cy + 1, cx - 5, cy + 4, _dk(color, 0.3), w, h)
    fill_rect(px, cx + 5, cy + 1, cx + 9, cy + 4, _dk(color, 0.3), w, h)


def croc(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 2, cy, 10, 3, color, w, h)             # body
    fill_rect(px, cx + 6, cy - 1, cx + 14, cy + 2, color, w, h)  # long snout
    put(px, cx + 6, cy - 2, (255, 240, 180), w, h)
    for i in range(6):
        put(px, cx - 12 - i, cy + int(math.sin(i) * 2), color, w, h)   # tail
    for gx in range(-8, 6, 3):
        put(px, cx + gx, cy - 3, _dk(color, 0.4), w, h)         # back ridges
    _legs(px, cx - 2, cy, color, w, h, pairs=2, span=6, top=2, length=4)


# ── Birds ────────────────────────────────────────────────────────────────
def _bird_body(px, cx, cy, color, w, h, rx=7, ry=4):
    fill_ellipse(px, cx, cy, rx, ry, color, w, h)


def raptor(px, cx, cy, color, v, w, h):
    _bird_body(px, cx, cy, color, w, h, 6, 4)
    fill_ellipse(px, cx + 6, cy - 3, 3, 3, color, w, h)         # head
    put(px, cx + 9, cy - 3, (240, 200, 60), w, h)              # hooked beak
    put(px, cx + 9, cy - 2, (240, 200, 60), w, h)
    for s in (-1, 1):                                           # broad wings
        for i in range(8):
            put(px, cx - i, cy - 4 + s * i - (2 if s < 0 else 0), _lt(color, 0.2), w, h)


def owl(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy + 1, 7, 8, color, w, h)
    for s in (-1, 1):                                           # ear tufts
        put(px, cx + s * 4, cy - 9, color, w, h)
        put(px, cx + s * 4, cy - 8, color, w, h)
    for s in (-1, 1):                                           # big eye discs
        fill_ellipse(px, cx + s * 3, cy - 4, 3, 3, _lt(color, 0.5), w, h)
        put(px, cx + s * 3, cy - 4, (30, 20, 15), w, h)
    put(px, cx, cy - 2, (240, 200, 60), w, h)


def waterfowl(px, cx, cy, color, v, w, h):
    _line(px, cx - 13, cy + 6, cx + 13, cy + 6, blend((90, 130, 170), (255, 255, 255), 0.25), w, h)
    fill_ellipse(px, cx, cy + 2, 8, 4, color, w, h)            # floating body
    _line(px, cx + 6, cy + 2, cx + 8, cy - 5, color, w, h, 2)  # neck
    fill_ellipse(px, cx + 8, cy - 6, 3, 2, color, w, h)       # head
    fill_rect(px, cx + 10, cy - 6, cx + 13, cy - 4, (240, 190, 60), w, h)  # flat bill


def penguin(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy + 1, 7, 11, _dk(color, 0.3), w, h)  # dark back
    fill_ellipse(px, cx, cy + 3, 4, 8, (245, 245, 235), w, h)  # white belly
    fill_ellipse(px, cx, cy - 8, 4, 4, _dk(color, 0.4), w, h)  # head
    put(px, cx + 3, cy - 8, (240, 150, 40), w, h)             # beak
    for s in (-1, 1):
        fill_rect(px, cx + s * 5, cy - 2, cx + s * 6, cy + 6, _dk(color, 0.3), w, h)  # flippers


def parrot(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 1, cy + 1, 6, 8, color, w, h)
    fill_ellipse(px, cx + 4, cy - 6, 4, 4, color, w, h)       # head
    put(px, cx + 3, cy - 9, _lt(color, 0.5), w, h)           # crest
    put(px, cx + 8, cy - 5, (240, 160, 40), w, h)            # curved beak
    put(px, cx + 7, cy - 4, (240, 160, 40), w, h)
    for i in range(7):
        put(px, cx - 3 - i, cy + 6 + i, _dk(color, 0.2), w, h)  # long tail


def woodpecker(px, cx, cy, color, v, w, h):
    fill_rect(px, cx + 6, cy - 10, cx + 9, cy + 12, (120, 90, 55), w, h)   # trunk
    fill_ellipse(px, cx, cy, 5, 7, color, w, h)             # vertical body
    fill_ellipse(px, cx + 2, cy - 7, 3, 3, color, w, h)    # head
    _line(px, cx + 5, cy - 7, cx + 9, cy - 7, (230, 220, 200), w, h)  # straight beak to trunk


def hummingbird(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 4, 3, color, w, h)
    fill_ellipse(px, cx + 3, cy - 2, 2, 2, color, w, h)
    _line(px, cx + 5, cy - 2, cx + 13, cy - 4, (230, 220, 200), w, h)  # needle beak
    for s in (-1, 1):                                        # blur wings
        fill_ellipse(px, cx - 2, cy - 4, 6, 2, _lt(color, 0.55), w, h)


def ratite(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy - 1, 8, 6, color, w, h)         # big body
    _line(px, cx + 6, cy - 4, cx + 9, cy - 12, color, w, h, 2)  # long neck
    fill_ellipse(px, cx + 9, cy - 13, 3, 2, color, w, h)   # small head
    for dx in (-2, 3):                                       # long legs
        _line(px, cx + dx, cy + 4, cx + dx, cy + 13, _dk(color, 0.2), w, h)


def flamingo(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 2, cy - 2, 6, 4, color, w, h)     # body
    pts = [(3, -4), (6, -8), (5, -12), (2, -13)]            # S-neck
    for dx, dy in pts:
        put(px, cx + dx, cy + dy, color, w, h)
        put(px, cx + dx + 1, cy + dy, color, w, h)
    put(px, cx + 1, cy - 14, (30, 20, 15), w, h)           # bent bill
    for dx in (-2, 2):                                       # long legs
        _line(px, cx + dx, cy + 2, cx + dx, cy + 13, _dk(color, 0.2), w, h)


def heron(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 2, cy, 6, 4, color, w, h)
    _line(px, cx + 3, cy - 2, cx + 6, cy - 11, color, w, h, 2)  # long neck
    fill_ellipse(px, cx + 6, cy - 12, 2, 2, color, w, h)
    _line(px, cx + 7, cy - 12, cx + 13, cy - 13, (240, 200, 60), w, h)  # dagger beak
    for dx in (-3, 1):
        _line(px, cx + dx, cy + 3, cx + dx, cy + 13, _dk(color, 0.2), w, h)


# ── Mammals ────────────────────────────────────────────────────────────────
def _quad_base(px, cx, cy, color, w, h, tail=True):
    fill_ellipse(px, cx, cy, 9, 5, color, w, h)
    fill_ellipse(px, cx + 8, cy - 3, 4, 3, color, w, h)        # head
    fill_rect(px, cx - 6, cy + 4, cx - 3, cy + 11, _dk(color, 0.3), w, h)
    fill_rect(px, cx + 3, cy + 4, cx + 6, cy + 11, _dk(color, 0.3), w, h)
    if tail:
        _line(px, cx - 9, cy - 1, cx - 13, cy - 4, color, w, h)


def cat(px, cx, cy, color, v, w, h):
    _quad_base(px, cx, cy, color, w, h)
    put(px, cx + 6, cy - 6, color, w, h); put(px, cx + 6, cy - 7, color, w, h)   # ears
    put(px, cx + 10, cy - 6, color, w, h); put(px, cx + 10, cy - 7, color, w, h)
    _line(px, cx - 9, cy - 1, cx - 13, cy - 6, color, w, h, 2)   # upright tail
    put(px, cx + 11, cy - 2, (255, 240, 150), w, h)


def dog(px, cx, cy, color, v, w, h):
    _quad_base(px, cx, cy, color, w, h)
    fill_rect(px, cx + 11, cy - 3, cx + 14, cy - 1, color, w, h)  # snout
    fill_ellipse(px, cx + 6, cy - 6, 2, 3, _dk(color, 0.2), w, h)  # floppy ear
    _line(px, cx - 9, cy - 2, cx - 13, cy - 5, color, w, h)       # tail up


def bear(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 11, 7, color, w, h)               # bulky body
    fill_ellipse(px, cx + 9, cy - 4, 4, 4, color, w, h)       # head
    fill_ellipse(px, cx + 7, cy - 8, 2, 2, color, w, h)      # round ear
    fill_ellipse(px, cx + 11, cy - 8, 2, 2, color, w, h)
    fill_rect(px, cx - 7, cy + 5, cx - 3, cy + 12, _dk(color, 0.3), w, h)
    fill_rect(px, cx + 3, cy + 5, cx + 7, cy + 12, _dk(color, 0.3), w, h)


def rodent(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 7, 5, color, w, h)
    fill_ellipse(px, cx + 6, cy - 1, 3, 3, color, w, h)       # head
    fill_ellipse(px, cx + 5, cy - 5, 3, 3, color, w, h)      # big round ear
    put(px, cx + 9, cy - 1, (30, 20, 15), w, h)             # eye
    for i in range(9):                                        # long thin tail
        put(px, cx - 7 - i, cy + int(i * 0.4), _dk(color, 0.3), w, h)


def rabbit(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy + 1, 7, 6, color, w, h)
    fill_ellipse(px, cx + 5, cy - 4, 3, 3, color, w, h)      # head
    for dx in (3, 6):                                         # long ears
        fill_rect(px, cx + dx, cy - 12, cx + dx + 2, cy - 5, color, w, h)
    fill_ellipse(px, cx - 7, cy + 3, 2, 2, _lt(color, 0.5), w, h)   # cotton tail


def horse(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 10, 5, color, w, h)
    _line(px, cx + 8, cy - 2, cx + 11, cy - 9, color, w, h, 2)   # neck
    fill_ellipse(px, cx + 12, cy - 10, 3, 2, color, w, h)      # head
    for k in range(6):
        put(px, cx + 8 + k // 2, cy - 9 + k, _dk(color, 0.4), w, h)   # mane
    for dx in (-6, -2, 3, 6):
        _line(px, cx + dx, cy + 4, cx + dx, cy + 12, _dk(color, 0.3), w, h)


def elephant(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 11, 8, color, w, h)
    fill_ellipse(px, cx + 9, cy - 2, 5, 5, color, w, h)      # head
    fill_ellipse(px, cx + 6, cy - 1, 4, 4, _dk(color, 0.25), w, h)  # big ear
    for k in range(7):                                        # trunk down-curve
        put(px, cx + 13 + int(math.sin(k * 0.4) * 2), cy + 1 + k, color, w, h)
    put(px, cx + 12, cy + 6, (245, 240, 225), w, h)         # tusk hint
    for dx in (-7, -2, 3, 7):
        fill_rect(px, cx + dx, cy + 6, cx + dx + 2, cy + 13, _dk(color, 0.3), w, h)


def deer(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 9, 4, color, w, h)
    _line(px, cx + 7, cy - 2, cx + 10, cy - 8, color, w, h, 2)   # neck
    fill_ellipse(px, cx + 11, cy - 9, 2, 2, color, w, h)      # head
    for s in (-1, 1):                                          # branching antlers
        _line(px, cx + 11, cy - 10, cx + 11 + s * 3, cy - 15, _lt(color, 0.4), w, h)
        put(px, cx + 11 + s * 2, cy - 15, _lt(color, 0.4), w, h)
    for dx in (-6, -2, 3, 6):
        _line(px, cx + dx, cy + 3, cx + dx, cy + 12, _dk(color, 0.3), w, h)


def bovid(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 10, 6, color, w, h)
    fill_ellipse(px, cx + 9, cy - 2, 4, 3, color, w, h)      # head
    for s in (-1, 1):                                         # curved horns
        _line(px, cx + 8, cy - 5, cx + 8 + s * 4, cy - 9, _lt(color, 0.5), w, h)
    for dx in (-6, -2, 3, 6):
        fill_rect(px, cx + dx, cy + 5, cx + dx + 2, cy + 12, _dk(color, 0.3), w, h)


def kangaroo(px, cx, cy, color, v, w, h):
    _line(px, cx, cy + 9, cx + 2, cy - 6, color, w, h, 3)     # upright torso
    fill_ellipse(px, cx + 3, cy - 8, 3, 3, color, w, h)      # head
    for dx in (4, 6):
        fill_rect(px, cx + dx, cy - 13, cx + dx + 1, cy - 8, color, w, h)  # ears
    _line(px, cx, cy + 6, cx - 6, cy + 12, _dk(color, 0.2), w, h, 2)       # big foot
    _line(px, cx, cy + 4, cx - 11, cy + 9, color, w, h, 2)                 # thick tail


def seal(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 12, 5, color, w, h)
    fill_ellipse(px, cx + 10, cy - 2, 3, 3, color, w, h)     # head
    put(px, cx + 12, cy - 2, (30, 20, 15), w, h)
    for s in (-1, 1):                                         # fore flippers
        _line(px, cx - 2, cy + 3, cx - 2 + s * 4, cy + 8, _dk(color, 0.2), w, h, 2)
    _line(px, cx - 12, cy - 2, cx - 14, cy + 2, color, w, h)  # tail flipper


def ape(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy + 1, 8, 9, color, w, h)          # bulky torso
    fill_ellipse(px, cx, cy - 8, 5, 5, color, w, h)         # head
    fill_ellipse(px, cx, cy - 7, 3, 3, _lt(color, 0.4), w, h)  # face
    for s in (-1, 1):                                         # long arms
        _line(px, cx + s * 6, cy - 2, cx + s * 10, cy + 8, color, w, h, 2)


def monkey(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx, cy, 6, 5, color, w, h)
    fill_ellipse(px, cx + 5, cy - 4, 3, 3, color, w, h)     # head
    fill_ellipse(px, cx + 5, cy - 4, 2, 2, _lt(color, 0.4), w, h)
    pts = [(-7, 0), (-11, -2), (-13, -6), (-11, -10)]        # long curled tail
    for dx, dy in pts:
        put(px, cx + dx, cy + dy, color, w, h)


def sloth(px, cx, cy, color, v, w, h):
    _line(px, cx - 12, cy - 8, cx + 12, cy - 8, (120, 90, 55), w, h)   # branch
    fill_ellipse(px, cx, cy, 7, 6, color, w, h)             # hanging body
    fill_ellipse(px, cx - 5, cy - 3, 3, 3, color, w, h)    # head
    for dx in (-6, -1, 4):                                    # hooking arms
        _line(px, cx + dx, cy - 4, cx + dx, cy - 8, color, w, h)


def anteater(px, cx, cy, color, v, w, h):
    fill_ellipse(px, cx - 2, cy, 8, 5, color, w, h)
    for k in range(7):                                        # long snout down
        put(px, cx + 6 + k, cy - 1 + k, color, w, h)
    for i in range(9):                                        # bushy tail
        put(px, cx - 9 - i // 2, cy - 4 - i // 2, _lt(color, 0.2), w, h)
        put(px, cx - 10 - i // 2, cy - 2 - i // 2, color, w, h)


TAXA_SIL = {
    "rod": rod, "spiral": spiral, "coccus": coccus, "diatom": diatom,
    "amoeba": amoeba, "redalga": redalga, "greenalga": greenalga,
    "yeast": yeast, "lichen": lichen,
    "moss": moss, "clubmoss": clubmoss, "horsetail": horsetail, "cycad": cycad,
    "ginkgo": ginkgo, "conifer": conifer, "palm": palm, "orchid": orchid,
    "cactus": cactus, "waterlily": waterlily, "seed": seed,
    "coral": coral, "anemone": anemone,
    "starfish": starfish, "urchin": urchin, "crinoid": crinoid, "seacucumber": seacucumber,
    "snail": snail, "clam": clam, "octopus": octopus, "chiton": chiton,
    "worm": worm, "earthworm": earthworm, "leech": leech, "flatworm": flatworm,
    "beetle": beetle, "butterfly": butterfly, "ant": ant, "bee": bee, "fly": fly,
    "dragonfly": dragonfly, "grasshopper": grasshopper, "mantis": mantis,
    "roach": roach, "cicada": cicada, "scorpion": scorpion, "shrimp": shrimp,
    "centipede": centipede, "millipede": millipede, "tardigrade": tardigrade,
    "shark": shark, "ray": ray, "lamprey": lamprey, "coelacanth": coelacanth,
    "salamander": salamander, "lizard": lizard, "turtle": turtle, "croc": croc,
    "raptor": raptor, "owl": owl, "waterfowl": waterfowl, "penguin": penguin,
    "parrot": parrot, "woodpecker": woodpecker, "hummingbird": hummingbird,
    "ratite": ratite, "flamingo": flamingo, "heron": heron,
    "cat": cat, "dog": dog, "bear": bear, "rodent": rodent, "rabbit": rabbit,
    "horse": horse, "elephant": elephant, "deer": deer, "bovid": bovid,
    "kangaroo": kangaroo, "seal": seal, "ape": ape, "monkey": monkey,
    "sloth": sloth, "anteater": anteater,
}
