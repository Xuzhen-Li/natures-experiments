#!/usr/bin/env python3
"""Build story_network.json: lanes x periods, from the clade spine.

Lane membership is the N1 table in .cursor/plans/evo-story-network-v2.md.
Spans, anchors, forks, and chapter placement are computed. Crossing ages
come from canon / earth_state. Laterals are kept only with a fetched quote.

  python3 evo-novel/graph/web/data/build_story_network.py
  python3 evo-novel/graph/web/data/build_story_network.py --check
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import build_clade_spine as spine_mod
import place_chapters as places

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SPINE_PATH = HERE / "clade_spine.json"
TIMELINE_PATH = HERE / "earth_timeline.json"
STATE_PATH = HERE / "earth_state.json"
INDEX_PATH = ROOT / "evo-novel" / "graph" / "index.json"
LIFE_PATH = ROOT / "evo-novel" / "canon" / "life-history.md"
EARTH_PATH = ROOT / "evo-novel" / "canon" / "earth-history.md"
OUT_PATH = HERE / "story_network.json"

# Plan table. Do not regroup keys. L10 has no stations.
# Reviewer-approved root change: L02 root is archaea (canon 3500; ott may be null).
# euryarchaeota stays a station. L08 root stays mollusca once TEXT_ORIGINS dates it.
LANES = [
    {"id": "L00", "name_zh": "起源", "root_key": "biota", "parent_lane": None,
     "stations": ["biota"]},
    {"id": "L01", "name_zh": "细菌", "root_key": "bacteria", "parent_lane": "L00",
     "stations": ["cyanobacteria", "proteobacteria", "firmicutes", "actinobacteria"]},
    {"id": "L02", "name_zh": "古菌", "root_key": "archaea", "parent_lane": "L00",
     "stations": ["euryarchaeota", "asgardarchaeota"]},
    {"id": "L03", "name_zh": "原生真核", "root_key": "eukaryota", "parent_lane": "L00",
     "stations": ["alveolata", "dinoflagellata", "ciliophora", "apicomplexa",
                  "foraminifera", "radiolaria", "amoebozoa", "oomycota",
                  "opisthokonta", "choanoflagellata"]},
    {"id": "L04", "name_zh": "植物", "root_key": "plantae", "parent_lane": "L03",
     "stations": ["glaucophyta", "rhodophyta", "chlorophyta", "viridiplantae",
                  "streptophyta", "charophyta", "embryophyta", "bryophyta",
                  "lycopodiophyta", "polypodiopsida", "gymnospermae", "pinophyta",
                  "ginkgoales", "cycadales", "angiospermae", "monocots", "eudicots"]},
    {"id": "L05", "name_zh": "真菌", "root_key": "fungi", "parent_lane": "L03",
     "stations": ["ascomycota", "basidiomycota"]},
    {"id": "L06", "name_zh": "动物主干", "root_key": "metazoa", "parent_lane": "L03",
     "stations": ["porifera", "ctenophora", "cnidaria"]},
    {"id": "L07", "name_zh": "节肢", "root_key": "arthropoda", "parent_lane": "L06",
     "stations": ["chelicerata", "myriapoda", "crustacea", "hexapoda", "insecta",
                  "onychophora", "tardigrada"]},
    {"id": "L08", "name_zh": "其他两侧对称", "root_key": "mollusca", "parent_lane": "L06",
     "stations": ["annelida", "brachiopoda", "bryozoa", "platyhelminthes", "rotifera",
                  "nematoda", "echinodermata", "hemichordata"]},
    {"id": "L09", "name_zh": "早期脊索与脊椎", "root_key": "chordata", "parent_lane": "L06",
     "stations": ["cephalochordata", "tunicata", "vertebrata"]},
    {"id": "L10", "name_zh": "软骨鱼", "root_key": "chondrichthyes", "parent_lane": "L09",
     "stations": []},
    {"id": "L11", "name_zh": "辐鳍鱼", "root_key": "actinopterygii", "parent_lane": "L09",
     "stations": ["osteichthyes"]},
    {"id": "L12", "name_zh": "肉鳍→四足→两栖", "root_key": "sarcopterygii", "parent_lane": "L09",
     "stations": ["tetrapoda", "amphibia"]},
    {"id": "L13", "name_zh": "合弓→哺乳→人", "root_key": "amniota", "parent_lane": "L12",
     "stations": ["synapsida", "mammalia", "rodentia", "chiroptera", "carnivora",
                  "artiodactyla", "cetacea", "primates", "hominidae", "pan", "homo",
                  "homo sapiens"]},
    {"id": "L14", "name_zh": "蜥形→恐龙→鸟", "root_key": "sauropsida", "parent_lane": "L13",
     "stations": ["reptilia", "testudines", "squamata", "crocodylia", "dinosauria",
                  "theropoda", "aves", "passeriformes", "columba"]},
]

# Primary walk toward humans. Each step except the last switches via fork or lateral.
PRIMARY_LEGS = [
    ("L00", "fork"),
    ("L01", "lateral"),
    ("L03", "fork"),
    ("L06", "fork"),
    ("L09", "fork"),
    ("L12", "fork"),
    ("L13", None),
]
MITO_ID = "lat-mitochondria"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def is_number(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def slot_id(lane_id: str, period_id: str) -> str:
    return lane_id + "@" + period_id


def age_cell(text: str, needle: str, column: int) -> str:
    for line in text.splitlines():
        if needle in line and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) > column:
                return cells[column]
    raise SystemExit(f"no canon table row for {needle}")


def chain_keys(lane: dict) -> list[str]:
    keys = [lane["root_key"]]
    for key in lane["stations"]:
        if key not in keys:
            keys.append(key)
    return keys


def existed_during(origin_ma, period: dict) -> bool:
    """True when a dated origin had already happened before the period ended.

    Periods use from_ma >= age > to_ma, and a larger Ma is older. The plan's
    phrase "origin_ma <= from_ma" points the wrong way under that convention:
    it would treat younger clades as already present. "Existed at some point
    in the period" means the origin is older than to_ma (this period or any
    older one). An origin equal to to_ma belongs to the next period.
    """
    if not is_number(origin_ma):
        return False
    return origin_ma > period["to_ma"]


def origin_in_period(origin_ma, period: dict) -> bool:
    if not is_number(origin_ma):
        return False
    return period["from_ma"] >= origin_ma > period["to_ma"]


def anchor_for(chain: list[str], spine: dict, period: dict) -> str:
    """Tipward-most dated station already present; root if none qualify."""
    chosen = None
    for key in chain:
        row = spine.get(key)
        if row and existed_during(row.get("origin_ma"), period):
            chosen = key
    return chosen if chosen is not None else chain[0]


def period_by_id(periods: list[dict]) -> dict[str, dict]:
    return {p["id"]: p for p in periods}


def require_quaternary(periods: list[dict]) -> None:
    if not periods or periods[-1]["id"] != "quaternary":
        raise SystemExit("timeline does not end at quaternary")
    prev = None
    for period in periods:
        if prev is not None and period["from_ma"] > prev:
            raise SystemExit("periods are not ordered old to young")
        prev = period["from_ma"]


def build_lanes(spine: dict, periods: list[dict]) -> list[dict]:
    by_id = period_by_id(periods)
    lanes = []
    for spec in LANES:
        root = spec["root_key"]
        row = spine.get(root)
        if row is None:
            raise SystemExit(f"lane {spec['id']} root {root} missing from spine")
        origin = row.get("origin_ma")
        if is_number(origin):
            period = places.period_id_for(periods, origin)
            if period not in by_id:
                raise SystemExit(period)
        else:
            period = None
        missing = [key for key in spec["stations"] if key not in spine]
        undated = []
        for key in spec["stations"]:
            hit = spine.get(key)
            if hit is not None and not is_number(hit.get("origin_ma")):
                undated.append(key)
        lanes.append({
            "id": spec["id"],
            "name_zh": spec["name_zh"],
            "root_key": root,
            "parent_lane": spec["parent_lane"],
            "stations": list(spec["stations"]),
            "root_origin_ma": origin if is_number(origin) else None,
            "root_period": period,
            "missing_keys": missing,
            "undated_stations": undated,
        })
    return lanes


def build_slots(lanes: list[dict], spine: dict, periods: list[dict]) -> list[dict]:
    specs = {spec["id"]: spec for spec in LANES}
    slots = []
    ids = [p["id"] for p in periods]
    by_id = period_by_id(periods)
    for lane in lanes:
        start = lane["root_period"]
        if start is None:
            continue
        chain = chain_keys(specs[lane["id"]])
        for pid in ids[ids.index(start):]:
            period = by_id[pid]
            new_stations = []
            for key in chain:
                row = spine.get(key)
                if row and origin_in_period(row.get("origin_ma"), period):
                    new_stations.append(key)
            slots.append({
                "id": slot_id(lane["id"], pid),
                "lane": lane["id"],
                "period_id": pid,
                "anchor_key": anchor_for(chain, spine, period),
                "new_stations": new_stations,
                "chapters": [],
            })
    return slots


def build_forks(lanes: list[dict], slot_ids: set[str]) -> list[dict]:
    by_id = {lane["id"]: lane for lane in lanes}
    forks = []
    for lane in lanes:
        parent = lane["parent_lane"]
        if not parent or not lane["root_period"]:
            continue
        parent_lane = by_id[parent]
        if not parent_lane["root_period"]:
            raise SystemExit(f"{lane['id']} parent {parent} has no root period")
        src = slot_id(parent, lane["root_period"])
        dst = slot_id(lane["id"], lane["root_period"])
        if src not in slot_ids or dst not in slot_ids:
            raise SystemExit(f"fork {src} -> {dst} missing a slot")
        forks.append({
            "from": src,
            "to": dst,
            "clade": lane["root_key"],
            "ma": lane["root_origin_ma"],
        })
    return forks


def alive_slots(slots: list[dict], period_id: str) -> list[str]:
    return [slot["id"] for slot in slots if slot["period_id"] == period_id]


def ordered_ages_ma(text: str) -> list[float]:
    """Ages in left-to-right order. A range contributes its older number first."""
    found: list[tuple[int, float]] = []
    masked = list(text)
    for match in spine_mod._RANGE.finditer(text):
        unit = match.group(3)
        found.append((match.start(), spine_mod._scale(unit, match.group(1))))
        found.append((match.start() + 1, spine_mod._scale(unit, match.group(2))))
        for index in range(match.start(), match.end()):
            masked[index] = " "
    for match in spine_mod._SINGLE.finditer("".join(masked)):
        found.append((match.start(), spine_mod._scale(match.group(2), match.group(1))))
    found.sort(key=lambda item: item[0])
    return [age for _, age in found]


def canon_ma_in_period(periods: list[dict], cell: str, want_period: str, pick: str) -> float:
    ages = ordered_ages_ma(cell)
    if not ages:
        raise SystemExit(f"no age in {cell!r}")
    inside = []
    for age in ages:
        try:
            pid = places.period_id_for(periods, age)
        except ValueError:
            continue
        if pid == want_period:
            inside.append(age)
    if not inside:
        raise SystemExit(f"no age in {cell!r} falls in {want_period}")
    if pick == "older":
        return max(inside)
    if pick == "leading":
        return inside[0]
    raise SystemExit(pick)


def build_crossings(slots: list[dict], periods: list[dict], state: dict) -> list[dict]:
    life = LIFE_PATH.read_text(encoding="utf-8")
    earth = EARTH_PATH.read_text(encoding="utf-8")
    goe_cell = age_cell(life, "ev-goe", 2)
    snow_cell = age_cell(life, "ev-snowball", 2)
    camb_cell = age_cell(life, "hub-cambrian", 2)
    plant_cell = age_cell(earth, "Land plants (early)", 1)
    tetra_cell = age_cell(earth, "Tetrapod landward", 1)
    goe_ma = spine_mod.tidy(canon_ma_in_period(periods, goe_cell, "siderian", "older"))
    snow_ma = spine_mod.tidy(canon_ma_in_period(periods, snow_cell, "cryogenian", "leading"))
    camb_ma = spine_mod.tidy(canon_ma_in_period(periods, camb_cell, "cambrian", "leading"))
    plant_ma = spine_mod.tidy(canon_ma_in_period(periods, plant_cell, "ordovician", "older"))
    tetra_ages = spine_mod.ages_ma(tetra_cell)
    tetra_periods = []
    for age in tetra_ages:
        tetra_periods.append(places.period_id_for(periods, age))
    if any(pid != "devonian" for pid in tetra_periods):
        raise SystemExit(f"tetrapod canon ages leave devonian: {list(zip(tetra_ages, tetra_periods))}")
    tetra_ma = spine_mod.tidy(max(tetra_ages))
    state_periods = {p["id"]: p for p in state.get("periods") or []}
    ordovician = state_periods.get("ordovician") or {}
    devonian = state_periods.get("devonian") or {}
    plant_support = ""
    if ordovician.get("paleomap_ma") == plant_ma:
        plant_support = f"; earth_state ordovician paleomap_ma {plant_ma}"
    tetra_support = ""
    if "四足" in (devonian.get("blurb_zh") or ""):
        tetra_support = "; earth_state devonian blurb names 四足动物"
    rows = [
        {
            "id": "goe",
            "name_zh": "大氧化",
            "period_id": "siderian",
            "ma": goe_ma,
            "source": "evo-novel/canon/life-history.md#ev-goe " + goe_cell,
        },
        {
            "id": "snowball",
            "name_zh": "雪球地球",
            "period_id": "cryogenian",
            "ma": snow_ma,
            "source": "evo-novel/canon/life-history.md#ev-snowball " + snow_cell,
        },
        {
            "id": "cambrian_explosion",
            "name_zh": "寒武大爆发",
            "period_id": "cambrian",
            "ma": camb_ma,
            "source": "evo-novel/canon/life-history.md hub-cambrian " + camb_cell,
        },
        {
            "id": "land_plants",
            "name_zh": "植物登陆",
            "period_id": "ordovician",
            "ma": plant_ma,
            "source": "evo-novel/canon/earth-history.md Land plants (early) " + plant_cell + plant_support,
        },
        {
            "id": "tetrapod_land",
            "name_zh": "四足动物登陆",
            "period_id": "devonian",
            "ma": tetra_ma,
            "source": "evo-novel/canon/earth-history.md Tetrapod landward " + tetra_cell + tetra_support,
        },
    ]
    for event in state.get("extinction_events") or []:
        rows.append({
            "id": event["id"],
            "name_zh": event["name_zh"],
            "period_id": event["period_before"],
            "ma": event["ma"],
            "source": (
                "evo-novel/graph/web/data/earth_state.json#extinction_events/"
                + event["id"]
                + " placed on period_before (ending period)"
            ),
        })
    crossings = []
    for row in rows:
        found = alive_slots(slots, row["period_id"])
        if not found:
            raise SystemExit(f"crossing {row['id']} has no living lanes")
        row["slots"] = found
        crossings.append(row)
    return crossings


def lateral(lat_id, kind, src, dst, url, quote, note) -> dict:
    return {
        "id": lat_id,
        "type": kind,
        "from_slot": src,
        "to_slot": dst,
        "url": url,
        "quote": quote,
        "note": note,
    }


def build_laterals(slots: list[dict], periods: list[dict], spine: dict) -> tuple[list[dict], list[dict]]:
    have = {slot["id"] for slot in slots}
    kept = []
    dropped = []

    def add(lat_id, kind, lane_a, lane_b, period_id, url, quote, note):
        src = slot_id(lane_a, period_id)
        dst = slot_id(lane_b, period_id)
        if src not in have or dst not in have:
            dropped.append({
                "id": lat_id,
                "reason": f"slot missing for {period_id}: {src if src not in have else dst}",
            })
            return
        kept.append(lateral(lat_id, kind, src, dst, url, quote, note))

    # Mitochondria. OpenStax dates the first eukaryotic fossils, and the
    # ancestor that already had mitochondria, to about 2 Ga.
    add(
        MITO_ID, "endosymbiosis", "L01", "L03",
        places.period_id_for(periods, 2000),
        "https://openstax.org/books/biology-2e/pages/23-1-eukaryotic-origins",
        (
            "Most mitochondria are shaped like alpha-proteobacteria and are surrounded "
            "by two membranes; the inner membrane is bacterial in nature whereas the "
            "outer membrane is eukaryotic in nature."
        ),
        (
            "同时段引文：Recall that the first fossils that we believe to be eukaryotes "
            "date to about 2 billion years old. Also, recall that all extant eukaryotes "
            "descended from an ancestor with mitochondria. 2000 Ma 落在造山纪；L01 与 L03 当时都已有格子。"
        ),
    )
    # Plastids. The same page gives 1 to 1.5 Ga for the Archaeplastida event.
    # The slot uses the older bound, which is the only end that names a single period.
    plastid_ma = 1500
    add(
        "lat-plastid", "endosymbiosis", "L01", "L04",
        places.period_id_for(periods, plastid_ma),
        "https://openstax.org/books/biology-2e/pages/23-1-eukaryotic-origins",
        (
            "We now know that plastids are derived from cyanobacteria that lived inside "
            "the cells of an ancestral, aerobic, heterotrophic eukaryote."
        ),
        (
            "时段引文：Researchers have suggested that the endosymbiotic event that led to "
            "Archaeplastida occurred 1 to 1.5 billion years ago. 取较老一端 1.5 Ga = 1500 Ma"
            "（盖层纪）。较年轻一端 1 Ga 落在拉伸纪起点，区间跨多个纪，格子只钉较老一端。"
        ),
    )
    add(
        "lat-mycorrhizae", "mutualism", "L05", "L04", "ordovician",
        "https://openstax.org/books/biology-2e/pages/25-1-early-plant-life",
        (
            "Plants also established early symbiotic relationships with fungi, creating "
            "mycorrhizae: a relationship in which the fungal network of filaments increases "
            "the efficiency of the plant root system, and the plants provide the fungi with "
            "byproducts of photosynthesis."
        ),
        (
            "同一页：The major event to mark the Ordovician, more than 500 million years ago, "
            "was the colonization of land by the ancestors of modern land plants. "
            "正典 earth-history 写登陆植物约 470 Ma，按时间轴落在奥陶纪。候选是双向 L05↔L04，"
            "这里记成一条互惠边，方向不表示谁先。"
        ),
    )
    add(
        "lat-flower-insect", "coevolution", "L04", "L07", "cretaceous",
        "https://openstax.org/books/biology-2e/pages/26-1-evolution-of-seed-plants",
        (
            "By the mid-Cretaceous, a staggering number of diverse flowering plants crowd "
            "the fossil record. The same geological period is also marked by the appearance "
            "of many modern groups of insects, suggesting that pollinating insects played "
            "a key role in the evolution of flowering plants."
        ),
        (
            "同一页：flowering plants first appeared about 125 million years ago in the Lower "
            "Cretaceous. 125 Ma 在白垩纪内。候选 L04↔L07 记成一条协同边。"
        ),
    )
    flight_quote = (
        "The (c) wing of a honeybee is similar in shape to a (b) bird wing and (a) bat wing, "
        "and it serves the same function. However, the honeybee wing is not composed of bones "
        "and has a distinctly different structure and embryonic origin. These wing types "
        "(insect versus bat and bird) illustrate an analogy—similar structures that do not "
        "share an evolutionary history."
    )
    flight_url = "https://openstax.org/books/biology-2e/pages/20-2-determining-evolutionary-relationships"
    aves_period = places.period_id_for(periods, spine["aves"]["origin_ma"])
    bat_period = places.period_id_for(periods, spine["chiroptera"]["origin_ma"])
    add(
        "lat-flight-insect-bird", "convergence", "L07", "L14", aves_period,
        flight_url, flight_quote,
        (
            "引文没有年代。昆虫车道更早，鸟翼用 aves 的 spine 起源所在纪（较晚的飞行类群）。"
            "同一句也写了蝙蝠，蝙蝠边另按 chiroptera 的起源纪。"
        ),
    )
    add(
        "lat-flight-insect-bat", "convergence", "L07", "L13", bat_period,
        flight_url, flight_quote,
        "与昆虫–鸟同一条 OpenStax 引文。格子用 chiroptera 起源所在纪，因为蝙蝠是三者里最晚出现的。",
    )
    add(
        "lat-flight-bird-bat", "convergence", "L14", "L13", bat_period,
        "https://ucmp.berkeley.edu/vertebrates/flight/converge.html",
        (
            "Possibly the most amazing example of convergent evolution among vertebrates is "
            "the evolution of flight in three different taxa. In their similarities, we see "
            "indications of common constraints imposed by the phylogeny and the biomechanics "
            "of organisms. In their differences, we see how evolution has taken unique routes "
            "to comply with these constraints, resulting in different functional patterns. "
            "The evolution of flight is a classic example of macroevolution — the fossil record "
            "shows that once powered flight is attained, flying lineages tend to evolve quickly "
            "and radiate into diverse niches. You might be surprised, but the evolution of flight "
            "is, for the most part, well documented with transitional forms. Let's investigate "
            "the origin and evolution of flight in our representative taxa: the Pterosauria "
            "(pterosaurs), Aves (birds), and Chiroptera (bats)."
        ),
        (
            "页上的第三类是翼龙，不是车道。鸟与蝙蝠用这条。格子取较晚的 chiroptera 起源纪。"
            "OpenStax 20.2 把鸟翼骨和蝙蝠翼骨写成同源，飞行趋同以 UCMP 这一页为准。"
        ),
    )
    return kept, dropped


def span(periods: list[dict], start_id: str, end_id: str) -> list[str]:
    ids = [p["id"] for p in periods]
    a = ids.index(start_id)
    b = ids.index(end_id)
    if b < a:
        raise SystemExit(f"span {start_id} -> {end_id} goes backward")
    return ids[a:b + 1]


def build_primary(lanes: list[dict], periods: list[dict], laterals: list[dict]) -> dict:
    by_id = {lane["id"]: lane for lane in lanes}
    mito = next((lat for lat in laterals if lat["id"] == MITO_ID), None)
    if mito is None:
        raise SystemExit("mitochondrial lateral was dropped; primary path has no jump to L03")
    mito_from_lane, mito_period = mito["from_slot"].split("@", 1)
    mito_to_lane, mito_to_period = mito["to_slot"].split("@", 1)
    if (mito_from_lane, mito_to_lane) != ("L01", "L03"):
        raise SystemExit(f"mitochondrial lateral is {mito['from_slot']} -> {mito['to_slot']}")
    if mito_period != mito_to_period:
        raise SystemExit("mitochondrial lateral changes period; primary would skip or rewind")

    slots: list[str] = []
    switches = []
    for index, (lane_id, via) in enumerate(PRIMARY_LEGS):
        lane = by_id[lane_id]
        if index == 0:
            start = lane["root_period"]
        elif via_prev == "fork":
            start = lane["root_period"]
        else:
            start = mito_to_period
        if via == "fork":
            child = by_id[PRIMARY_LEGS[index + 1][0]]
            end = child["root_period"]
        elif via == "lateral":
            end = mito_period
        else:
            end = "quaternary"
        if start is None or end is None:
            raise SystemExit(f"primary leg {lane_id} missing a period ({start} -> {end})")
        for pid in span(periods, start, end):
            slots.append(slot_id(lane_id, pid))
        if via:
            nxt = PRIMARY_LEGS[index + 1][0]
            at = slot_id(nxt, end if via == "fork" else mito_to_period)
            switches.append({"at": at, "via": via})
        via_prev = via
    # The leg after a fork must start on the switch target, which span() just
    # appended as the next leg's first id. Guard a duplicated or skipped join.
    for switch in switches:
        if switch["at"] not in slots:
            raise SystemExit(f"switch {switch} is not on the primary path")
    return {"slots": slots, "switches": switches}


def clade_names(spine: dict, key: str) -> set[str]:
    """Keys that are this clade: the key itself, plus spine rows sharing its ott.

    A null ott is not an alias group. euk and eukaryota share ott 304358;
    bac and bacteria share 844192; animalia and metazoa share 691846.
    """
    row = spine.get(key)
    ott = row.get("ott") if row else None
    if ott is None:
        return {key}
    return {name for name, hit in spine.items() if hit.get("ott") == ott}


def lane_for_pov(pov: str, spine: dict) -> str | None:
    if pov == "biota":
        return "L00"
    names = clade_names(spine, pov)
    hits = []
    for spec in LANES:
        keys = {spec["root_key"], *spec["stations"]}
        if names & keys:
            hits.append(spec["id"])
    if len(hits) > 1:
        raise SystemExit(f"pov {pov} is on more than one lane: {hits}")
    return hits[0] if hits else None


def build_placement(index: dict, spine: dict, periods: list[dict], slot_ids: set[str], primary_ids: set[str]) -> list[dict]:
    placed = []
    for node in index.get("nodes") or []:
        if "scene_ma" not in node or "pov_clade" not in node:
            continue
        nid = node.get("id")
        pov = node.get("pov_clade")
        scene = node.get("scene_ma")
        if not isinstance(pov, str) or not is_number(scene):
            placed.append({
                "id": nid,
                "lane": None,
                "slot": None,
                "on_primary": False,
                "reason": "scene_ma or pov_clade is not usable",
            })
            continue
        lane = lane_for_pov(pov, spine)
        period_id = places.period_id_for(periods, scene)
        if lane is None:
            placed.append({
                "id": nid,
                "lane": None,
                "slot": None,
                "on_primary": False,
                "reason": f"pov_clade {pov} is not a lane root or station",
            })
            continue
        sid = slot_id(lane, period_id)
        if sid not in slot_ids:
            placed.append({
                "id": nid,
                "lane": lane,
                "slot": None,
                "on_primary": False,
                "reason": f"{sid} does not exist",
            })
            continue
        placed.append({
            "id": nid,
            "lane": lane,
            "slot": sid,
            "on_primary": sid in primary_ids,
        })
    return placed


def attach_chapters(slots: list[dict], placement: list[dict]) -> None:
    by_slot = {slot["id"]: slot for slot in slots}
    for rec in placement:
        sid = rec.get("slot")
        if sid and sid in by_slot:
            by_slot[sid]["chapters"].append(rec["id"])


def build_network() -> dict:
    spine_rows = load_json(SPINE_PATH)
    spine = {row["key"]: row for row in spine_rows}
    periods = load_json(TIMELINE_PATH)["periods"]
    state = load_json(STATE_PATH)
    index = load_json(INDEX_PATH)
    require_quaternary(periods)
    lanes = build_lanes(spine, periods)
    slots = build_slots(lanes, spine, periods)
    slot_ids = {slot["id"] for slot in slots}
    forks = build_forks(lanes, slot_ids)
    crossings = build_crossings(slots, periods, state)
    laterals, dropped = build_laterals(slots, periods, spine)
    primary = build_primary(lanes, periods, laterals)
    if len(primary["slots"]) != len(set(primary["slots"])):
        raise SystemExit("primary path repeats a slot")
    placement = build_placement(index, spine, periods, slot_ids, set(primary["slots"]))
    attach_chapters(slots, placement)
    return {
        "lanes": lanes,
        "slots": slots,
        "forks": forks,
        "crossings": crossings,
        "laterals": laterals,
        "laterals_dropped": dropped,
        "primary": primary,
        "placement": placement,
    }


def dump(network: dict) -> str:
    return json.dumps(network, ensure_ascii=False, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    network = build_network()
    text = dump(network)
    if argv == ["--check"]:
        if not OUT_PATH.is_file():
            print("missing", OUT_PATH.name)
            return 1
        have = OUT_PATH.read_text(encoding="utf-8")
        if have != text:
            print("story_network.json drifted from build_story_network.py")
            return 1
        print("ok story_network.json matches generator", "slots", len(network["slots"]))
        return 0
    if argv:
        print("usage: build_story_network.py [--check]")
        return 2
    OUT_PATH.write_text(text, encoding="utf-8")
    print(
        f"wrote {OUT_PATH.name} lanes={len(network['lanes'])} slots={len(network['slots'])} "
        f"forks={len(network['forks'])} crossings={len(network['crossings'])} "
        f"laterals={len(network['laterals'])} dropped={len(network['laterals_dropped'])} "
        f"primary={len(network['primary']['slots'])}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
