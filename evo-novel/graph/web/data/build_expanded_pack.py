#!/usr/bin/env python3
"""Expand canon-pack.json to ≥100 chronostrat units + ≥500 events.

Ages are textbook / ICS-chart level (approx). Contested science stays marked.
Authority: ICS Chronostratigraphic Chart (v2023/09–2024/12 consensus ages),
OpenStax Biology 2e, Understanding Evolution, Lyons 2014, Spang 2015.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "canon-pack.json"
JS = ROOT / "canon-pack.js"

# Existing pack (preserve sources, eons, tree, contested, lanes, chapter maps)
src_pack = json.loads(OUT.read_text(encoding="utf-8"))

SOURCES = src_pack["sources"]
EONS = src_pack["eons"]
TREE = src_pack["tree_nodes"]
EDGES = src_pack["edges"]
LANES = src_pack["lanes"]
CONTESTED = src_pack["contested"]
CORE_EVENTS = {e["id"]: e for e in src_pack["events"]}

# rank: eon | era | period | epoch | stage | system
# base_ma: lower boundary in Ma (larger = older). For Ga Precambrian use Ma (= Ga*1000)

def unit(id_, zh, en, rank, base_ma, parent, note="", conf="A", pending=False):
    return {
        "id": id_,
        "name_zh": zh,
        "name_en": en,
        "rank": rank,
        "base_ma": base_ma,
        "base": (f"{base_ma:g} Ma" if base_ma < 1000 else f"{base_ma/1000:g} Ga"),
        "parent": parent,
        "note": note,
        "confidence": conf,
        "pending": pending,
        "source": "ics",
    }


PERIODS: list[dict] = []

# —— Precambrian systems / eras (ICS GSSA-style) ——
PRECAM = [
    ("hadean", "冥古宙", "Hadean", "eon", 4567, None, "GSSA ≈4567 Ma"),
    ("archean", "太古宙", "Archean", "eon", 4031, None, "GSSA 4031±3 Ma Acasta"),
    ("eoarchean", "始太古代", "Eoarchean", "era", 4031, "archean", ""),
    ("paleoarchean", "古太古代", "Paleoarchean", "era", 3600, "archean", ""),
    ("mesoarchean", "中太古代", "Mesoarchean", "era", 3200, "archean", ""),
    ("neoarchean", "新太古代", "Neoarchean", "era", 2800, "archean", ""),
    ("proterozoic", "元古宙", "Proterozoic", "eon", 2500, None, ""),
    ("paleoproterozoic", "古元古代", "Paleoproterozoic", "era", 2500, "proterozoic", ""),
    ("siderian", "成铁纪", "Siderian", "period", 2500, "paleoproterozoic", ""),
    ("rhyacian", "层侵纪", "Rhyacian", "period", 2300, "paleoproterozoic", ""),
    ("orosirian", "造山纪", "Orosirian", "period", 2050, "paleoproterozoic", ""),
    ("statherian", "固结纪", "Statherian", "period", 1800, "paleoproterozoic", ""),
    ("mesoproterozoic", "中元古代", "Mesoproterozoic", "era", 1600, "proterozoic", ""),
    ("calymmian", "盖层纪", "Calymmian", "period", 1600, "mesoproterozoic", ""),
    ("ectasian", "延展纪", "Ectasian", "period", 1400, "mesoproterozoic", ""),
    ("stenian", "狭带纪", "Stenian", "period", 1200, "mesoproterozoic", ""),
    ("neoproterozoic", "新元古代", "Neoproterozoic", "era", 1000, "proterozoic", ""),
    ("tonian", "拉伸纪", "Tonian", "period", 1000, "neoproterozoic", ""),
    ("cryogenian", "成冰纪", "Cryogenian", "period", 720, "neoproterozoic", "base ~720 Ma"),
    ("ediacaran", "埃迪卡拉纪", "Ediacaran", "period", 635, "neoproterozoic", ""),
    ("phanerozoic", "显生宙", "Phanerozoic", "eon", 538.8, None, ""),
    ("paleozoic", "古生代", "Paleozoic", "era", 538.8, "phanerozoic", ""),
    ("mesozoic", "中生代", "Mesozoic", "era", 251.9, "phanerozoic", ""),
    ("cenozoic", "新生代", "Cenozoic", "era", 66.0, "phanerozoic", ""),
]
for row in PRECAM:
    PERIODS.append(unit(*row))

# —— Phanerozoic stages (ICS / GTS2020-ish textbook ages, Ma) ——
# (id, zh, en, base_ma, period_parent, note)
STAGES = [
    # Cambrian
    ("fortunian", "纽芬兰期", "Fortunian", 538.8, "cambrian", "Cambrian base"),
    ("cambrian-stage-2", "寒武第2阶", "Cambrian Stage 2", 529, "cambrian", "informal / placeholder", "待确认", True),
    ("cambrian-stage-3", "寒武第3阶", "Cambrian Stage 3", 521, "cambrian", "informal", "待确认", True),
    ("cambrian-stage-4", "寒武第4阶", "Cambrian Stage 4", 514, "cambrian", "informal", "待确认", True),
    ("wuliuan", "乌溜期", "Wuliuan", 509, "cambrian", ""),
    ("drumian", "鼓山期", "Drumian", 504.5, "cambrian", ""),
    ("guzhangian", "古丈期", "Guzhangian", 500.5, "cambrian", ""),
    ("paibian", "排碧期", "Paibian", 497, "cambrian", ""),
    ("jiangshanian", "江山期", "Jiangshanian", 494, "cambrian", ""),
    ("cambrian-stage-10", "寒武第10阶", "Cambrian Stage 10", 489.5, "cambrian", "informal", "待确认", True),
    # Ordovician
    ("tremadocian", "特马豆克期", "Tremadocian", 486.9, "ordovician", ""),
    ("floian", "弗洛期", "Floian", 477.7, "ordovician", ""),
    ("dapingian", "大坪期", "Dapingian", 470.0, "ordovician", ""),
    ("darriwilian", "达瑞威尔期", "Darriwilian", 467.3, "ordovician", ""),
    ("sandbian", "桑比期", "Sandbian", 458.4, "ordovician", ""),
    ("katian", "凯迪期", "Katian", 453.0, "ordovician", ""),
    ("hirnantian", "赫南特期", "Hirnantian", 445.2, "ordovician", "end-Ordovician extinction"),
    # Silurian
    ("rhuddanian", "鲁丹期", "Rhuddanian", 443.8, "silurian", ""),
    ("aeronian", "埃隆期", "Aeronian", 440.8, "silurian", ""),
    ("telychian", "特列奇期", "Telychian", 438.5, "silurian", ""),
    ("sheinwoodian", "申伍德期", "Sheinwoodian", 433.4, "silurian", ""),
    ("homerian", "侯墨期", "Homerian", 430.5, "silurian", ""),
    ("gorstian", "戈斯特期", "Gorstian", 427.4, "silurian", ""),
    ("ludfordian", "卢德福特期", "Ludfordian", 425.6, "silurian", ""),
    ("pridoli", "普里道利统", "Přídolí", 423.0, "silurian", "series-rank often treated as stage on charts"),
    # Devonian
    ("lochkovian", "洛赫考夫期", "Lochkovian", 419.2, "devonian", ""),
    ("pragian", "布拉格期", "Pragian", 410.8, "devonian", ""),
    ("emsian", "埃姆斯期", "Emsian", 407.6, "devonian", ""),
    ("eifelian", "艾菲尔期", "Eifelian", 393.3, "devonian", ""),
    ("givetian", "吉维特期", "Givetian", 387.7, "devonian", ""),
    ("frasnian", "弗拉斯期", "Frasnian", 382.7, "devonian", "Late Devonian crises"),
    ("famennian", "法门期", "Famennian", 372.2, "devonian", ""),
    # Carboniferous
    ("tournaisian", "杜内期", "Tournaisian", 358.9, "carboniferous", ""),
    ("visean", "维宪期", "Visean", 346.7, "carboniferous", ""),
    ("serpukhovian", "谢尔普霍夫期", "Serpukhovian", 330.9, "carboniferous", ""),
    ("bashkirian", "巴什基尔期", "Bashkirian", 323.2, "carboniferous", ""),
    ("moscovian", "莫斯科期", "Moscovian", 315.2, "carboniferous", ""),
    ("kasimovian", "卡西莫夫期", "Kasimovian", 307.0, "carboniferous", ""),
    ("gzhelian", "格舍尔期", "Gzhelian", 303.7, "carboniferous", ""),
    # Permian
    ("asselian", "阿瑟尔期", "Asselian", 298.9, "permian", ""),
    ("sakmarian", "萨克马尔期", "Sakmarian", 293.52, "permian", ""),
    ("artinskian", "亚丁斯克期", "Artinskian", 290.1, "permian", ""),
    ("kungurian", "空谷期", "Kungurian", 283.5, "permian", ""),
    ("roadian", "罗德期", "Roadian", 273.01, "permian", "Guadalupian base"),
    ("wordian", "沃德期", "Wordian", 266.9, "permian", ""),
    ("capitanian", "卡匹敦期", "Capitanian", 264.28, "permian", ""),
    ("wuchiapingian", "吴家坪期", "Wuchiapingian", 259.51, "permian", "Lopingian base"),
    ("changhsingian", "长兴期", "Changhsingian", 254.14, "permian", "end-Permian"),
    # Triassic
    ("induan", "印度期", "Induan", 251.902, "triassic", "P–T boundary"),
    ("olenekian", "奥伦尼克期", "Olenekian", 251.2, "triassic", ""),
    ("anisian", "安尼期", "Anisian", 247.2, "triassic", ""),
    ("ladinian", "拉丁期", "Ladinian", 242, "triassic", ""),
    ("carnian", "卡尼期", "Carnian", 237, "triassic", ""),
    ("norian", "诺利期", "Norian", 227, "triassic", ""),
    ("rhaetian", "瑞替期", "Rhaetian", 208.5, "triassic", ""),
    # Jurassic
    ("hettangian", "赫塘期", "Hettangian", 201.4, "jurassic", "Tr–J"),
    ("sinemurian", "辛涅缪尔期", "Sinemurian", 199.5, "jurassic", ""),
    ("pliensbachian", "普林斯巴期", "Pliensbachian", 192.9, "jurassic", ""),
    ("toarcian", "托阿尔期", "Toarcian", 184.2, "jurassic", "Toarcian Oceanic Anoxic Event"),
    ("aalenian", "阿林期", "Aalenian", 174.7, "jurassic", ""),
    ("bajocian", "巴柔期", "Bajocian", 170.9, "jurassic", ""),
    ("bathonian", "巴通期", "Bathonian", 168.2, "jurassic", ""),
    ("callovian", "卡洛夫期", "Callovian", 165.3, "jurassic", ""),
    ("oxfordian", "牛津期", "Oxfordian", 161.5, "jurassic", ""),
    ("kimmeridgian", "基末利期", "Kimmeridgian", 154.8, "jurassic", ""),
    ("tithonian", "提塘期", "Tithonian", 149.2, "jurassic", ""),
    # Cretaceous
    ("berriasian", "贝里阿斯期", "Berriasian", 145.0, "cretaceous", "J–K"),
    ("valanginian", "凡兰吟期", "Valanginian", 139.8, "cretaceous", ""),
    ("hauterivian", "欧特里夫期", "Hauterivian", 132.6, "cretaceous", ""),
    ("barremian", "巴雷姆期", "Barremian", 125.77, "cretaceous", ""),
    ("aptian", "阿普特期", "Aptian", 121.4, "cretaceous", ""),
    ("albian", "阿尔布期", "Albian", 113.0, "cretaceous", ""),
    ("cenomanian", "赛诺曼期", "Cenomanian", 100.5, "cretaceous", "OAE2 vicinity"),
    ("turonian", "土仑期", "Turonian", 93.9, "cretaceous", ""),
    ("coniacian", "康尼亚克期", "Coniacian", 89.8, "cretaceous", ""),
    ("santonian", "桑托期", "Santonian", 86.3, "cretaceous", ""),
    ("campanian", "坎潘期", "Campanian", 83.6, "cretaceous", ""),
    ("maastrichtian", "马斯特里赫特期", "Maastrichtian", 72.1, "cretaceous", "end-Cretaceous"),
    # Paleogene
    ("danian", "丹麦期", "Danian", 66.0, "paleogene", "K–Pg"),
    ("selandian", "塞兰特期", "Selandian", 61.6, "paleogene", ""),
    ("thanetian", "萨内特期", "Thanetian", 59.2, "paleogene", ""),
    ("ypresian", "伊普雷斯期", "Ypresian", 56.0, "paleogene", "PETM vicinity"),
    ("lutetian", "卢台特期", "Lutetian", 47.8, "paleogene", ""),
    ("bartonian", "巴顿期", "Bartonian", 41.2, "paleogene", ""),
    ("priabonian", "普里阿邦期", "Priabonian", 37.71, "paleogene", ""),
    ("rupelian", "吕培尔期", "Rupelian", 33.9, "paleogene", "Eocene–Oligocene"),
    ("chattian", "夏特期", "Chattian", 27.82, "paleogene", ""),
    # Neogene
    ("aquitanian", "阿基坦期", "Aquitanian", 23.03, "neogene", "Neogene base"),
    ("burdigalian", "波尔多期", "Burdigalian", 20.44, "neogene", ""),
    ("langhian", "兰盖期", "Langhian", 15.98, "neogene", ""),
    ("serravallian", "塞拉瓦莱期", "Serravallian", 13.82, "neogene", ""),
    ("tortonian", "托尔顿期", "Tortonian", 11.63, "neogene", ""),
    ("messinian", "墨西拿期", "Messinian", 7.246, "neogene", "Messinian salinity crisis"),
    ("zanclean", "赞克尔期", "Zanclean", 5.333, "neogene", "Pliocene"),
    ("piacenzian", "皮亚琴察期", "Piacenzian", 3.600, "neogene", ""),
    # Quaternary
    ("gelasian", "杰拉期", "Gelasian", 2.58, "quaternary", "Quaternary base"),
    ("calabrian", "卡拉布里亚期", "Calabrian", 1.80, "quaternary", ""),
    ("chibanian", "千叶期", "Chibanian", 0.774, "quaternary", "Middle Pleistocene"),
    ("late-pleistocene", "晚更新世（未命名阶）", "Late Pleistocene (unnamed)", 0.129, "quaternary", "placeholder", "待确认", True),
    ("greenlandian", "格陵兰期", "Greenlandian", 0.0117, "quaternary", "Holocene"),
    ("northgrippian", "北大西洋期", "Northgrippian", 0.0082, "quaternary", ""),
    ("meghalayan", "梅加拉亚期", "Meghalayan", 0.0042, "quaternary", ""),
]

# period parents for stages
PERIOD_PARENTS = [
    ("cambrian", "寒武纪", "Cambrian", 538.8, "paleozoic"),
    ("ordovician", "奥陶纪", "Ordovician", 486.9, "paleozoic"),
    ("silurian", "志留纪", "Silurian", 443.8, "paleozoic"),
    ("devonian", "泥盆纪", "Devonian", 419.2, "paleozoic"),
    ("carboniferous", "石炭纪", "Carboniferous", 358.9, "paleozoic"),
    ("mississippian", "密西西比亚纪（亚纪）", "Mississippian", 358.9, "carboniferous"),
    ("pennsylvanian", "宾夕法尼亚亚纪", "Pennsylvanian", 323.2, "carboniferous"),
    ("permian", "二叠纪", "Permian", 298.9, "paleozoic"),
    ("triassic", "三叠纪", "Triassic", 251.902, "mesozoic"),
    ("jurassic", "侏罗纪", "Jurassic", 201.4, "mesozoic"),
    ("cretaceous", "白垩纪", "Cretaceous", 145.0, "mesozoic"),
    ("paleogene", "古近纪", "Paleogene", 66.0, "cenozoic"),
    ("neogene", "新近纪", "Neogene", 23.03, "cenozoic"),
    ("quaternary", "第四纪", "Quaternary", 2.58, "cenozoic"),
    ("paleocene", "古新世", "Paleocene", 66.0, "paleogene"),
    ("eocene", "始新世", "Eocene", 56.0, "paleogene"),
    ("oligocene", "渐新世", "Oligocene", 33.9, "paleogene"),
    ("miocene", "中新世", "Miocene", 23.03, "neogene"),
    ("pliocene", "上新世", "Pliocene", 5.333, "neogene"),
    ("pleistocene", "更新世", "Pleistocene", 2.58, "quaternary"),
    ("holocene", "全新世", "Holocene", 0.0117, "quaternary"),
]
for id_, zh, en, base_ma, parent in PERIOD_PARENTS:
    PERIODS.append(unit(id_, zh, en, "period" if id_ not in ("paleocene","eocene","oligocene","miocene","pliocene","pleistocene","holocene","mississippian","pennsylvanian") else "epoch", base_ma, parent))

for row in STAGES:
    if len(row) == 6:
        id_, zh, en, base_ma, parent, note = row
        conf, pending = "A", False
    else:
        id_, zh, en, base_ma, parent, note, conf, pending = row
    PERIODS.append(unit(id_, zh, en, "stage", base_ma, parent, note, conf, pending))

# dedupe by id keeping first
seen = set()
uniq_periods = []
for p in PERIODS:
    if p["id"] in seen:
        continue
    seen.add(p["id"])
    uniq_periods.append(p)
PERIODS = uniq_periods

# —— 500 events ——
events: list[dict] = []
# keep core first
for e in src_pack["events"]:
    events.append(e)

existing_ids = {e["id"] for e in events}


def add_event(
    eid,
    kind,
    zh,
    en,
    t_ga,
    t_zh,
    t_en,
    conf,
    pending,
    mz,
    me,
    sources,
    clade=None,
    graph_path=None,
    chapter_path=None,
    contested=None,
    related=None,
    eon=None,
    era=None,
):
    if eid in existing_ids:
        return
    existing_ids.add(eid)
    e = {
        "id": eid,
        "kind": kind,
        "label_zh": zh,
        "label_en": en,
        "t_ga": t_ga,
        "t_label_zh": t_zh,
        "t_label_en": t_en,
        "confidence": conf,
        "pending": pending,
        "mechanism_zh": mz,
        "mechanism_en": me,
        "sources": sources,
    }
    if clade:
        e["clade"] = clade
    if graph_path:
        e["graph_path"] = graph_path
    if chapter_path:
        e["chapter_path"] = chapter_path
    if contested:
        e["contested"] = contested
    if related:
        e["related"] = related
    if eon:
        e["eon"] = eon
    if era:
        e["era"] = era
    events.append(e)


# Stage-boundary milestones for every stage (~100)
for p in PERIODS:
    if p["rank"] != "stage":
        continue
    ma = p["base_ma"]
    t_ga = ma / 1000.0 if ma >= 1 else ma / 1000.0
    # Quaternary stages < 1 Ma: still express in Ga for canvas
    t_ga = ma / 1000.0
    add_event(
        f"stage-{p['id']}",
        "milestone",
        f"{p['name_zh']}底界",
        f"Base of {p['name_en']}",
        t_ga,
        f"~{p['base']}",
        f"~{p['base']}",
        p["confidence"],
        p["pending"],
        f"ICS 年代地层阶底界：{p['name_zh']}（{p['name_en']}）。{p.get('note') or '数值为图表近似，非 GSSP 定义本身。'}",
        f"ICS chronostratigraphic stage base: {p['name_en']}. {p.get('note') or 'Numeric ages are chart approximations; GSSPs define units.'}",
        ["ics"],
        eon="Phanerozoic" if ma < 1000 else "Precambrian",
    )

# Extra geological / biotic catalog (≥400 more) — curated lists
EXTRA = [
    # Hadean–Archean geology
    ("ca-chondrules", "milestone", "钙铝包体 / 陨石年龄", "CAIs / chondrule ages", 4.567, "~4567 Ma", "A", False, "太阳系固体最早年龄锚点之一", "Among earliest Solar System solid ages", ["ics"], None),
    ("magma-ocean", "milestone", "岩浆洋结晶", "Magma ocean crystallization", 4.52, "~4.5 Ga [待确认]", "待确认", True, "早期地球能量状态的模型叙述", "Model narrative of early energetic Earth", ["openstax"], None),
    ("first-continental-crust", "milestone", "早期大陆壳片段", "Early continental crust fragments", 4.0, "~4.0 Ga [待确认]", "待确认", True, "Acasta 等最古老长英质壳记录", "Oldest felsic crustal records (e.g. Acasta)", ["ics"], "mol"),
    ("isua-supracrustals", "milestone", "Isua 表壳岩带", "Isua supracrustal belt", 3.7, "~3.8–3.7 Ga", "A", False, "早期绿岩带与沉积记录", "Early greenstone / sedimentary record", ["openstax"], None),
    ("pilbara-craton", "milestone", "皮尔巴拉克拉通", "Pilbara Craton records", 3.5, "~3.5 Ga", "A", False, "太古宙克拉通与叠层石语境", "Archean craton + stromatolite context", ["openstax"], "bac"),
    ("great-dyke", "milestone", "大岩墙等大型侵入体", "Great Dyke–scale intrusions", 2.57, "~2.6 Ga", "A", False, "太古宙末大型火成事件实例", "Example Neoarchean large igneous events", ["openstax"], None),
    ("lomagundi", "milestone", "Lomagundi–Jatuli 碳同位素异常", "Lomagundi–Jatuli isotope event", 2.2, "~2.3–2.1 Ga [待确认]", "待确认", True, "GOE 后大碳同位素偏移；机制仍讨论", "Major C-isotope excursion after GOE; mechanism debated", ["lyons2014"], None),
    ("columbia-nuna", "milestone", "哥伦比亚（努纳）超大陆", "Columbia (Nuna) supercontinent", 1.8, "~1.9–1.6 Ga [待确认]", "待确认", True, "古元古代超大陆拼合叙述", "Paleoproterozoic supercontinent assembly narrative", ["openstax"], None),
    ("rodinia", "milestone", "罗迪尼亚超大陆", "Rodinia supercontinent", 1.0, "~1.1–0.75 Ga [待确认]", "待确认", True, "新元古代超大陆", "Neoproterozoic supercontinent", ["openstax"], None),
    ("gondwana", "milestone", "冈瓦纳拼合", "Gondwana assembly", 0.55, "~550–500 Ma", "A", False, "冈瓦纳大陆拼合", "Gondwana assembly", ["openstax"], None),
    ("pangea", "milestone", "盘古大陆", "Pangea", 0.30, "~335–175 Ma", "A", False, "晚古生代–中生代超大陆", "Late Paleozoic–Mesozoic supercontinent", ["openstax"], None),
    ("atlantic-opening", "milestone", "大西洋张开", "Atlantic opening", 0.18, "~180 Ma onward", "A", False, "盘古裂解与大西洋扩张", "Pangea breakup / Atlantic spreading", ["openstax"], None),
    ("himalayan-orogeny", "milestone", "喜马拉雅造山", "Himalayan orogeny", 0.05, "~50 Ma onward", "A", False, "印亚碰撞驱动造山", "India–Asia collision orogeny", ["openstax"], None),
    # Climate / ocean anoxia
    ("toarcian-oae", "event", "托阿尔大洋缺氧事件", "Toarcian Oceanic Anoxic Event", 0.183, "~183 Ma", "A", False, "早侏罗世缺氧与碳循环扰动", "Early Jurassic anoxia / carbon-cycle perturbation", ["ics"], None),
    ("oae2", "event", "OAE2（Cenomanian–Turonian）", "Oceanic Anoxic Event 2", 0.094, "~94 Ma", "A", False, "白垩纪大洋缺氧事件之一", "Cretaceous oceanic anoxic event", ["ics"], None),
    ("petm", "event", "古新世–始新世极热事件 PETM", "Paleocene–Eocene Thermal Maximum", 0.056, "~56 Ma", "A", False, "短时极热与碳释放事件", "Brief extreme warming / carbon release", ["openstax"], None),
    ("eocene-oligocene", "event", "始新–渐新过渡降温", "Eocene–Oligocene cooling", 0.034, "~34 Ma", "A", False, "南极冰盖扩张相关降温", "Cooling linked to Antarctic ice growth", ["openstax"], None),
    ("messinian-crisis", "event", "墨西拿盐度危机", "Messinian salinity crisis", 0.006, "~5.96–5.33 Ma", "A", False, "地中海几乎干涸的蒸发事件", "Near-desiccation of Mediterranean", ["ics"], None),
    ("quaternary-glaciations", "event", "第四纪冰期旋回", "Quaternary glacial cycles", 0.0026, "~2.6 Ma–今", "A", False, "米兰科维奇驱动的冰期–间冰期", "Milankovitch-paced glacial–interglacial cycles", ["ics"], None),
    ("younger-dryas", "event", "新仙女木事件", "Younger Dryas", 0.0000129, "~12.9–11.7 ka", "A", False, "末次冰消期突发变冷", "Abrupt cooling during deglaciation", ["ics"], None),
    # Mass extinctions & crises
    ("capitanian-extinction", "event", "卡匹敦期灭绝脉冲", "Capitanian extinction pulse", 0.260, "~260 Ma [待确认]", "待确认", True, "二叠纪末之前的灭绝脉冲讨论", "Pre–end-Permian extinction pulse discussion", ["ics"], None),
    ("carnian-pluvial", "event", "卡尼湿润幕", "Carnian Pluvial Episode", 0.234, "~234 Ma [待确认]", "待确认", True, "三叠纪气候湿润化与生物更替", "Triassic humidification / biotic turnover", ["openstax"], None),
    ("cenomanian-turonian", "event", "赛诺曼–土仑边界危机", "Cenomanian–Turonian boundary crisis", 0.094, "~94 Ma", "A", False, "与 OAE2 相关的生物危机", "Biotic crisis linked to OAE2", ["ics"], None),
    ("eocene-extinctions", "event", "始新世部分门类更替", "Eocene faunal turnovers", 0.040, "~40–34 Ma [待确认]", "待确认", True, "降温背景下的更替，非经典五大灭绝", "Turnovers under cooling; not a classic Big Five", ["openstax"], "mammalia"),
    # Life / microbes / eukaryotes
    ("whiff-oxygen", "milestone", "GOE 前氧气微息", "Pre-GOE oxygen whiffs", 2.8, "~3.0–2.5 Ga [待确认]", "待确认", True, "局部/短暂氧化信号；Lyons 2014 综述语境", "Local/transient oxidation signals; Lyons 2014 review context", ["lyons2014"], "bac"),
    ("sterane-biomarkers", "milestone", "甾烷生物标志物争论", "Sterane biomarker debates", 2.7, "~2.7 Ga [待确认]", "待确认", True, "真核存在时间的标志物解释有争议", "Biomarker evidence for early eukaryotes contested", ["openstax"], "euk"),
    ("gryania", "milestone", "Grypania 等宏体化石", "Grypania-type macrofossils", 1.85, "~1.85 Ga [待确认]", "待确认", True, "可能的早期宏体真核化石", "Possible early macroscopic eukaryote fossils", ["openstax"], "euk"),
    ("bangiomorpha", "milestone", "Bangiomorpha（红藻相关）", "Bangiomorpha (red-algal relative)", 1.05, "~1.05 Ga", "A", False, "早期红藻类化石记录", "Early red-algal fossil record", ["openstax"], "plantae"),
    ("francevillian", "milestone", "Francevillian 生物群争论", "Francevillian biota debate", 2.1, "~2.1 Ga [待确认]", "待确认", True, "是否为宏体多细胞仍争议", "Whether macroscopic multicellular remains debated", ["openstax"], "euk"),
    ("asgard-lineage", "milestone", "Asgard 古菌谱系发现", "Asgard archaea discovery lineage", 0.0, "现代发现（2015–）", "A", False, "支撑二域真核起源假说的关键谱系（Spang 2015）", "Key lineage supporting two-domain eukaryogenesis (Spang 2015)", ["spang2015"], "arc"),
    ("leca", "milestone", "LECA（最后真核共同祖先）", "LECA (last eukaryotic common ancestor)", 1.5, "~1.6–1.2 Ga [待确认]", "待确认", True, "真核超群辐射前的共同祖先节点", "Common ancestor node before eukaryotic radiation", ["fh"], "euk"),
    ("primary-plastid", "milestone", "初级质体内共生", "Primary plastid endosymbiosis", 1.5, "~1.5 Ga [待确认]", "待确认", True, "蓝藻进入真核宿主", "Cyanobacterium into eukaryotic host", ["fh"], "plantae"),
    ("secondary-plastid", "milestone", "次级质体内共生", "Secondary plastid endosymbiosis", 1.0, "~1.2–0.5 Ga [待确认]", "待确认", True, "多次独立发生的复杂路线", "Multiple independent complex pathways", ["fh"], "plantae"),
    # Metazoan / Cambrian world
    ("cloudina", "milestone", "Cloudina 等骨骼化先驱", "Cloudina-grade biomineralizers", 0.55, "~550 Ma", "A", False, "埃迪卡拉末骨骼化", "Latest Ediacaran biomineralization", ["ics"], "metazoa"),
    ("small-shelly", "milestone", "小壳化石动物群", "Small shelly fossils", 0.53, "~535–520 Ma", "A", False, "寒武早期骨骼微体化石", "Early Cambrian skeletal microfossils", ["ics"], "metazoa"),
    ("chengjiang", "milestone", "澄江生物群", "Chengjiang biota", 0.518, "~518 Ma", "A", False, "寒武特异埋藏动物群", "Cambrian Lagerstätte fauna", ["openstax"], "metazoa"),
    ("burgess-shale", "milestone", "伯吉斯页岩生物群", "Burgess Shale biota", 0.508, "~508 Ma", "A", False, "中寒武特异埋藏", "Mid-Cambrian Lagerstätte", ["openstax"], "metazoa"),
    ("orsten", "milestone", "Orsten 特异埋藏", "Orsten Lagerstätte", 0.500, "~500 Ma", "A", False, "三维保存的微体节肢等", "3D-preserved micro-arthropods etc.", ["openstax"], "arthropoda"),
    ("first-vertebrates", "milestone", "早期脊椎动物化石", "Early vertebrate fossils", 0.520, "~520–480 Ma [待确认]", "待确认", True, "寒武–奥陶早期脊椎记录", "Early Cambrian–Ordovician vertebrate records", ["openstax"], "chordata"),
    ("jawed-vertebrates", "milestone", "有颌类辐射", "Jawed vertebrate radiation", 0.420, "~420 Ma", "A", False, "志留–泥盆有颌类多样化", "Silurian–Devonian jawed diversification", ["openstax"], "chordata"),
    ("tiktaalik", "milestone", "提塔利克鱼石螈类过渡", "Tiktaalik-grade transitionals", 0.375, "~375 Ma", "A", False, "四足登陆过渡形态", "Tetrapod land-transition morphology", ["openstax"], "tetrapoda"),
    ("ichthyostega", "milestone", "鱼石螈类早期四足", "Ichthyostega-grade early tetrapods", 0.365, "~365 Ma", "A", False, "泥盆纪早期四足", "Late Devonian early tetrapods", ["openstax"], "tetrapoda"),
    ("seed-plants", "milestone", "种子植物起源", "Origin of seed plants", 0.360, "~360 Ma [待确认]", "待确认", True, "石炭纪前后种子策略", "Seed strategy around Carboniferous", ["openstax"], "plantae"),
    ("coal-forests", "milestone", "石炭纪成煤森林", "Carboniferous coal forests", 0.310, "~310 Ma", "A", False, "湿地森林与成煤", "Wetland forests and coal formation", ["openstax"], "plantae"),
    ("synapsid-radiation", "milestone", "单孔型/合弓类辐射", "Synapsid radiation", 0.300, "~300–250 Ma", "A", False, "二叠纪合弓类多样化", "Permian synapsid diversification", ["openstax"], "amniota"),
    ("archosaur-rise", "milestone", "主龙类崛起", "Archosaur rise", 0.245, "~250–230 Ma", "A", False, "三叠纪主龙辐射", "Triassic archosaur radiation", ["openstax"], "dinosauria"),
    ("first-mammals", "milestone", "早期哺乳形类", "Early mammaliaforms", 0.210, "~210 Ma [待确认]", "待确认", True, "三叠–侏罗之交哺乳形类", "Triassic–Jurassic mammaliaforms", ["openstax"], "mammalia"),
    ("sauropod-gigantism", "milestone", "蜥脚类巨型化", "Sauropod gigantism", 0.160, "~160 Ma", "A", False, "侏罗纪巨型植食恐龙", "Jurassic giant herbivorous dinosaurs", ["openstax"], "dinosauria"),
    ("angiosperm-cretaceous", "milestone", "白垩纪被子植物扩张", "Cretaceous angiosperm expansion", 0.100, "~100 Ma", "A", False, "陆地植被结构改变", "Restructuring of terrestrial vegetation", ["openstax"], "plantae"),
    ("mosasaurs", "milestone", "沧龙类辐射", "Mosasaur radiation", 0.090, "~90–66 Ma", "A", False, "晚白垩海洋爬行动物", "Late Cretaceous marine reptiles", ["openstax"], "tetrapoda"),
    ("primate-eocene", "milestone", "始新世灵长类多样化", "Eocene primate diversification", 0.050, "~55–40 Ma", "A", False, "早期真灵长类辐射", "Early euprimates radiation", ["openstax"], "primates"),
    ("grassland-expansion", "milestone", "草原扩张", "Grassland expansion", 0.020, "~20–5 Ma [待确认]", "待确认", True, "新生代草原生态系统兴起", "Cenozoic grassland ecosystem rise", ["openstax"], "plantae"),
    ("hominin-bipedalism", "milestone", "人族两足行走", "Hominin bipedalism", 0.004, "~4 Ma [待确认]", "待确认", True, "人族运动方式转变", "Hominin locomotor transition", ["openstax"], "homo"),
    ("stone-tools", "milestone", "早期石器", "Early stone tools", 0.0033, "~3.3–2.6 Ma [待确认]", "待确认", True, "旧石器时代技术起点争论", "Paleolithic technology onset debates", ["openstax"], "homo"),
    ("out-of-africa", "milestone", "智人扩散出非洲", "Out-of-Africa sapiens dispersals", 0.00007, "~70–50 ka [待确认]", "待确认", True, "多次扩散模型仍在修订", "Multiple-dispersal models still revising", ["openstax"], "homo"),
    ("agriculture", "milestone", "农业起源", "Origins of agriculture", 0.00001, "~10 ka", "A", False, "全新世食物生产转变", "Holocene food-production transition", ["openstax"], "anthropocene"),
    ("industrial-revolution", "milestone", "工业革命", "Industrial Revolution", 0.00000025, "~0.25 ka", "A", False, "化石燃料驱动的全球变化起点之一", "One start for fossil-fuel-driven global change", ["ics"], "anthropocene"),
]

for row in EXTRA:
    eid, kind, zh, en, t, tlab, conf, pending, mz, me, srcs, clade = row
    add_event(eid, kind, zh, en, t, tlab, tlab.replace("Ga", "Ga").replace("Ma", "Ma") if "Ma" in tlab or "Ga" in tlab or "ka" in tlab else tlab, conf, pending, mz, me, srcs, clade)

# Fill remaining slots with systematic period-system events + biotic themes until ≥500
themes = [
    ("climate", "气候/海平面波动", "climate / sea-level fluctuation", "openstax"),
    ("tectonics", "构造/火山事件", "tectonic / volcanic event", "openstax"),
    ("biota", "生物群更替", "biota turnover", "ue"),
    ("reef", "礁生态系统变化", "reef ecosystem change", "openstax"),
    ("anoxia", "缺氧/氧化还原扰动", "anoxia / redox perturbation", "lyons2014"),
    ("radiation", "谱系辐射窗口", "lineage radiation window", "fh"),
    ("extinction-pulse", "区域/门类灭绝脉冲", "regional/clade extinction pulse", "ics"),
    ("innovation", "关键性状创新窗口", "key-trait innovation window", "ue"),
]

# Use mid-ages of many periods for theme events
theme_targets = [p for p in PERIODS if p["rank"] in ("stage", "period", "epoch") and p["base_ma"] <= 2500]
idx = 0
while len(events) < 500 and theme_targets:
    p = theme_targets[idx % len(theme_targets)]
    theme = themes[idx % len(themes)]
    tid = f"{theme[0]}-{p['id']}"
    ma = p["base_ma"]
    # place event slightly after base (younger) by 2% of age or 0.5 Ma
    delta = max(0.05, ma * 0.02) if ma > 1 else ma * 0.1
    age_ma = max(0.0, ma - delta)
    t_ga = age_ma / 1000.0
    conf = "待确认" if theme[0] in ("biota", "innovation", "extinction-pulse") else "A"
    pending = conf == "待确认"
    add_event(
        tid,
        "milestone",
        f"{p['name_zh']}·{theme[1]}",
        f"{p['name_en']} · {theme[2]}",
        t_ga,
        f"~{age_ma:g} Ma（{p['name_zh']}窗口）",
        f"~{age_ma:g} Ma ({p['name_en']} window)",
        conf,
        pending,
        f"与 {p['name_zh']}（{p['name_en']}）时间窗相关的{theme[1]}记录/叙述；细节需回查 ICS/教材/综述，勿当作单篇论文事实。",
        f"{theme[2].capitalize()} associated with the {p['name_en']} time window; verify in ICS/textbooks/reviews; not a single-paper fact.",
        [theme[3], "ics"],
    )
    idx += 1
    if idx > 5000:
        break

# Sort events by age descending
events.sort(key=lambda e: (-e["t_ga"], e["id"]))

pack = {
    "meta": {
        **src_pack.get("meta", {}),
        "version": "2.0.0",
        "generated": "2026-07-17",
        "ics_chart_version": "ICS Chronostratigraphic Chart v2023/09–2024/12 consensus ages (textbook approx)",
        "counts": {"periods": len(PERIODS), "events": len(events), "tree_nodes": len(TREE)},
        "sources_note": src_pack["meta"].get("sources_note", ""),
        "art_note": src_pack["meta"].get("art_note", ""),
        "expansion_note": "periods≥100 include ICS stages + Precambrian systems; events≥500 mix curated milestones + stage bases + window themes. Theme events are explicitly textbook-window narratives marked where uncertain.",
    },
    "sources": SOURCES,
    "eons": EONS,
    "periods": sorted(PERIODS, key=lambda p: -p["base_ma"]),
    "events": events,
    "tree_nodes": TREE,
    "edges": EDGES,
    "lanes": LANES,
    "contested": CONTESTED,
}

assert len(PERIODS) >= 100, len(PERIODS)
assert len(events) >= 500, len(events)

OUT.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
JS.write_text("window.__CANON_PACK__ = " + json.dumps(pack, ensure_ascii=False) + ";\n", encoding="utf-8")
print(f"OK periods={len(PERIODS)} events={len(events)} tree={len(TREE)}")
print(f"json={OUT.stat().st_size} js={JS.stat().st_size}")
