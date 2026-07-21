from __future__ import annotations
import math
import random
from PIL import Image
from art.primitives import (
    PW, PH, blend, fill_ellipse, fill_rect, put, sky_grad, stars, sun, ground, hills,
    volcano, meteor,
)
from art.sprites import (
    spr_cell, spr_cyano, spr_strom, spr_algae, spr_ediacara, spr_trilobite, spr_nautiloid,
    spr_fish, spr_fern, spr_tree, spr_dino, spr_sauropod, spr_mammal, spr_bird, spr_flower,
    spr_human,
)
PERIOD_PALETTE = {
    "siderian": ((25, 15, 20), (90, 25, 30), (140, 40, 30), "iron"),
    "rhyacian": ((20, 30, 50), (60, 80, 70), (90, 70, 50), "craton"),
    "orosirian": ((40, 50, 70), (80, 70, 60), (100, 80, 55), "mount"),
    "statherian": ((50, 70, 100), (70, 90, 80), (110, 95, 60), "plain"),
    "calymmian": ((40, 80, 120), (50, 100, 110), (160, 120, 70), "shelf"),
    "ectasian": ((45, 75, 115), (55, 95, 100), (150, 110, 65), "shelf"),
    "stenian": ((35, 65, 105), (60, 90, 95), (140, 100, 60), "shelf"),
    "tonian": ((30, 55, 95), (70, 80, 70), (120, 90, 55), "rift"),
    "cryogenian": ((180, 200, 230), (140, 170, 210), (220, 230, 240), "ice"),
    "ediacaran": ((30, 70, 100), (40, 90, 95), (170, 140, 90), "ediacara"),
    "cambrian": ((60, 120, 170), (40, 100, 130), (180, 150, 90), "cambrian"),
    "ordovician": ((50, 130, 160), (30, 110, 140), (160, 140, 80), "ordovician"),
    "silurian": ((70, 140, 180), (80, 130, 90), (140, 120, 70), "silurian"),
    "devonian": ((90, 150, 200), (70, 130, 70), (150, 110, 60), "devonian"),
    "carboniferous": ((50, 90, 70), (40, 80, 50), (60, 50, 35), "coal"),
    "permian": ((120, 90, 60), (140, 100, 55), (160, 120, 70), "permian"),
    "triassic": ((100, 140, 180), (90, 120, 70), (130, 110, 70), "triassic"),
    "jurassic": ((90, 160, 210), (70, 120, 55), (100, 90, 50), "jurassic"),
    "cretaceous": ((100, 170, 220), (80, 130, 60), (120, 100, 55), "cretaceous"),
    "paleogene": ((110, 165, 220), (90, 140, 70), (140, 120, 70), "paleogene"),
    "neogene": ((120, 170, 230), (100, 150, 70), (160, 140, 80), "neogene"),
    "quaternary": ((140, 180, 230), (180, 200, 220), (200, 210, 220), "quaternary"),
}


def scene_period(pid: str, rng: random.Random) -> Image.Image:
    sky_t, sky_b, gcol, motif = PERIOD_PALETTE.get(
        pid, ((60, 100, 140), (40, 80, 110), (120, 100, 60), "plain")
    )
    img = Image.new("RGB", (PW, PH), sky_t)
    px = img.load()
    sky_grad(px, sky_t, sky_b)
    mid = int(PH * 0.52)

    if motif == "iron":
        stars(px, rng, 30)
        ground(px, mid, (120, 35, 25), (60, 15, 12))
        for i in range(8):
            fill_rect(px, 10 + i * 24, mid - 2 - (i % 3), 28 + i * 24, mid + 2, (180, 50, 30))
        for _ in range(12):
            spr_cell(px, rng.randint(10, PW - 10), rng.randint(30, mid - 8), (80, 160, 100))
    elif motif == "ice":
        ground(px, mid - 5, (210, 225, 240), (160, 180, 210))
        for x in range(0, PW, 3):
            tip = mid - 20 - int(15 * abs(math.sin(x * 0.08)))
            for y in range(tip, mid):
                put(px, x, y, blend((230, 240, 255), (150, 180, 210), (y - tip) / 30))
        sun(px, 30, 25, 8, (200, 210, 230))
    elif motif == "ediacara":
        ground(px, mid + 10, (150, 110, 70), (90, 60, 40))
        fill_rect(px, 0, mid - 8, PW, mid + 10, (30, 80, 100))
        for i in range(5):
            spr_ediacara(px, 30 + i * 35, mid + 5 + (i % 2) * 8)
        for _ in range(10):
            spr_cell(px, rng.randint(8, PW - 8), rng.randint(40, mid - 5), (140, 190, 160))
        sun(px, PW - 40, 22, 10)
    elif motif == "cambrian":
        sun(px, PW - 35, 22, 11)
        fill_rect(px, 0, mid, PW, PH, (25, 85, 120))
        hills(px, mid, (170, 140, 80), 8)
        for i in range(6):
            spr_trilobite(px, 25 + i * 28, mid + 18 + (i % 3) * 10)
        for i in range(5):
            spr_fish(px, 40 + i * 30, mid + 40 + (i % 2) * 12, (60, 160, 140))
    elif motif == "ordovician":
        sun(px, 28, 20, 10)
        fill_rect(px, 0, mid, PW, PH, (20, 90, 130))
        for i in range(4):
            spr_nautiloid(px, 40 + i * 40, mid + 25 + (i % 2) * 15)
        for i in range(4):
            spr_trilobite(px, 20 + i * 35, mid + 50)
    elif motif == "silurian":
        sun(px, PW - 40, 20, 10)
        ground(px, mid, (120, 140, 70), (90, 100, 50))
        fill_rect(px, PW // 2, mid, PW, PH, (30, 90, 130))
        for i in range(6):
            spr_fern(px, 12 + i * 14, mid + 4, 12 + i % 4)
        for i in range(4):
            spr_fish(px, PW // 2 + 20 + i * 25, mid + 30)
    elif motif == "devonian":
        sun(px, 35, 22, 11)
        ground(px, mid, (90, 130, 60), (60, 90, 40))
        fill_rect(px, int(PW * 0.55), mid, PW, PH, (25, 80, 120))
        for i in range(7):
            spr_fern(px, 8 + i * 12, mid + 2, 14 + i % 5)
        spr_tree(px, 50, mid + 4, 16)
        for i in range(5):
            spr_fish(px, int(PW * 0.55) + 15 + i * 22, mid + 28 + (i % 2) * 14, (90, 140, 180))
    elif motif == "coal":
        sky_grad(px, (40, 70, 55), (25, 45, 35))
        ground(px, mid - 5, (45, 70, 40), (30, 40, 25))
        for i in range(5):
            spr_tree(px, 20 + i * 38, mid, 18 + i % 6)
        for i in range(10):
            spr_fern(px, 10 + i * 18, mid + 8, 10 + i % 4)
        # mist
        for _ in range(40):
            put(px, rng.randint(0, PW - 1), rng.randint(20, mid), (100, 140, 110))
    elif motif == "permian":
        sky_grad(px, (180, 120, 70), (120, 70, 40))
        ground(px, mid, (160, 120, 70), (100, 70, 40))
        hills(px, mid, (140, 100, 55), 18, 0.04)
        for i in range(3):
            spr_mammal(px, 50 + i * 45, mid + 25, (130, 90, 60))  # synapsid-ish
        for i in range(4):
            spr_fern(px, 15 + i * 20, mid + 5, 10)
    elif motif in ("triassic", "jurassic", "cretaceous"):
        sun(px, 30 if motif != "jurassic" else PW - 35, 20, 11)
        ground(px, mid, (70, 115, 50), (50, 80, 35))
        for i in range(8):
            spr_fern(px, 6 + i * 18, mid + 2, 16 + i % 5)
        spr_tree(px, 25, mid + 4, 18)
        spr_tree(px, PW - 30, mid + 6, 22)
        if motif == "triassic":
            spr_dino(px, 90, mid + 30)
            spr_dino(px, 130, mid + 38)
        elif motif == "jurassic":
            spr_sauropod(px, 110, mid + 28)
            spr_sauropod(px, 150, mid + 40)
            spr_dino(px, 55, mid + 35)
        else:
            spr_dino(px, 100, mid + 28)
            spr_dino(px, 140, mid + 36)
            for i in range(6):
                spr_flower(px, 40 + i * 18, mid + 20)
            for bx, by in [(80, 25), (120, 30), (160, 22)]:
                spr_bird(px, bx, by)
    elif motif in ("paleogene", "neogene"):
        sun(px, PW - 40, 22, 11)
        ground(px, mid, (100, 145, 60), (70, 110, 45))
        hills(px, mid, (80, 120, 55), 10)
        spr_tree(px, 30, mid + 4, 20)
        spr_tree(px, PW - 35, mid + 6, 24)
        for i in range(12):
            spr_flower(px, 40 + i * 12, mid + 16 + (i % 3) * 5)
        spr_mammal(px, 80, mid + 35, (160, 120, 80))
        spr_mammal(px, 120, mid + 40, (110, 85, 65))
        spr_mammal(px, 155, mid + 32, (180, 150, 110))
        for bx, by in [(70, 28), (110, 22), (150, 30)]:
            spr_bird(px, bx, by)
    elif motif == "quaternary":
        sky_grad(px, (150, 185, 230), (200, 215, 235))
        ground(px, mid, (190, 205, 220), (160, 175, 195))
        hills(px, mid, (170, 185, 200), 14)
        spr_mammal(px, 70, mid + 30, (200, 200, 210))  # mammoth-ish light
        spr_mammal(px, 120, mid + 38, (180, 180, 190))
        spr_human(px, 160, mid + 28)
        for bx, by in [(50, 30), (100, 25)]:
            spr_bird(px, bx, by)
    elif motif == "mount":
        stars(px, rng, 20, y_max=40)
        ground(px, mid + 20, (90, 75, 55), (50, 40, 30))
        for peak, ht in [(40, 55), (100, 70), (160, 50)]:
            for i in range(ht):
                half = max(1, 20 - i // 3)
                fill_rect(px, peak - half, mid + 20 - i, peak + half, mid + 21 - i, (70, 60, 50))
            fill_ellipse(px, peak, mid + 20 - ht, 6, 3, (220, 230, 240))
    elif motif == "craton":
        stars(px, rng, 25)
        ground(px, mid, (80, 90, 60), (50, 55, 35))
        hills(px, mid, (70, 80, 50), 10)
        for _ in range(15):
            spr_cell(px, rng.randint(8, PW - 8), rng.randint(35, mid - 5), (70, 170, 120))
    elif motif in ("shelf", "rift", "plain"):
        sun(px, PW - 35, 22, 9)
        fill_rect(px, 0, mid, PW, PH, (25, 75, 110))
        hills(px, mid, gcol, 8)
        for i in range(5):
            spr_algae(px, 20 + i * 35, mid + 10)
        for _ in range(14):
            spr_cell(px, rng.randint(8, PW - 8), rng.randint(30, mid - 5),
                     rng.choice([(80, 180, 140), (160, 140, 200), (200, 160, 80)]))
    else:
        sun(px, 40, 22, 10)
        ground(px, mid, gcol, blend(gcol, (40, 30, 20), 0.4))
    return img


def scene_eon_fallback(band: str, rng: random.Random) -> Image.Image:
    """Keep 6 eon plates as coarse fallbacks."""
    proxy = {
        "hadean": "siderian",
        "archean": "rhyacian",
        "proterozoic": "ediacaran",
        "paleozoic": "devonian",
        "mesozoic": "jurassic",
        "cenozoic": "neogene",
    }.get(band, "cambrian")
    if band == "hadean":
        img = Image.new("RGB", (PW, PH), (12, 6, 18))
        px = img.load()
        stars(px, rng, 70)
        ground(px, int(PH * 0.6), (90, 25, 15), (40, 10, 8))
        volcano(px, PW // 2, int(PH * 0.6), 48)
        meteor(px, 20, 10)
        meteor(px, 60, 18)
        meteor(px, 110, 8)
        return img
    if band == "archean":
        img = Image.new("RGB", (PW, PH), (8, 25, 40))
        px = img.load()
        sky_grad(px, (20, 55, 75), (6, 20, 35))
        mid = PH - 24
        ground(px, mid, (40, 55, 35), (25, 35, 25))
        for i in range(8):
            spr_strom(px, 15 + i * 24, mid, 12 + i % 4)
        for _ in range(20):
            spr_cell(px, rng.randint(8, PW - 8), rng.randint(30, mid - 8),
                     rng.choice([(60, 200, 130), (100, 200, 90), (200, 140, 80)]))
        return img
    return scene_period(proxy, rng)


