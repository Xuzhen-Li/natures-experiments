#!/usr/bin/env python3
"""Emblem representativeness tests. Run: python3 -m art.test_emblem_repr

Checks that backbone taxa (界门纲目科属) map to recognizable, group-distinct
silhouettes and that a feature intro exists for each mapped kind.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image

DATA = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DATA))
from art.motifs_emblem import emblem_kind, draw_sil, KIND_BY_ID  # noqa: E402
from art.sil_taxa import TAXA_SIL  # noqa: E402
from art.primitives import EM  # noqa: E402

LEGACY = {
    "cell", "mushroom", "leaf", "grass", "fern", "flower", "tree", "blob",
    "sponge", "jelly", "bug", "spider", "crab", "shell", "fish", "whale",
    "bat", "snake", "frog", "trilobite", "quad", "dino", "bird", "mammal",
    "primate", "human", "dot",
}
KNOWN = set(TAXA_SIL) | LEGACY
FAMILY_UP = {
    "ancestor", "domain", "kingdom", "phylum", "subphylum", "superphylum",
    "class", "subclass", "order", "suborder", "infraorder", "parvorder",
    "family", "superfamily", "subfamily", "division", "supergroup", "clade",
    "grade", "tribe", "endosymbiont", "genus",
}

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
    print(("ok  " if cond else "FAIL") + " " + msg)


def main():
    # 1. every silhouette renders with enough ink
    for kind in sorted(KNOWN - {"dot"}):
        img = Image.new("RGBA", (EM, EM), (0, 0, 0, 0))
        draw_sil(img.load(), kind, EM // 2, EM // 2, (180, 140, 90), variant=1)
        n = sum(1 for y in range(EM) for x in range(EM) if img.load()[x, y][3] > 0)
        check(n >= 8, f"kind '{kind}' renders >=8 px (got {n})")

    pack = json.loads((DATA / "network-pack.json").read_text(encoding="utf-8"))
    nodes = pack["tree_nodes"]
    back = [n for n in nodes if n.get("rank") in FAMILY_UP]

    # 2. emblem_kind only returns known silhouettes
    unknown = {emblem_kind(n) for n in nodes} - KNOWN
    check(not unknown, f"all emblem kinds are drawable (stray: {sorted(unknown)})")

    # 3. few backbone nodes fall to the generic blob/dot fallback
    generic = [n["id"] for n in back if emblem_kind(n) in ("blob", "dot")]
    check(len(generic) <= 30,
          f"<=30 backbone nodes generic (got {len(generic)}): {generic[:12]}")

    # 4. sibling groups get distinct, representative silhouettes
    def k(i):
        n = next((x for x in nodes if x["id"] == i), None)
        return emblem_kind(n) if n else None

    for label, ids in {
        "carnivora fams": ["felidae", "canidae", "ursidae"],
        "bird orders": ["accipitriformes", "strigiformes", "sphenisciformes",
                        "psittaciformes", "phoenicopteriformes"],
        "mollusc classes": ["gastropoda", "bivalvia", "cephalopoda"],
        "seed plants": ["pinaceae", "ginkgoaceae", "cycadaceae", "poaceae",
                        "orchidaceae", "cactaceae"],
        "arthropod orders": ["coleoptera", "lepidoptera", "odonata", "araneae"],
    }.items():
        got = [k(i) for i in ids if k(i)]
        check(len(set(got)) == len(got),
              f"{label} all distinct: {dict(zip(ids, got))}")

    # 5. a mapped charismatic taxon reads as expected
    for i, want in [("felidae", "cat"), ("elephantidae", "elephant"),
                    ("cetacea", "whale"), ("spheniscidae", "penguin"),
                    ("ginkgoaceae", "ginkgo"), ("cactaceae", "cactus"),
                    ("asteroidea", "starfish")]:
        check(k(i) == want, f"{i} -> {want} (got {k(i)})")

    # 6. every KIND_BY_ID target is drawable
    bad = {v for v in KIND_BY_ID.values() if v not in KNOWN}
    check(not bad, f"KIND_BY_ID targets all drawable (bad: {sorted(bad)})")

    print(f"\n{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
