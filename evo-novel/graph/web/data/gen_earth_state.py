#!/usr/bin/env python3
"""Generate earth_state.json — per-period planetary state for the "small Earth".

Merges names/ages from earth_timeline.json (single source of truth for the ICS
ribbon) with a curated, *sourced* science layer (atmosphere, climate, sea level,
continents, ice, biosphere cast) so the small-Earth renderer can draw a distinct
globe per geological period showing land / ocean / biota / atmosphere state.

Scientific values are order-of-magnitude / state-level, not point estimates:
  - CO2: GEOCARB III RCO2 (relative to 280 ppm preindustrial) -> representative ppm.
    Berner & Kothavala 2001 (doi:10.2475/ajs.301.2.182). Model runs hot in the
    Mesozoic vs proxies (Royer 2014), so values are marked approximate.
  - O2: Berner GEOCARBSULF 2006 / Royer 2014 (Treatise) / Krause et al. 2022.
    Phanerozoic oscillates ~15-25%, Permo-Carboniferous peak ~30-35%.
    Precambrian: ~0 pre-GOE; GOE ~2400 Ma; Neoproterozoic oxygenation -> marked 待确认.
  - Climate / ice / continents: standard ICS + PALEOMAP (Scotese) narrative.
  - paleomap_ma: nearest Ancient Earth / Scotese equirectangular texture time point
    (0-750 Ma). Periods older than 750 Ma have no paleogeography texture -> null
    (renderer uses a stylized procedural globe there).

Anything not directly supported by the cited sources is marked with 待确认 and a
lower confidence. This is a state schematic, NOT paleogeography or fossil imagery.

Usage: python3 gen_earth_state.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TIMELINE = os.path.join(HERE, "earth_timeline.json")
OUT = os.path.join(HERE, "earth_state.json")

# Scotese / Ancient Earth equirectangular texture time points (Ma) actually present
# in vendor/ancient-earth/images/scrape/ (000present + 020..600 Marect). Deepest = 600 Ma.
PALEOMAP_MA = [0, 20, 35, 50, 65, 90, 105, 120, 150, 170, 200, 220, 240,
               260, 280, 300, 340, 370, 400, 430, 450, 470, 500, 540, 560, 600]

SOURCES = {
    "geocarb3": "Berner & Kothavala 2001, GEOCARB III, Am. J. Sci. (doi:10.2475/ajs.301.2.182)",
    "royer2014": "Royer 2014, 'Atmospheric CO2 and O2 During the Phanerozoic', Treatise on Geochemistry 2nd ed.",
    "geocarbsulf": "Berner 2006, GEOCARBSULF, Geochim. Cosmochim. Acta (doi:10.1016/j.gca.2005.11.032)",
    "krause2022": "Krause et al. 2022, 'Evolution of Atmospheric O2 Through the Phanerozoic, Revisited', Annu. Rev. Earth Planet. Sci.",
    "copse": "Bergman, Lenton & Watson 2004, COPSE, Am. J. Sci. (doi:10.2475/ajs.304.5.397)",
    "lyons2014": "Lyons, Reinhard & Planavsky 2014, 'The rise of oxygen in Earth's early ocean and atmosphere', Nature 506:307 (doi:10.1038/nature13068)",
    "scotese": "Scotese, PALEOMAP Project — earthbyte.org/paleomap-paleoatlas-for-gplates",
    "ics": "International Chronostratigraphic Chart v2023 — stratigraphy.org/chart",
    "wilde2001": "Wilde et al. 2001, 'Evidence from detrital zircons for ... continental crust and oceans 4.4 Gyr ago', Nature 409:175 (doi:10.1038/35051550)",
    "rosing1999": "Rosing 1999, '13C-Depleted Carbon Microparticles in >3700-Ma Sea-Floor Sedimentary Rocks from West Greenland', Science 283:674 (doi:10.1126/science.283.5402.674)",
    "noffke2013": "Noffke et al. 2013, 'Microbially Induced Sedimentary Structures Recording an Ancient Ecosystem in the ca. 3.48 Ga Dresser Formation', Astrobiology 13:1103 (doi:10.1089/ast.2013.1030)",
    "anbar2007": "Anbar et al. 2007, 'A Whiff of Oxygen Before the Great Oxidation Event?', Science 317:1903 (doi:10.1126/science.1140325)",
    "wiki_extinction": "Wikipedia, 'Extinction event' (aggregates Stanley 2016 PNAS doi:10.1073/pnas.1613094113 + primary lit.) — en.wikipedia.org/wiki/Extinction_event",
    "nps_fossils": "U.S. National Park Service, 'Mass Extinctions Through Geologic Time' — nps.gov/subjects/fossils/mass-extinctions-through-geologic-time.htm",
    "owid_extinctions": "Our World in Data, 'There have been five mass extinctions in Earth's history' — ourworldindata.org/mass-extinctions",
    "geo_libretexts": "Bentley et al., Historical Geology, §11.2 'The Big Five' — geo.libretexts.org",
}

# The "Big Five" Phanerozoic mass extinctions. Dates pinned to the ICS period
# boundaries already in earth_timeline.json (each ma below == that period's
# to_ma), so they land exactly between two adjacent periods with no separate
# lookup needed. Percentages are ranges because estimates vary by study/taxon
# scope (genera vs species, marine vs all) — shown as ranges, not single
# point values, to avoid false precision. Precambrian extinctions are NOT
# listed: the fossil record before ~540 Ma is too sparse to quantify losses
# (Our World in Data 2023), so none are claimed here.
EXTINCTIONS = [
    dict(id="end_ordovician", ma=443.8, period_before="ordovician", period_after="silurian",
         name_zh="奥陶纪末大灭绝（赫南特）", name_en="End-Ordovician (Hirnantian) extinction",
         genera_pct="~49–57%", species_pct="~85–86%",
         cause_zh="冈瓦纳大陆冰盖扩张、海平面骤降压缩浅海生境；两幕式灭绝，第二幕与冰期消退、气候回暖相关。仅限海洋（陆地尚未被大量定居）。",
         cause_en="Gondwanan ice-sheet expansion and sea-level fall compressed shallow-marine habitat; two extinction pulses, the second linked to deglaciation/warming. Marine-only (land not yet widely colonised).",
         src=["wiki_extinction", "nps_fossils", "owid_extinctions"]),
    dict(id="late_devonian", ma=358.9, period_before="devonian", period_after="carboniferous",
         name_zh="晚泥盆纪大灭绝（凱尔瓦瑟/汉根堡事件）", name_en="Late Devonian extinction (Kellwasser/Hangenberg events)",
         genera_pct="~31–35%", species_pct="~75%",
         cause_zh="多幕式事件；主流假说之一是陆地植物快速扩张改变风化与营养输入，触发海洋缺氧 [具体驱动机制待确认]。",
         cause_en="Multi-pulse event; one leading hypothesis links rapid land-plant expansion to altered weathering/nutrient runoff and marine anoxia [precise driver 待确认].",
         src=["wiki_extinction", "owid_extinctions"]),
    dict(id="end_permian", ma=251.902, period_before="permian", period_after="triassic",
         name_zh="二叠纪末大灭绝（大灭绝之王 / Great Dying）", name_en="End-Permian (\"Great Dying\") extinction",
         genera_pct="~56–84%（多研究集中~62%海洋属）", species_pct="~81–96%",
         cause_zh="西伯利亚大火成岩省剧烈火山活动，驱动剧烈温室效应、海洋酸化与大范围缺氧；已知显生宙最严重的一次灭绝，陆地脊椎动物物种或仅~17%存活。",
         cause_en="Siberian Traps volcanism drove intense warming, ocean acidification and widespread anoxia; the most severe extinction of the Phanerozoic — perhaps only ~17% of terrestrial vertebrate species survived.",
         src=["wiki_extinction", "nps_fossils", "owid_extinctions", "geo_libretexts"]),
    dict(id="end_triassic", ma=201.4, period_before="triassic", period_after="jurassic",
         name_zh="三叠纪末大灭绝", name_en="End-Triassic extinction",
         genera_pct="~47–48%", species_pct="~70–80%",
         cause_zh="中大西洋岩浆省（CAMP）大规模玄武岩喷发驱动变暖与海洋化学剧变；清空生态位，为恐龙的辐射铺路。",
         cause_en="Central Atlantic Magmatic Province (CAMP) flood-basalt volcanism drove warming and ocean-chemistry upheaval; cleared ecological space that dinosaurs subsequently radiated into.",
         src=["wiki_extinction", "owid_extinctions"]),
    dict(id="end_cretaceous", ma=66.0, period_before="cretaceous", period_after="paleogene",
         name_zh="白垩纪末大灭绝（K–Pg 灭绝）", name_en="End-Cretaceous (K–Pg) extinction",
         genera_pct="~40–47%", species_pct="~76%",
         cause_zh="希克苏鲁伯陨石撞击尤卡坦半岛，叠加德干高原火山活动背景；终结了非鸟恐龙时代，为哺乳动物辐射让出空间。",
         cause_en="Chicxulub asteroid impact (Yucatán) against a backdrop of Deccan Traps volcanism; ended the age of non-avian dinosaurs and opened ecological space for mammal radiation.",
         src=["wiki_extinction", "nps_fossils", "owid_extinctions"]),
]

# Curated science layer keyed by earth_timeline period id.
# co2_ppm: representative midpoint (approx); o2_pct: representative %; both order-of-magnitude.
# climate: greenhouse|transitional|icehouse|snowball ; sea_level: high|mid|low
# continents: short config label ; ice: none|montane|polar|extensive|global
# biosphere flags: microbes, algae, marine_animals, land_plants, forests, land_animals, flowers, grass
# cast: <=4 schematic biota tokens for the globe legend (ASCII kind ids)
# atmosphere: halo tint (rgb) encoding haze/greenhouse; land/ocean: schematic base colors
SCI = {
    # ---- Hadean + Archean (Earth's birth -> origin of life; no paleogeography) ----
    "hadean":       dict(co2_ppm=None, o2_pct=0.0,  climate="greenhouse", sea_level="high", continents="岩浆洋→初生地壳/微陆核", ice="none",
                         bio=[], cast=[], atmo=[210,110,50], land=[70,55,50], ocean=[120,45,30], conf="C",
                         note_zh="地球诞生：吸积、月球形成巨撞击后的岩浆洋，随后冷却；~4.4–4.3 Ga 锆石指示可能已有液态水海洋。富 CO2/水汽、无氧，生命未确证。", src=["wilde2001","ics"], pending=True),
    "eoarchean":    dict(co2_ppm=None, o2_pct=0.0,  climate="greenhouse", sea_level="high", continents="小型陆核（阿卡斯塔）", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[170,110,70], land=[80,70,60], ocean=[55,80,105], conf="C",
                         note_zh="最古老岩石与伊苏亚 ~3.7–3.8 Ga 碳同位素——最早生命迹象；缺氧、甲烷—CO2 温室下的微弱年轻太阳。", src=["rosing1999","ics"], pending=True),
    "paleoarchean": dict(co2_ppm=None, o2_pct=0.0,  climate="greenhouse", sea_level="high", continents="皮尔巴拉/巴伯顿克拉通生长", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[165,120,75], land=[95,80,62], ocean=[60,88,112], conf="C",
                         note_zh="~3.48 Ga 叠层石与微生物席——确凿微生物世界；可能已有不产氧光合；海洋富铁、大气缺氧。", src=["noffke2013","ics"], pending=False),
    "mesoarchean":  dict(co2_ppm=None, o2_pct=0.0,  climate="greenhouse", sea_level="mid", continents="克拉通稳步扩大", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[160,125,80], land=[100,85,65], ocean=[62,90,118], conf="C",
                         note_zh="叠层石广布；蓝细菌（产氧光合）可能起源于此，但大气整体仍缺氧 [时间待确认]。", src=["ics"], pending=True),
    "neoarchean":   dict(co2_ppm=None, o2_pct=0.2,  climate="transitional", sea_level="mid", continents="克拉通化高峰", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[150,125,85], land=[105,90,70], ocean=[62,92,120], conf="C",
                         note_zh="大氧化事件前的局部「氧气微涌」（~2.5 Ga）：蓝细菌已在局部产氧，为紧随的 GOE 铺垫。", src=["anbar2007","ics"], pending=True),
    # ---- Proterozoic (no paleogeography texture; >538.8 Ma, most >750 Ma) ----
    "siderian":     dict(co2_ppm=None, o2_pct=1.0,  climate="transitional", sea_level="mid", continents="Kenorland breakup / Nuna 拼合前", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[120,90,60], land=[110,95,80], ocean=[60,90,120], conf="C",
                         note_zh="大氧化事件后不久，游离氧刚开始积累，海洋铁化学活跃（条带状铁建造）。", src=["lyons2014","ics"], pending=True),
    "rhyacian":     dict(co2_ppm=None, o2_pct=2.0,  climate="icehouse", sea_level="mid", continents="Nuna 拼合期", ice="extensive",
                         bio=["microbes"], cast=["cell"], atmo=[130,120,90], land=[110,95,80], ocean=[70,100,130], conf="C",
                         note_zh="大氧化事件（GOE, ~2.4 Ga）前后；休伦冰期可能与氧上升耦合。", src=["lyons2014","ics"], pending=True),
    "orosirian":    dict(co2_ppm=None, o2_pct=2.0,  climate="greenhouse", sea_level="mid", continents="Nuna(Columbia) 造山", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[150,120,80], land=[115,100,80], ocean=[65,95,125], conf="C",
                         note_zh="造山活跃、大陆增厚；氧化后大气 [待确认具体分压]。", src=["ics"], pending=True),
    "statherian":   dict(co2_ppm=None, o2_pct=2.0,  climate="greenhouse", sea_level="mid", continents="Nuna 超大陆", ice="none",
                         bio=["microbes"], cast=["cell"], atmo=[150,120,80], land=[115,100,80], ocean=[65,95,125], conf="C",
                         note_zh="稳定克拉通与盖层沉积；真核生物早期记录出现。", src=["ics"], pending=True),
    "calymmian":    dict(co2_ppm=None, o2_pct=2.0,  climate="greenhouse", sea_level="high", continents="Nuna→Rodinia 过渡", ice="none",
                         bio=["microbes","algae"], cast=["cell","algae"], atmo=[150,125,85], land=[115,100,80], ocean=[60,100,130], conf="C",
                         note_zh="浅海盖层广布，真核逐渐重要但化石稀疏。", src=["ics"], pending=True),
    "ectasian":     dict(co2_ppm=None, o2_pct=2.0,  climate="greenhouse", sea_level="high", continents="Rodinia 拼合前", ice="none",
                         bio=["microbes","algae"], cast=["cell","algae"], atmo=[150,125,85], land=[115,100,80], ocean=[60,100,130], conf="C",
                         note_zh="稳定台地、缓慢演化的微生物—藻类世界。", src=["ics"], pending=True),
    "stenian":      dict(co2_ppm=None, o2_pct=2.0,  climate="greenhouse", sea_level="mid", continents="Rodinia 拼合", ice="none",
                         bio=["microbes","algae"], cast=["cell","algae"], atmo=[150,125,85], land=[120,105,85], ocean=[60,100,130], conf="C",
                         note_zh="狭长造山带、罗迪尼亚超大陆拼合背景。", src=["ics"], pending=True),
    "tonian":       dict(co2_ppm=None, o2_pct=3.0,  climate="greenhouse", sea_level="high", continents="Rodinia 开始裂解", ice="none",
                         bio=["microbes","algae"], cast=["cell","algae"], atmo=[150,130,90], land=[120,105,85], ocean=[55,105,135], conf="C",
                         note_zh="罗迪尼亚裂解开始；真核多样性上升前夜。", src=["ics"], pending=True),
    "cryogenian":   dict(co2_ppm=None, o2_pct=4.0,  climate="snowball", sea_level="low", continents="Rodinia 裂解", ice="global",
                         bio=["microbes","algae"], cast=["cell","algae"], atmo=[200,215,230], land=[220,225,235], ocean=[150,180,210], conf="B",
                         note_zh="「雪球地球」（斯特蒂安/马里诺）：近全球海冰假说、冰后盖帽碳酸盐岩。", src=["ics"], pending=False),
    "ediacaran":    dict(co2_ppm=None, o2_pct=6.0,  climate="transitional", sea_level="high", continents="Pannotia", ice="none",
                         bio=["microbes","algae","marine_animals"], cast=["algae","blob","frond"], atmo=[150,140,110], land=[125,110,85], ocean=[50,110,140], conf="B",
                         note_zh="冰期后新元古代氧化；埃迪卡拉软躯体宏体生物群，动物辐射前的奇特底栖世界。", src=["lyons2014","ics"], pending=False),
    # ---- Paleozoic ----
    "cambrian":     dict(co2_ppm=5600, o2_pct=15.0, climate="greenhouse", sea_level="high", continents="Gondwana + 小陆块", ice="none",
                         bio=["microbes","algae","marine_animals"], cast=["trilobite","shell","jelly","sponge"], atmo=[180,150,120], land=[150,120,80], ocean=[40,110,150], conf="B",
                         note_zh="动物门类大辐射（寒武爆发）；CO2 高、O2 仍偏低；生命集中在海洋。", src=["geocarb3","royer2014","scotese"], pending=False),
    "ordovician":   dict(co2_ppm=4500, o2_pct=18.0, climate="greenhouse", sea_level="high", continents="Gondwana 向南极漂移", ice="polar",
                         bio=["microbes","algae","marine_animals"], cast=["cephalopod","trilobite","coral","shell"], atmo=[175,150,120], land=[150,125,85], ocean=[40,110,150], conf="B",
                         note_zh="海洋多样性高峰、造礁扩张；末期冈瓦纳南极冰盖→赫南特冰期大灭绝。", src=["geocarb3","royer2014","scotese"], pending=False),
    "silurian":     dict(co2_ppm=4000, o2_pct=18.0, climate="greenhouse", sea_level="high", continents="Euramerica 拼合中", ice="none",
                         bio=["microbes","algae","marine_animals","land_plants"], cast=["fish","coral","plant_early","shell"], atmo=[175,155,125], land=[140,135,95], ocean=[45,110,150], conf="B",
                         note_zh="海洋复苏、早期维管植物登陆；滨海开始变绿。", src=["geocarb3","royer2014","scotese"], pending=False),
    "devonian":     dict(co2_ppm=2200, o2_pct=15.0, climate="greenhouse", sea_level="high", continents="Euramerica + Gondwana", ice="none",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals"], cast=["fish","fern","tree","bug"], atmo=[170,160,120], land=[110,140,80], ocean=[45,110,150], conf="B",
                         note_zh="「鱼类时代」；森林扩张开始拉低 CO2；四足动物祖先登陆。", src=["geocarb3","royer2014","scotese"], pending=False),
    "carboniferous":dict(co2_ppm=400,  o2_pct=32.0, climate="icehouse", sea_level="mid", continents="Pangaea 拼合中", ice="extensive",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals"], cast=["tree","bug","frog","fern"], atmo=[150,175,150], land=[60,130,60], ocean=[45,105,145], conf="A",
                         note_zh="广阔热带煤沼；埋碳使 O2 冲上~30-35%（巨型昆虫）、CO2 跌至冰室；冈瓦纳冰盖。", src=["geocarbsulf","royer2014","copse"], pending=False),
    "permian":      dict(co2_ppm=400,  o2_pct=30.0, climate="icehouse", sea_level="low", continents="Pangaea", ice="extensive",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals"], cast=["reptile","tree","bug","fish"], atmo=[170,160,120], land=[150,120,70], ocean=[50,105,140], conf="A",
                         note_zh="泛大陆干旱化、煤沼退缩；O2 仍高后期回落；末期最大规模灭绝之一。", src=["geocarbsulf","royer2014","scotese"], pending=False),
    "triassic":     dict(co2_ppm=1700, o2_pct=16.0, climate="greenhouse", sea_level="low", continents="Pangaea", ice="none",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals"], cast=["reptile","dino","tree","fish"], atmo=[180,150,110], land=[160,120,70], ocean=[50,105,140], conf="B",
                         note_zh="灭绝后复苏；炎热季节性强的泛大陆；O2 跌至低位，早期恐龙与主龙类辐射。", src=["geocarb3","geocarbsulf","royer2014"], pending=False),
    "jurassic":     dict(co2_ppm=1900, o2_pct=13.0, climate="greenhouse", sea_level="high", continents="Pangaea 开始裂解", ice="none",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals"], cast=["dino","tree","bird","fish"], atmo=[175,160,115], land=[70,130,70], ocean=[45,110,150], conf="B",
                         note_zh="温室气候、浅海扩张；针叶—苏铁—银杏—蕨林；蜥脚类繁盛，鸟类祖先出现。", src=["geocarb3","royer2014","scotese"], pending=False),
    "cretaceous":   dict(co2_ppm=1700, o2_pct=21.0, climate="greenhouse", sea_level="high", continents="大陆持续裂解", ice="none",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals","flowers"], cast=["dino","flower","bird","tree"], atmo=[170,165,120], land=[70,135,70], ocean=[40,115,155], conf="A",
                         note_zh="被子植物崛起并在晚白垩占优；恐龙多样化；高海平面、无极冰；末期 K–Pg 灭绝。", src=["geocarb3","royer2014","scotese"], pending=False),
    # ---- Cenozoic ----
    "paleogene":    dict(co2_ppm=800,  o2_pct=21.0, climate="transitional", sea_level="mid", continents="接近现代格局", ice="polar",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals","flowers"], cast=["mammal","bird","tree","flower"], atmo=[160,175,140], land=[80,135,70], ocean=[40,115,155], conf="A",
                         note_zh="恐龙之后哺乳动物与鸟类辐射；始新世暖峰后长期变冷，始新—渐新之交南极结冰。", src=["geocarb3","royer2014"], pending=False),
    "neogene":      dict(co2_ppm=350,  o2_pct=21.0, climate="icehouse", sea_level="mid", continents="接近现代", ice="polar",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals","flowers","grass"], cast=["mammal","grass","bird","tree"], atmo=[150,180,150], land=[90,140,70], ocean=[40,115,160], conf="A",
                         note_zh="草原扩张、哺乳动物适应开阔环境；持续变冷，人科演化背景。", src=["royer2014","ics"], pending=False),
    "quaternary":   dict(co2_ppm=280,  o2_pct=21.0, climate="icehouse", sea_level="low", continents="现代", ice="polar",
                         bio=["microbes","algae","marine_animals","land_plants","forests","land_animals","flowers","grass"], cast=["mammal","human","grass","tree"], atmo=[150,185,155], land=[95,145,75], ocean=[40,115,165], conf="A",
                         note_zh="冰期—间冰期旋回与现代人类扩散；两极冰盖；生物群接近今日但剧烈波动。", src=["royer2014","ics"], pending=False),
}


# Scotese plates stop at 600 Ma; allow mid-period ages up to 750 Ma so Cryogenian
# (~678 Ma mid) and Ediacaran (~587 Ma mid) resolve to 600/560 rather than missing
# deeptime/*.jpg paths (those two ids were never generated).
PALEOMAP_MAX_QUERY_MA = 750


def nearest_paleomap(target_ma):
    """Nearest Scotese texture time point if target is within 0..750 Ma."""
    if target_ma is None or target_ma > PALEOMAP_MAX_QUERY_MA:
        return None
    return min(PALEOMAP_MA, key=lambda m: abs(m - target_ma))


def texture_for(pid, paleomap_ma):
    """Globe texture path relative to vendor/ancient-earth/.
    Real Scotese plate when a paleomap_ma is chosen; else generated deep-time map
    (see gen_deeptime_maps.py) for >750 Ma periods."""
    if paleomap_ma is None:
        return "images/deeptime/" + pid + ".jpg"
    if paleomap_ma == 0:
        return "images/scrape/000present.jpg"
    s = str(paleomap_ma)
    return "images/scrape/" + ("0" + s if len(s) < 3 else s) + "Marect.jpg"


def load_ecology():
    """Optional per-period ecology prose (period_ecology.json)."""
    path = os.path.join(HERE, "period_ecology.json")
    if not os.path.isfile(path):
        return {}
    data = json.load(open(path, encoding="utf-8"))
    return data.get("periods", data) if isinstance(data, dict) else {}


def main():
    tl = json.load(open(TIMELINE, encoding="utf-8"))
    periods = tl["periods"]
    ecology_map = load_ecology()
    out_periods = []
    missing = []
    for p in periods:
        pid = p["id"]
        s = SCI.get(pid)
        if not s:
            missing.append(pid)
            continue
        # Mid-period paleomap reduces skew for long intervals (Cretaceous, Carboniferous).
        mid_ma = (p["from_ma"] + p["to_ma"]) / 2.0
        paleo = nearest_paleomap(mid_ma)
        eco = ecology_map.get(pid)
        rec = {
            "id": pid,
            "name_zh": p.get("name_zh", pid),
            "name_en": p.get("name_en", pid.capitalize()),
            "from_ma": p["from_ma"],
            "to_ma": p["to_ma"],
            "mid_ma": mid_ma,
            "band": p.get("band", ""),
            "co2_ppm": s["co2_ppm"],
            "co2_note": "approx; GEOCARB III RCO2×280ppm" if s["co2_ppm"] else "Precambrian 待确认",
            "o2_pct": s["o2_pct"],
            "climate": s["climate"],
            "sea_level": s["sea_level"],
            "continents": s["continents"],
            "ice": s["ice"],
            "biosphere": s["bio"],
            "cast": s["cast"],
            "atmosphere_rgb": s["atmo"],
            "land_rgb": s["land"],
            "ocean_rgb": s["ocean"],
            "paleomap_ma": paleo,
            "texture": texture_for(pid, paleo),
            "imagery": {
                "globe_kind": "scotese" if paleo is not None else "deeptime",
                "path": texture_for(pid, paleo),
                "paleomap_ma": paleo,
                "pick": "mid_period",
                "not_paleogeography_photo": True,
                "vignette": None,
            },
            # Reader-facing blurbs: earth_timeline.json is SoT (thickened 2026-07-23).
            "blurb_zh": p.get("blurb_zh") or s.get("note_zh", ""),
            "blurb_en": p.get("blurb_en") or "",
            "sources": [SOURCES[k] for k in s["src"]],
            "confidence": s["conf"],
            "pending": s["pending"],
        }
        if eco:
            rec["ecology"] = eco
        out_periods.append(rec)

    extinction_events = []
    for e in EXTINCTIONS:
        rec = dict(e)
        rec["sources"] = [SOURCES[k] for k in e["src"]]
        del rec["src"]
        extinction_events.append(rec)

    payload = {
        "meta": {
            "generator": "gen_earth_state.py",
            "note": "Per-period planetary STATE schematic (atmosphere/climate/sea/continents/ice/biota). "
                    "Not paleogeography or fossil imagery. CO2/O2 are order-of-magnitude model values. "
                    "extinction_events are the Phanerozoic 'Big Five' only (pre-540Ma losses unquantified).",
            "scale": {"co2_preindustrial_ppm": 280, "o2_modern_pct": 20.95},
            "paleomap_time_points_ma": PALEOMAP_MA,
            "sources": SOURCES,
        },
        "periods": out_periods,
        "extinction_events": extinction_events,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print("wrote", os.path.relpath(OUT, HERE), "periods:", len(out_periods))
    if missing:
        print("WARNING missing science for:", missing)


if __name__ == "__main__":
    main()
