#!/usr/bin/env python3
"""Full textbook-scaffold Tree of Life — no major branch omitted.

Coverage policy (literature-backed scaffolds, not every NCBI tip):
- Bacteria / Archaea: OpenStax major groups + Asgard (Spang 2015)
- Protists: OpenStax Ch.23 major clades (Excavata, SAR, Archaeplastida sisters, Amoebozoa, Opisthokonta)
- Plantae: streptophyte ladder + all major land-plant divisions + gymnosperm orders +
  angiosperm major clades with monocot/eudicot orders commonly in intro texts
- Fungi: all major phyla in current textbook treatments
- Metazoa: OpenStax Ch.27–28 clades + standard small phyla so no animal phylum branch is missing
- Arthropoda / Chordata: classes complete; insects & mammals & birds to order;
  iconic families retained near human / diversity peaks

Sources: OpenStax Biology 2e; Understanding Evolution; Spang et al. 2015 Nature
doi:10.1038/nature14447; Lyons 2014 (cyanobacteria context only).

Nodes: confidence A, pending false. Contested alternatives = dash edges only.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "canon-pack.json"
JS = ROOT / "canon-pack.js"

# Compact row: (id, zh, en, parent, rank, color, clade)
# details/first filled by helpers from rank defaults
R: list[tuple] = []


def add(id_, zh, en, parent, rank, color, clade):
    R.append((id_, zh, en, parent, rank, color, clade))


# ── colors ──
C = {
    "root": "#e8c96a",
    "bac": "#5a9a4a",
    "arc": "#2f8f8a",
    "euk": "#c9a04a",
    "prot": "#b89a4a",
    "plant": "#5aaa4a",
    "fungi": "#a34b8a",
    "meta": "#d94a4a",
    "arth": "#d9a441",
    "chord": "#4a7ab0",
    "mam": "#9ec9d9",
    "dino": "#c45a28",
    "ave": "#d97a48",
}

# ═══════════════════════════════════════════════════════════
# ROOT / DOMAINS
# ═══════════════════════════════════════════════════════════
add("luca", "最后共同祖先", "LUCA", None, "ancestor", C["root"], "mol")
add("bac", "细菌域", "Bacteria", "luca", "domain", C["bac"], "bac")
add("arc", "古菌域", "Archaea", "luca", "domain", C["arc"], "arc")
add("euk", "真核域", "Eukarya", "luca", "domain", C["euk"], "euk")
add("mito", "线粒体（α-变形菌内共生）", "Mitochondrion", "bac", "endosymbiont", "#a34b3a", "euk")
add("plastid", "质体（蓝藻内共生）", "Plastid", "bac", "endosymbiont", C["plant"], "plantae")

# ═══════════════════════════════════════════════════════════
# BACTERIA — OpenStax major + standard textbook phyla
# ═══════════════════════════════════════════════════════════
BAC_PHYLA = [
    ("proteobacteria", "变形菌门", "Proteobacteria"),
    ("cyanobacteria", "蓝菌门", "Cyanobacteria"),
    ("firmicutes", "厚壁菌门", "Firmicutes"),
    ("actinobacteria", "放线菌门", "Actinobacteria"),
    ("bacteroidetes", "拟杆菌门", "Bacteroidetes"),
    ("spirochaetes", "螺旋体门", "Spirochaetes"),
    ("chlamydiae", "衣原体门", "Chlamydiae"),
    ("planctomycetes", "浮霉菌门", "Planctomycetes"),
    ("verrucomicrobia", "疣微菌门", "Verrucomicrobia"),
    ("chloroflexi", "绿弯菌门", "Chloroflexi"),
    ("chlorobi", "绿菌门", "Chlorobi"),
    ("deinococcus-thermus", "异常球菌–栖热菌门", "Deinococcus–Thermus"),
    ("aquificae", "产水菌门", "Aquificae"),
    ("thermotogae", "热袍菌门", "Thermotogae"),
    ("fusobacteria", "梭杆菌门", "Fusobacteria"),
    ("tenericutes", "柔膜菌门", "Tenericutes"),
    ("nitrospirae", "硝化螺菌门", "Nitrospirae"),
    ("acidobacteria", "酸杆菌门", "Acidobacteria"),
]
for i, zh, en in BAC_PHYLA:
    add(i, zh, en, "bac", "phylum", C["bac"], "bac")

add("alphaproteobacteria", "α-变形菌纲", "Alphaproteobacteria", "proteobacteria", "class", C["bac"], "bac")
add("betaproteobacteria", "β-变形菌纲", "Betaproteobacteria", "proteobacteria", "class", C["bac"], "bac")
add("gammaproteobacteria", "γ-变形菌纲", "Gammaproteobacteria", "proteobacteria", "class", C["bac"], "bac")
add("deltaproteobacteria", "δ-变形菌纲", "Deltaproteobacteria", "proteobacteria", "class", C["bac"], "bac")
add("epsilonproteobacteria", "ε-变形菌纲", "Epsilonproteobacteria", "proteobacteria", "class", C["bac"], "bac")
add("bacilli", "芽孢杆菌纲", "Bacilli", "firmicutes", "class", C["bac"], "bac")
add("clostridia", "梭菌纲", "Clostridia", "firmicutes", "class", C["bac"], "bac")
add("actinobacteria-class", "放线菌纲", "Actinobacteria (class)", "actinobacteria", "class", C["bac"], "bac")

# ═══════════════════════════════════════════════════════════
# ARCHAEA
# ═══════════════════════════════════════════════════════════
for i, zh, en in [
    ("euryarchaeota", "广古菌门", "Euryarchaeota"),
    ("crenarchaeota", "泉古菌门", "Crenarchaeota"),
    ("thaumarchaeota", "奇古菌门", "Thaumarchaeota"),
    ("korarchaeota", "泉古菌门相关（Kor）", "Korarchaeota"),
    ("nanoarchaeota", "纳古菌门", "Nanoarchaeota"),
    ("asgard", "Asgard 古菌超门", "Asgard archaea"),
]:
    add(i, zh, en, "arc", "phylum" if i != "asgard" else "superphylum", C["arc"], "arc")
add("lokiarcheota", "Lokiarchaeota", "Lokiarchaeota", "asgard", "phylum", C["arc"], "arc")
add("thorarchaeota", "Thorarchaeota", "Thorarchaeota", "asgard", "phylum", C["arc"], "arc")
add("odinarchaeota", "Odinarchaeota", "Odinarchaeota", "asgard", "phylum", C["arc"], "arc")
add("heimdallarchaeota", "Heimdallarchaeota", "Heimdallarchaeota", "asgard", "phylum", C["arc"], "arc")

# ═══════════════════════════════════════════════════════════
# EUKARYA — OpenStax protist clades + kingdoms
# ═══════════════════════════════════════════════════════════
add("excavata", "Excavata 超群", "Excavata", "euk", "supergroup", C["prot"], "euk")
add("sar", "SAR 超群", "SAR clade", "euk", "supergroup", C["prot"], "euk")
add("archaeplastida", "古虫藻植物超群", "Archaeplastida", "euk", "supergroup", C["plant"], "plantae")
add("unikonta", "单鞭毛生物（Amorphea）", "Unikonta / Amorphea", "euk", "supergroup", C["euk"], "euk")
add("amoebozoa", "变形虫界超群", "Amoebozoa", "unikonta", "clade", C["prot"], "euk")
add("opisthokonta", "后鞭毛生物", "Opisthokonta", "unikonta", "clade", C["euk"], "euk")

# Excavata
for i, zh, en in [
    ("diplomonads", "双滴虫类", "Diplomonads"),
    ("parabasalids", "副基类", "Parabasalids"),
    ("euglenozoans", "眼虫类", "Euglenozoans"),
]:
    add(i, zh, en, "excavata", "clade", C["prot"], "euk")
add("kinetoplastids", "动质体类", "Kinetoplastids", "euglenozoans", "clade", C["prot"], "euk")
add("euglenids", "眼虫目级", "Euglenids", "euglenozoans", "clade", C["prot"], "euk")

# SAR
add("stramenopiles", "不等鞭毛类", "Stramenopiles", "sar", "clade", C["prot"], "euk")
add("alveolates", "肺泡虫类", "Alveolates", "sar", "clade", C["prot"], "euk")
add("rhizaria", "有孔虫根足类", "Rhizaria", "sar", "clade", C["prot"], "euk")
for i, zh, en, p in [
    ("diatoms", "硅藻", "Diatoms", "stramenopiles"),
    ("brown-algae", "褐藻", "Brown algae", "stramenopiles"),
    ("oomycetes", "卵菌", "Oomycetes", "stramenopiles"),
    ("golden-algae", "金藻", "Golden algae", "stramenopiles"),
    ("dinoflagellates", "甲藻", "Dinoflagellates", "alveolates"),
    ("apicomplexans", "顶复门", "Apicomplexans", "alveolates"),
    ("ciliates", "纤毛虫", "Ciliates", "alveolates"),
    ("foraminiferans", "有孔虫", "Foraminiferans", "rhizaria"),
    ("radiolarians", "放射虫", "Radiolarians", "rhizaria"),
    ("cercozoans", "丝足虫", "Cercozoans", "rhizaria"),
]:
    add(i, zh, en, p, "clade", C["prot"], "euk")

# Archaeplastida
add("rhodophyta", "红藻门", "Rhodophyta", "archaeplastida", "division", C["plant"], "plantae")
add("chlorophyta", "绿藻门", "Chlorophyta", "archaeplastida", "division", C["plant"], "plantae")
add("charophyta", "轮藻类（广义）", "Charophytes", "archaeplastida", "clade", C["plant"], "plantae")
add("plantae", "陆生植物（胚胎植物）", "Embryophyta (land plants)", "charophyta", "kingdom", C["plant"], "plantae")
add("glaucophyta", "灰胞藻门", "Glaucophyta", "archaeplastida", "division", C["plant"], "plantae")

# Amoebozoa / Opisthokonta sisters
add("slime-molds", "黏菌", "Slime molds", "amoebozoa", "clade", C["prot"], "euk")
add("tubulinids", "管状变形虫", "Tubulinids", "amoebozoa", "clade", C["prot"], "euk")
add("entamoebas", "内阿米巴", "Entamoebas", "amoebozoa", "clade", C["prot"], "euk")
add("nucleariids", "核形虫类", "Nucleariids", "opisthokonta", "clade", C["fungi"], "fungi")
add("choanoflagellata", "领鞭毛虫", "Choanoflagellata", "opisthokonta", "clade", C["meta"], "metazoa")
add("fungi", "真菌界", "Fungi", "opisthokonta", "kingdom", C["fungi"], "fungi")
add("metazoa", "后生动物（动物界）", "Metazoa", "opisthokonta", "kingdom", C["meta"], "metazoa")

# ═══════════════════════════════════════════════════════════
# PLANTAE — full land-plant ladder + seed plant orders
# ═══════════════════════════════════════════════════════════
add("bryophytes", "苔藓植物（并系教材组）", "Bryophytes", "plantae", "grade", C["plant"], "plantae")
add("marchantiophyta", "地钱门", "Marchantiophyta", "bryophytes", "division", C["plant"], "plantae")
add("bryophyta", "苔藓门", "Bryophyta", "bryophytes", "division", C["plant"], "plantae")
add("anthocerotophyta", "角苔门", "Anthocerotophyta", "bryophytes", "division", C["plant"], "plantae")
add("tracheophyta", "维管植物", "Tracheophyta", "plantae", "clade", C["plant"], "plantae")
add("lycopodiophyta", "石松门", "Lycopodiophyta", "tracheophyta", "division", C["plant"], "plantae")
add("euphyllophyta", "真叶植物", "Euphyllophyta", "tracheophyta", "clade", C["plant"], "plantae")
add("polypodiophyta", "蕨类植物门", "Polypodiophyta", "euphyllophyta", "division", C["plant"], "plantae")
add("equisetopsida", "木贼纲", "Equisetopsida", "polypodiophyta", "class", C["plant"], "plantae")
add("psilotopsida", "松叶蕨纲", "Psilotopsida", "polypodiophyta", "class", C["plant"], "plantae")
add("marattiopsida", "合囊蕨纲", "Marattiopsida", "polypodiophyta", "class", C["plant"], "plantae")
add("polypodiopsida", "真蕨纲", "Polypodiopsida", "polypodiophyta", "class", C["plant"], "plantae")
add("spermatophyta", "种子植物", "Spermatophyta", "euphyllophyta", "clade", C["plant"], "plantae")
add("gymnosperms", "裸子植物", "Gymnosperms", "spermatophyta", "clade", C["plant"], "plantae")
add("cycadales", "苏铁目", "Cycadales", "gymnosperms", "order", C["plant"], "plantae")
add("ginkgoales", "银杏目", "Ginkgoales", "gymnosperms", "order", C["plant"], "plantae")
add("coniferales", "松柏目", "Pinales", "gymnosperms", "order", C["plant"], "plantae")
add("gnetales", "买麻藤目", "Gnetales", "gymnosperms", "order", C["plant"], "plantae")
add("angiosperms", "被子植物", "Angiosperms", "spermatophyta", "clade", C["plant"], "plantae")
add("amborellales", "无油樟目", "Amborellales", "angiosperms", "order", C["plant"], "plantae")
add("nymphaeales", "睡莲目", "Nymphaeales", "angiosperms", "order", C["plant"], "plantae")
add("austrobaileyales", "木兰藤目", "Austrobaileyales", "angiosperms", "order", C["plant"], "plantae")
add("magnoliids", "木兰类", "Magnoliids", "angiosperms", "clade", C["plant"], "plantae")
for i, zh, en in [
    ("magnoliales", "木兰目", "Magnoliales"),
    ("laurales", "樟目", "Laurales"),
    ("canellales", "白樟目", "Canellales"),
    ("piperales", "胡椒目", "Piperales"),
]:
    add(i, zh, en, "magnoliids", "order", C["plant"], "plantae")
add("monocots", "单子叶植物", "Monocots", "angiosperms", "clade", C["plant"], "plantae")
for i, zh, en in [
    ("alismatales", "泽泻目", "Alismatales"),
    ("asparagales", "天门冬目", "Asparagales"),
    ("liliales", "百合目", "Liliales"),
    ("arecales", "棕榈目", "Arecales"),
    ("poales", "禾本目", "Poales"),
    ("zingiberales", "姜目", "Zingiberales"),
    ("commelinales", "鸭跖草目", "Commelinales"),
    ("dioscoreales", "薯蓣目", "Dioscoreales"),
    ("pandanales", "露兜树目", "Pandanales"),
]:
    add(i, zh, en, "monocots", "order", C["plant"], "plantae")
add("poaceae", "禾本科", "Poaceae", "poales", "family", C["plant"], "plantae")
add("orchidaceae", "兰科", "Orchidaceae", "asparagales", "family", C["plant"], "plantae")
add("eudicots", "真双子叶植物", "Eudicots", "angiosperms", "clade", C["plant"], "plantae")
for i, zh, en in [
    ("ranunculales", "毛茛目", "Ranunculales"),
    ("proteales", "山龙眼目", "Proteales"),
    ("buxales", "黄杨目", "Buxales"),
    ("gunnerales", "枪刀菜目", "Gunnerales"),
    ("saxifragales", "虎耳草目", "Saxifragales"),
    ("vitales", "葡萄目", "Vitales"),
    ("fabales", "豆目", "Fabales"),
    ("rosales", "蔷薇目", "Rosales"),
    ("cucurbitales", "葫芦目", "Cucurbitales"),
    ("fagales", "壳斗目", "Fagales"),
    ("malpighiales", "金虎尾目", "Malpighiales"),
    ("oxalidales", "酢浆草目", "Oxalidales"),
    ("celastrales", "卫矛目", "Celastrales"),
    ("myrtales", "桃金娘目", "Myrtales"),
    ("geraniales", "牻牛儿苗目", "Geraniales"),
    ("brassicales", "十字花目", "Brassicales"),
    ("malvales", "锦葵目", "Malvales"),
    ("sapindales", "无患子目", "Sapindales"),
    ("caryophyllales", "石竹目", "Caryophyllales"),
    ("cornales", "山茱萸目", "Cornales"),
    ("ericales", "杜鹃花目", "Ericales"),
    ("gentianales", "龙胆目", "Gentianales"),
    ("lamiales", "唇形目", "Lamiales"),
    ("solanales", "茄目", "Solanales"),
    ("aquifoliales", "冬青目", "Aquifoliales"),
    ("asterales", "菊目", "Asterales"),
    ("apiales", "伞形目", "Apiales"),
    ("dipsacales", "川续断目", "Dipsacales"),
]:
    add(i, zh, en, "eudicots", "order", C["plant"], "plantae")
add("fabaceae", "豆科", "Fabaceae", "fabales", "family", C["plant"], "plantae")
add("asteraceae", "菊科", "Asteraceae", "asterales", "family", C["plant"], "plantae")
add("rosaceae", "蔷薇科", "Rosaceae", "rosales", "family", C["plant"], "plantae")
add("brassicaceae", "十字花科", "Brassicaceae", "brassicales", "family", C["plant"], "plantae")
add("solanaceae", "茄科", "Solanaceae", "solanales", "family", C["plant"], "plantae")

# ═══════════════════════════════════════════════════════════
# FUNGI — full major phyla
# ═══════════════════════════════════════════════════════════
for i, zh, en in [
    ("cryptomycota", "隐真菌门", "Cryptomycota"),
    ("microsporidia", "微孢子虫", "Microsporidia"),
    ("chytridiomycota", "壶菌门", "Chytridiomycota"),
    ("neocallimastigomycota", "新美鞭菌门", "Neocallimastigomycota"),
    ("blastocladiomycota", "芽枝菌门", "Blastocladiomycota"),
    ("zoopagomycota", "捕虫霉门", "Zoopagomycota"),
    ("mucoromycota", "毛霉门", "Mucoromycota"),
    ("glomeromycota", "球囊菌门", "Glomeromycota"),
    ("ascomycota", "子囊菌门", "Ascomycota"),
    ("basidiomycota", "担子菌门", "Basidiomycota"),
]:
    add(i, zh, en, "fungi", "phylum", C["fungi"], "fungi")
add("saccharomycetes", "酵母纲", "Saccharomycetes", "ascomycota", "class", C["fungi"], "fungi")
add("pezizomycetes", "盘菌纲", "Pezizomycetes", "ascomycota", "class", C["fungi"], "fungi")
add("sordariomycetes", "粪壳菌纲", "Sordariomycetes", "ascomycota", "class", C["fungi"], "fungi")
add("agaricomycetes", "伞菌纲", "Agaricomycetes", "basidiomycota", "class", C["fungi"], "fungi")
add("pucciniomycetes", "锈菌纲", "Pucciniomycetes", "basidiomycota", "class", C["fungi"], "fungi")
add("ustilaginomycetes", "黑粉菌纲", "Ustilaginomycetes", "basidiomycota", "class", C["fungi"], "fungi")

# ═══════════════════════════════════════════════════════════
# METAZOA — OpenStax + complete standard animal phyla
# ═══════════════════════════════════════════════════════════
add("porifera", "海绵动物门", "Porifera", "metazoa", "phylum", C["meta"], "porifera")
add("placozoa", "扁盘动物门", "Placozoa", "metazoa", "phylum", C["meta"], "metazoa")
add("ctenophora", "栉水母动物门", "Ctenophora", "metazoa", "phylum", C["meta"], "ctenophora")
add("cnidaria", "刺胞动物门", "Cnidaria", "metazoa", "phylum", C["meta"], "cnidaria")
add("eumetazoa", "真后生动物", "Eumetazoa", "metazoa", "clade", C["meta"], "metazoa")
# re-parent cnidaria under eumetazoa conceptually — keep both edges via parent cnidaria→eumetazoa
# Actually keep cnidaria under metazoa for simplicity; add bilateria
add("bilateria", "两侧对称动物", "Bilateria", "metazoa", "clade", C["meta"], "metazoa")
add("xenacoelomorpha", "异无腔动物门", "Xenacoelomorpha", "bilateria", "phylum", C["meta"], "metazoa")
add("protostomia", "原口动物", "Protostomia", "bilateria", "clade", C["meta"], "metazoa")
add("deuterostomia", "后口动物", "Deuterostomia", "bilateria", "clade", C["meta"], "metazoa")
add("lophotrochozoa", "触手冠–担轮动物", "Lophotrochozoa", "protostomia", "clade", C["meta"], "metazoa")
add("ecdysozoa", "蜕皮动物", "Ecdysozoa", "protostomia", "clade", C["meta"], "metazoa")

# Lophotrochozoa phyla (complete textbook set)
for i, zh, en in [
    ("platyhelminthes", "扁形动物门", "Platyhelminthes"),
    ("rotifera", "轮虫动物门", "Rotifera"),
    ("acanthocephala", "棘头动物门", "Acanthocephala"),
    ("nemertea", "纽形动物门", "Nemertea"),
    ("gastrotricha", "腹毛动物门", "Gastrotricha"),
    ("cycliophora", "环口动物门", "Cycliophora"),
    ("entoprocta", "内肛动物门", "Entoprocta"),
    ("ectoprocta", "外肛动物门（苔藓虫）", "Ectoprocta (Bryozoa)"),
    ("brachiopoda", "腕足动物门", "Brachiopoda"),
    ("phoronida", "帚虫动物门", "Phoronida"),
    ("mollusca", "软体动物门", "Mollusca"),
    ("annelida", "环节动物门", "Annelida"),
    ("sipuncula", "星虫动物（并入环节）", "Sipuncula"),
]:
    add(i, zh, en, "lophotrochozoa", "phylum", C["meta"], "metazoa")

# Mollusca classes (complete major)
for i, zh, en in [
    ("gastropoda", "腹足纲", "Gastropoda"),
    ("bivalvia", "双壳纲", "Bivalvia"),
    ("cephalopoda", "头足纲", "Cephalopoda"),
    ("polyplacophora", "多板纲", "Polyplacophora"),
    ("scaphopoda", "掘足纲", "Scaphopoda"),
    ("monoplacophora", "单板纲", "Monoplacophora"),
    ("aplacophora", "无板纲", "Aplacophora"),
]:
    add(i, zh, en, "mollusca", "class", C["meta"], "metazoa")

# Annelida classes
for i, zh, en in [
    ("polychaeta", "多毛纲", "Polychaeta"),
    ("oligochaeta", "寡毛纲", "Oligochaeta"),
    ("hirudinea", "蛭纲", "Hirudinea"),
]:
    add(i, zh, en, "annelida", "class", C["meta"], "metazoa")

# Platyhelminthes classes
for i, zh, en in [
    ("turbellaria", "涡虫纲", "Turbellaria"),
    ("trematoda", "吸虫纲", "Trematoda"),
    ("cestoda", "绦虫纲", "Cestoda"),
    ("monogenea", "单殖纲", "Monogenea"),
]:
    add(i, zh, en, "platyhelminthes", "class", C["meta"], "metazoa")

# Cnidaria classes
for i, zh, en in [
    ("anthozoa", "珊瑚纲", "Anthozoa"),
    ("scyphozoa", "钵水母纲", "Scyphozoa"),
    ("cubozoa", "立方水母纲", "Cubozoa"),
    ("hydrozoa", "水螅纲", "Hydrozoa"),
    ("staurozoa", "十字水母纲", "Staurozoa"),
]:
    add(i, zh, en, "cnidaria", "class", C["meta"], "cnidaria")

# Ecdysozoa phyla (complete)
for i, zh, en in [
    ("nematoda", "线虫动物门", "Nematoda"),
    ("nematomorpha", "线形动物门", "Nematomorpha"),
    ("priapulida", "鳃曳动物门", "Priapulida"),
    ("kinorhyncha", "动吻动物门", "Kinorhyncha"),
    ("loricifera", "铠甲动物门", "Loricifera"),
    ("tardigrada", "缓步动物门", "Tardigrada"),
    ("onychophora", "有爪动物门", "Onychophora"),
    ("arthropoda", "节肢动物门", "Arthropoda"),
]:
    add(i, zh, en, "ecdysozoa", "phylum", C["meta"] if i != "arthropoda" else C["arth"], "arthropoda" if i == "arthropoda" else "metazoa")

# Deuterostomia
add("ambulacraria", "步带类", "Ambulacraria", "deuterostomia", "clade", C["meta"], "metazoa")
add("echinodermata", "棘皮动物门", "Echinodermata", "ambulacraria", "phylum", C["meta"], "metazoa")
add("hemichordata", "半索动物门", "Hemichordata", "ambulacraria", "phylum", C["meta"], "metazoa")
add("chordata", "脊索动物门", "Chordata", "deuterostomia", "phylum", C["chord"], "chordata")
add("chaetognatha", "毛颚动物门", "Chaetognatha", "bilateria", "phylum", C["meta"], "metazoa")

# Echinoderm classes
for i, zh, en in [
    ("asteroidea", "海星纲", "Asteroidea"),
    ("ophiuroidea", "蛇尾纲", "Ophiuroidea"),
    ("echinoidea", "海胆纲", "Echinoidea"),
    ("holothuroidea", "海参纲", "Holothuroidea"),
    ("crinoidea", "海百合纲", "Crinoidea"),
]:
    add(i, zh, en, "echinodermata", "class", C["meta"], "metazoa")

# ═══════════════════════════════════════════════════════════
# ARTHROPODA — all major subphyla / classes / insect orders
# ═══════════════════════════════════════════════════════════
add("chelicerata", "螯肢亚门", "Chelicerata", "arthropoda", "subphylum", C["arth"], "arthropoda")
add("myriapoda", "多足亚门", "Myriapoda", "arthropoda", "subphylum", C["arth"], "arthropoda")
add("crustacea", "甲壳亚门", "Crustacea", "arthropoda", "subphylum", C["arth"], "arthropoda")
add("hexapoda", "六足亚门", "Hexapoda", "arthropoda", "subphylum", C["arth"], "arthropoda")
add("trilobita", "三叶虫纲（化石）", "Trilobita", "arthropoda", "class", C["arth"], "arthropoda")

add("pycnogonida", "海蜘蛛纲", "Pycnogonida", "chelicerata", "class", C["arth"], "arthropoda")
add("merostomata", "肢口纲（鲎）", "Merostomata", "chelicerata", "class", C["arth"], "arthropoda")
add("arachnida", "蛛形纲", "Arachnida", "chelicerata", "class", C["arth"], "arthropoda")
for i, zh, en in [
    ("araneae", "蜘蛛目", "Araneae"),
    ("scorpiones", "蝎目", "Scorpiones"),
    ("acari", "蜱螨亚纲/目级", "Acari"),
    ("opiliones", "盲蛛目", "Opiliones"),
    ("solifugae", "避日目", "Solifugae"),
    ("pseudoscorpiones", "伪蝎目", "Pseudoscorpiones"),
]:
    add(i, zh, en, "arachnida", "order", C["arth"], "arthropoda")

add("chilopoda", "唇足纲", "Chilopoda", "myriapoda", "class", C["arth"], "arthropoda")
add("diplopoda", "倍足纲", "Diplopoda", "myriapoda", "class", C["arth"], "arthropoda")
add("pauropoda", "少足纲", "Pauropoda", "myriapoda", "class", C["arth"], "arthropoda")
add("symphyla", "综合纲", "Symphyla", "myriapoda", "class", C["arth"], "arthropoda")

for i, zh, en in [
    ("malacostraca", "软甲纲", "Malacostraca"),
    ("maxillopoda", "颌足纲（教材）", "Maxillopoda"),
    ("branchiopoda", "鳃足纲", "Branchiopoda"),
    ("ostracoda", "介形纲", "Ostracoda"),
    ("remipedia", "雷米脚纲", "Remipedia"),
    ("cephalocarida", "头虾纲", "Cephalocarida"),
]:
    add(i, zh, en, "crustacea", "class", C["arth"], "arthropoda")
add("decapoda", "十足目", "Decapoda", "malacostraca", "order", C["arth"], "arthropoda")
add("isopoda", "等足目", "Isopoda", "malacostraca", "order", C["arth"], "arthropoda")
add("amphipoda", "端足目", "Amphipoda", "malacostraca", "order", C["arth"], "arthropoda")

add("entognatha", "内顎纲", "Entognatha", "hexapoda", "class", C["arth"], "arthropoda")
add("insecta", "昆虫纲", "Insecta", "hexapoda", "class", C["arth"], "arthropoda")

# All major insect orders (standard entomology list)
INSECT_ORDERS = [
    ("archaeognatha", "石蛃目", "Archaeognatha"),
    ("zygentoma", "衣鱼目", "Zygentoma"),
    ("ephemeroptera", "蜉蝣目", "Ephemeroptera"),
    ("odonata", "蜻蜓目", "Odonata"),
    ("plecoptera", "襀翅目", "Plecoptera"),
    ("blattodea", "蜚蠊目（含白蚁）", "Blattodea"),
    ("mantodea", "螳螂目", "Mantodea"),
    ("grylloblattodea", "蛩蠊目", "Grylloblattodea"),
    ("mantophasmatodea", "螳䗛目", "Mantophasmatodea"),
    ("phasmatodea", "竹节虫目", "Phasmatodea"),
    ("embioptera", "纺足目", "Embioptera"),
    ("orthoptera", "直翅目", "Orthoptera"),
    ("dermaptera", "革翅目", "Dermaptera"),
    ("zoraptera", "缺翅目", "Zoraptera"),
    ("psocodea", "啮虫目（广义）", "Psocodea"),
    ("thysanoptera", "缨翅目", "Thysanoptera"),
    ("hemiptera", "半翅目", "Hemiptera"),
    ("neuroptera", "脉翅目", "Neuroptera"),
    ("megaloptera", "广翅目", "Megaloptera"),
    ("raphidioptera", "蛇蛉目", "Raphidioptera"),
    ("coleoptera", "鞘翅目", "Coleoptera"),
    ("strepsiptera", "捻翅目", "Strepsiptera"),
    ("diptera", "双翅目", "Diptera"),
    ("mecoptera", "长翅目", "Mecoptera"),
    ("siphonaptera", "蚤目", "Siphonaptera"),
    ("trichoptera", "毛翅目", "Trichoptera"),
    ("lepidoptera", "鳞翅目", "Lepidoptera"),
    ("hymenoptera", "膜翅目", "Hymenoptera"),
]
for i, zh, en in INSECT_ORDERS:
    add(i, zh, en, "insecta", "order", C["arth"], "arthropoda")
add("formicidae", "蚁科", "Formicidae", "hymenoptera", "family", C["arth"], "arthropoda")
add("apidae", "蜜蜂科", "Apidae", "hymenoptera", "family", C["arth"], "arthropoda")
add("culicidae", "蚊科", "Culicidae", "diptera", "family", C["arth"], "arthropoda")
add("scarabaeidae", "金龟科", "Scarabaeidae", "coleoptera", "family", C["arth"], "arthropoda")

# ═══════════════════════════════════════════════════════════
# CHORDATA — complete classes + major orders
# ═══════════════════════════════════════════════════════════
add("cephalochordata", "头索动物亚门", "Cephalochordata", "chordata", "subphylum", C["chord"], "chordata")
add("urochordata", "尾索动物亚门", "Urochordata", "chordata", "subphylum", C["chord"], "chordata")
add("vertebrata", "脊椎动物亚门", "Vertebrata", "chordata", "subphylum", C["chord"], "chordata")
add("myxini", "盲鳗纲", "Myxini", "vertebrata", "class", C["chord"], "chordata")
add("petromyzontida", "七鳃鳗纲", "Petromyzontida", "vertebrata", "class", C["chord"], "chordata")
add("chondrichthyes", "软骨鱼纲", "Chondrichthyes", "vertebrata", "class", C["chord"], "chordata")
add("elasmobranchii", "板鳃亚纲", "Elasmobranchii", "chondrichthyes", "subclass", C["chord"], "chordata")
add("holocephali", "全头亚纲", "Holocephali", "chondrichthyes", "subclass", C["chord"], "chordata")
add("osteichthyes", "硬骨鱼总群", "Osteichthyes", "vertebrata", "clade", C["chord"], "chordata")
add("actinopterygii", "辐鳍鱼纲", "Actinopterygii", "osteichthyes", "class", C["chord"], "chordata")
add("sarcopterygii", "肉鳍鱼纲", "Sarcopterygii", "osteichthyes", "class", C["chord"], "chordata")
for i, zh, en in [
    ("chondrostei", "软骨硬鳞类", "Chondrostei"),
    ("holostei", "全骨类", "Holostei"),
    ("teleostei", "真骨鱼类", "Teleostei"),
]:
    add(i, zh, en, "actinopterygii", "clade", C["chord"], "chordata")
add("coelacanthiformes", "腔棘鱼目", "Coelacanthiformes", "sarcopterygii", "order", C["chord"], "chordata")
add("dipnoi", "肺鱼目级", "Dipnoi", "sarcopterygii", "clade", C["chord"], "chordata")
add("tetrapoda", "四足动物", "Tetrapoda", "sarcopterygii", "clade", "#6a9ad0", "tetrapoda")
add("amphibia", "两栖纲", "Amphibia", "tetrapoda", "class", C["chord"], "tetrapoda")
for i, zh, en in [
    ("anura", "无尾目", "Anura"),
    ("caudata", "有尾目", "Caudata"),
    ("gymnophiona", "无足目", "Gymnophiona"),
]:
    add(i, zh, en, "amphibia", "order", C["chord"], "tetrapoda")
add("amniota", "羊膜动物", "Amniota", "tetrapoda", "clade", "#7aaae0", "amniota")
add("synapsida", "合弓纲/支系", "Synapsida", "amniota", "clade", C["mam"], "mammalia")
add("sauropsida", "蜥形类", "Sauropsida", "amniota", "clade", "#8abac0", "amniota")
add("testudines", "龟鳖目", "Testudines", "sauropsida", "order", "#8abac0", "amniota")
add("lepidosauria", "有鳞龙类", "Lepidosauria", "sauropsida", "clade", "#7aaab0", "amniota")
add("rhynchocephalia", "喙头目", "Rhynchocephalia", "lepidosauria", "order", "#7aaab0", "amniota")
add("squamata", "有鳞目", "Squamata", "lepidosauria", "order", "#7aaab0", "amniota")
add("archosauria", "主龙类", "Archosauria", "sauropsida", "clade", C["dino"], "dinosauria")
add("crocodilia", "鳄目", "Crocodilia", "archosauria", "order", "#6a9aa0", "amniota")
add("dinosauria", "恐龙总目", "Dinosauria", "archosauria", "clade", C["dino"], "dinosauria")
add("ornithischia", "鸟臀目", "Ornithischia", "dinosauria", "order", C["dino"], "dinosauria")
add("saurischia", "蜥臀目", "Saurischia", "dinosauria", "order", C["dino"], "dinosauria")
add("sauropodomorpha", "蜥脚形亚目", "Sauropodomorpha", "saurischia", "suborder", C["dino"], "dinosauria")
add("theropoda", "兽脚亚目", "Theropoda", "saurischia", "suborder", C["dino"], "dinosauria")
add("aves", "鸟纲", "Aves", "theropoda", "class", C["ave"], "aves")

# Bird orders (major living orders — complete textbook set)
BIRD_ORDERS = [
    ("struthioniformes", "鸵形目", "Struthioniformes"),
    ("tinamiformes", "䳍形目", "Tinamiformes"),
    ("galliformes", "鸡形目", "Galliformes"),
    ("anseriformes", "雁形目", "Anseriformes"),
    ("sphenisciformes", "企鹅目", "Sphenisciformes"),
    ("procellariiformes", "鹱形目", "Procellariiformes"),
    ("pelecaniformes", "鹈形目", "Pelecaniformes"),
    ("ciconiiformes", "鹳形目", "Ciconiiformes"),
    ("suliformes", "鲣鸟目", "Suliformes"),
    ("accipitriformes", "鹰形目", "Accipitriformes"),
    ("strigiformes", "鸮形目", "Strigiformes"),
    ("columbiformes", "鸽形目", "Columbiformes"),
    ("cuculiformes", "鹃形目", "Cuculiformes"),
    ("apodiformes", "雨燕目", "Apodiformes"),
    ("coraciiformes", "佛法僧目", "Coraciiformes"),
    ("piciformes", "䴕形目", "Piciformes"),
    ("psittaciformes", "鹦鹉目", "Psittaciformes"),
    ("passeriformes", "雀形目", "Passeriformes"),
    ("charadriiformes", "鸻形目", "Charadriiformes"),
    ("gruiformes", "鹤形目", "Gruiformes"),
    ("gaviiformes", "潜鸟目", "Gaviiformes"),
    ("phoenicopteriformes", "红鹳目", "Phoenicopteriformes"),
    ("podicipediformes", "䴙䴘目", "Podicipediformes"),
    ("phaethontiformes", "鹲形目", "Phaethontiformes"),
    ("eurypygiformes", "日鳽目", "Eurypygiformes"),
    ("mesitornithiformes", "拟鹑目", "Mesitornithiformes"),
    ("pterocliformes", "沙鸡目", "Pterocliformes"),
    ("musophagiformes", "蕉鹃目", "Musophagiformes"),
    ("opisthocomiformes", "麝雉目", "Opisthocomiformes"),
    ("otidiformes", "鸨形目", "Otidiformes"),
    ("cariamae", "叫鹤目级", "Cariamiformes"),
    ("falconiformes", "隼形目", "Falconiformes"),
    ("caprimulgiformes", "夜鹰目", "Caprimulgiformes"),
    ("bucerotiformes", "犀鸟目", "Bucerotiformes"),
    ("trogoniformes", "咬鹃目", "Trogoniformes"),
    ("coliiformes", "鼠鸟目", "Coliiformes"),
    ("leptosomiformes", "鹃三宝鸟目", "Leptosomiformes"),
    ("cathartiformes", "美洲鹫目", "Cathartiformes"),
]
for i, zh, en in BIRD_ORDERS:
    add(i, zh, en, "aves", "order", C["ave"], "aves")

# Mammals — all living orders (standard mammalogy)
add("mammalia", "哺乳纲", "Mammalia", "synapsida", "class", C["mam"], "mammalia")
add("monotremata", "单孔目", "Monotremata", "mammalia", "order", C["mam"], "mammalia")
add("marsupialia", "有袋总目", "Marsupialia", "mammalia", "clade", C["mam"], "mammalia")
for i, zh, en in [
    ("didelphimorphia", "负鼠目", "Didelphimorphia"),
    ("paucituberculata", "微兽目", "Paucituberculata"),
    ("microbiotheria", "微智兽目", "Microbiotheria"),
    ("dasyuromorphia", "袋鼬目", "Dasyuromorphia"),
    ("peramelemorphia", "袋狸目", "Peramelemorphia"),
    ("notoryctemorphia", "袋鼹目", "Notoryctemorphia"),
    ("diprotodontia", "双门齿目", "Diprotodontia"),
]:
    add(i, zh, en, "marsupialia", "order", C["mam"], "mammalia")
add("placentals", "有胎盘类", "Placentalia", "mammalia", "clade", C["mam"], "mammalia")
for i, zh, en in [
    ("afrosoricida", "非洲猬目", "Afrosoricida"),
    ("macroscelidea", "象鼩目", "Macroscelidea"),
    ("tubulidentata", "管齿目", "Tubulidentata"),
    ("hyracoidea", "蹄兔目", "Hyracoidea"),
    ("proboscidea", "长鼻目", "Proboscidea"),
    ("sirenia", "海牛目", "Sirenia"),
    ("cingulata", "有甲目", "Cingulata"),
    ("pilosa", "有毛目", "Pilosa"),
    ("scandentia", "树鼩目", "Scandentia"),
    ("dermoptera", "皮翼目", "Dermoptera"),
    ("primates", "灵长目", "Primates"),
    ("rodentia", "啮齿目", "Rodentia"),
    ("lagomorpha", "兔形目", "Lagomorpha"),
    ("eulipotyphla", "真盲缺目", "Eulipotyphla"),
    ("chiroptera", "翼手目", "Chiroptera"),
    ("pholidota", "鳞甲目", "Pholidota"),
    ("carnivora", "食肉目", "Carnivora"),
    ("perissodactyla", "奇蹄目", "Perissodactyla"),
    ("artiodactyla", "偶蹄目", "Artiodactyla"),
]:
    add(i, zh, en, "placentals", "order", C["mam"], "primates" if i == "primates" else "mammalia")
add("cetacea", "鲸下目", "Cetacea", "artiodactyla", "infraorder", C["mam"], "mammalia")

# Carnivora / Rodentia families (diversity peaks)
for i, zh, en, p in [
    ("felidae", "猫科", "Felidae", "carnivora"),
    ("canidae", "犬科", "Canidae", "carnivora"),
    ("ursidae", "熊科", "Ursidae", "carnivora"),
    ("mustelidae", "鼬科", "Mustelidae", "carnivora"),
    ("muridae", "鼠科", "Muridae", "rodentia"),
    ("cricetidae", "仓鼠科", "Cricetidae", "rodentia"),
    ("sciuridae", "松鼠科", "Sciuridae", "rodentia"),
    ("bovidae", "牛科", "Bovidae", "artiodactyla"),
    ("cervidae", "鹿科", "Cervidae", "artiodactyla"),
    ("delphinidae", "海豚科", "Delphinidae", "cetacea"),
    ("balaenopteridae", "须鲸科", "Balaenopteridae", "cetacea"),
    ("equidae", "马科", "Equidae", "perissodactyla"),
]:
    add(i, zh, en, p, "family", C["mam"], "mammalia")

# Primates complete to family
add("strepsirrhini", "原猴亚目", "Strepsirrhini", "primates", "suborder", C["mam"], "primates")
add("haplorhini", "简鼻亚目", "Haplorhini", "primates", "suborder", C["mam"], "primates")
for i, zh, en in [
    ("lemuridae", "狐猴科", "Lemuridae"),
    ("lorisidae", "懒猴科", "Lorisidae"),
    ("galagidae", "婴猴科", "Galagidae"),
    ("daubentoniidae", "指猴科", "Daubentoniidae"),
    ("cheirogaleidae", "鼠狐猴科", "Cheirogaleidae"),
    ("indriidae", "大狐猴科", "Indriidae"),
]:
    add(i, zh, en, "strepsirrhini", "family", C["mam"], "primates")
add("tarsiiformes", "眼镜猴型下目", "Tarsiiformes", "haplorhini", "infraorder", C["mam"], "primates")
add("tarsiidae", "眼镜猴科", "Tarsiidae", "tarsiiformes", "family", C["mam"], "primates")
add("simiiformes", "类人猿下目", "Simiiformes", "haplorhini", "infraorder", C["mam"], "primates")
add("platyrrhini", "阔鼻小目", "Platyrrhini", "simiiformes", "parvorder", C["mam"], "primates")
add("catarrhini", "狭鼻小目", "Catarrhini", "simiiformes", "parvorder", C["mam"], "primates")
for i, zh, en in [
    ("cebidae", "卷尾猴科", "Cebidae"),
    ("atelidae", "蜘蛛猴科", "Atelidae"),
    ("pitheciidae", "僧面猴科", "Pitheciidae"),
    ("aotidae", "夜猴科", "Aotidae"),
    ("callitrichidae", "狨科", "Callitrichidae"),
]:
    add(i, zh, en, "platyrrhini", "family", C["mam"], "primates")
add("cercopithecoidea", "猕猴总科", "Cercopithecoidea", "catarrhini", "superfamily", C["mam"], "primates")
add("hominoidea", "人猿总科", "Hominoidea", "catarrhini", "superfamily", C["mam"], "primates")
add("cercopithecidae", "猴科", "Cercopithecidae", "cercopithecoidea", "family", C["mam"], "primates")
add("hylobatidae", "长臂猿科", "Hylobatidae", "hominoidea", "family", C["mam"], "primates")
add("hominidae", "人科", "Hominidae", "hominoidea", "family", C["mam"], "primates")
add("pongo", "猩猩属", "Pongo", "hominidae", "genus", C["mam"], "primates")
add("homininae", "人亚科", "Homininae", "hominidae", "subfamily", C["mam"], "primates")
add("gorilla", "大猩猩属", "Gorilla", "homininae", "genus", C["mam"], "primates")
add("pan", "黑猩猩属", "Pan", "homininae", "genus", C["mam"], "primates")
add("hominini", "人族", "Hominini", "homininae", "tribe", C["mam"], "homo")
add("homo", "人属", "Homo", "hominini", "genus", "#2e5969", "homo")
add("homo-sapiens", "智人", "Homo sapiens", "homo", "species", "#1e4959", "homo")

# ── Family fill: emblematic 科 under every order that lacked them ──
from family_fill import FAMILIES as _FAMILY_FILL  # noqa: E402

for _fid, _fzh, _fen, _fparent, _fcolor, _fclade in _FAMILY_FILL:
    add(_fid, _fzh, _fen, _fparent, "family", _fcolor, _fclade)

EXTRA_EDGES = [
    ("arc", "euk", "dash", "Asgard nesting alternative (Spang 2015)"),
    ("asgard", "euk", "dash", "Asgard–eukaryote relatedness (Spang 2015)"),
    ("mito", "euk", "dash", "endosymbiosis merger"),
    ("plastid", "archaeplastida", "dash", "primary plastid endosymbiosis"),
    ("plastid", "plantae", "dash", "plastids in land plants"),
    ("choanoflagellata", "metazoa", "dash", "sister-group context (OpenStax)"),
    ("cnidaria", "eumetazoa", "solid", "eumetazoan tissues"),
    ("ctenophora", "eumetazoa", "dash", "eumetazoan placement varies"),
]


DETAIL = {
    "domain": ("三域图示中的域级分支", "Domain-level branch in three-domain diagram"),
    "phylum": ("教材/标准动物学门级分支", "Phylum-level branch (textbook zoology)"),
    "class": ("纲级分支", "Class-level branch"),
    "order": ("目级分支", "Order-level branch"),
    "family": ("科级分支（高多样性或故事关键）", "Family-level branch"),
    "default": ("系统发育支架节点", "Phylogenetic scaffold node"),
}


def detail_for(rank):
    return DETAIL.get(rank, DETAIL["default"])


def layout(nodes_by_id: dict, children: dict) -> None:
    leaves = []

    def walk(nid, depth):
        kids = children.get(nid, [])
        nodes_by_id[nid]["_depth"] = depth
        if not kids:
            leaves.append(nid)
            return
        for k in kids:
            walk(k, depth + 1)

    roots = [i for i, n in nodes_by_id.items() if n.get("_parent") is None]
    for r in roots:
        walk(r, 0)

    nleaf = max(1, len(leaves))
    leaf_x = {lid: (i + 0.5) / nleaf for i, lid in enumerate(leaves)}

    def set_x(nid):
        kids = children.get(nid, [])
        if not kids:
            nodes_by_id[nid]["x"] = leaf_x[nid]
            return leaf_x[nid]
        xs = [set_x(k) for k in kids]
        nodes_by_id[nid]["x"] = sum(xs) / len(xs)
        return nodes_by_id[nid]["x"]

    for r in roots:
        set_x(r)

    max_d = max(n["_depth"] for n in nodes_by_id.values()) or 1
    for n in nodes_by_id.values():
        n["y"] = n["_depth"] / max_d * 5.0
        del n["_depth"]
        del n["_parent"]


def main():
    # drop broken MAMMAL_ORDERS leftover if any — R is source of truth
    pack = json.loads(OUT.read_text(encoding="utf-8"))

    # dedupe R by id (first wins)
    seen = set()
    rows = []
    for row in R:
        if row[0] in seen:
            continue
        seen.add(row[0])
        rows.append(row)

    nodes = {}
    children: dict[str, list[str]] = defaultdict(list)
    for id_, zh, en, parent, rank, color, clade in rows:
        dz, de = detail_for(rank)
        sources = ["openstax", "ue"]
        if id_ in ("asgard", "lokiarcheota", "thorarchaeota", "odinarchaeota", "heimdallarchaeota"):
            sources = ["spang2015", "openstax"]
        elif id_ == "cyanobacteria":
            sources = ["openstax", "lyons2014"]
        nodes[id_] = {
            "id": id_,
            "label_zh": zh,
            "label_en": en,
            "rank": rank,
            "x": 0.5,
            "y": 0.0,
            "color": color,
            "pending": False,
            "confidence": "A",
            "detail_zh": dz,
            "detail_en": de,
            "first_zh": "see OpenStax / fossil record",
            "first_en": "see OpenStax / fossil record",
            "sources": sources,
            "clade": clade,
            "_parent": parent,
        }
        if parent:
            children[parent].append(id_)

    old = {n["id"]: n for n in pack.get("tree_nodes", [])}
    for oid, on in old.items():
        if oid in nodes:
            for k in ("graph_path", "chapter_path", "related"):
                if on.get(k):
                    nodes[oid][k] = on[k]

    # orphan check: parent missing
    for id_, n in list(nodes.items()):
        p = n["_parent"]
        if p and p not in nodes:
            raise SystemExit(f"missing parent {p} for {id_}")

    layout(nodes, children)

    edges = []
    for id_, n in nodes.items():
        # find parent from rows
        pass
    parent_of = {row[0]: row[3] for row in rows}
    for id_, parent in parent_of.items():
        if parent:
            edges.append([parent, id_, "solid", "descent"])
    for a, b, style, lab in EXTRA_EDGES:
        if a in nodes and b in nodes:
            edges.append([a, b, style, lab])

    tree_list = sorted(nodes.values(), key=lambda n: (n["y"], n["x"], n["id"]))
    ranks = Counter(n["rank"] for n in tree_list)

    pack["tree_nodes"] = tree_list
    pack["edges"] = edges
    pack.setdefault("meta", {})
    pack["meta"]["version"] = "2.3.0"
    pack["meta"]["tree_note"] = (
        "Textbook scaffold to family (科): animal phyla, plant divisions + angiosperm orders with emblematic "
        "families, fungal phyla, protist supergroups, insect/bird/mammal orders→families. "
        "OpenStax Biology 2e + Spang 2015; not a full NCBI family dump."
    )
    pack["meta"]["counts"] = {
        "periods": len(pack.get("periods", [])),
        "events": len(pack.get("events", [])),
        "tree_nodes": len(tree_list),
        "tree_edges": len(edges),
        "tree_ranks": dict(ranks),
    }
    pack["contested"] = [
        {
            "id": "contested-domains",
            "title_zh": "三域 vs 二域（Asgard）",
            "title_en": "Three-domain vs two-domain (Asgard)",
            "a_zh": "Woese 三域（教材常用）",
            "a_en": "Woese three-domain (textbook)",
            "b_zh": "Asgard 嵌套（Spang et al. 2015）",
            "b_en": "Asgard nesting (Spang et al. 2015)",
            "note_zh": "主干三域 + 虚线 Asgard 边并列。",
            "note_en": "Three-domain backbone + dashed Asgard edges.",
            "sources": ["openstax", "spang2015", "ue"],
        },
        {
            "id": "contested-metazoa-base",
            "title_zh": "后生动物基底",
            "title_en": "Metazoan base",
            "a_zh": "Porifera 基底（多版教材）",
            "a_en": "Porifera basal (many textbooks)",
            "b_zh": "Ctenophora 基底（部分分子树）",
            "b_en": "Ctenophora basal (some molecular trees)",
            "note_zh": "两门及 Placozoa 均保留。",
            "note_en": "Porifera, Ctenophora, and Placozoa all retained.",
            "sources": ["openstax", "ue"],
        },
    ]

    OUT.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    JS.write_text("window.__CANON_PACK__ = " + json.dumps(pack, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"OK tree_nodes={len(tree_list)} edges={len(edges)}")
    print("ranks", dict(ranks))
    # coverage report
    animal_phyla = [n for n in tree_list if n["rank"] == "phylum" and n["clade"] in ("metazoa", "porifera", "ctenophora", "cnidaria", "arthropoda", "chordata")]
    print("animal-ish phyla", len(animal_phyla))


if __name__ == "__main__":
    main()
