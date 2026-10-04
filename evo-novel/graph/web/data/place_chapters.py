#!/usr/bin/env python3
"""Derive story-node period_id and ott from authored scene_ma + pov_clade.

Authored on each chapter/stub node (kinds tutorial, story, chapter):
  scene_ma   — when the scene happens, in Ma
  pov_clade  — clade_spine.json key, or null when the chapter has no tree taxon

Derived for those nodes:
  period_id  — the earth_timeline.json period with from_ma >= scene_ma > to_ma
  ott        — spine[pov_clade].ott, or null
  oz_pinpoint — kept when it already ends at that ott; otherwise rebuilt
               as @SciName=ott (same shape as resolve_story_otts.py) or dropped

Validity: a non-null origin_ma must be >= scene_ma. Null origin_ma warns.

Every node with a scientific_name and/or ott (hubs, events, asides, chapters)
must use the clade_spine ott for that name. Match key, sci_name, or oz_name,
case-insensitive. A null spine ott requires ott null and no oz_pinpoint. --write also marks
that node unresolved (the tree hook allows a missing OneZoom id only then).
A scientific_name with no spine row is a warning. --write sets ott, rebuilds
oz_pinpoint as @Name=ott when the stored pinpoint does not already end at
that ott, and sets ott_source to spine.

  python3 evo-novel/graph/web/data/place_chapters.py --check
  python3 evo-novel/graph/web/data/place_chapters.py --write
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
INDEX = ROOT / "evo-novel" / "graph" / "index.json"
TIMELINE = HERE / "earth_timeline.json"
SPINE = HERE / "clade_spine.json"
SHELL = HERE.parent / "js" / "explore-shell.js"

CHAPTER_KINDS = {"tutorial", "story", "chapter"}
PLANNED_FLY_GUARD = 'n.status !== "planned"'


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_periods() -> list[dict]:
    return load_json(TIMELINE)["periods"]


def load_spine() -> dict[str, dict]:
    rows = load_json(SPINE)
    return {row["key"]: row for row in rows}


def periods_containing(periods: list[dict], ma: float) -> list[dict]:
    hits = []
    for period in periods:
        start = period.get("from_ma")
        end = period.get("to_ma")
        if not is_number(start) or not is_number(end):
            continue
        if start >= ma > end:
            hits.append(period)
    return hits


def period_id_for(periods: list[dict], ma: float) -> str:
    hits = periods_containing(periods, ma)
    if len(hits) != 1:
        ids = [p.get("id") for p in hits]
        raise ValueError(f"scene_ma {ma} matches {len(hits)} periods: {ids}")
    return hits[0]["id"]


def origin_status(origin_ma, scene_ma: float) -> str:
    """'ok', 'warn' (null origin), or 'error' (clade younger than the scene)."""
    if origin_ma is None:
        return "warn"
    if not is_number(origin_ma):
        return "error"
    if origin_ma < scene_ma:
        return "error"
    return "ok"


def in_scope(node: dict) -> bool:
    return node.get("kind") in CHAPTER_KINDS


def pinpoint_ott(pinpoint) -> int | None:
    if not pinpoint or "=" not in str(pinpoint):
        return None
    tail = str(pinpoint).rsplit("=", 1)[-1]
    try:
        return int(tail)
    except ValueError:
        return None


def build_pinpoint(name: str, ott: int) -> str:
    return "@" + name.replace(" ", "_") + "=" + str(ott)


def assess(node: dict, periods: list[dict], spine: dict[str, dict]):
    """Return (errors, warnings, derived or None)."""
    nid = node.get("id") or "?"
    errors: list[str] = []
    warnings: list[str] = []
    if "scene_ma" not in node or not is_number(node.get("scene_ma")):
        errors.append(f"{nid}: scene_ma must be a number")
        return errors, warnings, None
    if "pov_clade" not in node:
        errors.append(f"{nid}: pov_clade is missing (use null when there is no tree taxon)")
        return errors, warnings, None
    scene_ma = node["scene_ma"]
    pov = node.get("pov_clade")
    if pov is not None and not isinstance(pov, str):
        errors.append(f"{nid}: pov_clade must be a spine key or null")
        return errors, warnings, None
    try:
        period_id = period_id_for(periods, scene_ma)
    except ValueError as exc:
        errors.append(f"{nid}: {exc}")
        return errors, warnings, None

    row = None
    ott = None
    pin_name = None
    if pov is None:
        pass
    elif pov not in spine:
        errors.append(f"{nid}: unknown pov_clade {pov!r}")
        return errors, warnings, None
    else:
        row = spine[pov]
        status = origin_status(row.get("origin_ma"), scene_ma)
        if status == "error":
            errors.append(
                f"{nid}: {pov} origin_ma {row.get('origin_ma')} < scene_ma {scene_ma}"
            )
            return errors, warnings, None
        if status == "warn":
            warnings.append(f"{nid}: {pov} origin_ma is null")
        raw_ott = row.get("ott")
        if raw_ott is not None:
            ott = int(raw_ott)
        pin_name = row.get("sci_name") or row.get("oz_name") or node.get("scientific_name")

    derived = {
        "period_id": period_id,
        "ott": ott,
        "pin_name": pin_name,
    }
    return errors, warnings, derived


def stored_mismatches(node: dict, derived: dict) -> list[str]:
    nid = node.get("id") or "?"
    problems = []
    if node.get("period_id") != derived["period_id"]:
        problems.append(
            f"{nid}: period_id {node.get('period_id')!r} != {derived['period_id']}"
        )
    if node.get("ott") != derived["ott"]:
        problems.append(f"{nid}: ott {node.get('ott')!r} != {derived['ott']!r}")
    pinpoint = node.get("oz_pinpoint")
    if derived["ott"] is None:
        if pinpoint:
            problems.append(f"{nid}: oz_pinpoint should be absent when ott is null")
    else:
        if pinpoint_ott(pinpoint) != derived["ott"]:
            problems.append(f"{nid}: oz_pinpoint {pinpoint!r} does not use ott {derived['ott']}")
        sci = derived.get("pin_name")
        if sci and node.get("scientific_name") != sci:
            problems.append(
                f"{nid}: scientific_name {node.get('scientific_name')!r} != {sci!r}"
            )
    return problems


def norm_ott(value):
    if value is None:
        return None
    if is_number(value):
        return int(value)
    return value


def spine_rows_for_name(spine: dict[str, dict], name: str) -> list[dict]:
    needle = name.casefold()
    hits = []
    for row in spine.values():
        for field in ("key", "sci_name", "oz_name"):
            val = row.get(field)
            if isinstance(val, str) and val.casefold() == needle:
                hits.append(row)
                break
    return hits


def has_named_taxon(node: dict) -> bool:
    name = node.get("scientific_name")
    if isinstance(name, str) and name.strip():
        return True
    if node.get("ott") is not None:
        return True
    return bool(node.get("oz_pinpoint"))


def named_taxon_report(node: dict, spine: dict[str, dict]):
    """Return (errors, warnings, fix or None).

    fix is {"ott", "name"} when the spine names this taxon, including when
    the stored ott already matches. None means do not write an ott.
    """
    nid = node.get("id") or "?"
    if not has_named_taxon(node):
        return [], [], None
    raw_name = node.get("scientific_name")
    name = raw_name.strip() if isinstance(raw_name, str) else ""
    if not name:
        return [f"{nid}: ott/oz_pinpoint set without scientific_name"], [], None
    hits = spine_rows_for_name(spine, name)
    if not hits:
        return [], [f"{nid}: scientific_name {name!r} has no spine row"], None
    otts = {norm_ott(row.get("ott")) for row in hits}
    if len(otts) != 1:
        listed = ", ".join(sorted(repr(item) for item in otts))
        return [
            f"{nid}: scientific_name {name!r} matches spine rows with otts {listed}"
        ], [], None
    expected = next(iter(otts))
    errors = []
    if norm_ott(node.get("ott")) != expected:
        errors.append(
            f"{nid}: ott {node.get('ott')!r} != spine ott {expected!r} for {name!r}"
        )
    pinpoint = node.get("oz_pinpoint")
    if expected is None:
        if pinpoint:
            errors.append(f"{nid}: oz_pinpoint should be absent when spine ott is null")
    elif pinpoint_ott(pinpoint) != expected:
        errors.append(
            f"{nid}: oz_pinpoint {pinpoint!r} does not use ott {expected}"
        )
    return errors, [], {"ott": expected, "name": name}


def named_needs_write(node: dict, expected: dict | None, problems: list[str]) -> bool:
    """True when --write should apply the spine ott, including a null-ott flag."""
    if expected is None:
        return False
    if problems:
        return True
    if expected["ott"] is None:
        return not node.get("unresolved") or not node.get("unresolved_reason")
    return bool(node.get("unresolved") or node.get("unresolved_reason"))


def apply_named_taxon(node: dict, expected: dict) -> None:
    ott = expected["ott"]
    node["ott"] = ott
    node["ott_source"] = "spine"
    if ott is None:
        node.pop("oz_pinpoint", None)
        node["unresolved"] = True
        node["unresolved_reason"] = f"no ott for {expected['name']!r}"
        return
    node.pop("unresolved", None)
    node.pop("unresolved_reason", None)
    if pinpoint_ott(node.get("oz_pinpoint")) == ott:
        return
    node["oz_pinpoint"] = build_pinpoint(expected["name"], ott)


def apply_derived(node: dict, derived: dict) -> None:
    node["period_id"] = derived["period_id"]
    node["ott"] = derived["ott"]
    node["ott_source"] = "spine"
    node.pop("unresolved", None)
    node.pop("unresolved_reason", None)
    if derived["ott"] is None:
        node.pop("oz_pinpoint", None)
        return
    if pinpoint_ott(node.get("oz_pinpoint")) == derived["ott"]:
        if derived.get("pin_name"):
            node["scientific_name"] = derived["pin_name"]
        return
    name = derived.get("pin_name")
    if name:
        node["scientific_name"] = name
        node["oz_pinpoint"] = build_pinpoint(name, derived["ott"])
    else:
        node.pop("oz_pinpoint", None)


def iter_scope(data: dict):
    for node in data.get("nodes") or []:
        if in_scope(node):
            yield node


def planned_fly_errors() -> list[str]:
    if not SHELL.is_file():
        return ["explore-shell.js missing"]
    text = SHELL.read_text(encoding="utf-8")
    if PLANNED_FLY_GUARD not in text:
        return ["explore-shell.js fly button does not skip status planned"]
    return []


def collect(data: dict, periods: list[dict], spine: dict[str, dict]):
    errors: list[str] = []
    warnings: list[str] = []
    derived_by_id = {}
    for node in iter_scope(data):
        node_errors, node_warnings, derived = assess(node, periods, spine)
        errors.extend(node_errors)
        warnings.extend(node_warnings)
        if derived is not None and not node_errors:
            derived_by_id[node["id"]] = (node, derived)
            errors.extend(stored_mismatches(node, derived))
    for node in data.get("nodes") or []:
        node_errors, node_warnings, _expected = named_taxon_report(node, spine)
        errors.extend(node_errors)
        warnings.extend(node_warnings)
    errors.extend(planned_fly_errors())
    return errors, warnings, derived_by_id


def dump_index(data: dict) -> None:
    INDEX.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    write = "--write" in args
    check = "--check" in args or write
    if not check:
        print("usage: place_chapters.py --check | --write", file=sys.stderr)
        return 2
    data = load_json(INDEX)
    periods = load_periods()
    spine = load_spine()
    if write:
        pre_errors = []
        pre_warnings = []
        for node in iter_scope(data):
            node_errors, node_warnings, derived = assess(node, periods, spine)
            pre_errors.extend(node_errors)
            pre_warnings.extend(node_warnings)
            if derived is not None and not node_errors:
                apply_derived(node, derived)
        if pre_errors:
            for line in pre_errors:
                print("ERROR", line)
            for line in pre_warnings:
                print("WARN", line)
            print(f"place_chapters FAIL  {len(pre_errors)} error(s), not written")
            return 1
        for node in data.get("nodes") or []:
            problems, _node_warnings, expected = named_taxon_report(node, spine)
            if named_needs_write(node, expected, problems):
                apply_named_taxon(node, expected)
    errors, warnings, derived_by_id = collect(data, periods, spine)
    if write and not errors:
        dump_index(data)
    for line in warnings:
        print("WARN", line)
    for line in errors:
        print("ERROR", line)
    if errors:
        print(f"place_chapters FAIL  {len(errors)} error(s) / {len(warnings)} warning(s)")
        return 1
    print(f"place_chapters OK  {len(derived_by_id)} nodes / {len(warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
