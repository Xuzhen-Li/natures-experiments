#!/usr/bin/env python3
"""Checks for the sourced period layer in earth_state.json.

Run: python3 evo-novel/graph/web/data/test_earth_state_layer.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlparse

import gen_earth_state as gen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
STATE = HERE / "earth_state.json"
TIMELINE = HERE / "earth_timeline.json"
SPINE = HERE / "clade_spine.json"

FA = re.compile(r"^首现(?:（据 OneZoom 节点年代）)?：(.+)（约 ([0-9.]+) Ma）$")
KINDS = {"first_appearance", "event", "life", "environment"}
# Hosts allowed on sourced layer rows. ICS is boundary ages only.
ALLOWED_HOSTS = {
    "openstax.org",
    "www.openstax.org",
    "ucmp.berkeley.edu",
    "www.ucmp.berkeley.edu",
    "evolution.berkeley.edu",
    "www.evolution.berkeley.edu",
    "naturalhistory.si.edu",
    "www.naturalhistory.si.edu",
    "stratigraphy.org",
    "www.stratigraphy.org",
}
# Periods whose earth-state sources list is only the ICS chart.
CHART_ONLY = {
    "mesoarchean",
    "orosirian",
    "statherian",
    "calymmian",
    "ectasian",
    "stenian",
    "tonian",
    "cryogenian",
}


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def load():
    raw = STATE.read_text(encoding="utf-8")
    data = json.loads(raw)
    spine = json.loads(SPINE.read_text(encoding="utf-8"))
    timeline = json.loads(TIMELINE.read_text(encoding="utf-8"))
    return raw, data, spine, timeline["periods"]


def test_no_old_boundary(raw, data):
    check("485.4" not in raw, "485.4 still in earth_state.json")
    by_id = {p["id"]: p for p in data["periods"]}
    for pid in ("cambrian", "ordovician"):
        eco = by_id[pid]["ecology"]
        for key in ("detail_zh", "detail_en"):
            check("486.9" in eco[key], pid + " " + key + " missing 486.9")
            check("485.4" not in eco[key], pid + " " + key + " still has 485.4")


def test_o2_badge(data):
    periods = data["periods"]
    check(len(periods) == 27, "want 27 periods")
    false_ids = []
    for p in periods:
        check("o2_badge" in p, p["id"] + " missing o2_badge")
        check(isinstance(p["o2_badge"], bool), p["id"] + " o2_badge not bool")
        check("o2_pct" in p, p["id"] + " dropped o2_pct")
        chart_only = (
            len(p["sources"]) == 1 and "stratigraphy.org/chart" in p["sources"][0]
        )
        check(p["o2_badge"] is (not chart_only), p["id"] + " o2_badge disagrees with sources")
        if not p["o2_badge"]:
            false_ids.append(p["id"])
            check(p["o2_pct"] is not None, p["id"] + " chart-only period lost its oxygen value")
    check(set(false_ids) == CHART_ONLY, "o2_badge false set " + ",".join(false_ids))


def test_sources_link(data):
    for p in data["periods"]:
        link = p.get("sources_link")
        check(isinstance(link, dict), p["id"] + " sources_link")
        check(set(link) == set(p["sources"]), p["id"] + " sources_link keys != sources")
        for src, meta in link.items():
            check(isinstance(meta.get("label"), str) and meta["label"].strip(), p["id"])
            url = meta.get("url")
            check("url" in meta, p["id"] + " sources_link missing url")
            if url is not None:
                ok = (
                    url == "https://stratigraphy.org/chart"
                    or url.startswith("https://openstax.org/")
                    or url.startswith("evo-novel/canon/")
                )
                check(ok, p["id"] + " unexpected url " + url)
            if "stratigraphy.org/chart" in src:
                check(url == "https://stratigraphy.org/chart", p["id"] + " ICS url")


def test_layer_shape_and_spine(data, spine, timeline_periods):
    by_tl = {p["id"]: p for p in timeline_periods}
    canon = gen.canon_layer_by_period(timeline_periods)
    for p in data["periods"]:
        layer = p.get("layer_zh")
        check(isinstance(layer, list), p["id"] + " layer_zh")
        check(len(layer) <= 10, p["id"] + " layer longer than 10")
        expect = gen.build_layer(by_tl[p["id"]], spine, canon.get(p["id"], []))
        check(layer == expect, p["id"] + " layer_zh drifted from generator")
        for it in layer:
            check(isinstance(it.get("text"), str) and it["text"].strip(), p["id"])
            check(it.get("kind") in KINDS, p["id"] + " kind " + str(it.get("kind")))
            src = it.get("source")
            check(isinstance(src, str) and src.strip(), p["id"] + " empty source")
            if it["kind"] != "first_appearance":
                continue
            m = FA.fullmatch(it["text"])
            check(m, "first_appearance text " + it["text"])
            name, ma = m.group(1), float(m.group(2))
            onezoom = "OneZoom" in src
            check(("据 OneZoom 节点年代" in it["text"]) is onezoom, it["text"])
            hits = [
                r for r in spine
                if r.get("origin_source") == src
                and r.get("origin_ma") is not None
                and abs(float(r["origin_ma"]) - ma) < 1e-4
                and (r.get("label_zh") == name or r.get("sci_name") == name)
                and by_tl[p["id"]]["from_ma"] >= float(r["origin_ma"]) > by_tl[p["id"]]["to_ma"]
            ]
            check(hits, p["id"] + " first_appearance does not match a spine row: " + it["text"])


def test_event_numbers(data):
    cache = {}
    for p in data["periods"]:
        for it in p["layer_zh"]:
            if it["kind"] == "first_appearance" or it.get("url"):
                continue
            rel, _, heading = it["source"].partition("#")
            check(rel.startswith("evo-novel/canon/") and heading, it["source"])
            key = (rel, heading)
            if key not in cache:
                text = (ROOT / rel).read_text(encoding="utf-8")
                cache[key] = gen.section_body(text, heading)
            gen.assert_numbers_in_section(it["text"], it["source"], {key: cache[key]})


def test_extinction(data):
    events = {e["period_before"]: e for e in data["extinction_events"]}
    check(set(events) == {"ordovician", "devonian", "permian", "triassic", "cretaceous"},
          "extinction period_before set")
    for p in data["periods"]:
        ev = events.get(p["id"])
        if not ev:
            check("extinction" not in p, p["id"] + " unexpected extinction")
            continue
        ext = p.get("extinction")
        check(isinstance(ext, dict), p["id"] + " extinction")
        check(ext.get("name_zh") == ev["name_zh"], p["id"] + " name")
        check(ext.get("genus_loss_pct") == ev["genera_pct"], p["id"] + " genus")
        check(ext.get("species_loss_pct") == ev["species_pct"], p["id"] + " species")
        check(isinstance(ext.get("source"), str) and ext["source"].strip(), p["id"])
        for src in ev["sources"]:
            check(src in ext["source"], p["id"] + " dropped extinction source")


def test_web_layer_quotes(data):
    """Sourced add-ons: a url requires a quote, and the host is on the allow-list."""
    for p in data["periods"]:
        layer = p["layer_zh"]
        check(len(layer) <= 10, p["id"] + " has more than 10 layer items")
        for it in layer:
            url = it.get("url")
            if not url:
                continue
            quote = it.get("quote")
            check(isinstance(quote, str) and quote.strip(), p["id"] + " url without quote")
            host = (urlparse(url).hostname or "").lower()
            check(host in ALLOWED_HOSTS, p["id"] + " host not allowed: " + host)


def test_bif_wording(data):
    """The 2.4–1.8 Ga peak line is gone. Pending ages need not be in the canon row."""
    by = {p["id"]: p for p in data["periods"]}
    want = {
        "siderian": "2.5–2.4 Ga（年代待确认）",
        "rhyacian": "大体停歇（年代待确认）",
        "orosirian": "1.88 Ga（年代待确认）",
        "cryogenian": "曾短暂再出现（年代待确认）",
    }
    for pid, needle in want.items():
        texts = [it["text"] for it in by[pid]["layer_zh"]]
        check(any(needle in t for t in texts), pid + " missing " + needle)
    for p in data["periods"]:
        blob = p.get("blurb_zh") or ""
        eco = p.get("ecology") or {}
        joined = blob + "\n" + "\n".join(
            str(eco.get(k) or "") for k in ("summary_zh", "ocean_zh", "detail_zh")
        )
        for it in p["layer_zh"]:
            joined += "\n" + it["text"]
        check("条带状铁建造高峰" not in joined, p["id"] + " still says 高峰")
        check("进入高峰语境" not in joined, p["id"] + " still says 高峰语境")
        check("2.4–1.8" not in joined and "2.4-1.8" not in joined, p["id"] + " still says 2.4–1.8")
    earth = (ROOT / "evo-novel/canon/earth-history.md").read_text(encoding="utf-8")
    body = gen.section_body(earth, "Geological milestones (secondary ledger)")
    key = ("evo-novel/canon/earth-history.md", "Geological milestones (secondary ledger)")
    src = "evo-novel/canon/earth-history.md#Geological milestones (secondary ledger)"
    bodies = {key: body}
    bif = next(it["text"] for it in by["siderian"]["layer_zh"] if "2.5–2.4" in it["text"])
    gen.assert_numbers_in_section(bif, src, bodies)
    try:
        gen.assert_numbers_in_section("虚构事件（约 9.99 Ga）。", src, bodies)
    except SystemExit:
        return
    raise AssertionError("bare invented age was accepted")


def test_assignment_locks(timeline_periods):
    check(gen.periods_for("冥古宙 Hadean", "4.567–4.031 Ga", timeline_periods) == ["hadean"],
          "hadean span leaked")
    check(gen.periods_for("大氧化事件 GOE", "~2.4–2.3 Ga", timeline_periods) == ["siderian"],
          "GOE span")
    check(gen.periods_for("二叠纪末大灭绝", "~251.9 Ma", timeline_periods) == ["permian"],
          "end-Permian lock")
    check(gen.periods_for("白垩纪末 K–Pg", "~66.0 Ma", timeline_periods) == ["cretaceous"],
          "K-Pg lock")
    check(gen.periods_for("三叠纪末灭绝", "~201.4 Ma", timeline_periods) == ["triassic"],
          "end-Triassic lock")
    check(gen.periods_for("奥陶纪末大灭绝", "~445–443 Ma", timeline_periods) == ["ordovician"],
          "end-Ordovician lock")


def main():
    raw, data, spine, timeline_periods = load()
    test_no_old_boundary(raw, data)
    test_o2_badge(data)
    test_sources_link(data)
    test_layer_shape_and_spine(data, spine, timeline_periods)
    test_event_numbers(data)
    test_web_layer_quotes(data)
    test_bif_wording(data)
    test_extinction(data)
    test_assignment_locks(timeline_periods)
    print("ok earth_state layer", len(data["periods"]), "periods")


if __name__ == "__main__":
    main()
