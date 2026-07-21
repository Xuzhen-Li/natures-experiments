#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build network-pack.json(+.js): emblematic genera, ages, baked tidy-tree layout.

Layout: parent→child cladogram (OneZoom/book-tree style), NOT PoE scatter.
Policy: 1 genus tip per family lacking genus children (OpenStax-style scaffold).
Not NCBI-complete. Ages are textbook heuristics → mark pending where needed.
"""
from __future__ import annotations

import json
import math
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CANON = ROOT / "canon-pack.json"
OUT_JSON = ROOT / "network-pack.json"
OUT_JS = ROOT / "network-pack.js"

EONS = [
    ("hadean", 4.567, 4.0),
    ("archean", 4.0, 2.5),
    ("proterozoic", 2.5, 0.5388),
    ("paleozoic", 0.5388, 0.2519),
    ("mesozoic", 0.2519, 0.066),
    ("cenozoic", 0.066, 0.0),
]

# Wide PoE canvas — lanes far apart so clusters breathe
LANE_X = {
    "mol": 280,
    "bac": 720,
    "arc": 1400,
    "protist": 1900,
    "fungi": 2200,
    "euk": 2500,
    "plantae": 3000,
    "animalia": 3500,
    "metazoa": 3500,
}

RANK_W = {
    "ancestor": 0, "domain": 1, "supergroup": 2, "kingdom": 2, "superphylum": 3,
    "phylum": 4, "division": 4, "endosymbiont": 4, "subphylum": 5, "clade": 5,
    "grade": 5, "class": 6, "subclass": 6, "order": 7, "suborder": 7,
    "infraorder": 7, "parvorder": 7, "superfamily": 7, "family": 8,
    "subfamily": 8, "tribe": 8, "genus": 9, "species": 10,
}


def approx_ga_from_y(y) -> float:
    if y is None:
        return 1.0
    y = max(0.0, min(5.0, float(y)))
    return 4.2 - (y / 5.0) * 4.2


def band_for_ga(ga: float) -> str:
    for name, a, b in EONS:
        if ga <= a + 1e-9 and ga > b - 1e-9:
            return name
        if name == "cenozoic" and ga <= a:
            return name
    return "proterozoic"


def lane_for(node: dict) -> str:
    c = (node.get("clade") or "").lower()
    if c in LANE_X:
        return c
    if c in ("bac", "bacteria"):
        return "bac"
    if c in ("arc", "archaea"):
        return "arc"
    if c in ("euk", "eukarya"):
        return "euk"
    return "euk"


def type_genus_labels(fam: dict) -> tuple[str, str, str]:
    """Return (id, zh, en) for emblematic genus under family."""
    fid = fam["id"]
    en = fam.get("label_en") or fam.get("name_en") or fid
    zh = fam.get("label_zh") or fam.get("name_zh") or en
    stem = re.sub(r"(aceae|idae|ales|inae)$", "", en, flags=re.I)
    if not stem or stem == en:
        stem = re.sub(r"[^a-zA-Z]+", "", en)[:8] or fid
    genus_en = stem[:1].upper() + stem[1:].lower() if stem else fid
    # Latin-ish: Felidae→Felis-style truncation already; append -us if looks like stem
    if not genus_en.endswith(("us", "a", "is", "es", "um", "on")):
        genus_en = genus_en + "us" if len(genus_en) > 2 else genus_en
    gid = "g-" + fid
    genus_zh = zh.replace("科", "属") if "科" in zh else (zh + "属")
    return gid, genus_zh, genus_en


def build_index(nodes, edges):
    by_id = {n["id"]: n for n in nodes}
    children = defaultdict(list)
    parent = {}
    for e in edges:
        if len(e) > 2 and e[2] == "dash":
            continue
        a, b = e[0], e[1]
        parent[b] = a
        children[a].append(b)
    return by_id, children, parent


def main():
    pack = json.loads(CANON.read_text(encoding="utf-8"))
    nodes = [dict(n) for n in pack["tree_nodes"]]
    edges = [list(e) for e in pack["edges"]]
    by_id, children, parent = build_index(nodes, edges)

    # Existing genus under family
    has_genus_child = set()
    for n in nodes:
        if n.get("rank") == "genus":
            p = parent.get(n["id"])
            if p:
                has_genus_child.add(p)

    added = 0
    for n in list(nodes):
        if n.get("rank") != "family":
            continue
        if n["id"] in has_genus_child:
            continue
        gid, gzh, gen = type_genus_labels(n)
        if gid in by_id:
            continue
        ga = approx_ga_from_y(n.get("y"))
        gnode = {
            "id": gid,
            "label_zh": gzh,
            "label_en": gen,
            "rank": "genus",
            "clade": n.get("clade") or "euk",
            "color": n.get("color") or "#888888",
            "y": n.get("y"),
            "x": n.get("x"),
            "appear_ga": round(ga * 0.98, 4),
            "extinct_ga": None,
            "pending": True,
            "sources": n.get("sources") or ["openstax"],
            "detail_zh": f"教材级代表属（示意）· 隶属 {n.get('label_zh', n['id'])}",
            "detail_en": f"Emblematic genus tip under {gen} family scaffold [待确认]",
            "first_zh": n.get("first_zh") or "",
            "first_en": n.get("first_en") or "",
            "confidence": "scaffold",
        }
        nodes.append(gnode)
        edges.append([n["id"], gid])
        by_id[gid] = gnode
        children[n["id"]].append(gid)
        parent[gid] = n["id"]
        added += 1

    # Ages for all nodes
    for n in nodes:
        if n.get("appear_ga") is None:
            n["appear_ga"] = round(approx_ga_from_y(n.get("y")), 4)
        if "extinct_ga" not in n:
            n["extinct_ga"] = None
        n["band"] = band_for_ga(float(n["appear_ga"]))
        n["lane"] = lane_for(n)
        n["rank_w"] = RANK_W.get(n.get("rank"), 5)

    # ─── Tidy cladogram (parent→child), OneZoom / book-tree family ───
    LANE_ORDER = {"mol": 0, "bac": 1, "arc": 2, "protist": 3, "fungi": 4,
                  "euk": 5, "plantae": 6, "animalia": 7, "metazoa": 7}

    def sort_key(nid: str):
        n = by_id.get(nid) or {}
        return (LANE_ORDER.get(n.get("lane") or "euk", 5),
                n.get("appear_ga") or 0, n.get("label_en") or nid)

    for pid in list(children.keys()):
        children[pid] = sorted(children[pid], key=sort_key)

    roots = [n["id"] for n in nodes if n["id"] not in parent]
    if "luca" in by_id:
        roots = ["luca"] + [r for r in roots if r != "luca"]
    roots = sorted(roots, key=sort_key)

    depth: dict[str, int] = {}

    def walk_depth(nid: str, d: int):
        depth[nid] = d
        for c in children.get(nid, []):
            walk_depth(c, d + 1)

    for r in roots:
        walk_depth(r, 0)

    leaves: list[str] = []

    def collect_leaves(nid: str):
        kids = children.get(nid, [])
        if not kids:
            leaves.append(nid)
            return
        for c in kids:
            collect_leaves(c)

    for r in roots:
        collect_leaves(r)

    n_leaves = max(1, len(leaves))
    max_d = max(depth.values()) if depth else 1
    # Square-ish canvas so fitAll is not a thin ribbon (was ~3.2:1 wide)
    gap_y = max(8.0, min(14.0, 4200.0 / n_leaves))
    depth_gap = max(140.0, min(220.0, 5200.0 / max(1, max_d)))
    ox, oy = 80.0, 48.0

    pos: dict[str, dict] = {}
    for i, lid in enumerate(leaves):
        pos[lid] = {"x": ox + depth.get(lid, 0) * depth_gap, "y": oy + i * gap_y}

    def place(nid: str) -> dict:
        if nid in pos:
            return pos[nid]
        kids = children.get(nid, [])
        if not kids:
            pos[nid] = {"x": ox + depth.get(nid, 0) * depth_gap, "y": oy}
            return pos[nid]
        ys = [place(c)["y"] for c in kids]
        pos[nid] = {
            "x": ox + depth.get(nid, 0) * depth_gap,
            "y": sum(ys) / len(ys),
        }
        return pos[nid]

    for r in roots:
        place(r)
    # ensure every node placed (orphans)
    for n in nodes:
        if n["id"] not in pos:
            place(n["id"])

    for n in nodes:
        p = pos[n["id"]]
        n["x"] = round(p["x"], 2)
        n["y"] = round(p["y"], 2)
        n["depth"] = depth.get(n["id"], 0)
        n["is_leaf"] = n["id"] in set(leaves)

    # Media: prefer local pixel emblems; examples still from taxon-media.py
    import importlib.util
    _em_dir = ROOT.parent / "img" / "emblems"
    for n in nodes:
        safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in n["id"])
        local = _em_dir / f"{safe}.png"
        if local.exists():
            n["thumb"] = f"img/emblems/{safe}.png"
            n["thumb_src"] = "pixel-emblem"
    _tm_path = ROOT / "taxon-media.py"
    if _tm_path.exists():
        _spec = importlib.util.spec_from_file_location("taxon_media", _tm_path)
        _tm = importlib.util.module_from_spec(_spec)
        _spec.loader.exec_module(_tm)
        for n in nodes:
            m = _tm.TAXON_MEDIA.get(n["id"]) or _tm.RANK_FALLBACK.get(n.get("rank"), {})
            if m.get("thumb") and not n.get("thumb"):
                n["thumb"] = m["thumb"]
            if m.get("example_zh"):
                n["example_zh"] = m["example_zh"]
            if m.get("example_en"):
                n["example_en"] = m["example_en"]

    # Cards: prefer detail/first blurbs; genus stays scaffold-marked
    for n in nodes:
        rw = n["rank_w"]
        zh = n.get("detail_zh") or n.get("first_zh") or ""
        en = n.get("detail_en") or n.get("first_en") or ""
        band = n.get("band") or ""
        if rw <= 2:
            n["card_zh"] = zh or f"{n.get('label_zh')}：生命之树骨干节点（{n.get('rank')}）。"
            n["card_en"] = en or f"{n.get('label_en')}: backbone node ({n.get('rank')})."
        elif rw <= 6:
            n["card_zh"] = zh or (
                f"{n.get('label_zh')}（{n.get('rank')}）· 约 {n.get('appear_ga')} Ga · {band}。"
            )
            n["card_en"] = en or (
                f"{n.get('label_en')} ({n.get('rank')}) · ~{n.get('appear_ga')} Ga · {band}."
            )
        elif n.get("rank") == "genus":
            n["card_zh"] = (
                f"{n.get('label_zh')}：隶属上方科级的教材代表属（示意，非完整属名录）[待确认]。"
            )
            n["card_en"] = (
                f"{n.get('label_en')}: emblematic genus tip under its family "
                f"(scaffold, not NCBI-complete) [待确认]."
            )
        else:
            n["card_zh"] = zh or f"{n.get('label_zh')} · 教材级节点 [待确认]"
            n["card_en"] = en or f"{n.get('label_en')} · textbook scaffold [待确认]"

    era_blurbs = {
        "hadean": {"zh": "冥古宙：熔岩海洋与撞击主导的地球。", "en": "Hadean: molten surface and heavy bombardment."},
        "archean": {"zh": "太古宙：生命出现与早期原核世界。", "en": "Archean: early life and prokaryotic world."},
        "proterozoic": {"zh": "元古宙：氧上升与真核崛起。", "en": "Proterozoic: oxygen rise and eukaryotes."},
        "paleozoic": {"zh": "古生代：海洋动物辐射与登陆。", "en": "Paleozoic: marine radiations and land invasion."},
        "mesozoic": {"zh": "中生代：恐龙时代与开花植物。", "en": "Mesozoic: dinosaurs and flowering plants."},
        "cenozoic": {"zh": "新生代：哺乳动物辐射与人类谱系。", "en": "Cenozoic: mammal radiation and human lineage."},
    }

    net = {
        "meta": {
            "version": "2.0.0",
            "title": "EVO Tree of Life pack",
            "layout": "tidy-cladogram",
            "policy": "emblematic genus scaffold (1/family); not NCBI-complete",
            "genus_added": added,
            "tree_nodes": len(nodes),
            "tree_edges": len(edges),
            "leaf_count": n_leaves,
            "max_depth": max_d,
            "gap_y": gap_y,
            "depth_gap": depth_gap,
            "authority_links": {
                "onezoom": "https://www.onezoom.org/",
                "lifemap": "https://lifemap.cnrs.fr/",
            },
        },
        "eons": [{"id": a[0], "from": a[1], "to": a[2]} for a in EONS],
        "era_blurbs": era_blurbs,
        "lanes": list(LANE_X.keys()),
        "sources": pack.get("sources", {}),
        "periods": pack.get("periods", []),
        "events": pack.get("events", [])[:80],
        "tree_nodes": nodes,
        "edges": edges,
        "maps": (
            [
                {"band": b, "rank": "eon", "file": f"img/maps/map-{b}.png"}
                for b in ("hadean", "archean", "proterozoic", "paleozoic", "mesozoic", "cenozoic")
            ]
            + [
                {"band": p["id"], "rank": "period", "file": f"img/maps/period-{p['id']}.png"}
                for p in pack.get("periods", [])
                if p.get("rank") == "period"
            ]
        ),
    }
    # attach event art paths when files exist
    _ev_dir = ROOT.parent / "img" / "events"
    for ev in net["events"]:
        eid = ev.get("id")
        if not eid:
            continue
        ef = _ev_dir / f"ev-{eid}.png"
        if ef.exists():
            ev["art"] = f"img/events/ev-{eid}.png"
    net["meta"]["art"] = {
        "version": "1.0.0",
        "note": "procedural pixel; run data/gen_pixel_art.py",
    }

    OUT_JSON.write_text(json.dumps(net, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_JS.write_text(
        "window.__NETWORK_PACK__ = " + json.dumps(net, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    genera = sum(1 for n in nodes if n.get("rank") == "genus")
    print(f"OK network-pack nodes={len(nodes)} genera={genera} added={added}")
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_JS}")


if __name__ == "__main__":
    main()
