#!/usr/bin/env python3
"""Checks for story_network.json. Exit non-zero on failure.

Run: python3 evo-novel/graph/web/data/test_story_network.py
"""
from __future__ import annotations

import json
from pathlib import Path

import build_story_network as net

HERE = Path(__file__).resolve().parent
OUT = HERE / "story_network.json"
SPINE = HERE / "clade_spine.json"
TIMELINE = HERE / "earth_timeline.json"
CHAPTERS = ["ch001", "ch002", "ch003", "ch004", "ch005", "ch006"]


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def period_index(periods: list[dict]) -> dict[str, int]:
    return {period["id"]: index for index, period in enumerate(periods)}


def test_network():
    check(OUT.is_file(), "story_network.json missing; run build_story_network.py")
    on_disk = json.loads(OUT.read_text(encoding="utf-8"))
    fresh = net.build_network()
    check(on_disk == fresh, "story_network.json drifted from build_story_network.py")
    data = fresh
    spine = {row["key"]: row for row in json.loads(SPINE.read_text(encoding="utf-8"))}
    periods = json.loads(TIMELINE.read_text(encoding="utf-8"))["periods"]
    by_period = {period["id"]: period for period in periods}
    order = period_index(periods)
    lanes = {lane["id"]: lane for lane in data["lanes"]}
    slots = {slot["id"]: slot for slot in data["slots"]}

    check(len(data["lanes"]) == len(net.LANES), "lane table drifted")
    for lane in data["lanes"]:
        check(lane["root_key"] in spine, f"missing root {lane['id']} {lane['root_key']}")
        check(not lane["missing_keys"], lane["missing_keys"])
        count = sum(1 for slot in data["slots"] if slot["lane"] == lane["id"])
        if lane["root_origin_ma"] is None:
            check(count == 0, f"{lane['id']} undated root still has slots")
        else:
            check(count > 0, f"{lane['id']} dated root has no slots")
            check(lane["root_period"], lane["id"])

    for slot in data["slots"]:
        period = by_period[slot["period_id"]]
        row = spine[slot["anchor_key"]]
        origin = row.get("origin_ma")
        check(
            isinstance(origin, (int, float)) and not isinstance(origin, bool) and origin > period["to_ma"],
            f"{slot['id']} anchor {slot['anchor_key']} origin {origin} was not present in {slot['period_id']}",
        )
        for key in slot["new_stations"]:
            born = spine[key]["origin_ma"]
            check(period["from_ma"] >= born > period["to_ma"], f"{slot['id']} new {key} {born}")

    ediacaran = slots["L06@ediacaran"]
    check(ediacaran["anchor_key"] == "ctenophora", ediacaran)
    check("ctenophora" in ediacaran["new_stations"], ediacaran["new_stations"])

    for fork in data["forks"]:
        child_id, period_id = fork["to"].split("@", 1)
        parent_id, parent_period = fork["from"].split("@", 1)
        child = lanes[child_id]
        check(period_id == child["root_period"], fork)
        check(parent_period == child["root_period"], fork)
        check(child["parent_lane"] == parent_id, fork)
        check(fork["to"] in slots and fork["from"] in slots, fork)

    primary = data["primary"]["slots"]
    check(primary, "empty primary")
    prev_i = None
    prev_lane = None
    for sid in primary:
        check(sid in slots, sid)
        lane_id, period_id = sid.split("@", 1)
        index = order[period_id]
        if prev_i is not None:
            check(index >= prev_i, f"primary rewinds at {sid}")
            if lane_id == prev_lane:
                check(index == prev_i + 1, f"primary skips a period before {sid}")
        prev_i = index
        prev_lane = lane_id
    seen = set()
    for switch in data["primary"]["switches"]:
        check(switch["via"] in ("fork", "lateral"), switch)
        check(switch["at"] in primary, switch)
        seen.add(switch["at"])
    # A switch lands on the first slot of the next lane, same period or younger.
    for pos, sid in enumerate(primary):
        if sid not in seen or pos == 0:
            continue
        prev = primary[pos - 1]
        check(order[sid.split("@", 1)[1]] >= order[prev.split("@", 1)[1]], sid)

    placed = {rec["id"]: rec for rec in data["placement"]}
    reports = []
    for cid in CHAPTERS:
        rec = placed.get(cid)
        check(rec and rec.get("slot"), f"{cid} was not placed")
        if not rec["on_primary"]:
            reports.append(f"{cid} slot {rec['slot']} is not on the primary path")
    if reports:
        print("REPORT ch001-ch006 not all on primary:")
        for line in reports:
            print("REPORT", line)
    else:
        print("ch001-ch006 on primary")

    euk = placed.get("ch006-euk")
    check(euk and euk.get("lane") == "L03" and euk.get("slot") == "L03@orosirian", euk)
    check(euk["on_primary"] is True, euk)
    check(lanes["L02"]["root_key"] == "archaea" and lanes["L02"]["root_origin_ma"] == 3500, lanes["L02"])
    check(lanes["L08"]["root_key"] == "mollusca" and lanes["L08"]["root_origin_ma"] == 550, lanes["L08"])

    for lat in data["laterals"]:
        check(isinstance(lat.get("url"), str) and lat["url"].startswith("http"), lat["id"])
        check(isinstance(lat.get("quote"), str) and lat["quote"].strip(), lat["id"])
        check(lat["from_slot"] in slots and lat["to_slot"] in slots, lat["id"])
    check(isinstance(data["laterals_dropped"], list), "laterals_dropped")

    chapter_ids = []
    for slot in data["slots"]:
        chapter_ids.extend(slot["chapters"])
    for rec in data["placement"]:
        if rec.get("slot"):
            check(rec["id"] in slots[rec["slot"]]["chapters"], rec["id"])
    check(len(chapter_ids) == len(set(chapter_ids)), "chapter listed twice")


def main():
    test_network()
    data = json.loads(OUT.read_text(encoding="utf-8"))
    print("ok", len(data["slots"]), "slots", len(data["forks"]), "forks", len(data["laterals"]), "laterals")


if __name__ == "__main__":
    main()
