#!/usr/bin/env python3
"""Build a clean deep-time ribbon (earth_timeline.json) for the fractal explorer.

One entry per ICS period that has a reconstruction illustration, ordered old->new,
with real from/to ages (Ma), eon color, and bilingual blurb. This is the honest
"Earth History" layer fused into the tree page: a geologic reference ribbon, not a
false per-taxon age axis.
"""
import json
import os

WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK = os.path.join(WEB, "data", "network-pack.json")
OUT = os.path.join(WEB, "data", "earth_timeline.json")
IMGDIR = os.path.join(WEB, "img", "maps")

# eon of each period -> band color (our scheme, not IUCN)
BAND_COLOR = {
    "hadean": "#5b3a2e", "archean": "#6a3f6a", "proterozoic": "#3f6a7a",
    "paleozoic": "#3f7a5a", "mesozoic": "#7a6a3f", "cenozoic": "#7a4f3f",
}
# period id -> eon band (for coloring)
ERA_OF = {
    "siderian": "proterozoic", "rhyacian": "proterozoic", "orosirian": "proterozoic",
    "statherian": "proterozoic", "calymmian": "proterozoic", "ectasian": "proterozoic",
    "stenian": "proterozoic", "tonian": "proterozoic", "cryogenian": "proterozoic",
    "ediacaran": "proterozoic",
    "cambrian": "paleozoic", "ordovician": "paleozoic", "silurian": "paleozoic",
    "devonian": "paleozoic", "carboniferous": "paleozoic", "permian": "paleozoic",
    "triassic": "mesozoic", "jurassic": "mesozoic", "cretaceous": "mesozoic",
    "paleogene": "cenozoic", "neogene": "cenozoic", "quaternary": "cenozoic",
}


def main():
    d = json.load(open(PACK))
    periods = [p for p in d["periods"] if p["rank"] == "period"]
    periods.sort(key=lambda p: -p["base_ma"])   # old -> new

    rows = []
    for i, p in enumerate(periods):
        base = p["base_ma"]                      # older boundary
        top = periods[i + 1]["base_ma"] if i + 1 < len(periods) else 0.0
        slug = p["name_en"].lower()
        img = f"img/maps/period-{slug}.png"
        if not os.path.exists(os.path.join(WEB, img)):
            img = None
        band = ERA_OF.get(p["id"], "proterozoic")
        rows.append({
            "id": p["id"],
            "name_zh": p["name_zh"], "name_en": p["name_en"],
            "from_ma": base, "to_ma": top,
            "band": band, "color": BAND_COLOR.get(band, "#556"),
            "img": img,
            "blurb_zh": p.get("blurb_zh") or p.get("note") or "",
            "blurb_en": p.get("blurb_en") or "",
        })

    eons = []
    for e in d.get("eons", []):
        eb = d.get("era_blurbs", {}).get(e["id"], {})
        eons.append({
            "id": e["id"], "from_ma": e["from"] * 1000, "to_ma": e["to"] * 1000,
            "color": BAND_COLOR.get(e["id"], "#556"),
            "blurb_zh": eb.get("zh", ""), "blurb_en": eb.get("en", ""),
            "img": f"img/maps/map-{e['id']}.png"
            if os.path.exists(os.path.join(IMGDIR, f"map-{e['id']}.png")) else None,
        })

    out = {
        "meta": {"source": "ICS chart + project reconstructions",
                 "note": "geologic reference ribbon; illustrations are reconstructions, not paleogeographic maps"},
        "eons": eons,
        "periods": rows,
    }
    json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(rows)} periods, {len(eons)} eons, "
          f"{sum(1 for r in rows if r['img'])} with illustration")


if __name__ == "__main__":
    main()
