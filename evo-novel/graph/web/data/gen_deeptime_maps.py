#!/usr/bin/env python3
"""Generate Scotese-style equirectangular textures for the deep-time periods.

The Ancient Earth / Scotese paleogeography textures only reach 600 Ma. The 8
pre-600 Ma periods (Siderian..Tonian) have no real paleogeography, so we paint
stylized-but-plausible maps in the *same visual grammar* as the Scotese plates
(dark-blue deep water, cyan shelves, olive->tan->grey->white land-by-elevation),
deterministically per period, driven by each period's continent configuration,
ice and colours from earth_state.json.

These are SCHEMATIC (not paleogeography): supercontinent periods get one clumped
landmass, breakup/assembly periods get more fragments; ice level adds polar caps.
Precambrian land is biased barren (tan/grey, no land plants) rather than lush.

Output: vendor/ancient-earth/images/deeptime/<id>.jpg (750x375, 2:1).
Seed = period id, so re-runs are byte-stable.

Usage: python3 gen_deeptime_maps.py
"""
import hashlib
import json
import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "earth_state.json")
# .../evo-novel/graph/web/data -> project root is 4 up
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
OUTDIR = os.path.join(ROOT, "vendor", "ancient-earth", "images", "deeptime")

W, H = 750, 375

# Scotese-style palette (sampled from images/scrape/*Marect.jpg)
DEEP = np.array([1, 57, 91])        # deep ocean
SHELF = np.array([96, 210, 235])    # shallow/coastal cyan
LAND_LOW = np.array([104, 116, 78])  # low elevation (olive)
LAND_MID = np.array([150, 134, 92])  # mid (tan)
LAND_HI = np.array([176, 150, 112])  # high (brown-tan, not pale)
PEAK = np.array([238, 238, 240])     # peaks / ice (sparse)

# Hadean molten palette: glowing magma "ocean" + dark solidified basalt crust.
LAVA_HOT = np.array([255, 200, 70])   # hottest (deep) magma
LAVA_COOL = np.array([150, 35, 20])   # cooler magma near crust
CRUST = np.array([55, 45, 45])        # dark basaltic crust rafts

# Per-period continental style: land fraction, clumping (0..1 supercontinent),
# number of continental seeds. Derived from the ICS/PALEOMAP narrative.
STYLE = {
    # Hadean/Archean: Earth's birth -> origin of life. Little continental crust yet;
    # land fraction grows through the Archean. Hadean is a molten world (lava ocean).
    "hadean":     dict(land=0.08, clump=0.20, seeds=9, molten=True),  # magma ocean + dark basalt crust
    "eoarchean":  dict(land=0.06, clump=0.30, seeds=7),   # tiny protocontinents, ocean world
    "paleoarchean":dict(land=0.10, clump=0.40, seeds=6),  # Pilbara/Barberton cratons growing
    "mesoarchean":dict(land=0.14, clump=0.50, seeds=5),
    "neoarchean": dict(land=0.20, clump=0.60, seeds=4),   # cratonization peak
    "siderian":   dict(land=0.26, clump=0.25, seeds=6),   # Kenorland breakup / pre-Nuna
    "rhyacian":   dict(land=0.28, clump=0.45, seeds=4),   # Nuna assembly (+ Huronian ice)
    "orosirian":  dict(land=0.32, clump=0.75, seeds=2),   # Nuna orogeny / supercontinent
    "statherian": dict(land=0.33, clump=0.80, seeds=2),   # Nuna supercontinent
    # Mesoproterozoic: deliberately distinct land fractions / clumping so neighbouring
    # "boring billion" maps are not lookalikes (Phase 3 imagery distinctness).
    "calymmian":  dict(land=0.28, clump=0.45, seeds=4),   # Nuna -> Rodinia (more fragments)
    "ectasian":   dict(land=0.32, clump=0.65, seeds=3),   # mid transition
    "stenian":    dict(land=0.35, clump=0.85, seeds=2),   # Rodinia assembly
    "tonian":     dict(land=0.31, clump=0.55, seeds=4),   # Rodinia begins breakup
    # Optional snowball / Pannotia schematics (product globe uses Scotese 600 Ma for
    # Cryogenian/Ediacaran; these exist if texture policy switches back to deeptime).
    "cryogenian": dict(land=0.34, clump=0.50, seeds=3, ice="global"),
    "ediacaran":  dict(land=0.30, clump=0.40, seeds=4),
}


def seed_of(pid):
    return int(hashlib.md5(("evo-deeptime:" + pid).encode()).hexdigest()[:8], 16)


def fractal_noise(rng, shape, octaves=5, persistence=0.55):
    """Fractal value noise, seamless (periodic) in the X (longitude) axis."""
    h, w = shape
    out = np.zeros(shape, dtype=float)
    amp, total = 1.0, 0.0
    for o in range(octaves):
        gw = max(2, 2 ** (o + 2))          # coarse grid width (periodic)
        gh = max(2, gw // 2)
        grid = rng.random((gh, gw))
        # wrap in x by tiling one extra column; interpolate to full res
        gridx = np.concatenate([grid, grid[:, :1]], axis=1)   # periodic seam
        img = np.asarray(Image.fromarray((gridx * 255).astype("uint8"))
                         .resize((w + 1, h), Image.BILINEAR), dtype=float)[:, :w] / 255.0
        out += amp * img
        total += amp
        amp *= persistence
    return out / total


def lat_weight(h):
    """Column of latitudes 90..-90 -> gentle taper (less land at very poles)."""
    lat = np.linspace(90, -90, h)
    return lat


def build_period(pid, st):
    rng = np.random.default_rng(seed_of(pid))
    style = STYLE[pid]

    elev = fractal_noise(rng, (H, W), octaves=6, persistence=0.55)

    # Continental clumping: add broad gaussian bumps at seeded longitudes/latitudes.
    lon = np.linspace(-np.pi, np.pi, W, endpoint=False)
    lat = np.deg2rad(np.linspace(85, -85, H))
    LON, LAT = np.meshgrid(lon, lat)
    bump = np.zeros((H, W))
    for _ in range(style["seeds"]):
        clon = rng.uniform(-np.pi, np.pi)
        clat = rng.uniform(-0.9, 0.9)
        # great-circle-ish angular distance (periodic in lon)
        dlon = np.arctan2(np.sin(LON - clon), np.cos(LON - clon))
        d2 = (dlon ** 2) + ((LAT - clat) ** 2) * 1.4
        spread = 0.7 + (1.0 - style["clump"]) * 0.9
        bump += np.exp(-d2 / (2 * spread * spread))
    bump /= bump.max() + 1e-9

    field = (1 - style["clump"]) * elev + style["clump"] * (0.35 * elev + 0.65 * bump)
    # slight pole taper so continents sit in mid-latitudes like the Scotese plates
    field *= (0.72 + 0.28 * np.cos(LAT))

    # sea level: pick threshold so land fraction ~ style['land']
    thr = np.quantile(field, 1.0 - style["land"])
    land_mask = field >= thr

    # ---- colour ----
    img = np.zeros((H, W, 3), dtype=float)

    if style.get("molten"):
        # Magma ocean: hotter (brighter) toward the deep, cooling to maroon at crust
        # edges; land_mask becomes dark basaltic crust rafts. Distinct "newborn Earth".
        ocean = ~land_mask
        depth = np.clip((thr - field) / (thr - field.min() + 1e-9), 0, 1)  # 0 coast .. 1 deep
        glow = fractal_noise(rng, (H, W), octaves=4)  # mottled hot spots
        hot = np.clip(depth * 0.7 + glow * 0.4, 0, 1)
        for c in range(3):
            img[..., c][ocean] = (LAVA_COOL[c] + (LAVA_HOT[c] - LAVA_COOL[c]) * hot)[ocean]
            img[..., c][land_mask] = CRUST[c]
        # a few incandescent cracks through the crust
        cracks = (fractal_noise(rng, (H, W), octaves=6) > 0.72) & land_mask
        for c in range(3):
            img[..., c][cracks] = LAVA_HOT[c] * 0.85
        return Image.fromarray(np.clip(img, 0, 255).astype("uint8"), "RGB")

    # ocean: thin cyan coastal shelf, deep navy everywhere else (matches Scotese,
    # whose shallow band hugs the coasts rather than filling the basin).
    ocean = ~land_mask
    depth = np.clip((thr - field) / (thr - field.min() + 1e-9), 0, 1)  # 0 coast .. 1 deep
    shelf = np.clip(1.0 - depth * 4.5, 0.0, 1.0)                       # cyan only nearest ~22%
    for c in range(3):
        img[..., c][ocean] = (DEEP[c] + (SHELF[c] - DEEP[c]) * shelf)[ocean]

    # land: elevation ramp low->mid->hi->peak, biased barren via period land_rgb
    barren = np.array(st.get("land_rgb", [130, 115, 85]), dtype=float)
    le = np.clip((field - thr) / (field.max() - thr + 1e-9), 0, 1)  # 0 coast .. 1 high
    low = 0.5 * LAND_LOW + 0.5 * barren            # barren-bias the lowlands
    for c in range(3):
        ramp = np.where(le < 0.55, low[c] + (LAND_MID[c] - low[c]) * (le / 0.55),
                np.where(le < 0.94, LAND_MID[c] + (LAND_HI[c] - LAND_MID[c]) * ((le - 0.55) / 0.39),
                         LAND_HI[c] + (PEAK[c] - LAND_HI[c]) * ((le - 0.94) / 0.06)))
        img[..., c][land_mask] = ramp[land_mask]

    # ice caps: whiten polar bands by ice level
    ice = st.get("ice", "none")
    cap = {"none": 0.0, "montane": 0.04, "polar": 0.10, "extensive": 0.18, "global": 0.5}.get(ice, 0.0)
    if cap > 0:
        latdeg = np.abs(np.linspace(90, -90, H))
        capw = np.clip((latdeg - (90 - cap * 180)) / (cap * 180 + 1e-9), 0, 1)  # 0..1 toward poles
        capw = (capw[:, None] * np.ones((1, W)))
        # a little noise so caps aren't perfect circles
        capw *= (0.7 + 0.3 * fractal_noise(rng, (H, W), octaves=3))
        for c in range(3):
            img[..., c] = img[..., c] * (1 - capw) + PEAK[c] * capw

    return Image.fromarray(np.clip(img, 0, 255).astype("uint8"), "RGB")


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    data = json.load(open(STATE, encoding="utf-8"))
    by_id = {p["id"]: p for p in data["periods"]}
    made = []
    for pid in STYLE:
        st = by_id.get(pid, {})
        im = build_period(pid, st)
        out = os.path.join(OUTDIR, pid + ".jpg")
        im.save(out, quality=88)
        made.append(pid)
    print("wrote", len(made), "deep-time maps ->", os.path.relpath(OUTDIR, ROOT))
    print("  ", ", ".join(made))


if __name__ == "__main__":
    main()
