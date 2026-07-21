#!/usr/bin/env python3
"""Open Tree of Life -> fractal-tree engine ingestion (CC0 data, commercial-safe).

Fetches a subtree (arguson format, which carries taxon name + rank + num_tips)
from the OpenTree synthetic-tree API and flattens it into the {tree_nodes, edges}
shape consumed by js/fractal-tree.js.

Nodes that are internal in the full tree but terminal in this fetch (num_tips > 1
and no children returned) are marked `expandable: true` with their `node_id`, so
the frontend / a later pass can lazily fetch deeper — the OneZoom on-demand model,
which keeps this scalable to the whole 2.2M-tip tree without one giant download.

Usage:
    python3 otol_ingest.py --name Felidae --out otol/felidae.json
    python3 otol_ingest.py --ott 563159 --height 8 --out otol/felidae.json

Data: Open Tree of Life, CC0 (https://tree.opentreeoflife.org/about/licenses).
"""
import argparse
import json
import os
import sys
import time
import urllib.request

API = "https://api.opentreeoflife.org/v3"

# color by high-level clade name substring (our own scheme, NOT IUCN colors)
CLADE_COLORS = {
    "Bacteria": "#5aa9e6", "Archaea": "#e6a15a", "Eukaryota": "#8fd694",
    "Metazoa": "#e06a6a", "Animalia": "#e06a6a", "Chordata": "#e0866a",
    "Arthropoda": "#d6b84a", "Mollusca": "#b06ad6", "Viridiplantae": "#6ad68a",
    "Plantae": "#6ad68a", "Fungi": "#c98a6a", "Mammalia": "#e0736a",
    "Aves": "#6ab0e0", "Insecta": "#d6c24a",
}


def _post(path, payload, retries=3):
    data = json.dumps(payload).encode()
    url = API + path
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url, data=data, headers={"content-type": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001 — network flakiness, retry
            if attempt == retries - 1:
                raise
            time.sleep(1.5 * (attempt + 1))
    return None


def resolve_ott(name):
    d = _post("/tnrs/match_names", {"names": [name]})
    matches = d["results"][0]["matches"]
    if not matches:
        sys.exit(f"no OTT match for {name!r}")
    t = matches[0]["taxon"]
    return t["ott_id"], t["name"], t.get("rank")


def fetch_arguson(ott_id, height_limit):
    payload = {"ott_id": ott_id, "format": "arguson"}
    if height_limit:
        payload["height_limit"] = height_limit
    d = _post("/tree_of_life/subtree", payload)
    return d["arguson"]


def clade_color(name):
    for key, col in CLADE_COLORS.items():
        if key.lower() in (name or "").lower():
            return col
    return None


def flatten(arg, nodes, edges, parent_id=None, color=None, seen=None):
    """Depth-first flatten of arguson node into tree_nodes + edges."""
    if seen is None:
        seen = set()
    taxon = arg.get("taxon") or {}
    node_id = arg.get("node_id") or ("ott" + str(taxon.get("ott_id", "")))
    nid = str(node_id)
    if nid in seen:
        return
    seen.add(nid)

    name = taxon.get("name") or ""
    # unnamed MRCA/synthetic branch points carry ids like "mrcaott19397ott882765";
    # they're real bifurcations but have no taxon name -> keep as unlabeled joints
    is_synth = not name or nid.startswith("mrca")
    my_color = clade_color(name) or color
    kids = arg.get("children") or []
    num_tips = arg.get("num_tips", 1)

    node = {
        "id": nid,
        "label_en": "" if is_synth else name,
        "label_zh": "" if is_synth else name,   # zh filled later by translation pass
        "rank": taxon.get("rank") or ("clade" if kids or num_tips > 1 else "species"),
        "ott_id": taxon.get("ott_id"),
        "num_tips": num_tips,
        "extinct": bool(arg.get("extinct")),
    }
    if my_color:
        node["color"] = my_color
    # terminal-here but internal-in-full-tree -> lazy expansion frontier
    if not kids and num_tips > 1:
        node["expandable"] = True
        node["node_id"] = nid
    nodes.append(node)

    if parent_id is not None:
        edges.append([parent_id, nid, "solid", "descent"])

    for c in kids:
        flatten(c, nodes, edges, nid, my_color, seen)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name")
    ap.add_argument("--ott", type=int)
    ap.add_argument("--height", type=int, default=0,
                    help="arguson height_limit (0 = server default)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    if args.ott:
        ott, sci, rank = args.ott, None, None
    elif args.name:
        ott, sci, rank = resolve_ott(args.name)
        print(f"resolved {args.name!r} -> ott{ott} ({sci}, {rank})")
    else:
        sys.exit("need --name or --ott")

    arg = fetch_arguson(ott, args.height)
    nodes, edges = [], []
    flatten(arg, nodes, edges)

    # normalize: give the fetched root a stable engine root id if it's cellular life
    pack = {
        "meta": {
            "source": "Open Tree of Life synthetic tree (CC0)",
            "source_url": "https://tree.opentreeoflife.org/about/licenses",
            "root_ott": ott, "root_name": sci,
            "n_nodes": len(nodes), "n_edges": len(edges),
            "expandable": sum(1 for n in nodes if n.get("expandable")),
        },
        "tree_nodes": nodes,
        "edges": edges,
    }
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(pack, f, ensure_ascii=False, indent=1)
    print(f"wrote {args.out}: {len(nodes)} nodes, {len(edges)} edges, "
          f"{pack['meta']['expandable']} expandable frontiers")


if __name__ == "__main__":
    main()
