"""Validate story-graph hooks onto the tree / earth_state periods."""
from __future__ import annotations

import json
import os
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
INDEX = os.path.join(ROOT, "evo-novel", "graph", "index.json")
EARTH = os.path.join(HERE, "earth_state.json")
INTROS = os.path.join(ROOT, "vendor", "OZtree", "taxon_intros.json")


def load_json(path: str) -> Any:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def period_ids(earth: dict | None = None) -> set[str]:
    earth = earth or load_json(EARTH)
    return {p["id"] for p in earth.get("periods", [])}


def hook_errors(node: dict, periods: set[str]) -> list[str]:
    errs = []
    nid = node.get("id", "?")
    name = (node.get("scientific_name") or "").strip()
    if not name or name.startswith("["):
        errs.append(f"{nid}: scientific_name missing")
    pid = node.get("period_id")
    if pid not in periods:
        errs.append(f"{nid}: period_id {pid!r} not in earth_state")
    ott = node.get("ott")
    unresolved = bool(node.get("unresolved"))
    if unresolved:
        if not node.get("unresolved_reason"):
            errs.append(f"{nid}: unresolved without reason")
    elif not isinstance(ott, int):
        errs.append(f"{nid}: ott must be int or unresolved=true")
    return errs


def all_hook_errors(index: dict | None = None, earth: dict | None = None) -> list[str]:
    index = index or load_json(INDEX)
    periods = period_ids(earth)
    out = []
    for n in index.get("nodes", []):
        out.extend(hook_errors(n, periods))
    return out


def intro_gaps(index: dict | None = None, intros: dict | None = None) -> list[str]:
    index = index or load_json(INDEX)
    intros = intros or load_json(INTROS)
    by_name = {k.lower(): v for k, v in (intros.get("by_name") or {}).items()}
    missing = []
    for n in index.get("nodes", []):
        key = (n.get("scientific_name") or "").strip().lower()
        if key and key not in by_name:
            missing.append(n["id"] + ":" + key)
    return missing
