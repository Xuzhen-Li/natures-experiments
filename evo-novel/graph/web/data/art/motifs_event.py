from __future__ import annotations
import math
import random
from PIL import Image
from art.primitives import (
    EW, EH, PW, PH, blend, fill_ellipse, fill_rect, put, sky_grad, stars, sun, ground,
    volcano, meteor,
)
from art.sprites import (
    spr_cell, spr_cyano, spr_strom, spr_algae, spr_fish, spr_fern, spr_tree,
    spr_dino, spr_sauropod, spr_mammal, spr_bird, spr_flower, spr_human,
)
def event_motif(ev: dict) -> str:
    blob = " ".join([
        str(ev.get("id") or ""),
        str(ev.get("label_en") or ""),
        str(ev.get("label_zh") or ""),
        str(ev.get("mechanism_en") or ""),
    ]).lower()
    rules = [
        (("impact", "moon", "meteor", "bombard", "碰撞", "撞击", "月球"), "impact"),
        (("magma", "lava", "火山", "岩浆"), "lava"),
        (("ocean", "sea", "水", "海洋"), "ocean"),
        (("oxygen", "goe", "o2", "氧"), "oxygen"),
        (("ice", "snowball", "glaci", "冰"), "ice"),
        (("stromatol", "叠层"), "strom"),
        (("luca", "life", "origin", "生命", "起源"), "life"),
        (("photo", "cyano", "光合", "蓝藻"), "photo"),
        (("extinct", "k-pg", "灭绝"), "extinct"),
        (("flower", "angios", "花"), "flower"),
        (("dino", "恐龙"), "dino"),
        (("mammal", "哺乳"), "mammal"),
        (("human", "homo", "人类"), "human"),
        (("reef", "礁"), "reef"),
        (("forest", "land plant", "登陆", "森林"), "forest"),
        (("fish", "鱼"), "fish"),
    ]
    for keys, motif in rules:
        if any(k in blob for k in keys):
            return motif
    t = ev.get("t_ga")
    if t is None:
        return "generic"
    if t > 4.0:
        return "lava"
    if t > 2.5:
        return "strom"
    if t > 0.54:
        return "ocean"
    if t > 0.25:
        return "forest"
    if t > 0.066:
        return "dino"
    return "mammal"


def scene_event(ev: dict, rng: random.Random) -> Image.Image:
    motif = event_motif(ev)
    img = Image.new("RGB", (EW, EH), (20, 24, 32))
    px = img.load()
    mid = int(EH * 0.55)

    if motif == "impact":
        sky_grad(px, (20, 10, 30), (60, 20, 15), EW, EH)
        stars(px, rng, 40, EW, EH)
        ground(px, mid, (80, 40, 25), (40, 20, 15), EW, EH)
        meteor(px, 20, 15, EW, EH)
        fill_ellipse(px, EW // 2, mid + 10, 25, 8, (255, 120, 40), EW, EH)
        fill_ellipse(px, EW // 2, mid + 8, 12, 4, (255, 220, 100), EW, EH)
    elif motif == "lava":
        sky_grad(px, (15, 8, 20), (40, 15, 10), EW, EH)
        stars(px, rng, 30, EW, EH)
        ground(px, mid, (120, 40, 20), (50, 15, 10), EW, EH)
        volcano(px, EW // 2, mid, 35, EW, EH)
    elif motif == "ocean":
        sky_grad(px, (40, 90, 140), (20, 50, 90), EW, EH)
        sun(px, EW - 30, 18, 8, w=EW, h=EH)
        fill_rect(px, 0, mid - 5, EW, EH, (20, 70, 110), EW, EH)
        for _ in range(8):
            spr_cell(px, rng.randint(10, EW - 10), rng.randint(mid, EH - 10),
                     (80, 180, 160), EW, EH)
    elif motif == "oxygen":
        sky_grad(px, (60, 120, 180), (30, 70, 120), EW, EH)
        ground(px, mid, (140, 80, 40), (90, 50, 25), EW, EH)
        for i in range(20):
            fill_ellipse(px, 20 + (i * 17) % (EW - 20), mid - 10 - i * 2,
                         3, 3, (180, 220, 255), EW, EH)
        for i in range(3):
            spr_cyano(px, 30 + i * 40, mid - 5, EW, EH)
    elif motif == "ice":
        sky_grad(px, (180, 200, 230), (140, 170, 210), EW, EH)
        ground(px, mid, (220, 230, 245), (170, 190, 220), EW, EH)
        for x in range(0, EW, 4):
            tip = mid - 15 - int(12 * abs(math.sin(x * 0.1)))
            for y in range(tip, mid):
                put(px, x, y, (230, 240, 255), EW, EH)
    elif motif == "strom":
        sky_grad(px, (15, 40, 60), (8, 25, 40), EW, EH)
        ground(px, mid + 10, (40, 55, 35), (25, 35, 25), EW, EH)
        for i in range(6):
            spr_strom(px, 18 + i * 24, mid + 10, 10 + i % 4, EW, EH)
        for _ in range(10):
            spr_cell(px, rng.randint(8, EW - 8), rng.randint(30, mid), (70, 190, 130), EW, EH)
    elif motif == "life":
        sky_grad(px, (10, 30, 50), (5, 15, 30), EW, EH)
        stars(px, rng, 25, EW, EH)
        # hero cell
        fill_ellipse(px, EW // 2, EH // 2, 18, 14, (70, 200, 140), EW, EH)
        fill_ellipse(px, EW // 2 + 8, EH // 2, 5, 4, (20, 40, 30), EW, EH)
        fill_ellipse(px, EW // 2 - 5, EH // 2 - 4, 3, 3, (255, 255, 200), EW, EH)
        for _ in range(12):
            spr_cell(px, rng.randint(10, EW - 10), rng.randint(20, EH - 20),
                     rng.choice([(100, 200, 150), (200, 160, 80)]), EW, EH)
    elif motif == "photo":
        sky_grad(px, (40, 100, 80), (20, 50, 40), EW, EH)
        ground(px, mid, (50, 80, 40), (30, 50, 25), EW, EH)
        for i in range(5):
            spr_cyano(px, 20 + i * 28, mid - 8, EW, EH)
            spr_algae(px, 25 + i * 28, mid + 5, EW, EH)
    elif motif == "extinct":
        sky_grad(px, (60, 40, 30), (30, 20, 15), EW, EH)
        ground(px, mid, (80, 60, 40), (40, 30, 20), EW, EH)
        # ash + silhouettes
        for i in range(3):
            spr_dino(px, 40 + i * 40, mid + 20, EW, EH)
        for _ in range(50):
            put(px, rng.randint(0, EW - 1), rng.randint(10, mid), (100, 90, 80), EW, EH)
    elif motif == "flower":
        sky_grad(px, (100, 160, 210), (70, 130, 180), EW, EH)
        ground(px, mid, (90, 140, 60), (60, 100, 40), EW, EH)
        for i in range(14):
            spr_flower(px, 12 + i * 11, mid + 10 + (i % 3) * 6, EW, EH)
        spr_tree(px, 30, mid + 2, 16, EW, EH)
    elif motif == "dino":
        sky_grad(px, (90, 150, 200), (60, 110, 160), EW, EH)
        ground(px, mid, (70, 110, 50), (45, 75, 35), EW, EH)
        spr_fern(px, 20, mid + 2, 18, EW, EH)
        spr_fern(px, 40, mid + 2, 14, EW, EH)
        spr_sauropod(px, 100, mid + 22, EW, EH)
        spr_dino(px, 50, mid + 28, EW, EH)
    elif motif == "mammal":
        sky_grad(px, (110, 165, 220), (80, 130, 180), EW, EH)
        ground(px, mid, (100, 145, 65), (70, 110, 45), EW, EH)
        spr_mammal(px, 60, mid + 25, (150, 110, 80), EW, EH)
        spr_mammal(px, 110, mid + 30, (120, 90, 70), EW, EH)
        spr_tree(px, EW - 30, mid + 2, 18, EW, EH)
    elif motif == "human":
        sky_grad(px, (130, 170, 220), (100, 140, 190), EW, EH)
        ground(px, mid, (120, 140, 80), (90, 100, 55), EW, EH)
        spr_human(px, EW // 2, mid + 20, EW, EH)
        spr_mammal(px, 40, mid + 28, (140, 100, 70), EW, EH)
    elif motif == "reef":
        sky_grad(px, (40, 120, 180), (20, 70, 130), EW, EH)
        fill_rect(px, 0, mid - 10, EW, EH, (15, 60, 100), EW, EH)
        for i in range(6):
            fill_ellipse(px, 20 + i * 25, mid + 20, 8, 12, (200, 120, 140), EW, EH)
        for i in range(4):
            spr_fish(px, 30 + i * 30, mid + 10 + (i % 2) * 15, (60, 180, 160), EW, EH)
    elif motif == "forest":
        sky_grad(px, (80, 140, 100), (40, 80, 55), EW, EH)
        ground(px, mid, (50, 90, 45), (30, 55, 30), EW, EH)
        for i in range(4):
            spr_tree(px, 25 + i * 35, mid + 2, 14 + i * 2, EW, EH)
        for i in range(8):
            spr_fern(px, 15 + i * 18, mid + 8, 10, EW, EH)
    elif motif == "fish":
        sky_grad(px, (50, 110, 160), (25, 70, 120), EW, EH)
        fill_rect(px, 0, mid - 15, EW, EH, (20, 70, 110), EW, EH)
        for i in range(6):
            spr_fish(px, 25 + i * 22, mid + 10 + (i % 3) * 12,
                     rng.choice([(70, 150, 180), (160, 120, 80), (90, 180, 120)]), EW, EH)
    else:
        sky_grad(px, (40, 50, 70), (20, 30, 45), EW, EH)
        ground(px, mid, (80, 90, 70), (50, 55, 40), EW, EH)
        sun(px, EW // 2, 30, 10, w=EW, h=EH)

    # thin frame
    for x in range(EW):
        put(px, x, 0, (212, 176, 106), EW, EH)
        put(px, x, EH - 1, (212, 176, 106), EW, EH)
    for y in range(EH):
        put(px, 0, y, (212, 176, 106), EW, EH)
        put(px, EW - 1, y, (212, 176, 106), EW, EH)
    return img


