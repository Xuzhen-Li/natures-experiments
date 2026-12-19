#!/usr/bin/env python3
"""Tiny fixtures for check_outline_v2.py. Does not read the real outline.

  python3 evo-novel/graph/web/data/test_check_outline_v2.py
"""
from __future__ import annotations

import check_outline_v2 as chk


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def context():
    network = {
        "lanes": [
            {"id": "L00", "root_key": "biota", "stations": []},
            {"id": "L01", "root_key": "bacteria", "stations": ["cyanobacteria"]},
        ],
        "crossings": [{"id": "goe"}],
        "laterals": [{"id": "lat-mitochondria"}],
    }
    budget = {
        "volumes": [{"id": "V02", "primary_id_range": "ch007–ch008"}],
        "slots": [
            {"id": "L01@rhyacian", "lane": "L01", "period_id": "rhyacian", "volume": "V02", "primary": True, "budget": 2},
            {"id": "L00@rhyacian", "lane": "L00", "period_id": "rhyacian", "volume": "V02", "primary": False, "budget": 1},
        ],
    }
    spine = [
        {"key": "biota", "origin_ma": 4100},
        {"key": "bacteria", "origin_ma": 3500},
        {"key": "cyanobacteria", "origin_ma": 2600},
        {"key": "undated", "origin_ma": None},
    ]
    periods = [{"id": "rhyacian", "from_ma": 2300, "to_ma": 2050}]
    return network, budget, spine, periods


HEADER = (
    "| id | scene_ma | pov_clade | 标题 | 科学点 | 故事钩子 | 交汇/侧链 | old_id |\n"
    "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
)


def outline(primary_rows, side_rows=None, primary_n=2, side_n=1):
    side_rows = side_rows if side_rows is not None else [
        "| nd-L00-001 | 2150 | biota | 旁 | 科 | 钩 | — | — |"
    ]
    return (
        "volume: V02\n\n"
        f"## L01@rhyacian — 细菌 (primary, {primary_n} 章)\n"
        + HEADER
        + "\n".join(primary_rows)
        + "\n\n"
        f"## L00@rhyacian — 起源 (side, {side_n} 章)\n"
        + HEADER
        + "\n".join(side_rows)
        + "\n"
    )


GOOD_PRIMARY = [
    "| ch007 | 2200 | cyanobacteria | 甲 | 科 | 钩 | — | — |",
    "| ch008 | 2100 | bacteria | 乙 | 科 | 钩 | lat-mitochondria | — |",
]


def errors_for(text, ctx=None):
    network, budget, spine, periods = ctx or context()
    return chk.check_documents(
        [("fixture.md", text)],
        network=network,
        budget=budget,
        spine_rows=spine,
        periods=periods,
    )


def test_good_and_failures():
    good = errors_for(outline(GOOD_PRIMARY))
    check(good == [], good)

    short = errors_for(outline(GOOD_PRIMARY[:1], primary_n=1))
    check(any("budget 2" in msg for msg in short), short)

    dup = errors_for(outline([
        "| ch007 | 2200 | cyanobacteria | 甲 | 科 | 钩 | — | — |",
        "| ch007 | 2100 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("duplicates" in msg for msg in dup), dup)

    gap = errors_for(outline([
        "| ch007 | 2200 | cyanobacteria | 甲 | 科 | 钩 | — | — |",
        "| ch009 | 2100 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("primary ids" in msg for msg in gap), gap)

    on_boundary = errors_for(outline([
        "| ch007 | 2300 | cyanobacteria | 甲 | 科 | 钩 | — | — |",
        "| ch008 | 2050 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("outside rhyacian" in msg and "ch008" in msg for msg in on_boundary), on_boundary)
    check(not any("ch007" in msg and "outside" in msg for msg in on_boundary), on_boundary)

    backwards = errors_for(outline([
        "| ch007 | 2100 | cyanobacteria | 甲 | 科 | 钩 | — | — |",
        "| ch008 | 2200 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("increases after" in msg for msg in backwards), backwards)

    off_lane = errors_for(outline([
        "| ch007 | 2200 | biota | 甲 | 科 | 钩 | — | — |",
        "| ch008 | 2100 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("not on lane L01" in msg for msg in off_lane), off_lane)

    missing_clade = errors_for(outline([
        "| ch007 | 2200 | no-such | 甲 | 科 | 钩 | — | — |",
        "| ch008 | 2100 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("not in clade_spine" in msg for msg in missing_clade), missing_clade)

    too_old_for_clade = errors_for(outline([
        "| ch007 | 2700 | cyanobacteria | 甲 | 科 | 钩 | — | — |",
        "| ch008 | 2100 | bacteria | 乙 | 科 | 钩 | — | — |",
    ]))
    check(any("origin_ma" in msg and "cyanobacteria" in msg for msg in too_old_for_clade), too_old_for_clade)

    network, budget, spine, periods = context()
    periods = [{"id": "rhyacian", "from_ma": 3000, "to_ma": 2000}]
    undated = errors_for(
        outline([
            "| ch007 | 2700 | undated | 甲 | 科 | 钩 | — | — |",
            "| ch008 | 2100 | bacteria | 乙 | 科 | 钩 | — | — |",
        ]),
        (network | {"lanes": [
            {"id": "L00", "root_key": "biota", "stations": []},
            {"id": "L01", "root_key": "bacteria", "stations": ["cyanobacteria", "undated"]},
        ]}, budget, spine, periods),
    )
    check(not any("undated" in msg and "origin_ma" in msg for msg in undated), undated)

    bad_link = errors_for(outline([
        "| ch007 | 2200 | cyanobacteria | 甲 | 科 | 钩 | nope | — |",
        "| ch008 | 2100 | bacteria | 乙 | 科 | 钩 | goe | — |",
    ]))
    check(any("unknown crossing/lateral nope" in msg for msg in bad_link), bad_link)
    check(not any("goe" in msg for msg in bad_link), bad_link)

    bad_side = errors_for(outline(
        GOOD_PRIMARY,
        ["| nd-L01-001 | 2150 | biota | 旁 | 科 | 钩 | — | — |"],
    ))
    check(any("nd-L00-NNN" in msg for msg in bad_side), bad_side)

    labeled_side = outline(GOOD_PRIMARY).replace("(primary, 2 章)", "(side, 2 章)", 1)
    mismatch = errors_for(labeled_side)
    check(any("budget says primary" in msg for msg in mismatch), mismatch)


def test_two_files_share_an_id():
    network, budget, spine, periods = context()
    first = outline(GOOD_PRIMARY)
    second = outline(GOOD_PRIMARY)
    errors = chk.check_documents(
        [("a.md", first), ("b.md", second)],
        network=network,
        budget=budget,
        spine_rows=spine,
        periods=periods,
    )
    check(any("duplicates" in msg and "ch007" in msg for msg in errors), errors)


def main():
    test_good_and_failures()
    test_two_files_share_an_id()
    print("ok check_outline_v2 fixtures")


if __name__ == "__main__":
    main()
