from __future__ import annotations
import math
from art.primitives import PW, PH, blend, fill_ellipse, fill_rect, put
def spr_cell(px, x, y, color, w=PW, h=PH):
    fill_ellipse(px, x, y, 5, 3, color, w, h)
    fill_ellipse(px, x - 1, y - 1, 2, 1, blend(color, (255, 255, 255), 0.35), w, h)
    put(px, x + 1, y, blend(color, (20, 20, 40), 0.45), w, h)
    for i in range(1, 6):
        put(px, x + 5 + i, y + int(math.sin(i * 1.3) * 2), blend(color, (255, 255, 200), 0.2), w, h)


def spr_cyano(px, x, y, w=PW, h=PH):
    for i in range(5):
        fill_ellipse(px, x + i * 4, y + (i % 2), 3, 2, (40, 145, 85), w, h)


def spr_strom(px, x, y, hh=14, w=PW, H=PH):
    for i in range(hh):
        ww = 3 + i // 3
        c = (50 + i * 4, 95 + i * 3, 60) if i % 2 == 0 else (40, 72, 50)
        fill_rect(px, x - ww, y - i, x + ww + 1, y - i + 1, c, w, H)


def spr_algae(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y, 4, 6, (30, 125, 70), w, h)
    fill_ellipse(px, x - 3, y + 2, 3, 4, (40, 140, 80), w, h)


def spr_ediacara(px, x, y, w=PW, h=PH):
    """Quilted oval — soft-bodied silhouette."""
    fill_ellipse(px, x, y, 10, 6, (180, 160, 140), w, h)
    for i in range(-8, 9, 3):
        fill_rect(px, x + i, y - 4, x + i + 1, y + 5, (140, 120, 100), w, h)


def spr_trilobite(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y, 8, 5, (150, 110, 55), w, h)
    fill_ellipse(px, x - 6, y, 4, 4, (170, 130, 70), w, h)
    for i in range(-4, 5, 2):
        fill_rect(px, x + i - 1, y - 4, x + i + 1, y + 5, (120, 85, 40), w, h)
    put(px, x - 8, y - 1, (30, 20, 10), w, h)
    put(px, x - 8, y + 1, (30, 20, 10), w, h)


def spr_nautiloid(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y, 7, 5, (180, 150, 90), w, h)
    for i in range(4):
        fill_ellipse(px, x - 2 + i, y, 5 - i, 4 - i // 2, blend((180, 150, 90), (120, 90, 50), i / 4), w, h)
    fill_rect(px, x + 6, y - 1, x + 14, y + 2, (200, 190, 160), w, h)


def spr_fish(px, x, y, color=(70, 145, 175), w=PW, h=PH):
    fill_ellipse(px, x, y, 7, 4, color, w, h)
    put(px, x + 4, y - 1, (255, 255, 220), w, h)
    for i in range(4):
        put(px, x - 8 - i, y + (i % 2) - 1, blend(color, (20, 20, 40), 0.3), w, h)


def spr_fern(px, x, y, hh=16, w=PW, H=PH):
    for i in range(hh):
        put(px, x, y - i, (40, 110, 50), w, H)
        if i % 2 == 0:
            put(px, x - 2 - i // 4, y - i, (50, 140, 60), w, H)
            put(px, x + 2 + i // 4, y - i, (50, 140, 60), w, H)


def spr_tree(px, x, y, trunk=14, w=PW, h=PH):
    fill_rect(px, x - 1, y - trunk, x + 2, y + 1, (90, 60, 35), w, h)
    fill_ellipse(px, x, y - trunk - 4, 9, 8, (40, 120, 55), w, h)
    fill_ellipse(px, x - 5, y - trunk, 6, 5, (50, 140, 65), w, h)


def spr_dino(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y, 8, 5, (90, 120, 70), w, h)
    fill_ellipse(px, x + 8, y - 4, 4, 3, (90, 120, 70), w, h)
    put(px, x + 10, y - 5, (255, 240, 180), w, h)
    fill_rect(px, x - 2, y + 4, x, y + 10, (70, 95, 55), w, h)
    fill_rect(px, x + 3, y + 4, x + 5, y + 10, (70, 95, 55), w, h)
    for i in range(8):
        put(px, x - 8 - i, y + 1 + i // 3, (80, 110, 60), w, h)


def spr_sauropod(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y, 10, 6, (100, 130, 80), w, h)
    for i in range(14):
        put(px, x + 8 + i // 3, y - 2 - i, (100, 130, 80), w, h)
    fill_ellipse(px, x + 12, y - 16, 3, 2, (100, 130, 80), w, h)
    fill_rect(px, x - 4, y + 5, x - 2, y + 14, (80, 100, 60), w, h)
    fill_rect(px, x + 4, y + 5, x + 6, y + 14, (80, 100, 60), w, h)


def spr_mammal(px, x, y, color=(150, 110, 75), w=PW, h=PH):
    fill_ellipse(px, x, y, 7, 5, color, w, h)
    fill_ellipse(px, x + 6, y - 2, 4, 3, color, w, h)
    put(px, x + 8, y - 3, (255, 240, 200), w, h)
    fill_rect(px, x - 3, y + 4, x - 1, y + 10, blend(color, (40, 30, 20), 0.3), w, h)
    fill_rect(px, x + 2, y + 4, x + 4, y + 10, blend(color, (40, 30, 20), 0.3), w, h)


def spr_bird(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y, 4, 2, (90, 90, 100), w, h)
    put(px, x + 4, y, (220, 150, 50), w, h)
    for i in range(5):
        put(px, x - 1 - i, y - 1 - i // 2, (110, 110, 130), w, h)


def spr_flower(px, x, y, w=PW, h=PH):
    put(px, x, y + 3, (40, 120, 40), w, h)
    put(px, x, y + 2, (40, 120, 40), w, h)
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        put(px, x + dx, y + dy, (210, 90, 130), w, h)
    put(px, x, y, (255, 220, 80), w, h)


def spr_human(px, x, y, w=PW, h=PH):
    fill_ellipse(px, x, y - 8, 2, 2, (220, 180, 140), w, h)
    fill_rect(px, x - 1, y - 6, x + 2, y + 2, (70, 90, 140), w, h)
    fill_rect(px, x - 1, y + 2, x, y + 8, (50, 50, 60), w, h)
    fill_rect(px, x + 1, y + 2, x + 2, y + 8, (50, 50, 60), w, h)


