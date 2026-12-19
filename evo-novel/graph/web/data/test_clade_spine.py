#!/usr/bin/env python3
"""Plain asserts for clade_spine.json. Exit non-zero on failure.

Run from anywhere: python3 evo-novel/graph/web/data/test_clade_spine.py
"""
from __future__ import annotations

import json
import sqlite3
from collections import defaultdict
from pathlib import Path

import build_clade_spine as spine

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SPINE_PATH = HERE / "clade_spine.json"
SQLITE_PATH = ROOT / "vendor" / "OZtree" / "localdb" / "oz.sqlite"
INTROS_PATH = ROOT / "vendor" / "OZtree" / "taxon_intros.json"
FIELDS = (
    "key", "sci_name", "label_zh", "ott", "oz_name", "oz_age_ma",
    "origin_ma", "origin_kind", "origin_source", "signpost_period", "note",
)


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def test_age_parser():
    check(spine.older_ma("4.1–3.5 Ga") == 4100, spine.older_ma("4.1–3.5 Ga"))
    check(spine.older_ma("4.1-3.5 Ga") == 4100, "ascii hyphen range")
    check(spine.older_ma("~375–360 Ma") == 375, "ma range")
    check(spine.older_ma("~1 Ga") == 1000, "1 Ga")
    check(spine.older_ma("~300 ka") == 0.3, spine.older_ma("~300 ka"))
    check(spine.older_ma("~225 Ma；辐射 66 Ma 后") == 225, "semicolon clauses")
    cell = "Homo ~2.8 Ma；H. sapiens ~300 ka"
    check(spine.older_ma(cell) == 2.8, spine.older_ma(cell))
    check(spine.older_ma(spine.clause_text(cell, "sapiens")) == 0.3, "sapiens clause")
    lanes = spine.parse_lane_cells(spine.LANES_PATH.read_text(encoding="utf-8"))
    check(spine.older_ma(lanes["mol"]) == 4100, lanes["mol"])
    check(spine.older_ma(lanes["bac"]) == 3500, lanes["bac"])
    check(spine.older_ma(lanes["plantae"]) == 1200, lanes["plantae"])
    check(spine.older_ma(spine.clause_text(lanes["plantae"], "登陆")) == 470, "landfall")
    check(spine.older_ma(lanes["dinosauria"]) == 230, lanes["dinosauria"])
    check(spine.older_ma(lanes["arthropoda"]) == 538, lanes["arthropoda"])
    check(spine.older_ma(lanes["homo"]) == 2.8, lanes["homo"])
    check(spine.older_ma(lanes["anthropocene"]) is None, lanes["anthropocene"])
    check(spine.older_ma(lanes["xeno"]) is None, lanes["xeno"])
    life = spine.LIFE_PATH.read_text(encoding="utf-8")
    check(spine.older_ma(spine.event_line(life, "origin-of-life")) == 4100, "origin-of-life")


def test_spine():
    check(SPINE_PATH.is_file(), "clade_spine.json missing; run build_clade_spine.py")
    rows = json.loads(SPINE_PATH.read_text(encoding="utf-8"))
    check(isinstance(rows, list) and rows, "spine must be a non-empty list")
    keys = [r["key"] for r in rows]
    check(len(keys) == len(set(keys)), "duplicate keys")
    check(set(keys) == spine.source_keys(), "spine keys != intros ∪ clade-lanes")
    check(keys == spine.SEED_KEYS, "row order drifted from SEED_KEYS")

    intros = json.loads(INTROS_PATH.read_text(encoding="utf-8"))["by_name"]
    by = {}
    for row in rows:
        check(tuple(row.keys()) == FIELDS, f"fields {row.get('key')}: {list(row)}")
        by[row["key"]] = row
        if row["key"] in intros:
            check(row["label_zh"] == (intros[row["key"]].get("label_zh") or None), row["key"])
            check(row["signpost_period"] == (intros[row["key"]].get("period_hint") or None), row["key"])
        else:
            check(row["label_zh"] is None, row["key"])
            check(row["signpost_period"] is None, row["key"])
        if row["origin_ma"] is not None:
            check(row["origin_kind"] in ("oz_node", "canon", "text"), row["key"])
            check(row["origin_source"], row["key"])
        else:
            check(row["origin_kind"] is None, row["key"])
            check(row["origin_source"] is None, row["key"])
            check(row["note"] and "[待确认]" in row["note"], row["key"])
        if row["origin_kind"] == "oz_node":
            check(row["origin_ma"] == row["oz_age_ma"], row["key"])
            check(row["origin_source"] == spine.OZ_SOURCE, row["key"])
        if row["origin_kind"] == "canon":
            check(row["oz_age_ma"] is None, row["key"])
        if row["origin_kind"] == "text":
            spec = spine.TEXT_ORIGINS.get(row["key"])
            check(spec, f"{row['key']} text origin missing from TEXT_ORIGINS")
            check(row["origin_ma"] == spine.tidy(spec["origin_ma"]), row["key"])
            check(row["origin_source"] == spec["url"], row["key"])
            check(spec["quote"] in (row["note"] or ""), row["key"])

    con = sqlite3.connect(f"file:{SQLITE_PATH}?mode=ro&immutable=1", uri=True)
    try:
        for row in rows:
            ott = row["ott"]
            if ott is None:
                check(row["oz_name"] is None and row["oz_age_ma"] is None, row["key"])
                continue
            node = con.execute("SELECT row FROM node WHERE ott=?", (ott,)).fetchone()
            leaf = con.execute("SELECT row FROM leaf WHERE ott=?", (ott,)).fetchone()
            check(node or leaf, f"{row['key']} ott {ott} missing from sqlite")
            binomial = bool(row["sci_name"] and " " in row["sci_name"])
            if node is None:
                check(binomial, f"clade {row['key']} maps to a leaf ott {ott}")
                name = json.loads(leaf[0])[3]
            else:
                arr = json.loads(node[0])
                name = arr[4]
                check(spine.tidy(arr[3]) == row["oz_age_ma"], f"{row['key']} age")
            check(name == row["oz_name"], f"{row['key']} oz_name {row['oz_name']!r} != {name!r}")
    finally:
        con.close()

    shared = defaultdict(list)
    for row in rows:
        if row["ott"] is not None:
            shared[row["ott"]].append(row["key"])
    for ott, group in shared.items():
        if len(group) < 2:
            continue
        for key in group:
            note = by[key]["note"] or ""
            check("share" in note.lower(), f"{key} shares ott {ott} without an explanation")
            for other in group:
                if other != key:
                    check(other in note, f"{key} note does not name {other}")

    check(by["amniota"]["ott"] == 229560, by["amniota"])
    check(by["amniota"]["oz_name"] == "Amniota", by["amniota"]["oz_name"])
    check(by["amniota"]["ott"] != 229558, "amniota must not be Theria")
    check(by["amniota"]["origin_ma"] == 320, by["amniota"]["origin_ma"])
    check(by["mammalia"]["ott"] == 244265, by["mammalia"]["ott"])
    check(by["mammalia"]["origin_ma"] == 180, by["mammalia"]["origin_ma"])
    check(by["mammalia"]["origin_kind"] == "oz_node", by["mammalia"]["origin_kind"])
    check(by["fungi"]["ott"] == 352914 and by["fungi"]["origin_ma"] == 950, by["fungi"])
    check(by["metazoa"]["ott"] == 691846 and by["metazoa"]["origin_ma"] == 650, by["metazoa"])
    check(by["eukaryota"]["ott"] == 304358 and by["eukaryota"]["origin_ma"] == 2150, by["eukaryota"])
    check(by["euk"]["ott"] == 304358, by["euk"])
    check(by["plantae"]["ott"] != 543, "Plantae must not be the liverwort leaf 543")
    check(by["plantae"]["oz_name"] == "Archaeplastida", by["plantae"]["oz_name"])
    check(by["plantae"]["ott"] == 5268475, by["plantae"]["ott"])
    check(by["plantae"]["origin_ma"] == 1850, by["plantae"]["origin_ma"])
    check(by["cyanobacteria"]["ott"] == 225495, by["cyanobacteria"])
    check(by["cyanobacteria"]["ott"] != 877769, "stale cyanobacteria ott")
    check(by["cyanobacteria"]["oz_name"] == "Cyanobacteria", by["cyanobacteria"]["oz_name"])
    check(by["cyanobacteria"]["origin_ma"] == 2600, by["cyanobacteria"]["origin_ma"])
    check(by["cyanobacteria"]["origin_kind"] == "text", by["cyanobacteria"]["origin_kind"])
    check(by["mollusca"]["origin_ma"] == 550, by["mollusca"]["origin_ma"])
    check(by["mollusca"]["origin_kind"] == "text", by["mollusca"]["origin_kind"])
    for key, spec in spine.TEXT_ORIGINS.items():
        check(isinstance(spec.get("url"), str) and spec["url"].startswith("http"), key)
        check(isinstance(spec.get("quote"), str) and spec["quote"].strip(), key)
        check(key in by, key)
    check(by["embryophyta"]["ott"] == 56610, by["embryophyta"])
    check(by["embryophyta"]["ott"] != 5342317, "stale embryophyta ott")
    check(by["embryophyta"]["origin_ma"] == 470, by["embryophyta"]["origin_ma"])
    check(by["dinosauria"]["ott"] is None, by["dinosauria"]["ott"])
    check(by["dinosauria"]["origin_ma"] == 230, by["dinosauria"]["origin_ma"])
    check(by["dinosauria"]["origin_kind"] == "canon", by["dinosauria"]["origin_kind"])
    check(by["bacteria"]["ott"] == 844192 and by["bacteria"]["oz_name"] == "Eubacteria", by["bacteria"])
    check(by["bac"]["ott"] == by["bacteria"]["ott"], "bac and bacteria diverged")
    check(by["bacteria"]["origin_ma"] == 3500 and by["bac"]["origin_ma"] == 3500, "bacteria age")
    check(by["archaea"]["ott"] is None and by["arc"]["ott"] is None, "archaea node should be absent")
    check(by["archaea"]["origin_ma"] == 3500 and by["arc"]["origin_ma"] == 3500, "archaea canon")
    check(by["animalia"]["ott"] == 691846 and by["animalia"]["oz_name"] == "Metazoa", by["animalia"])
    check(by["homo"]["ott"] is None and by["homo"]["origin_ma"] == 2.8, by["homo"])
    check(by["homo sapiens"]["ott"] == 770315, by["homo sapiens"])
    check(by["homo sapiens"]["oz_age_ma"] is None, "leaf has no node age")
    check(by["homo sapiens"]["origin_ma"] == 0.3, by["homo sapiens"]["origin_ma"])
    check(by["rhodophyta"]["ott"] is None, "Rhodophyceae is not the whole of Rhodophyta")
    check(by["mol"]["ott"] is None and by["mol"]["origin_ma"] == 4100, by["mol"])
    check(by["biota"]["ott"] == 93302 and by["biota"]["origin_ma"] == 4100, by["biota"])
    check("life-history.md#origin-of-life" in by["biota"]["origin_source"], by["biota"]["origin_source"])
    check(by["arthropoda"]["oz_age_ma"] is None and by["arthropoda"]["origin_ma"] == 538, by["arthropoda"])
    check(by["xeno"]["ott"] is None and by["xeno"]["origin_ma"] is None, by["xeno"])
    check("[待确认]" in by["xeno"]["note"], by["xeno"]["note"])
    check(by["ctenophora"]["ott"] == 641212, by["ctenophora"]["ott"])
    check(by["ctenophora"]["ott"] != 1043126, "ctenophora must not be the crane-fly genus")
    check(by["ctenophora"]["oz_name"] == "Ctenophora", by["ctenophora"]["oz_name"])
    check(by["ctenophora"]["origin_ma"] == 550, by["ctenophora"]["origin_ma"])
    check_ctenophora_ancestors(con_path=SQLITE_PATH)


def ancestor_names(con, node_id: int) -> list[str]:
    """Names of this node and its interior ancestors in the local OneZoom tree.

    completetree assigns interior metacodes in opening-bracket order, and that
    metacode is node.id. Walk until this id, then resolve names from sqlite.
    """
    tree_dir = SQLITE_PATH.parents[1] / "static" / "FinalOutputs" / "data"
    files = sorted(tree_dir.glob("completetree_*.js"))
    check(len(files) == 1, files)
    raw_file = files[0].read_text(encoding="utf-8")
    start = raw_file.find("'")
    end = raw_file.rfind("'")
    check(start >= 0 and end > start, "completetree string missing")
    raw = raw_file[start + 1:end]
    stack: list[int] = []
    found = None
    nid = 0
    for ch in raw:
        if ch in "({":
            nid += 1
            stack.append(nid)
            if nid == node_id:
                found = list(stack)
                break
        elif ch in ")}":
            stack.pop()
    check(found, f"node id {node_id} not in completetree")
    names = []
    for anc in found:
        row = con.execute("SELECT json_extract(row, '$[4]') FROM node WHERE id=?", (anc,)).fetchone()
        if row and row[0]:
            names.append(row[0])
    return names


def check_ctenophora_ancestors(con_path: Path):
    con = sqlite3.connect(f"file:{con_path}?mode=ro&immutable=1", uri=True)
    try:
        row = con.execute("SELECT id, row FROM node WHERE ott=?", (641212,)).fetchone()
        check(row, "ott 641212 missing")
        arr = json.loads(row[1])
        check(arr[4] == "Ctenophora", arr[4])
        names = ancestor_names(con, int(row[0]))
        check("Ctenophora" in names, names[-5:])
        check("Metazoa" in names, "ctenophora has no Metazoa ancestor")
        check("Insecta" not in names, "ctenophora resolved under Insecta")
    finally:
        con.close()


def main():
    test_age_parser()
    test_spine()
    print("ok", len(spine.SEED_KEYS), "clade spine rows")


if __name__ == "__main__":
    main()
