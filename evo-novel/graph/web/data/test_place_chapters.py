#!/usr/bin/env python3
"""Period boundaries and clade-vs-scene validity for place_chapters.py."""
from __future__ import annotations

import json
from pathlib import Path

import place_chapters as pc

HERE = Path(__file__).resolve().parent


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def test_period_boundaries():
    periods = json.loads((HERE / "earth_timeline.json").read_text(encoding="utf-8"))["periods"]
    at_2500 = pc.periods_containing(periods, 2500)
    check(len(at_2500) == 1, at_2500)
    check(at_2500[0]["from_ma"] == 2500, at_2500[0])
    check(pc.period_id_for(periods, 2500) == at_2500[0]["id"], at_2500[0]["id"])
    check(at_2500[0]["id"] == "siderian", at_2500[0]["id"])

    at_boundary = pc.periods_containing(periods, 486.9)
    check(len(at_boundary) == 1, at_boundary)
    check(at_boundary[0]["from_ma"] == 486.9, at_boundary[0])
    check(pc.period_id_for(periods, 486.9) == "ordovician", at_boundary[0]["id"])
    cambrian = next(p for p in periods if p["id"] == "cambrian")
    check(not (cambrian["from_ma"] >= 486.9 > cambrian["to_ma"]), cambrian)


def test_origin_must_predate_scene():
    spine = {row["key"]: row for row in json.loads((HERE / "clade_spine.json").read_text(encoding="utf-8"))}
    origin = spine["mammalia"]["origin_ma"]
    check(origin == 180, origin)
    check(pc.origin_status(origin, 200) == "error", "origin 180 at scene 200")
    check(pc.origin_status(180, 180) == "ok", "origin equal to scene is allowed")
    check(pc.origin_status(None, 200) == "warn", "null origin warns")


if __name__ == "__main__":
    test_period_boundaries()
    test_origin_must_predate_scene()
    print("ok — place_chapters boundaries")
