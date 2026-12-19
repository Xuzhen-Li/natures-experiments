#!/usr/bin/env python3
"""Resolve index.json scientific_name → ott / oz_pinpoint.

Tries local serve_evo /API/pinpoints.json, then a curated OneZoom OTT table.
Failures stay unresolved (never invent a silent success).
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
INDEX = os.path.join(ROOT, "evo-novel", "graph", "index.json")
API = os.environ.get("EVO_API", "http://127.0.0.1:8790/API")

# Common OneZoom / Open Tree OTTs for flagship names (used if API miss).
# [待确认] if live pinpoints disagree — script prefers API.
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


def fetch_pinpoint(name: str) -> int | None:
    pp = "@" + name.replace(" ", "_")
    url = API.rstrip("/") + "/pinpoints.json?" + urllib.parse.urlencode({"pinpoints": pp})
    try:
        with urllib.request.urlopen(url, timeout=8) as r:
            data = json.loads(r.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError):
        return None
    rows = data if isinstance(data, list) else data.get("pinpoints") or data.get("results") or []
    if not rows:
        return None
    row = rows[0] if isinstance(rows[0], dict) else {}
    ott = row.get("ott") or row.get("OTT")
    try:
        return int(ott) if ott is not None else None
    except (TypeError, ValueError):
        return None


def resolve_one(name: str) -> tuple[int | None, str]:
    key = name.strip().lower()
    ott = fetch_pinpoint(name)
    if ott:
        return ott, "api"
    if key in CURATED_OTT:
        return CURATED_OTT[key], "curated"
    return None, "miss"


def main() -> int:
    with open(INDEX, encoding="utf-8") as f:
        data = json.load(f)
    failed = []
    for n in data["nodes"]:
        # place_chapters.py owns ott for nodes that author pov_clade (including null).
        if "pov_clade" in n:
            continue
        name = (n.get("scientific_name") or "").strip()
        ott, src = resolve_one(name)
        if ott is None:
            n["unresolved"] = True
            n["unresolved_reason"] = f"no ott for {name!r}"
            n.pop("ott", None)
            n.pop("oz_pinpoint", None)
            failed.append(n["id"] + ":" + name)
            continue
        n["ott"] = ott
        n["oz_pinpoint"] = "@" + name.replace(" ", "_") + "=" + str(ott)
        n.pop("unresolved", None)
        n.pop("unresolved_reason", None)
        n["ott_source"] = src
    with open(INDEX, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    if failed:
        print("UNRESOLVED:", ", ".join(failed), file=sys.stderr)
        return 1
    print("resolved", len(data["nodes"]), "nodes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
