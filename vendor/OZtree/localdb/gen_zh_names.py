#!/usr/bin/env python3
"""Build localdb/zh_names.json: OTT → zh label from taxon_intros + index.json."""
from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
INTROS = os.path.join(ROOT, "vendor", "OZtree", "taxon_intros.json")
INDEX = os.path.join(ROOT, "evo-novel", "graph", "index.json")
SPINE = os.path.join(ROOT, "evo-novel", "graph", "web", "data", "clade_spine.json")
OUT = os.path.join(HERE, "zh_names.json")

# Same table as resolve_story_otts.CURATED_OTT — keep in sync.
CURATED_OTT = {
    "biota": 93302,
    "bacteria": 844192,
    "eukaryota": 304358,
    "animalia": 691846,
    "plantae": 5268475,
    "embryophyta": 56610,
    "fungi": 352914,
    "cyanobacteria": 225495,
    "chordata": 125642,
    "tetrapoda": 229562,
    "amniota": 229560,
    "mammalia": 244265,
    "primates": 913935,
    "homo sapiens": 770315,
    "aves": 81461,
    "insecta": 1062253,
    "arthropoda": 632179,
    "cnidaria": 641033,
    "testudines": 639666,
    "squamata": 35888,
    "columba": 938415,
    "porifera": 67819,
    "mollusca": 802117,
    "annelida": 941620,
    "echinodermata": 451020,
    "vertebrata": 801601,
    "hominidae": 770311,
    "chlorophyta": 979501,
    "glaucophyta": 664970,
    "opisthokonta": 332573,
    "choanoflagellata": 202765,
    "myriapoda": 177526,
    "nematoda": 395057,
    "chondrichthyes": 278108,
    "actinopterygii": 773483,
    "sarcopterygii": 458402,
    "amphibia": 544595,
    "gymnospermae": 5296507,
    "euryarchaeota": 635958,
    "tardigrada": 111438,
    "chelicerata": 1041457,
    "hexapoda": 568991,
    "foraminifera": 936399,
}


def index_otts() -> dict[str, int]:
    with open(INDEX, encoding="utf-8") as f:
        idx = json.load(f)
    out: dict[str, int] = {}
    for n in idx.get("nodes") or []:
        name = (n.get("scientific_name") or "").strip().lower()
        ott = n.get("ott")
        if name and ott:
            out[name] = int(ott)
    return out


def spine_otts() -> dict[str, int | None]:
    """Spine key and sci_name → ott. Null means the spine owns the name and index must not fill it."""
    with open(SPINE, encoding="utf-8") as f:
        rows = json.load(f)
    out: dict[str, int | None] = {}
    for row in rows:
        ott = row.get("ott")
        value = int(ott) if ott else None
        for raw in (row.get("key"), row.get("sci_name")):
            name = (raw or "").strip().lower()
            if name:
                out[name] = value
    return out


def main() -> int:
    intros = json.load(open(INTROS, encoding="utf-8"))["by_name"]
    want = {k: rec["label_zh"] for k, rec in intros.items() if rec.get("label_zh")}
    spine = spine_otts()
    otts = {}
    otts.update(CURATED_OTT)
    for name, ott in index_otts().items():
        if name in spine:
            continue
        otts[name] = ott
    for name, ott in spine.items():
        if ott:
            otts[name] = ott
        else:
            otts.pop(name, None)

    by_ott = {}
    unresolved = []
    for key, zh in want.items():
        ott = otts.get(key)
        if not ott:
            unresolved.append(key)
            continue
        by_ott[str(ott)] = zh

    payload = {
        "meta": {
            "note": "OTT → zh label. Sources: taxon_intros label_zh + index.json / curated OTT.",
            "updated": "2026-08-21",
            "count": len(by_ott),
            "unresolved": unresolved,
        },
        "by_ott": by_ott,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("wrote", OUT, "n=", len(by_ott), "unresolved", unresolved)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
