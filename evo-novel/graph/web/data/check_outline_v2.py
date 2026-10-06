#!/usr/bin/env python3
"""Check v2 outline tables against the story grid, budget, and clade spine.

  python3 evo-novel/graph/web/data/check_outline_v2.py

Reads evo-novel/outline/v2/*.md. Exit 1 with one FAIL line per problem.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUTLINE_DIR = ROOT / "evo-novel" / "outline" / "v2"

HEADING = re.compile(
    r"^##\s+(L\d+)@([A-Za-z0-9_]+)\s+[—–-]\s+(.+?)\s+\((primary|side),\s*(\d+)\s*章\)\s*$"
)
VOLUME = re.compile(r"^\s*-?\s*volume:\s*(V\d+)\s*$", re.M)
RANGE = re.compile(r"^ch(\d+)\s*[–—-]\s*ch(\d+)$")
PRIMARY_ID = re.compile(r"^ch(\d+)$")
SIDE_ID = re.compile(r"^nd-(L\d+)-(\d+)$")
SEP_CELL = re.compile(r"^:?-{3,}:?$")
EMPTY_LINK = {"", "—", "–", "-", "－", "―"}


def parse_range(spec: str) -> list[str] | None:
    match = RANGE.match(spec.strip())
    if not match:
        return None
    start, end = int(match.group(1)), int(match.group(2))
    width = len(match.group(1))
    if end < start:
        return None
    return [f"ch{n:0{width}d}" for n in range(start, end + 1)]


def parse_outline(text: str) -> tuple[str | None, list[dict]]:
    volume_m = VOLUME.search(text)
    volume = volume_m.group(1) if volume_m else None
    sections: list[dict] = []
    current = None
    for lineno, line in enumerate(text.splitlines(), 1):
        heading = HEADING.match(line.strip())
        if heading:
            lane, period, lane_name, kind, declared = heading.groups()
            current = {
                "line": lineno,
                "lane": lane,
                "lane_name": lane_name.strip(),
                "period": period,
                "slot": f"{lane}@{period}",
                "kind": kind,
                "declared": int(declared),
                "rows": [],
            }
            sections.append(current)
            continue
        if current is None or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or cells[0] == "id" or SEP_CELL.match(cells[0]):
            continue
        current["rows"].append({"line": lineno, "cells": cells})
    return volume, sections


def _link_ids(cell: str) -> list[str]:
    if cell.strip() in EMPTY_LINK:
        return []
    return [part for part in re.split(r"[,/、，\s]+", cell.strip()) if part and part not in EMPTY_LINK]


def check_documents(
    documents: list[tuple[str, str]],
    *,
    network: dict,
    budget: dict,
    spine_rows: list[dict],
    periods: list[dict],
) -> list[str]:
    """Return readable errors. documents are (label, markdown) pairs."""
    errors: list[str] = []
    lanes = {lane["id"]: lane for lane in network.get("lanes") or []}
    period_bounds = {row["id"]: row for row in periods}
    spine = {row["key"]: row for row in spine_rows}
    volumes = {vol["id"]: vol for vol in budget.get("volumes") or []}
    slots = [slot for slot in budget.get("slots") or []]
    known_links = {row["id"] for row in network.get("crossings") or []}
    known_links |= {row["id"] for row in network.get("laterals") or []}
    seen: dict[str, str] = {}
    primary_rows_by_doc: list[tuple[str, list[dict]]] = []

    for label, text in documents:
        volume, sections = parse_outline(text)
        if not volume:
            errors.append(f"{label}: missing volume: Vxx header")
            continue
        if volume not in volumes:
            errors.append(f"{label}: unknown volume {volume}")
            continue
        vol = volumes[volume]
        expected = {
            slot["id"]: slot
            for slot in slots
            if slot.get("volume") == volume and slot.get("budget", 0) > 0
        }
        seen_slots: set[str] = set()
        primary_rows: list[dict] = []

        for section in sections:
            slot_id = section["slot"]
            where = f"{label}:{section['line']} {slot_id}"
            slot = next((row for row in slots if row.get("id") == slot_id and row.get("volume") == volume), None)
            if slot is None:
                errors.append(f"{where}: slot is not in the outline budget for {volume}")
                continue
            if slot_id in seen_slots:
                errors.append(f"{where}: duplicate section")
            seen_slots.add(slot_id)
            budget_n = int(slot.get("budget") or 0)
            if budget_n <= 0 and section["rows"]:
                errors.append(f"{where}: budget is 0 but the table has {len(section['rows'])} rows")
            if section["declared"] != len(section["rows"]):
                errors.append(
                    f"{where}: heading says {section['declared']} 章, table has {len(section['rows'])}"
                )
            if budget_n > 0 and len(section["rows"]) != budget_n:
                errors.append(f"{where}: {len(section['rows'])} rows, budget {budget_n}")
            kind_primary = bool(slot.get("primary"))
            if (section["kind"] == "primary") != kind_primary:
                want = "primary" if kind_primary else "side"
                errors.append(f"{where}: heading says {section['kind']}, budget says {want}")
            lane = lanes.get(section["lane"])
            if lane is None:
                errors.append(f"{where}: lane {section['lane']} missing from story_network")
                allowed: set[str] = set()
            else:
                allowed = {lane.get("root_key")} | set(lane.get("stations") or [])
                allowed.discard(None)
            bounds = period_bounds.get(section["period"])
            if bounds is None:
                errors.append(f"{where}: period {section['period']} missing from earth_state")

            for raw in section["rows"]:
                cells = raw["cells"]
                loc = f"{label}:{raw['line']} {slot_id}"
                if len(cells) != 8:
                    errors.append(f"{loc}: expected 8 table cells, got {len(cells)}")
                    continue
                cid, scene_s, pov, _title, _sci, _hook, link, _old = cells
                if cid in seen:
                    errors.append(f"{loc} {cid}: duplicates {seen[cid]}")
                else:
                    seen[cid] = loc
                try:
                    scene = float(scene_s)
                except ValueError:
                    errors.append(f"{loc} {cid}: scene_ma {scene_s!r} is not a number")
                    scene = None
                if kind_primary:
                    if not PRIMARY_ID.match(cid):
                        errors.append(f"{loc} {cid}: primary id must be chNNN")
                    if scene is not None:
                        primary_rows.append({"id": cid, "scene": scene, "loc": loc})
                else:
                    side = SIDE_ID.match(cid)
                    if not side or side.group(1) != section["lane"]:
                        errors.append(f"{loc} {cid}: side id must be nd-{section['lane']}-NNN")
                if scene is not None and bounds is not None:
                    older, younger = bounds["from_ma"], bounds["to_ma"]
                    if not (older >= scene > younger):
                        errors.append(
                            f"{loc} {cid}: scene_ma {scene:g} outside {section['period']} "
                            f"(from_ma {older:g} >= scene_ma > to_ma {younger:g})"
                        )
                if pov not in spine:
                    errors.append(f"{loc} {cid}: pov_clade {pov} is not in clade_spine")
                elif pov not in allowed:
                    errors.append(f"{loc} {cid}: pov_clade {pov} is not on lane {section['lane']}")
                elif scene is not None:
                    origin = spine[pov].get("origin_ma")
                    if origin is not None and not (origin >= scene):
                        errors.append(
                            f"{loc} {cid}: pov_clade {pov} origin_ma {origin:g} < scene_ma {scene:g}"
                        )
                for link_id in _link_ids(link):
                    if link_id not in known_links:
                        errors.append(f"{loc} {cid}: unknown crossing/lateral {link_id}")

        missing = [slot_id for slot_id in expected if slot_id not in seen_slots]
        for slot_id in missing:
            errors.append(f"{label}: missing section for {slot_id} (budget {expected[slot_id]['budget']})")
        primary_rows_by_doc.append((label, vol, primary_rows))

    for label, vol, primary_rows in primary_rows_by_doc:
        spec = vol.get("primary_id_range")
        got = [row["id"] for row in primary_rows]
        if not spec:
            if got:
                errors.append(f"{label}: volume {vol['id']} has no primary_id_range but has {got[0]}")
            continue
        want = parse_range(spec)
        if want is None:
            errors.append(f"{label}: cannot parse primary_id_range {spec!r}")
            continue
        if got != want:
            errors.append(
                f"{label}: primary ids are {got[0] + '…' + got[-1] if got else '(none)'} "
                f"({len(got)}), want {spec} in path order"
            )
        previous = None
        for row in primary_rows:
            if previous is not None and row["scene"] > previous["scene"]:
                errors.append(
                    f"{row['loc']} {row['id']}: scene_ma {row['scene']:g} increases after "
                    f"{previous['id']} scene_ma {previous['scene']:g}"
                )
            previous = row
    return errors


def load_context() -> tuple[dict, dict, list[dict], list[dict]]:
    network = json.loads((HERE / "story_network.json").read_text(encoding="utf-8"))
    budget = json.loads((HERE / "outline_v2_budget.json").read_text(encoding="utf-8"))
    spine_rows = json.loads((HERE / "clade_spine.json").read_text(encoding="utf-8"))
    earth = json.loads((HERE / "earth_state.json").read_text(encoding="utf-8"))
    return network, budget, spine_rows, earth["periods"]


def main() -> int:
    files = sorted(OUTLINE_DIR.glob("*.md"))
    if not files:
        print(f"FAIL no outline markdown in {OUTLINE_DIR}")
        print("outline v2 FAIL  1")
        return 1
    network, budget, spine_rows, periods = load_context()
    documents = [(path.name, path.read_text(encoding="utf-8")) for path in files]
    errors = check_documents(
        documents,
        network=network,
        budget=budget,
        spine_rows=spine_rows,
        periods=periods,
    )
    nrows = 0
    for _label, text in documents:
        _volume, sections = parse_outline(text)
        nrows += sum(len(section["rows"]) for section in sections)
    if errors:
        for error in errors:
            print("FAIL", error)
        print(f"outline v2 FAIL  {len(errors)}")
        return 1
    print(f"outline v2 PASS  {len(files)} file, {nrows} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
