from __future__ import annotations

import hashlib
import math
import random
from pathlib import Path

try:
    from PIL import Image
except ImportError as e:
    raise SystemExit("need Pillow: pip install Pillow") from e

from art import ART_VER

ROOT = Path(__file__).resolve().parents[4]  # evolution-novel/evo-novel
# __file__ = evo-novel/graph/web/data/art/primitives.py → parents[0]=art [1]=data [2]=web [3]=graph [4]=evo-novel
WEB = ROOT / "graph" / "web"
PACK_JSON = WEB / "data" / "network-pack.json"
PACK_JS = WEB / "data" / "network-pack.js"
DIR_MAPS = WEB / "img" / "maps"
DIR_EV = WEB / "img" / "events"
DIR_EM = WEB / "img" / "emblems"
ART_MAPS = ROOT / "art" / "maps"
ART_EV = ROOT / "art" / "events"
ART_EM = ROOT / "art" / "emblems"

for d in (DIR_MAPS, DIR_EV, DIR_EM, ART_MAPS, ART_EV, ART_EM):
    d.mkdir(parents=True, exist_ok=True)

PW, PH = 200, 150
EW, EH = 160, 120
EM = 64

def seed_for(key: str) -> random.Random:
    h = hashlib.md5(f"evo-art-{ART_VER}:{key}".encode()).hexdigest()
    return random.Random(int(h[:8], 16))


def clamp(v, a=0, b=255):
    return max(a, min(b, int(v)))


def blend(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(clamp(a[i] + (b[i] - a[i]) * t) for i in range(3))


def put(px, x, y, c, w=None, h=None):
    w = w if w is not None else PW
    h = h if h is not None else PH
    if 0 <= x < w and 0 <= y < h:
        px[x, y] = c


def fill_rect(px, x0, y0, x1, y1, c, w=None, h=None):
    for y in range(y0, y1):
        for x in range(x0, x1):
            put(px, x, y, c, w, h)


def fill_ellipse(px, cx, cy, rx, ry, c, w=None, h=None):
    if rx <= 0 or ry <= 0:
        return
    for y in range(cy - ry - 1, cy + ry + 2):
        for x in range(cx - rx - 1, cx + rx + 2):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0:
                put(px, x, y, c, w, h)


def sky_grad(px, top, bot, w=PW, h=PH):
    for y in range(h):
        c = blend(top, bot, y / max(1, h - 1))
        for x in range(w):
            put(px, x, y, c, w, h)


def stars(px, rng, n=50, w=PW, h=PH, y_max=None):
    ym = y_max if y_max is not None else h // 3
    for _ in range(n):
        put(px, rng.randint(0, w - 1), rng.randint(0, ym),
            rng.choice([(220, 220, 230), (255, 240, 180), (180, 190, 220)]), w, h)


def sun(px, cx, cy, r, col=(255, 235, 140), w=PW, h=PH):
    fill_ellipse(px, cx, cy, r, r, col, w, h)
    fill_ellipse(px, cx - r // 3, cy - r // 3, max(1, r // 3), max(1, r // 3),
                 blend(col, (255, 255, 255), 0.4), w, h)


def ground(px, y0, c0, c1, w=PW, h=PH):
    for y in range(y0, h):
        t = (y - y0) / max(1, h - y0 - 1)
        c = blend(c0, c1, t)
        for x in range(w):
            n = 0.5 + 0.5 * math.sin(x * 0.17 + y * 0.09)
            put(px, x, y, blend(c, blend(c, (0, 0, 0), 0.15), n * 0.25), w, h)


def hills(px, base_y, color, amp=12, freq=0.06, w=PW, h=PH):
    for x in range(w):
        hy = base_y - int(amp * (0.55 + 0.45 * math.sin(x * freq)))
        for y in range(hy, base_y + 1):
            put(px, x, y, color, w, h)


def volcano(px, cx, ground_y, h=40, w=PW, hh=PH):
    for i in range(h):
        y = ground_y - i
        half = max(2, 28 - i // 2)
        fill_rect(px, cx - half, y, cx + half, y + 1, (55, 35, 30), w, hh)
    fill_ellipse(px, cx, ground_y - h, 8, 4, (255, 110, 30), w, hh)
    fill_ellipse(px, cx, ground_y - h - 2, 4, 2, (255, 220, 100), w, hh)


def meteor(px, ox, oy, w=PW, h=PH):
    for i in range(18):
        put(px, ox + i, oy + i // 2, (255, 210, 140) if i > 12 else (150, 160, 190), w, h)
    fill_ellipse(px, ox + 18, oy + 9, 3, 2, (255, 200, 80), w, h)


def upscale(img, ow, oh):
    return img.resize((ow, oh), Image.Resampling.NEAREST)


def save_dual(img, name: str, web_dir: Path, art_dir: Path):
    for dest in (web_dir, art_dir):
        path = dest / name
        img.save(path, optimize=True)



_FONT3 = {
    "A": (0b010, 0b101, 0b111, 0b101, 0b101),
    "B": (0b110, 0b101, 0b110, 0b101, 0b110),
    "C": (0b011, 0b100, 0b100, 0b100, 0b011),
    "D": (0b110, 0b101, 0b101, 0b101, 0b110),
    "E": (0b111, 0b100, 0b110, 0b100, 0b111),
    "F": (0b111, 0b100, 0b110, 0b100, 0b100),
    "G": (0b011, 0b100, 0b101, 0b101, 0b011),
    "H": (0b101, 0b101, 0b111, 0b101, 0b101),
    "I": (0b111, 0b010, 0b010, 0b010, 0b111),
    "J": (0b111, 0b001, 0b001, 0b101, 0b010),
    "K": (0b101, 0b101, 0b110, 0b101, 0b101),
    "L": (0b100, 0b100, 0b100, 0b100, 0b111),
    "M": (0b101, 0b111, 0b111, 0b101, 0b101),
    "N": (0b101, 0b111, 0b111, 0b111, 0b101),
    "O": (0b010, 0b101, 0b101, 0b101, 0b010),
    "P": (0b110, 0b101, 0b110, 0b100, 0b100),
    "Q": (0b010, 0b101, 0b101, 0b111, 0b011),
    "R": (0b110, 0b101, 0b110, 0b101, 0b101),
    "S": (0b011, 0b100, 0b010, 0b001, 0b110),
    "T": (0b111, 0b010, 0b010, 0b010, 0b010),
    "U": (0b101, 0b101, 0b101, 0b101, 0b111),
    "V": (0b101, 0b101, 0b101, 0b101, 0b010),
    "W": (0b101, 0b101, 0b111, 0b111, 0b101),
    "X": (0b101, 0b101, 0b010, 0b101, 0b101),
    "Y": (0b101, 0b101, 0b010, 0b010, 0b010),
    "Z": (0b111, 0b001, 0b010, 0b100, 0b111),
    "0": (0b111, 0b101, 0b101, 0b101, 0b111),
    "1": (0b010, 0b110, 0b010, 0b010, 0b111),
    "2": (0b110, 0b001, 0b010, 0b100, 0b111),
    "3": (0b110, 0b001, 0b010, 0b001, 0b110),
    "4": (0b101, 0b101, 0b111, 0b001, 0b001),
    "5": (0b111, 0b100, 0b110, 0b001, 0b110),
    "6": (0b011, 0b100, 0b110, 0b101, 0b010),
    "7": (0b111, 0b001, 0b010, 0b010, 0b010),
    "8": (0b010, 0b101, 0b010, 0b101, 0b010),
    "9": (0b010, 0b101, 0b011, 0b001, 0b110),
    "-": (0b000, 0b000, 0b111, 0b000, 0b000),
    ".": (0b000, 0b000, 0b000, 0b000, 0b010),
}


def hsv_rgb(h, s, v):
    i = int(h * 6); f = h * 6 - i
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    i %= 6
    r, g, b = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i]
    return (clamp(r * 255), clamp(g * 255), clamp(b * 255))


def id_hash_int(key: str) -> int:
    return int(hashlib.md5(f"evo-sig:{key}".encode()).hexdigest()[:8], 16)


def color_from_id(key: str, s=0.62, v=0.92):
    return hsv_rgb((id_hash_int(key) % 360) / 360.0, s, v)


def mono_letters(node: dict) -> str:
    """3-letter code: name initial + 2 hash letters → visually unique among 883."""
    nid = (node.get("id") or "").strip()
    raw = nid[2:] if nid.startswith("g-") else nid
    letters = [c.upper() for c in raw if c.isalpha()]
    h = id_hash_int(nid or "x")
    a = letters[0] if letters else chr(65 + (h % 26))
    b = chr(65 + (h % 26))
    c = chr(65 + ((h // 26) % 26))
    return a + b + c


def draw_char(px, ch, x0, y0, color, scale=1, w=EM, h=EM):
    rows = _FONT3.get(ch.upper())
    if not rows:
        return
    for ry, bits in enumerate(rows):
        for rx in range(3):
            if bits & (1 << (2 - rx)):
                for dy in range(scale):
                    for dx in range(scale):
                        put(px, x0 + rx * scale + dx, y0 + ry * scale + dy, color, w, h)


def draw_mono(px, text, x0, y0, color, scale=2, w=EM, h=EM):
    dark = (12, 10, 8)
    for i, ch in enumerate(text[:3]):
        ox = x0 + i * (3 * scale + 1)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            draw_char(px, ch, ox + dx, y0 + dy, dark, scale, w, h)
        draw_char(px, ch, ox, y0, color, scale, w, h)



def stamp_label(img, text, color=(255, 230, 160)):
    px = img.load()
    w, h = img.size
    label = "".join(ch for ch in text.upper() if ch.isalnum() or ch in "-_")[:12]
    if not label:
        return img
    fill_rect(px, 2, h - 12, w - 2, h - 2, (10, 8, 6), w, h)
    x = 4
    for ch in label:
        draw_char(px, ch, x, h - 10, color, scale=1, w=w, h=h)
        x += 4
        if x > w - 6:
            break
    return img



