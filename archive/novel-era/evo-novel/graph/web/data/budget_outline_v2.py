#!/usr/bin/env python3
"""Plan data for rewriting the outline onto the lane x period grid.

Does not edit outline markdown, chapters, index.json, or JS. Writes:

  evo-novel/graph/web/data/outline_v2_budget.json
  evo-novel/graph/web/data/outline_v2_mapping.json

  python3 evo-novel/graph/web/data/budget_outline_v2.py
"""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
NETWORK_PATH = HERE / "story_network.json"
TIMELINE_PATH = HERE / "earth_timeline.json"
OUTLINE_DIR = ROOT / "evo-novel" / "outline" / "volumes"
BUDGET_PATH = HERE / "outline_v2_budget.json"
MAPPING_PATH = HERE / "outline_v2_mapping.json"

# Editorial volume sizes. Sum is 835. Primary share is rounded half up
# (remainder * 2 >= denominator). Side is the rest of the volume.
# V01 then freezes primary at the six written chapters and moves the
# unspent primary count onto V01 side slots.
GRID_TOTAL = 835
VOLUME_PLAN = (
    ("V01", 30, 65, 100),
    ("V02", 55, 65, 100),
    ("V03", 50, 65, 100),
    ("V04", 100, 1, 2),
    ("V05", 90, 1, 2),
    ("V06", 85, 1, 2),
    ("V07", 110, 35, 100),
    ("V08", 90, 35, 100),
    ("V09", 110, 55, 100),
    ("V10", 115, 7, 10),
)
# Multiplies the raw slot weight before within-volume largest-remainder.
SPOTLIGHT = {
    "L07@cambrian": 3,
    "L07@ordovician": 2,
    "L07@carboniferous": 2,
    "L14@triassic": 3,
    "L14@jurassic": 3,
    "L14@cretaceous": 3,
    "L10@devonian": 2,
    "L11@devonian": 2,
    "L04@silurian": 2,
    "L04@devonian": 2,
    "L04@carboniferous": 2,
    "L04@cretaceous": 2,
    "L05@ordovician": 2,
    "L08@cambrian": 2,
}
# Applied after the within-volume side split. Each pinned slot keeps this
# count; the rest of that volume's side budget is largest-remainder'd
# across the other side slots by effective weight (raw × spotlight).
SLOT_OVERRIDES = {
    "L14@triassic": 18,
    "L14@jurassic": 22,
    "L14@cretaceous": 22,
    "L04@carboniferous": 6,
    "L07@carboniferous": 6,
    "L04@silurian": 4,
}
# Primary slots through L01@siderian. Empty lists are real zero budgets.
FROZEN_PREFIX = (
    ("L00@hadean", ()),
    ("L00@eoarchean", ("ch001", "ch002")),
    ("L00@paleoarchean", ()),
    ("L01@paleoarchean", ("ch003",)),
    ("L01@mesoarchean", ()),
    ("L01@neoarchean", ("ch004",)),
    ("L01@siderian", ("ch005", "ch006")),
)
FIXED_CHAPTERS = {
    sid: list(ids) for sid, ids in FROZEN_PREFIX if ids
}

# Time bands. Aside volumes have no periods.
VOLUMES = [
    ("V01", ["hadean", "eoarchean", "paleoarchean", "mesoarchean", "neoarchean", "siderian"]),
    ("V02", ["rhyacian", "orosirian", "statherian", "calymmian", "ectasian", "stenian", "tonian"]),
    ("V03", ["cryogenian", "ediacaran"]),
    ("V04", ["cambrian", "ordovician"]),
    ("V05", ["silurian", "devonian"]),
    ("V06", ["carboniferous", "permian"]),
    ("V07", ["triassic", "jurassic"]),
    ("V08", ["cretaceous"]),
    ("V09", ["paleogene", "neogene"]),
    ("V10", ["quaternary"]),
    ("V11", []),
    ("V12", []),
]
ASIDE = {
    "V11": {"old_volume": 10, "prefix": "as-xeno", "name_zh": "他星", "count": 70},
    "V12": {"old_volume": 11, "prefix": "as-frame", "name_zh": "框架", "count": 95},
}

# Longest key wins. A one-period list is an exact era; longer lists are coarse bands.
# 元古宙晚 (no 期) is the vol02 block sitting before 雪球地球, so it is tonian only.
ERA_BANDS = {
    "冥古宙": ["hadean"],
    "始太古代": ["eoarchean"],
    "太古宙初": ["eoarchean"],
    "古太古代": ["paleoarchean"],
    "中太古代": ["mesoarchean"],
    "新太古代": ["neoarchean"],
    "太古宙晚期": ["neoarchean"],
    "太古宙": ["eoarchean", "paleoarchean", "mesoarchean", "neoarchean"],
    "成铁纪": ["siderian"],
    "元古宙前中期": ["siderian", "rhyacian", "orosirian", "statherian", "calymmian", "ectasian", "stenian"],
    "元古宙中": ["calymmian", "ectasian", "stenian"],
    "元古宙晚期": ["tonian", "cryogenian", "ediacaran"],
    "元古宙晚": ["tonian"],
    "雪球地球": ["cryogenian"],
    "埃迪卡拉": ["ediacaran"],
    "寒武纪初": ["cambrian"],
    "寒武纪中": ["cambrian"],
    "寒武纪晚": ["cambrian"],
    "寒武纪": ["cambrian"],
    "奥陶初": ["ordovician"],
    "奥陶纪": ["ordovician"],
    "志留纪": ["silurian"],
    "泥盆纪": ["devonian"],
    "石炭初": ["carboniferous"],
    "石炭纪": ["carboniferous"],
    "二叠纪": ["permian"],
    "三叠纪": ["triassic"],
    "侏罗纪": ["jurassic"],
    "白垩纪": ["cretaceous"],
    "古近纪": ["paleogene"],
    "新近纪": ["neogene"],
    "上新世": ["neogene"],
    "更新世": ["quaternary"],
    "全新世": ["quaternary"],
    "人类世": ["quaternary"],
}

EXTINCTION_PERIODS = {
    "ordovician": "end_ordovician",
    "devonian": "late_devonian",
    "permian": "end_permian",
    "triassic": "end_triassic",
    "cretaceous": "end_cretaceous",
}

# phrase, lane, station key or None. FISH is resolved from the period.
# Longer phrases are applied first so 蓝藻 beats 藻 and 鱼石螈 beats 鱼.
PHRASES = [
    ("驯化动植物", "L13", None),
    ("第一分子", "L00", None),
    ("原始汤", "L00", None),
    ("地球形成", "L00", None),
    ("熔岩", "L00", None),
    ("水平基因转移", "L01", None),
    ("水平基因", "L01", None),
    ("细胞分裂", "L01", None),
    ("蓝细菌", "L01", "cyanobacteria"),
    ("蓝藻", "L01", "cyanobacteria"),
    ("变形菌", "L01", "proteobacteria"),
    ("厚壁菌", "L01", "firmicutes"),
    ("放线菌", "L01", "actinobacteria"),
    ("细菌", "L01", "bacteria"),
    ("原核", "L01", None),
    ("CRISPR", "L01", None),
    ("固氮", "L01", None),
    ("孢子", "L01", None),
    ("光合", "L01", None),
    ("光捕获", "L01", None),
    ("色素", "L01", None),
    ("产氧", "L01", None),
    ("厌氧", "L01", None),
    ("条带状铁", "L01", None),
    ("铁锈", "L01", None),
    ("氧气是毒", "L01", None),
    ("有氧毒", "L01", None),
    ("大氧化", "L01", None),
    ("GOE", "L01", None),
    ("内共生二次", "L04", None),
    ("叶绿体", "L04", None),
    ("质体", "L04", None),
    ("线粒体", "L03", None),
    ("内共生", "L03", None),
    ("菌根", "L04", None),
    ("古菌", "L02", "archaea"),
    ("阿斯加德", "L02", "asgardarchaeota"),
    ("广古菌", "L02", "euryarchaeota"),
    ("甲烷菌", "L02", None),
    ("染色体凝聚", "L03", None),
    ("减数分裂", "L03", None),
    ("领鞭毛", "L03", "choanoflagellata"),
    ("有孔虫", "L03", "foraminifera"),
    ("放射虫", "L03", "radiolaria"),
    ("纤毛虫", "L03", "ciliophora"),
    ("顶复", "L03", "apicomplexa"),
    ("变形虫", "L03", "amoebozoa"),
    ("黏菌", "L03", "amoebozoa"),
    ("甲藻", "L03", "dinoflagellata"),
    ("核膜", "L03", None),
    ("吞噬", "L03", None),
    ("有性", "L03", None),
    ("性前", "L03", None),
    ("性别", "L03", None),
    ("共生试探", "L03", None),
    ("内含子", "L03", None),
    ("重组", "L03", None),
    ("真核", "L03", "eukaryota"),
    ("群体遗传", "L03", None),
    ("配子大小", "L03", None),
    ("上岸植物", "L04", "embryophyta"),
    ("开花植物", "L04", "angiospermae"),
    ("有胚植物", "L04", "embryophyta"),
    ("被子植物", "L04", "angiospermae"),
    ("裸子植物", "L04", "gymnospermae"),
    ("绿色植物", "L04", "viridiplantae"),
    ("苔藓虫", "L08", "bryozoa"),
    ("苔藓", "L04", "bryophyta"),
    ("蕨类", "L04", "polypodiopsida"),
    ("真蕨", "L04", "polypodiopsida"),
    ("石松", "L04", "lycopodiophyta"),
    ("木贼", "L04", None),
    ("松柏", "L04", "pinophyta"),
    ("银杏", "L04", "ginkgoales"),
    ("苏铁", "L04", "cycadales"),
    ("花粉", "L04", None),
    ("开花", "L04", "angiospermae"),
    ("绿藻", "L04", "chlorophyta"),
    ("红藻", "L04", "rhodophyta"),
    ("轮藻", "L04", "charophyta"),
    ("灰藻", "L04", "glaucophyta"),
    ("植物", "L04", "plantae"),
    ("子囊菌", "L05", "ascomycota"),
    ("担子菌", "L05", "basidiomycota"),
    ("真菌", "L05", "fungi"),
    ("蘑菇", "L05", None),
    ("酵母", "L05", None),
    ("地衣", "L05", None),
    ("扇状生物", "L06", None),
    ("海底森林", "L06", None),
    ("后生动物", "L06", "metazoa"),
    ("多孔动物", "L06", "porifera"),
    ("栉水母", "L06", "ctenophora"),
    ("刺胞", "L06", "cnidaria"),
    ("浮游动物", "L06", None),
    ("海绵", "L06", "porifera"),
    ("水母", "L06", "cnidaria"),
    ("珊瑚", "L06", "cnidaria"),
    ("造礁", "L06", None),
    ("滤食", "L06", None),
    ("Hox", "L06", None),
    ("外骨骼", "L07", None),
    ("三叶虫", "L07", None),
    ("节肢", "L07", "arthropoda"),
    ("奇虾", "L07", None),
    ("叶足", "L07", "onychophora"),
    ("有爪", "L07", "onychophora"),
    ("缓步", "L07", "tardigrada"),
    ("昆虫", "L07", "insecta"),
    ("蜘蛛", "L07", "chelicerata"),
    ("甲壳", "L07", "crustacea"),
    ("蜈蚣", "L07", "myriapoda"),
    ("复眼", "L07", None),
    ("蜕皮", "L07", None),
    ("书肺", "L07", None),
    ("巨虫", "L07", None),
    ("蜜蜂", "L07", "insecta"),
    ("鱼石螈", "L12", None),
    ("腔棘鱼", "L12", None),
    ("软骨鱼", "L10", "chondrichthyes"),
    ("硬骨鱼", "L11", "osteichthyes"),
    ("辐鳍鱼", "L11", "actinopterygii"),
    ("肉鳍鱼", "L12", "sarcopterygii"),
    ("甲胄鱼", "L09", None),
    ("文昌鱼", "L09", "cephalochordata"),
    ("七鳃鳗", "L09", None),
    ("肺鱼", "L12", None),
    ("鲨鱼", "L10", "chondrichthyes"),
    ("鳐鱼", "L10", "chondrichthyes"),
    ("银鲛", "L10", "chondrichthyes"),
    ("无颌", "L09", None),
    ("有颌", "L09", None),
    ("鱼类", "FISH", None),
    ("鱼", "FISH", None),
    ("颌", "L09", None),
    ("头索", "L09", "cephalochordata"),
    ("被囊", "L09", "tunicata"),
    ("海鞘", "L09", "tunicata"),
    ("脊索", "L09", "chordata"),
    ("脊椎", "L09", "vertebrata"),
    ("牙形", "L09", None),
    ("软体", "L08", "mollusca"),
    ("贝壳", "L08", None),
    ("章鱼", "L08", None),
    ("乌贼", "L08", None),
    ("蜗牛", "L08", None),
    ("环节", "L08", "annelida"),
    ("蚯蚓", "L08", "annelida"),
    ("腕足", "L08", "brachiopoda"),
    ("笔石", "L08", "hemichordata"),
    ("扁形", "L08", "platyhelminthes"),
    ("轮虫", "L08", "rotifera"),
    ("线虫", "L08", "nematoda"),
    ("棘皮", "L08", "echinodermata"),
    ("海星", "L08", "echinodermata"),
    ("海胆", "L08", "echinodermata"),
    ("半索", "L08", "hemichordata"),
    ("提克塔利克", "L12", None),
    ("肉鳍", "L12", "sarcopterygii"),
    ("四足", "L12", "tetrapoda"),
    ("两栖", "L12", "amphibia"),
    ("蝾螈", "L12", "amphibia"),
    ("蛙", "L12", "amphibia"),
    ("南方古猿", "L13", None),
    ("尼安德特", "L13", None),
    ("走出非洲", "L13", None),
    ("工业革命", "L13", None),
    ("绿色革命", "L13", None),
    ("艺术之墙", "L13", None),
    ("火与消化", "L13", None),
    ("生物技术", "L13", None),
    ("抗生素", "L13", None),
    ("黑猩猩", "L13", "pan"),
    ("食肉目", "L13", "carnivora"),
    ("偶蹄", "L13", "artiodactyla"),
    ("啮齿", "L13", "rodentia"),
    ("蝙蝠", "L13", "chiroptera"),
    ("灵长", "L13", "primates"),
    ("哺乳", "L13", "mammalia"),
    ("合弓", "L13", "synapsida"),
    ("兽孔", "L13", None),
    ("人属", "L13", "homo"),
    ("智人", "L13", "homo sapiens"),
    ("人类世", "L13", None),
    ("人类", "L13", "homo"),
    ("鲸", "L13", "cetacea"),
    ("石器", "L13", None),
    ("双足", "L13", None),
    ("语言", "L13", None),
    ("文明", "L13", None),
    ("农业", "L13", None),
    ("瘟疫", "L13", None),
    ("脑量", "L13", None),
    ("文字与记忆", "L13", None),
    ("城市与选择", "L13", None),
    ("始祖鸟", "L14", "aves"),
    ("翼龙", "L14", None),
    ("兽脚", "L14", "theropoda"),
    ("蜥脚", "L14", None),
    ("恐龙", "L14", "dinosauria"),
    ("鳄鱼", "L14", "crocodylia"),
    ("蜥蜴", "L14", "squamata"),
    ("爬行", "L14", "reptilia"),
    ("鸟类", "L14", "aves"),
    ("鸟", "L14", "aves"),
    ("蛇", "L14", "squamata"),
    ("龟", "L14", "testudines"),
]

# Longer phrases win. Period is applied only when the era did not already
# name a single period (or a Ma age). Lane is used only when no taxon hit wins.
EVENTS = [
    ("内共生二次", "calymmian", "L04", "plastid-secondary"),
    ("叶绿体", "calymmian", "L04", "plastid"),
    ("质体", "calymmian", "L04", "plastid"),
    ("线粒体", "orosirian", "L03", "mitochondria"),
    ("内共生", "orosirian", "L03", "endosymbiosis"),
    ("菌根", "ordovician", "L04", "mycorrhizae"),
    ("条带状铁", "siderian", "L01", "bif"),
    ("铁锈", "siderian", "L01", "bif"),
    ("氧气是毒", "siderian", "L01", "goe"),
    ("有氧毒", "siderian", "L01", "goe"),
    ("大氧化", "siderian", "L01", "goe"),
    ("GOE", "siderian", "L01", "goe"),
    ("冰盖", "cryogenian", None, "snowball"),
    ("冰下", "cryogenian", None, "snowball"),
    ("解冻", "cryogenian", None, "snowball"),
    ("雪球", "cryogenian", None, "snowball"),
    ("成冰", "cryogenian", None, "snowball"),
    ("埃迪卡拉", "ediacaran", None, "ediacaran"),
]

EXTINCTION_WORDS = ("大灭绝", "灭绝", "灭世", "陨石")
EXTINCTION_NAMED = (
    ("第六次", "quaternary"),
    ("人类世", "quaternary"),
    ("奥陶", "ordovician"),
    ("泥盆", "devonian"),
    ("二叠", "permian"),
    ("三叠", "triassic"),
    ("白垩", "cretaceous"),
    ("希克苏鲁伯", "cretaceous"),
    ("陨石", "cretaceous"),
)

GENERIC_POV = {"物种POV", "框架POV", "叙述者"}
TEMPLATE_RE = re.compile(r"·\d+幕-\d+$")
ROW_RE = re.compile(r"^(?:ch)?(\d+)$")
MA_RE = re.compile(r"(\d+(?:\.\d+)?)亿")


def largest_remainder(weights: list[int], total: int, floors: list[int]) -> list[int]:
    """Hamilton apportionment, then raise anyone under `floors` by taking
    units from slots furthest under their own fractional claim.

    Fractions compare as (total * weight) % sum(weights), so the result is
    integer-only and independent of float rounding. Tie-break is the lower
    index (input order).
    """
    n = len(weights)
    if n == 0:
        if total != 0:
            raise ValueError("empty weights")
        return []
    if len(floors) != n:
        raise ValueError("floors length")
    if any(w < 0 for w in weights) or any(f < 0 for f in floors):
        raise ValueError("negative")
    if sum(floors) > total:
        raise ValueError("floors exceed total")
    wsum = sum(weights)
    if wsum <= 0:
        raise ValueError("weight sum")
    base = [(total * w) // wsum for w in weights]
    rem = [(total * w) % wsum for w in weights]
    alloc = base[:]
    left = total - sum(alloc)
    order = sorted(range(n), key=lambda i: (-rem[i], i))
    for k in range(left):
        alloc[order[k]] += 1
    need = 0
    for i in range(n):
        if alloc[i] < floors[i]:
            need += floors[i] - alloc[i]
            alloc[i] = floors[i]
    for _ in range(need):
        donors = [i for i in range(n) if alloc[i] > floors[i]]
        if not donors:
            raise ValueError("cannot satisfy floors")
        donors.sort(key=lambda i: (rem[i], -alloc[i], -i))
        alloc[donors[0]] -= 1
    if sum(alloc) != total or any(a < f for a, f in zip(alloc, floors)):
        raise ValueError("apportion failed")
    return alloc


def _dedupe_phrases(phrases: list[tuple]) -> list[tuple]:
    seen = set()
    out = []
    for phrase, lane, station in phrases:
        if phrase in seen:
            continue
        seen.add(phrase)
        out.append((phrase, lane, station))
    return out


def load_context() -> dict:
    network = json.loads(NETWORK_PATH.read_text(encoding="utf-8"))
    periods = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))["periods"]
    if len(periods) != 27:
        raise SystemExit(f"expected 27 periods, got {len(periods)}")
    order = {p["id"]: i for i, p in enumerate(periods)}
    vol_of = {}
    seen = []
    for vid, pids in VOLUMES:
        for pid in pids:
            if pid in vol_of:
                raise SystemExit(f"period {pid} in two volumes")
            if pid not in order:
                raise SystemExit(f"unknown period {pid}")
            vol_of[pid] = vid
            seen.append(pid)
    if set(seen) != set(order):
        raise SystemExit(f"volume bands miss {set(order) - set(seen)}")

    slots = network["slots"]
    slot_by_id = {s["id"]: s for s in slots}
    primary_ids = list(network["primary"]["slots"])
    primary_set = set(primary_ids)
    if len(primary_set) != len(primary_ids):
        raise SystemExit("duplicate primary slot")

    cross_of = defaultdict(list)
    for crossing in network["crossings"]:
        for sid in crossing["slots"]:
            if crossing["id"] not in cross_of[sid]:
                cross_of[sid].append(crossing["id"])
    lat_of = defaultdict(list)
    for lateral in network["laterals"]:
        for sid in (lateral["from_slot"], lateral["to_slot"]):
            if lateral["id"] not in lat_of[sid]:
                lat_of[sid].append(lateral["id"])

    fork_to = []
    for fork in network["forks"]:
        if fork["to"] not in fork_to:
            fork_to.append(fork["to"])

    debut = {}
    for slot in slots:
        for key in slot["new_stations"]:
            debut.setdefault(key, slot["period_id"])

    lane_meta = {lane["id"]: lane for lane in network["lanes"]}
    phrases = list(PHRASES)
    for lane in network["lanes"]:
        keys = [lane["root_key"], *lane["stations"]]
        for key in keys:
            if re.fullmatch(r"[A-Za-z][A-Za-z0-9 ]{4,}", key):
                phrases.append((key, lane["id"], key))
    phrases = _dedupe_phrases(phrases)

    dev_i = order["devonian"]
    return {
        "network": network,
        "periods": periods,
        "order": order,
        "vol_of": vol_of,
        "slots": slots,
        "slot_by_id": slot_by_id,
        "primary_ids": primary_ids,
        "primary_set": primary_set,
        "cross_of": cross_of,
        "lat_of": lat_of,
        "fork_to": fork_to,
        "debut": debut,
        "lane_meta": lane_meta,
        "phrases": phrases,
        "dev_i": dev_i,
    }


def period_for_ma(ma: float, periods: list[dict]) -> str:
    if ma > periods[0]["from_ma"]:
        return periods[0]["id"]
    for period in periods:
        if period["from_ma"] >= ma > period["to_ma"]:
            return period["id"]
    return periods[-1]["id"]


def parse_era(era: str, ctx: dict) -> tuple[list[str], str]:
    ma_period = None
    ma_match = MA_RE.search(era)
    if ma_match:
        ma_period = period_for_ma(float(ma_match.group(1)) * 100.0, ctx["periods"])
    band = None
    for key in sorted(ERA_BANDS, key=len, reverse=True):
        if key in era:
            band = list(ERA_BANDS[key])
            break
    if ma_period:
        return [ma_period], "ma"
    if band and len(band) == 1:
        return band, "exact"
    if band:
        return band, "band"
    return [], "none"


def match_phrases(text: str, phrases: list[tuple]) -> list[dict]:
    if not text:
        return []
    ordered = sorted(phrases, key=lambda item: (-len(item[0]), item[0]))
    occupied = [False] * len(text)
    found = []
    for phrase, lane, station in ordered:
        plen = len(phrase)
        start = 0
        while True:
            i = text.find(phrase, start)
            if i < 0:
                break
            end = i + plen
            if phrase.isascii():
                before_ok = i == 0 or not text[i - 1].isalpha()
                after_ok = end >= len(text) or not text[end].isalpha()
                if not (before_ok and after_ok):
                    start = i + 1
                    continue
            if any(occupied[i:end]):
                start = i + 1
                continue
            for j in range(i, end):
                occupied[j] = True
            found.append({"pos": i, "phrase": phrase, "lane": lane, "station": station})
            start = end
    found.sort(key=lambda hit: (hit["pos"], hit["phrase"]))
    return found


def best_event(text: str) -> dict | None:
    best = None
    for phrase, period, lane, label in EVENTS:
        i = text.find(phrase)
        if i < 0:
            continue
        rank = (-len(phrase), i, phrase)
        if best is None or rank < best[0]:
            best = (rank, {"phrase": phrase, "period": period, "lane": lane, "label": label, "pos": i})
    return None if best is None else best[1]


def fish_lanes(period_ids: list[str], ctx: dict) -> list[str]:
    if not period_ids:
        return []
    lanes = []
    for pid in period_ids:
        lane = "L11" if ctx["order"][pid] >= ctx["dev_i"] else "L09"
        if lane not in lanes:
            lanes.append(lane)
    return lanes


def _alive(ctx: dict, period_id: str) -> list[str]:
    return [slot["lane"] for slot in ctx["slots"] if slot["period_id"] == period_id]


def _primary_at(ctx: dict, period_id: str) -> list[str]:
    suffix = "@" + period_id
    return [sid for sid in ctx["primary_ids"] if sid.endswith(suffix)]


def _has_slot(ctx: dict, lane: str, period_id: str) -> bool:
    return f"{lane}@{period_id}" in ctx["slot_by_id"]


def propose_row(row: dict, ctx: dict) -> dict:
    """Map one vols 1–9 outline row to a slot. See module docstring rules."""
    title = row["title"]
    science = row["science"]
    pov = row["pov"]
    era = row["era"]
    boilerplate = TEMPLATE_RE.sub("", title).strip() == science.strip()
    period_ids, quality = parse_era(era, ctx)
    original_band = list(period_ids)

    if boilerplate:
        hit_text = title
        lane_source = "boilerplate"
        hits = match_phrases(hit_text, ctx["phrases"])
    else:
        pov_text = "" if pov in GENERIC_POV else pov
        hits = match_phrases(title, ctx["phrases"]) + match_phrases(pov_text, ctx["phrases"])
        if hits:
            lane_source = "title"
        else:
            hits = match_phrases(science, ctx["phrases"])
            lane_source = "science" if hits else "none"

    event_text = title + "\n" + science + "\n" + era
    event = best_event(event_text)
    outside = False
    if event and quality in ("band", "none"):
        outside = event["period"] not in original_band
        period_ids = [event["period"]]
        quality = "event"

    resolved = []
    fishes = fish_lanes(period_ids, ctx)
    for hit in hits:
        if hit["lane"] == "FISH":
            for lane in fishes:
                resolved.append({"lane": lane, "phrase": hit["phrase"], "station": None})
        else:
            resolved.append(hit)

    counts = Counter(hit["lane"] for hit in resolved)
    winner = None
    tied = []
    if counts:
        best = max(counts.values())
        tied = sorted(lane for lane, count in counts.items() if count == best)
        if len(tied) == 1:
            winner = tied[0]
            tied = sorted(lane for lane in counts if lane != winner)
        else:
            tied = list(tied)

    used_default = None
    if winner is None and not tied:
        if event and event["lane"]:
            winner = event["lane"]
            lane_source = "event"
        elif len(period_ids) == 1:
            alive = _alive(ctx, period_ids[0])
            if len(alive) == 1:
                winner = alive[0]
                used_default = "sole-lane"
                lane_source = "default"
            elif period_ids[0] == "cambrian":
                winner = "L07"
                used_default = "cambrian-default"
                lane_source = "default"
            elif any(word in event_text for word in EXTINCTION_WORDS) and period_ids[0] in EXTINCTION_PERIODS:
                prim = _primary_at(ctx, period_ids[0])
                if prim:
                    winner = prim[0].split("@", 1)[0]
                    used_default = "extinction-primary"
                    lane_source = "default"
            elif event:
                prim = _primary_at(ctx, period_ids[0])
                if prim:
                    winner = prim[0].split("@", 1)[0]
                    used_default = "event-primary"
                    lane_source = "default"

    # A named extinction in the title/era can still move a coarse band,
    # after taxon matching, when no geological event already did.
    if (
        quality in ("band", "none")
        and any(word in (title + "\n" + era) for word in EXTINCTION_WORDS)
    ):
        named = None
        blob = title + "\n" + era
        for word, pid in EXTINCTION_NAMED:
            if word in blob:
                named = pid
                break
        if named:
            outside = named not in original_band
            period_ids = [named]
            quality = "event"
            if winner is None and not tied and named in EXTINCTION_PERIODS:
                prim = _primary_at(ctx, named)
                if prim:
                    winner = prim[0].split("@", 1)[0]
                    used_default = "extinction-primary"
                    lane_source = "default"

    proposed = "unplaced"
    if tied and winner is None:
        proposed = "unplaced"
    elif winner:
        if quality == "band":
            stations = [
                hit["station"]
                for hit in resolved
                if hit["lane"] == winner and hit.get("station") and hit["station"] in ctx["debut"]
            ]
            debuts = sorted(
                {ctx["debut"][key] for key in stations if ctx["debut"][key] in period_ids},
                key=lambda pid: ctx["order"][pid],
            )
            if debuts:
                period_ids = [debuts[0]]
                quality = "debut"
            else:
                avail = [pid for pid in period_ids if _has_slot(ctx, winner, pid)]
                if avail:
                    period_ids = [avail[0]]
                else:
                    quality = "root"
                    period_ids = [ctx["lane_meta"][winner]["root_period"]]
        pid = period_ids[0] if period_ids else None
        if pid and not _has_slot(ctx, winner, pid):
            quality = "root"
            pid = ctx["lane_meta"][winner]["root_period"]
            outside = True
        if pid and _has_slot(ctx, winner, pid):
            proposed = f"{winner}@{pid}"
        else:
            proposed = "unplaced"

    if proposed == "unplaced":
        confidence = "unplaced"
    elif quality in ("band", "root") or used_default == "cambrian-default":
        confidence = "low"
    elif lane_source == "boilerplate" and tied:
        confidence = "low"
    elif (
        tied
        or lane_source in ("science", "default", "event")
        or quality == "debut"
        or outside
        or used_default
    ):
        confidence = "med"
    elif lane_source == "title" and quality in ("exact", "ma", "event"):
        confidence = "high"
    else:
        confidence = "med"

    reason = _reason(
        lane_source, resolved, winner, tied, quality, proposed, era, event, used_default, outside, counts
    )
    candidates = sorted(counts) if counts else ([winner] if winner else [])
    return {
        "old_id": row["old_id"],
        "old_volume": row["old_volume"],
        "old_title": title,
        "old_era": era,
        "old_science": science,
        "old_pov": pov,
        "proposed_slot": proposed,
        "confidence": confidence,
        "candidate_lanes": candidates,
        "reason": reason,
    }


def _reason(lane_source, resolved, winner, tied, quality, proposed, era, event, used_default, outside, counts) -> str:
    parts = []
    if counts:
        bits = []
        for lane in sorted(counts):
            phrases = []
            for hit in resolved:
                if hit["lane"] == lane and hit["phrase"] not in phrases:
                    phrases.append(hit["phrase"])
            bits.append(f"{lane}({'/'.join(phrases)})×{counts[lane]}")
        parts.append(lane_source + " " + ", ".join(bits))
    if used_default:
        parts.append("default " + used_default)
    if event:
        parts.append(f"event {event['phrase']}→{event['period']}" + (f"/{event['lane']}" if event["lane"] else ""))
    parts.append(f"era {era} quality {quality}")
    if outside:
        parts.append("era band does not contain the chosen period")
    if tied and winner:
        parts.append("also " + ",".join(tied))
    if tied and not winner:
        parts.append("tie " + ",".join(tied))
    parts.append("slot " + proposed)
    return "; ".join(parts)


def round_half_up_ratio(total: int, numer: int, denom: int) -> int:
    """round(total * numer / denom), halves away from zero. Integer only."""
    quotient, remainder = divmod(total * numer, denom)
    if remainder * 2 >= denom:
        return quotient + 1
    return quotient


def slot_weight(slot: dict, ctx: dict, primary: bool) -> tuple[int, dict]:
    n_new = len(slot["new_stations"])
    n_cross = len(ctx["cross_of"].get(slot["id"], []))
    n_lat = len(ctx["lat_of"].get(slot["id"], []))
    if primary:
        terms = {
            "base": 6,
            "stations": 2 * n_new,
            "crossings": 3 * n_cross,
            "laterals": 2 * n_lat,
        }
    else:
        terms = {
            "base": 1,
            "stations": 2 * n_new,
            "crossings": 2 * n_cross,
            "laterals": 2 * n_lat,
        }
    return sum(terms.values()), terms


def _protected_side(ctx: dict, sid: str) -> bool:
    return sid in ctx["fork_to"] or bool(ctx["lat_of"].get(sid))


def _slots_in_volume(ctx: dict, vid: str) -> tuple[list[dict], list[dict]]:
    primary = []
    for sid in ctx["primary_ids"]:
        slot = ctx["slot_by_id"][sid]
        if ctx["vol_of"][slot["period_id"]] == vid:
            primary.append(slot)
    side = [
        slot for slot in ctx["slots"]
        if slot["id"] not in ctx["primary_set"] and ctx["vol_of"][slot["period_id"]] == vid
    ]
    return primary, side


def _apply_side_overrides(
    ctx: dict,
    vid: str,
    side_slots: list[dict],
    side_total: int,
    alloc: dict[str, int],
    floors: dict[str, int],
) -> None:
    pinned = [slot for slot in side_slots if slot["id"] in SLOT_OVERRIDES]
    if not pinned:
        return
    for slot in pinned:
        override = SLOT_OVERRIDES[slot["id"]]
        if override < floors[slot["id"]]:
            raise SystemExit(f"override {slot['id']} is under its floor")
        alloc[slot["id"]] = override
    pinned_sum = sum(SLOT_OVERRIDES[slot["id"]] for slot in pinned)
    remainder = side_total - pinned_sum
    rest = [slot for slot in side_slots if slot["id"] not in SLOT_OVERRIDES]
    if remainder < 0:
        raise SystemExit(f"{vid} side overrides exceed the side budget")
    weights = []
    rfloors = []
    for slot in rest:
        weight, _terms = slot_weight(slot, ctx, False)
        weights.append(weight * SPOTLIGHT.get(slot["id"], 1))
        rfloors.append(floors[slot["id"]])
    if sum(rfloors) > remainder:
        raise SystemExit(f"{vid} side floors exceed the post-override remainder")
    if rest:
        shares = largest_remainder(weights, remainder, rfloors)
    elif remainder:
        raise SystemExit(f"{vid} override leaves side budget and no other slots")
    else:
        shares = []
    for slot, budget in zip(rest, shares):
        alloc[slot["id"]] = budget


def build_budget(ctx: dict) -> dict:
    frozen_ids = {sid: list(ids) for sid, ids in FROZEN_PREFIX}
    frozen_order = [sid for sid, _ids in FROZEN_PREFIX]
    if ctx["primary_ids"][: len(frozen_order)] != frozen_order:
        raise SystemExit("frozen prefix is not the start of primary")
    if sum(VOLUME_PLAN[i][1] for i in range(len(VOLUME_PLAN))) != GRID_TOTAL:
        raise SystemExit("volume totals do not sum to 835")

    alloc: dict[str, int] = {}
    floors: dict[str, int] = {}
    plan = []
    for vid, total, numer, denom in VOLUME_PLAN:
        nominal_p = round_half_up_ratio(total, numer, denom)
        nominal_s = total - nominal_p
        primary_slots, side_slots = _slots_in_volume(ctx, vid)
        moved = 0
        if vid == "V01":
            if [slot["id"] for slot in primary_slots] != frozen_order:
                raise SystemExit("V01 primary slots are not the frozen prefix")
            for slot in primary_slots:
                alloc[slot["id"]] = len(frozen_ids[slot["id"]])
                floors[slot["id"]] = alloc[slot["id"]]
            frozen_sum = sum(alloc[sid] for sid in frozen_order)
            moved = nominal_p - frozen_sum
            if moved < 0:
                raise SystemExit("frozen chapters exceed V01 nominal primary")
            side_total = nominal_s + moved
            primary_total = frozen_sum
        else:
            for slot in primary_slots:
                if slot["id"] in frozen_ids:
                    raise SystemExit(f"frozen slot {slot['id']} sits outside V01")
            weights = []
            pfloors = []
            for slot in primary_slots:
                weight, _terms = slot_weight(slot, ctx, True)
                weights.append(weight * SPOTLIGHT.get(slot["id"], 1))
                pfloors.append(1)
            if sum(pfloors) > nominal_p:
                raise SystemExit(f"{vid} primary floors exceed {nominal_p}")
            shares = largest_remainder(weights, nominal_p, pfloors) if primary_slots else []
            for slot, budget, floor in zip(primary_slots, shares, pfloors):
                alloc[slot["id"]] = budget
                floors[slot["id"]] = floor
            side_total = nominal_s
            primary_total = nominal_p
        sweights = []
        sfloors = []
        for slot in side_slots:
            weight, _terms = slot_weight(slot, ctx, False)
            sweights.append(weight * SPOTLIGHT.get(slot["id"], 1))
            need = 1 if side_total > 0 and _protected_side(ctx, slot["id"]) else 0
            sfloors.append(need)
        if sum(sfloors) > side_total:
            raise SystemExit(f"{vid} side floors exceed {side_total}")
        if side_slots:
            shares = largest_remainder(sweights, side_total, sfloors)
        elif side_total:
            raise SystemExit(f"{vid} has side budget and no side slots")
        else:
            shares = []
        for slot, budget, floor in zip(side_slots, shares, sfloors):
            alloc[slot["id"]] = budget
            floors[slot["id"]] = floor
        _apply_side_overrides(ctx, vid, side_slots, side_total, alloc, floors)
        if sum(alloc[slot["id"]] for slot in primary_slots) != primary_total:
            raise SystemExit(f"{vid} primary sum")
        if sum(alloc[slot["id"]] for slot in side_slots) != side_total:
            raise SystemExit(f"{vid} side sum")
        plan.append({
            "id": vid,
            "total": total,
            "share_numer": numer,
            "share_denom": denom,
            "nominal_primary": nominal_p,
            "primary": primary_total,
            "side": side_total,
            "moved_to_side": moved,
        })

    if sum(row["primary"] + row["side"] for row in plan) != GRID_TOTAL:
        raise SystemExit("plan does not sum to 835")
    missing = [sid for sid in SLOT_OVERRIDES if sid not in alloc or sid in ctx["primary_set"]]
    if missing:
        raise SystemExit(f"side overrides missing {missing}")
    for sid, count in SLOT_OVERRIDES.items():
        if alloc[sid] != count:
            raise SystemExit(f"override {sid} is {alloc[sid]}, want {count}")

    chapter_ids: dict[str, list[str]] = {}
    next_id = 7
    for sid in ctx["primary_ids"]:
        if sid in frozen_ids:
            chapter_ids[sid] = list(frozen_ids[sid])
            if len(chapter_ids[sid]) != alloc[sid]:
                raise SystemExit(f"frozen budget drifted {sid}")
            continue
        fresh = []
        for _ in range(alloc[sid]):
            fresh.append(f"ch{next_id:03d}")
            next_id += 1
        chapter_ids[sid] = fresh

    side_ids = {sid: [] for sid in alloc}
    by_lane = defaultdict(list)
    for slot in ctx["slots"]:
        if slot["id"] not in ctx["primary_set"]:
            by_lane[slot["lane"]].append(slot)
    for lane in sorted(by_lane):
        ordered = sorted(by_lane[lane], key=lambda slot: ctx["order"][slot["period_id"]])
        n = 1
        for slot in ordered:
            ids = []
            for _ in range(alloc[slot["id"]]):
                ids.append(f"nd-{lane}-{n:03d}")
                n += 1
            side_ids[slot["id"]] = ids

    records = []
    for slot in ctx["slots"]:
        sid = slot["id"]
        primary = sid in ctx["primary_set"]
        weight, terms = slot_weight(slot, ctx, primary)
        spotlight = SPOTLIGHT.get(sid, 1)
        ids = chapter_ids[sid] if primary else side_ids[sid]
        records.append({
            "id": sid,
            "lane": slot["lane"],
            "period_id": slot["period_id"],
            "volume": ctx["vol_of"][slot["period_id"]],
            "primary": primary,
            "frozen": sid in frozen_ids,
            "anchor_key": slot["anchor_key"],
            "new_stations": list(slot["new_stations"]),
            "crossing_ids": list(ctx["cross_of"].get(sid, [])),
            "lateral_ids": list(ctx["lat_of"].get(sid, [])),
            "weight": weight,
            "weight_terms": terms,
            "spotlight": spotlight,
            "effective_weight": weight * spotlight,
            "floor": floors[sid],
            "protected": (not primary) and _protected_side(ctx, sid),
            "budget": alloc[sid],
            "override": SLOT_OVERRIDES.get(sid),
            "fixed_chapter_ids": list(frozen_ids.get(sid, [])),
            "chapter_ids": ids,
        })
    v01 = next(row for row in plan if row["id"] == "V01")
    v01_side_lanes = sorted({
        rec["lane"] for rec in records
        if rec["volume"] == "V01" and not rec["primary"] and rec["budget"] > 0
    })
    return {
        "records": records,
        "alloc": alloc,
        "plan": plan,
        "v01_note": {
            "nominal_primary": v01["nominal_primary"],
            "frozen_primary": v01["primary"],
            "unspent_primary_moved_to_side": v01["moved_to_side"],
            "side": v01["side"],
            "side_lanes_with_budget": v01_side_lanes,
            "text": (
                f"V01 nominal primary {v01['nominal_primary']} "
                f"({v01['total']} × {v01['share_numer']}/{v01['share_denom']}). "
                f"Frozen prefix holds {v01['primary']} written chapters "
                f"and V01 has no primary slot after L01@siderian, so "
                f"{v01['moved_to_side']} unspent primary chapters move onto V01 side slots "
                f"({', '.join(v01_side_lanes)}). "
                f"V01 = {v01['primary']} frozen primary + {v01['side']} side."
            ),
        },
    }


def parse_outline_rows() -> list[dict]:
    rows = []
    files = sorted(OUTLINE_DIR.glob("vol*.md"))
    for path in files:
        vol_match = re.search(r"vol(\d+)", path.name)
        if not vol_match:
            continue
        volume = int(vol_match.group(1))
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|"):
                continue
            parts = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(parts) != 7:
                continue
            number = ROW_RE.fullmatch(parts[0])
            if not number:
                continue
            n = int(number.group(1))
            rows.append({
                "old_id": f"ch{n:03d}" if n < 1000 else f"ch{n}",
                "old_n": n,
                "old_volume": volume,
                "title": parts[1],
                "era": parts[2],
                "science": parts[4],
                "pov": parts[5],
            })
    rows.sort(key=lambda row: row["old_n"])
    return rows


def build_mapping(ctx: dict, budget_records: list[dict]) -> dict:
    rows = parse_outline_rows()
    by_vol = Counter(row["old_volume"] for row in rows)
    expected = {1: 65, 2: 90, 3: 110, 4: 90, 5: 70, 6: 130, 7: 110, 8: 90, 9: 80, 10: 70, 11: 95}
    if dict(by_vol) != expected:
        raise SystemExit(f"outline counts {dict(by_vol)} != {expected}")

    mapped = []
    aside = []
    xeno_n = 0
    frame_n = 0
    for row in rows:
        if row["old_volume"] <= 9:
            mapped.append(propose_row(row, ctx))
        elif row["old_volume"] == 10:
            xeno_n += 1
            aside.append({
                "old_id": row["old_id"],
                "old_volume": 10,
                "old_title": row["title"],
                "new_id": f"as-xeno-{xeno_n:03d}",
                "volume": "V11",
            })
        else:
            frame_n += 1
            aside.append({
                "old_id": row["old_id"],
                "old_volume": 11,
                "old_title": row["title"],
                "new_id": f"as-frame-{frame_n:03d}",
                "volume": "V12",
            })

    budget_of = {rec["id"]: rec["budget"] for rec in budget_records}
    vol_of_slot = {rec["id"]: rec["volume"] for rec in budget_records}
    landed = Counter()
    conf_by_vol = {v: Counter() for v in range(1, 10)}
    for row in mapped:
        conf_by_vol[row["old_volume"]][row["confidence"]] += 1
        if row["proposed_slot"] != "unplaced":
            landed[row["proposed_slot"]] += 1

    overflow = []
    for sid, count in sorted(landed.items()):
        budget = budget_of.get(sid, 0)
        if count > budget:
            overflow.append({
                "slot": sid,
                "volume": vol_of_slot.get(sid),
                "budget": budget,
                "mapped": count,
                "excess": count - budget,
            })
    overflow.sort(key=lambda item: (-item["excess"], -item["mapped"], item["slot"]))
    rows_in_overflow = sum(item["mapped"] for item in overflow)
    excess_rows = sum(item["excess"] for item in overflow)

    need_new = {vid: {"slots": 0, "budget": 0} for vid, _pids in VOLUMES if vid not in ASIDE}
    for rec in budget_records:
        if rec["budget"] > 0 and landed.get(rec["id"], 0) == 0:
            bucket = need_new[rec["volume"]]
            bucket["slots"] += 1
            bucket["budget"] += rec["budget"]

    fixed_vs = []
    by_id = {row["old_id"]: row for row in mapped}
    for sid, ids in FIXED_CHAPTERS.items():
        for old_id in ids:
            proposed = by_id[old_id]["proposed_slot"]
            if proposed != sid:
                fixed_vs.append({
                    "old_id": old_id,
                    "fixed_slot": sid,
                    "proposed_slot": proposed,
                    "confidence": by_id[old_id]["confidence"],
                    "reason": by_id[old_id]["reason"],
                })

    per_volume = []
    for volume in range(1, 10):
        counts = conf_by_vol[volume]
        per_volume.append({
            "old_volume": volume,
            "rows": sum(counts.values()),
            "high": counts["high"],
            "med": counts["med"],
            "low": counts["low"],
            "unplaced": counts["unplaced"],
        })

    return {
        "rows": mapped,
        "aside": aside,
        "summary": {
            "by_old_volume": per_volume,
            "overflow_slots": overflow,
            "rows_in_overflow_slots": rows_in_overflow,
            "excess_rows": excess_rows,
            "need_new_rows": need_new,
            "fixed_vs_proposed": fixed_vs,
        },
    }


def _id_num(chapter_id: str) -> int:
    match = re.search(r"(\d+)$", chapter_id)
    if not match:
        raise ValueError(chapter_id)
    return int(match.group(1))


def assemble(ctx: dict, built: dict, mapping: dict) -> tuple[dict, dict]:
    records = built["records"]
    plan_by_id = {row["id"]: row for row in built["plan"]}
    by_vol = {vid: {"primary": 0, "side": 0, "primary_ids": []} for vid, _p in VOLUMES}
    for rec in records:
        bucket = by_vol[rec["volume"]]
        if rec["primary"]:
            bucket["primary"] += rec["budget"]
            bucket["primary_ids"].extend(rec["chapter_ids"])
        else:
            bucket["side"] += rec["budget"]

    volumes = []
    for vid, pids in VOLUMES:
        bucket = by_vol[vid]
        if vid in ASIDE:
            info = ASIDE[vid]
            first = f"{info['prefix']}-001"
            last = f"{info['prefix']}-{info['count']:03d}"
            volumes.append({
                "id": vid,
                "name_zh": info["name_zh"],
                "kind": "aside",
                "periods": [],
                "primary_chapters": 0,
                "side_chapters": 0,
                "aside_chapters": info["count"],
                "total": info["count"],
                "primary_id_range": None,
                "aside_id_range": f"{first}–{last}",
                "old_volume": info["old_volume"],
            })
            continue
        nums = [_id_num(cid) for cid in bucket["primary_ids"]]
        if nums:
            id_range = f"ch{min(nums):03d}–ch{max(nums):03d}"
        else:
            id_range = None
        planned = plan_by_id[vid]
        volumes.append({
            "id": vid,
            "kind": "grid",
            "periods": list(pids),
            "nominal_primary": planned["nominal_primary"],
            "primary_moved_to_side": planned["moved_to_side"],
            "primary_chapters": bucket["primary"],
            "side_chapters": bucket["side"],
            "aside_chapters": 0,
            "total": bucket["primary"] + bucket["side"],
            "primary_id_range": id_range,
        })

    side_lanes = []
    for lane in ctx["network"]["lanes"]:
        recs = [rec for rec in records if rec["lane"] == lane["id"] and not rec["primary"]]
        side_lanes.append({
            "lane": lane["id"],
            "name_zh": lane["name_zh"],
            "budget": sum(rec["budget"] for rec in recs),
            "slots": len(recs),
            "slots_with_budget": sum(1 for rec in recs if rec["budget"] > 0),
        })

    top = sorted(records, key=lambda rec: (-rec["budget"], 0 if rec["primary"] else 1, rec["id"]))[:20]
    v01_note = built["v01_note"]
    conflicts = [
        v01_note["text"] + " L01 has no side slot inside V01; the side chapters land on L00 and L02.",
        "Primary share is round-half-up of volume×share (32.5→33, 42.5→43, 60.5→61, 80.5→81). Within a volume, raw weights times spotlight go through largest-remainder. Zero primary budgets exist only on the frozen prefix.",
        "ch007 starts at the first primary slot after L01@siderian, so numeric order matches reading order.",
        "nd-bac-014 and ch006-euk are graph nodes, not outline rows, and do not take a budget seat.",
        "Equal keyword ties (boilerplate 植物/节肢/鱼类/四足) stay unplaced. A strict majority still places the row at low confidence when the title is boilerplate.",
        "Bare 鱼 is L11 from the Devonian onward and L09 before that. L10 is only 软骨鱼/鲨/鳐. 寒武 with no taxon defaults to L07@cambrian (low). 奥陶 with no taxon stays unplaced.",
        "A Ma age in the era overrides the period name (太古宙晚期 24亿年 → siderian). Coarse bands that disagree with a title event (线粒体, 雪球, 叶绿体) use the event period.",
        "第六次灭绝 has no crossing in story_network; 全新世/人类世 map to quaternary. 上新世 maps to neogene.",
        "Side floors: fork targets and lateral endpoints get at least 1 when that volume's side budget is positive. Other side slots may be 0.",
    ]
    primary_total = sum(row["primary"] for row in built["plan"])
    side_total = sum(row["side"] for row in built["plan"])
    budget_doc = {
        "meta": {
            "grid_total": GRID_TOTAL,
            "primary_total": primary_total,
            "side_total": side_total,
            "primary_slots": len(ctx["primary_ids"]),
            "side_slots": len(ctx["slots"]) - len(ctx["primary_ids"]),
            "aside_xeno": 70,
            "aside_frame": 95,
            "v01": v01_note,
            "method": "Per-volume editorial totals. Primary share rounded half up, then Hamilton largest-remainder on spotlighted weights inside the volume. V01 primary is the frozen prefix only.",
            "conflicts": conflicts,
        },
        "volumes": volumes,
        "side_lanes": side_lanes,
        "top_slots": [
            {
                "slot": rec["id"],
                "primary": rec["primary"],
                "budget": rec["budget"],
                "anchor": rec["anchor_key"],
                "new_stations": rec["new_stations"],
                "crossings": rec["crossing_ids"],
                "laterals": rec["lateral_ids"],
                "weight": rec["weight"],
                "spotlight": rec["spotlight"],
                "effective_weight": rec["effective_weight"],
            }
            for rec in top
        ],
        "slots": records,
    }
    mapping_doc = {
        "meta": {
            "grid_rows": 835,
            "aside_rows": 165,
            "note": "proposed_slot is a keyword fit. Fixed chapter occupancy lives in the budget file and can disagree.",
            "conflicts": conflicts,
        },
        "summary": mapping["summary"],
        "rows": mapping["rows"],
        "aside": mapping["aside"],
    }
    return budget_doc, mapping_doc


def validate(ctx: dict, budget_doc: dict, mapping_doc: dict) -> None:
    records = budget_doc["slots"]
    by_id = {rec["id"]: rec for rec in records}
    frozen = {sid: list(ids) for sid, ids in FROZEN_PREFIX}
    if sum(rec["budget"] for rec in records) != GRID_TOTAL:
        raise SystemExit("grid sum")
    expected_totals = {vid: total for vid, total, _n, _d in VOLUME_PLAN}
    for vol in budget_doc["volumes"]:
        if vol["kind"] != "grid":
            continue
        if vol["total"] != expected_totals[vol["id"]]:
            raise SystemExit(f"{vol['id']} total {vol['total']}")
        if vol["primary_chapters"] + vol["side_chapters"] != vol["total"]:
            raise SystemExit(f"{vol['id']} split")
    v01 = next(vol for vol in budget_doc["volumes"] if vol["id"] == "V01")
    if (v01["primary_chapters"], v01["side_chapters"]) != (6, 24):
        raise SystemExit(f"V01 is {v01['primary_chapters']}+{v01['side_chapters']}, want 6+24")
    ids = []
    for rec in records:
        if rec["budget"] < rec["floor"]:
            raise SystemExit(f"floor {rec['id']}")
        if rec["primary"] and rec["budget"] < 1 and rec["id"] not in frozen:
            raise SystemExit(f"zero primary outside frozen prefix {rec['id']}")
        if rec["primary"] and rec["budget"] == 0 and rec["id"] not in frozen:
            raise SystemExit(f"empty primary {rec['id']}")
        if rec["protected"] and rec["budget"] < 1 and any(
            vol["id"] == rec["volume"] and vol["side_chapters"] > 0
            for vol in budget_doc["volumes"]
        ):
            raise SystemExit(f"protected side {rec['id']}")
        ids.extend(rec["chapter_ids"])
        if rec["primary"]:
            weight = 6 + 2 * len(rec["new_stations"]) + 3 * len(rec["crossing_ids"]) + 2 * len(rec["lateral_ids"])
        else:
            weight = 1 + 2 * len(rec["new_stations"]) + 2 * len(rec["crossing_ids"]) + 2 * len(rec["lateral_ids"])
        if weight != rec["weight"]:
            raise SystemExit(f"weight {rec['id']}")
        if rec["effective_weight"] != rec["weight"] * rec["spotlight"]:
            raise SystemExit(f"spotlight {rec['id']}")
        if rec["spotlight"] != SPOTLIGHT.get(rec["id"], 1):
            raise SystemExit(f"spotlight table {rec['id']}")
    if len(ids) != len(set(ids)):
        raise SystemExit("duplicate chapter ids")
    walk = []
    for sid in ctx["primary_ids"]:
        walk.extend(by_id[sid]["chapter_ids"])
    expect = [f"ch{n:03d}" for n in range(1, len(walk) + 1)]
    if walk != expect:
        raise SystemExit("primary reading order is not ch001..chN")
    for sid, fixed in FROZEN_PREFIX:
        rec = by_id[sid]
        if rec["chapter_ids"] != list(fixed) or rec["budget"] != len(fixed):
            raise SystemExit(f"frozen mismatch {sid}")
    if by_id["L01@rhyacian"]["chapter_ids"][:1] != ["ch007"]:
        raise SystemExit("ch007 does not open L01@rhyacian")
    side_budget = sum(rec["budget"] for rec in records if not rec["primary"])
    side_ids = [cid for rec in records if not rec["primary"] for cid in rec["chapter_ids"]]
    if len(side_ids) != side_budget:
        raise SystemExit("side id count")
    if mapping_doc["summary"]["by_old_volume"] and sum(
        item["rows"] for item in mapping_doc["summary"]["by_old_volume"]
    ) != 835:
        raise SystemExit("mapping rows")
    if len(mapping_doc["rows"]) != 835 or len(mapping_doc["aside"]) != 165:
        raise SystemExit("mapping length")
    known = {rec["id"] for rec in records}
    for row in mapping_doc["rows"]:
        if row["proposed_slot"] != "unplaced" and row["proposed_slot"] not in known:
            raise SystemExit(f"bad slot {row['proposed_slot']}")
        if row["confidence"] not in ("high", "med", "low", "unplaced"):
            raise SystemExit("bad confidence")
        if row["confidence"] == "unplaced" and row["proposed_slot"] != "unplaced":
            raise SystemExit("unplaced inconsistency")
        if row["confidence"] != "unplaced" and row["proposed_slot"] == "unplaced":
            raise SystemExit("placed inconsistency")
    vol_total = sum(vol["total"] for vol in budget_doc["volumes"] if vol["kind"] == "grid")
    if vol_total != GRID_TOTAL:
        raise SystemExit("volume totals")
    aside_total = sum(vol["total"] for vol in budget_doc["volumes"] if vol["kind"] == "aside")
    if aside_total != 165:
        raise SystemExit("aside totals")


def build() -> tuple[dict, dict]:
    ctx = load_context()
    built = build_budget(ctx)
    mapping = build_mapping(ctx, built["records"])
    budget_doc, mapping_doc = assemble(ctx, built, mapping)
    validate(ctx, budget_doc, mapping_doc)
    return budget_doc, mapping_doc


def dump(doc: dict) -> str:
    return json.dumps(doc, ensure_ascii=False, indent=2) + "\n"


def _self_test() -> None:
    if largest_remainder([1, 1, 1], 2, [0, 0, 0]) != [1, 1, 0]:
        raise SystemExit("hamilton tie-break")
    repaired = largest_remainder([1, 1, 1], 2, [0, 0, 1])
    if sum(repaired) != 2 or repaired[2] < 1:
        raise SystemExit(f"floor repair {repaired}")
    clamped = largest_remainder([100, 1, 1], 3, [1, 1, 1])
    if clamped != [1, 1, 1]:
        raise SystemExit(f"clamp {clamped}")


def _print_report(budget_doc: dict, mapping_doc: dict) -> None:
    print(budget_doc["meta"]["v01"]["text"])
    print("VOLUMES")
    for vol in budget_doc["volumes"]:
        periods = ",".join(vol["periods"]) if vol["periods"] else vol.get("name_zh", "")
        id_range = vol.get("primary_id_range") or vol.get("aside_id_range")
        moved = vol.get("primary_moved_to_side") or 0
        extra = f" moved={moved}" if moved else ""
        print(
            f"{vol['id']} {periods} primary={vol['primary_chapters']} "
            f"side={vol['side_chapters']} total={vol['total']} range={id_range}{extra}"
        )
    print("TOP")
    for rec in budget_doc["top_slots"]:
        print(
            f"{rec['slot']} primary={rec['primary']} budget={rec['budget']} "
            f"anchor={rec['anchor']} new={rec['new_stations']} "
            f"cross={rec['crossings']} lat={rec['laterals']}"
        )
    print("SIDE_LANES")
    for lane in budget_doc["side_lanes"]:
        print(f"{lane['lane']} {lane['name_zh']} budget={lane['budget']}")
    summary = mapping_doc["summary"]
    print("MAPPING")
    for item in summary["by_old_volume"]:
        print(
            f"vol{item['old_volume']} rows={item['rows']} high={item['high']} "
            f"med={item['med']} low={item['low']} unplaced={item['unplaced']}"
        )
    print(
        f"overflow_slots={len(summary['overflow_slots'])} "
        f"rows_in_overflow={summary['rows_in_overflow_slots']} excess={summary['excess_rows']}"
    )
    for item in summary["overflow_slots"][:20]:
        print(f"  {item['slot']} budget={item['budget']} mapped={item['mapped']} excess={item['excess']}")
    print("NEED_NEW")
    for vid, bucket in summary["need_new_rows"].items():
        print(f"  {vid} slots={bucket['slots']} budget={bucket['budget']}")
    print("FIXED_VS")
    for item in summary["fixed_vs_proposed"]:
        print(f"  {item['old_id']} fixed={item['fixed_slot']} proposed={item['proposed_slot']} {item['confidence']}")


def main() -> None:
    _self_test()
    budget_doc, mapping_doc = build()
    BUDGET_PATH.write_text(dump(budget_doc), encoding="utf-8")
    MAPPING_PATH.write_text(dump(mapping_doc), encoding="utf-8")
    _print_report(budget_doc, mapping_doc)


if __name__ == "__main__":
    main()
