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
import re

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
                         note_zh="游离氧开始积累。条带状铁建造从太古宙到约 2.4 Ga（年代待确认）已经很多，体积最大的一段约在 2.5–2.4 Ga（年代待确认），大氧化之后大体停歇。约 1.88 Ga（年代待确认）另有一波，其后基本消失。成冰纪雪球时期曾短暂再出现（年代待确认）。", src=["lyons2014","ics"], pending=True),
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


# Repo root is four levels up from this file (data/web/graph/evo-novel).
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
EARTH_REL = "evo-novel/canon/earth-history.md"
LIFE_REL = "evo-novel/canon/life-history.md"
SPINE_PATH = os.path.join(HERE, "clade_spine.json")
WEB_LAYER = os.path.join(HERE, "period_layer_sources.json")
LAYER_MAX = 8
LAYER_TOTAL_MAX = 10
WEB_KINDS = {"event", "life", "environment"}

# Opening-range fix only: essays still say the old Cambrian/Ordovician
# boundary 485.4. earth_timeline.json and canon use 486.9.
BOUNDARY_AGE_FIX = {
    "cambrian": ("485.4", "486.9"),
    "ordovician": ("485.4", "486.9"),
}

# Extinctions whose stated age sits on, or rounds across, the next period's
# from_ma. Lock them to the period the canon names.
NAME_LOCK = (
    ("人类世", "quaternary"),
    ("奥陶纪末", "ordovician"),
    ("泥盆纪晚期", "devonian"),
    ("二叠纪末", "permian"),
    ("三叠纪末", "triassic"),
    ("白垩纪末", "cretaceous"),
    ("K–Pg", "cretaceous"),
    ("K-Pg", "cretaceous"),
)

# Milestone titles are English in earth-history.md. Chinese is a gloss of that
# title only; the age and any 待确认 clause are copied from the same row.
# "Banded iron formations peak" is not glossed: its canon window ~2.4–1.8 Ga
# is the wrong peak. Period lines below are the textbook sequence, ages pending.
BIF_LAYER_ZH = {
    "siderian": (
        "条带状铁建造从太古宙到约 2.4 Ga（年代待确认）已经很多，"
        "体积最大的一段约在 2.5–2.4 Ga（年代待确认）。"
        "大氧化之后大体停歇。"
    ),
    "rhyacian": "大氧化之后，条带状铁建造大体停歇（年代待确认）。",
    "orosirian": "约 1.88 Ga（年代待确认）条带状铁建造另有一波，其后基本消失。",
    "cryogenian": "成冰纪雪球时期，条带状铁建造曾短暂再出现（年代待确认）。",
}
MILESTONE_ZH = {
    "Moon-forming giant impact": "月球形成（大碰撞）",
    "Sturtian snowball": "Sturtian 雪球",
    "Marinoan snowball": "Marinoan 雪球",
    "Ediacaran base": "埃迪卡拉纪底界",
    "Cambrian base": "寒武系底界",
    "Land plants (early)": "早期陆地植物",
    "Tetrapod landward": "四足动物向陆",
}
# Life-history already states these in Chinese. Do not emit a second sentence.
SKIP_MILESTONES = {
    "Permian–Triassic extinction",
    "K–Pg extinction",
}

_RANGE = re.compile(
    r"(\d+(?:\.\d+)?)\s*[\u2012\u2013\u2014\-]\s*(\d+(?:\.\d+)?)\s*(Ga|Ma|ka)\b",
    re.IGNORECASE,
)
_SINGLE = re.compile(r"(\d+(?:\.\d+)?)\s*(Ga|Ma|ka)\b", re.IGNORECASE)
_NUM = re.compile(r"\d+(?:\.\d+)?")
_OPENSTAX = re.compile(r"https://openstax\.org/[^\s)\]>]+")


def _scale_ma(unit, number):
    n = float(number)
    u = unit.lower()
    if u == "ga":
        n = n * 1000.0
    elif u == "ka":
        n = n * 0.001
    # 4.031 Ga * 1000 is 4030.9999999999995; snap so it stays on the 4031 boundary.
    return round(n, 4)


def ages_ma(text):
    """Explicit Ga/Ma/ka ages in text, as Ma. A range contributes both ends."""
    if not text:
        return []
    vals = []
    masked = list(text)
    for m in _RANGE.finditer(text):
        vals.append(_scale_ma(m.group(3), m.group(1)))
        vals.append(_scale_ma(m.group(3), m.group(2)))
        for i in range(m.start(), m.end()):
            masked[i] = " "
    for m in _SINGLE.finditer("".join(masked)):
        vals.append(_scale_ma(m.group(2), m.group(1)))
    return vals


def assignment_ages(text):
    """Ages used to place a canon row. Drop ± uncertainty and 非正式 ages."""
    t = text or ""
    t = re.sub(r"±\s*\d+(?:\.\d+)?", " ", t)
    t = re.sub(
        r"非正式\s*~?\s*\d+(?:\.\d+)?\s*(?:Ga|Ma|ka)",
        " ",
        t,
        flags=re.IGNORECASE,
    )
    return ages_ma(t)


def interior_overlap(period, young, old):
    """Canon interval [young, old] overlaps (to_ma, from_ma] in its interior.

    A range that only touches the younger period's from_ma (the stated end of
    the canon interval) stays with the older period. A point age equal to
    from_ma does belong to the younger period.
    """
    hi = min(old, period["from_ma"])
    lo = max(young, period["to_ma"])
    if hi > lo:
        return True
    if young == old and period["to_ma"] < young <= period["from_ma"]:
        return True
    return False


def periods_for(title, age_text, periods):
    blob = (title or "") + " " + (age_text or "")
    for needle, pid in NAME_LOCK:
        if needle in blob:
            return [pid]
    vals = assignment_ages(age_text if age_text else title)
    if not vals:
        return []
    young, old = min(vals), max(vals)
    return [p["id"] for p in periods if interior_overlap(p, young, old)]


def clean_md(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = s.replace("**", "").replace("`", "")
    s = s.replace("[待确认]", "待确认")
    s = s.replace("“", "").replace("”", "")
    s = s.replace("/whiffs", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def polish_age(age):
    age = clean_md(age)
    age = re.sub(r"~\s*(?=\d)", "约 ", age)
    age = age.replace("~", "")
    age = age.replace("(F–F)", "F–F").replace("(F-F)", "F–F")
    age = re.sub(r"及\s+约\s+", "及约 ", age)
    age = re.sub(r"\s+", " ", age).strip()
    age = re.sub(r"(\S)\s+待确认", r"\1，待确认", age)
    return age


def confidence_note(conf, already):
    c = clean_md(conf)
    if "待确认" not in c or "待确认" in already:
        return ""
    if "分幕" in c:
        return "分幕待确认"
    if "精确值" in c:
        return "精确值待确认"
    if "最早陆地维管细节" in c:
        return "最早陆地维管细节待确认"
    return "待确认"


def one_sentence(title, age, note=""):
    title = clean_md(title)
    age_p = polish_age(age) if age else ""
    if note and note not in age_p and note not in title:
        if age_p.endswith("）"):
            age_p = age_p[:-1] + "，" + note + "）"
        elif age_p:
            age_p = age_p + "，" + note
        else:
            age_p = note
    if not age_p:
        return title + "。"
    if "（" in age_p:
        return title + "，" + age_p + "。"
    return title + "（" + age_p + "）。"


def iter_section_rows(md_text, heading):
    in_sec = False
    for line in md_text.splitlines():
        if line.startswith("#"):
            in_sec = line.lstrip("#").strip() == heading
            continue
        if not in_sec or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or set("".join(cells)) <= set("-: "):
            continue
        if cells[0] in (
            "宙 Eon",
            "Period",
            "Milestone",
            "event_id / anchor",
            "Claim",
        ):
            continue
        yield cells


def section_body(md_text, heading):
    lines = md_text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith("#") and line.lstrip("#").strip() == heading:
            start = i
            break
    if start is None:
        raise SystemExit("canon heading missing: " + heading)
    buf = []
    for line in lines[start + 1:]:
        if line.startswith("## ") or line.startswith("# "):
            break
        buf.append(line)
    return "\n".join(buf)


# Ages written as "2.5–2.4 Ga（年代待确认）" are not quotations from the canon row.
_PENDING_AGE = re.compile(
    r"\d+(?:\.\d+)?(?:\s*[\u2012\u2013\u2014\-]\s*\d+(?:\.\d+)?)?(?:\s*(?:Ga|Ma|ka))?\s*（年代待确认）",
    re.IGNORECASE,
)


def assert_numbers_in_section(text, source, bodies):
    rel, _, heading = source.partition("#")
    body = bodies.get((rel, heading))
    if body is None:
        raise SystemExit("no canon section for " + source)
    checked = _PENDING_AGE.sub(" ", text)
    missing = [n for n in _NUM.findall(checked) if n not in set(_NUM.findall(body))]
    if missing:
        raise SystemExit(
            "layer sentence has numbers not in " + source + ": " + ",".join(missing)
            + "\n" + text
        )


def canon_layer_by_period(periods):
    """Event/environment sentences copied from the two canon files.

    A period with no overlapping canon row is simply absent (empty layer).
    """
    earth = open(os.path.join(ROOT, EARTH_REL), encoding="utf-8").read()
    life = open(os.path.join(ROOT, LIFE_REL), encoding="utf-8").read()
    bodies = {
        (EARTH_REL, "Eon / Era skeleton"): section_body(earth, "Eon / Era skeleton"),
        (EARTH_REL, "Phanerozoic period boundaries (ICS-aligned, approx)"): section_body(
            earth, "Phanerozoic period boundaries (ICS-aligned, approx)"
        ),
        (EARTH_REL, "Geological milestones (secondary ledger)"): section_body(
            earth, "Geological milestones (secondary ledger)"
        ),
        (LIFE_REL, "Event ledger"): section_body(life, "Event ledger"),
        (LIFE_REL, "Key mechanism claims (for ScienceQA)"): section_body(
            life, "Key mechanism claims (for ScienceQA)"
        ),
    }
    buckets = {p["id"]: [] for p in periods}

    def add(pid, text, kind, source):
        assert_numbers_in_section(text, source, bodies)
        buckets[pid].append({"text": text, "kind": kind, "source": source})

    h_eon = "Eon / Era skeleton"
    src_eon = EARTH_REL + "#" + h_eon
    for cells in iter_section_rows(earth, h_eon):
        eon, _era, span, bg, _src = cells[:5]
        if "Hadean" not in eon and "Archean" not in eon:
            continue
        bg_main = bg.split("；")[0]
        text = one_sentence(bg_main, span)
        for pid in periods_for(eon, span, periods):
            add(pid, text, "environment", src_eon)
        if "Acasta" in bg and "；" in bg:
            clause = bg.split("；", 1)[1]
            clause = clean_md(clause)
            clause = re.sub(r"~\s*(?=\d)", "约 ", clause)
            if not clause.endswith("。"):
                clause += "。"
            for pid in periods_for(clause, clause, periods):
                add(pid, clause, "event", src_eon)

    h_b = "Phanerozoic period boundaries (ICS-aligned, approx)"
    src_b = EARTH_REL + "#" + h_b
    for cells in iter_section_rows(earth, h_b):
        period_name, base, notes = cells[0], cells[1], cells[2] if len(cells) > 2 else ""
        if "显生宙" not in notes:
            continue
        text = one_sentence(notes, base)
        for pid in periods_for(period_name + notes, base, periods):
            add(pid, text, "event", src_b)

    h_m = "Geological milestones (secondary ledger)"
    src_m = EARTH_REL + "#" + h_m
    for cells in iter_section_rows(earth, h_m):
        title, age, conf = cells[0], cells[1], cells[2]
        if title in SKIP_MILESTONES:
            continue
        if title == "Banded iron formations peak":
            for pid, text in BIF_LAYER_ZH.items():
                add(pid, text, "event", src_m)
            continue
        if title not in MILESTONE_ZH:
            raise SystemExit("unmapped earth-history milestone: " + title)
        note = confidence_note(conf, age + title)
        text = one_sentence(MILESTONE_ZH[title], age, note)
        for pid in periods_for(MILESTONE_ZH[title] + " " + title, age, periods):
            add(pid, text, "event", src_m)

    h_ev = "Event ledger"
    src_ev = LIFE_REL + "#" + h_ev
    for cells in iter_section_rows(life, h_ev):
        if len(cells) < 4:
            continue
        title, age, conf = cells[1], cells[2], cells[3]
        note = confidence_note(conf, title + age)
        text = one_sentence(title, age, note)
        for pid in periods_for(title, age, periods):
            add(pid, text, "event", src_ev)

    h_mech = "Key mechanism claims (for ScienceQA)"
    src_mech = LIFE_REL + "#" + h_mech
    goe_claim = (
        "GOE：大气氧从远低于 0.001% PAL 升向约 1–2%"
        "（数量级，精确百分比非教条）。"
    )
    for cells in iter_section_rows(life, h_mech):
        if not cells[0].startswith("GOE:"):
            continue
        assert_numbers_in_section(goe_claim, src_mech, bodies)
        for pid, items in buckets.items():
            if any("大氧化事件" in it["text"] for it in items):
                items.append({"text": goe_claim, "kind": "environment", "source": src_mech})

    for pid, items in buckets.items():
        seen = set()
        uniq = []
        for it in items:
            if it["text"] in seen:
                continue
            seen.add(it["text"])
            uniq.append(it)
        buckets[pid] = uniq
    return buckets


def fmt_ma(ma):
    ma = float(ma)
    if abs(ma - round(ma)) < 1e-9:
        return str(int(round(ma)))
    s = format(ma, ".10f").rstrip("0").rstrip(".")
    if abs(float(s) - ma) > 1e-6:
        s = json.dumps(ma)
    return s


def select_first_appearances(rows, period, limit):
    """Spine rows whose origin_ma falls in (to_ma, from_ma]. Prefer label_zh."""
    if limit <= 0:
        return []
    cand = []
    for r in rows:
        ma = r.get("origin_ma")
        src = r.get("origin_source")
        if ma is None or not src:
            continue
        if not (period["from_ma"] >= ma > period["to_ma"]):
            continue
        if not (r.get("label_zh") or r.get("sci_name")):
            continue
        cand.append(r)
    cand.sort(key=lambda r: (0 if r.get("label_zh") else 1, -float(r["origin_ma"]), r.get("key") or ""))
    kept = []
    seen_ott = set()
    seen_name = set()
    for r in cand:
        ott = r.get("ott")
        sci = (r.get("sci_name") or "").strip().lower()
        name_key = (sci, float(r["origin_ma"])) if sci else None
        if ott and ott in seen_ott:
            continue
        if name_key and name_key in seen_name:
            continue
        kept.append(r)
        if ott:
            seen_ott.add(ott)
        if name_key:
            seen_name.add(name_key)
        if len(kept) >= limit:
            break
    kept.sort(key=lambda r: -float(r["origin_ma"]))
    out = []
    for r in kept:
        name = r.get("label_zh") or r.get("sci_name")
        src = r["origin_source"]
        ma = fmt_ma(r["origin_ma"])
        if "OneZoom" in src:
            text = "首现（据 OneZoom 节点年代）：" + name + "（约 " + ma + " Ma）"
        else:
            text = "首现：" + name + "（约 " + ma + " Ma）"
        out.append({"text": text, "kind": "first_appearance", "source": src})
    return out


def load_web_layer():
    """period_id -> extra {text_zh, kind, source, url, quote} rows."""
    if not os.path.isfile(WEB_LAYER):
        return {}
    data = json.load(open(WEB_LAYER, encoding="utf-8"))
    rows = data.get("items") if isinstance(data, dict) else data
    if not isinstance(rows, list):
        raise SystemExit("period_layer_sources.json items must be a list")
    by = {}
    for row in rows:
        pid = row.get("period_id")
        if not pid:
            raise SystemExit("period_layer_sources.json row missing period_id")
        by.setdefault(pid, []).append(row)
    return by


def append_web_layer(pid, layer, web_by):
    """Keep canon and spine lines, then sourced web lines, capped at 10."""
    out = list(layer)
    for row in web_by.get(pid, []):
        if len(out) >= LAYER_TOTAL_MAX:
            break
        kind = row.get("kind")
        text = row.get("text_zh")
        quote = row.get("quote")
        url = row.get("url")
        source = row.get("source")
        if kind not in WEB_KINDS:
            raise SystemExit(pid + " web layer kind " + str(kind))
        if not isinstance(text, str) or not text.strip():
            raise SystemExit(pid + " web layer empty text_zh")
        if not isinstance(quote, str) or not quote.strip():
            raise SystemExit(pid + " web layer empty quote")
        if not isinstance(url, str) or not url.strip():
            raise SystemExit(pid + " web layer empty url")
        if not isinstance(source, str) or not source.strip():
            raise SystemExit(pid + " web layer empty source")
        out.append({
            "text": text,
            "kind": kind,
            "source": source,
            "url": url,
            "quote": quote,
        })
    return out


def build_layer(period, spine_rows, canon_items, web_by=None):
    canon = list(canon_items or [])
    canon.sort(key=lambda it: 0 if it["kind"] == "event" else 1)
    if len(canon) > LAYER_MAX:
        canon = canon[:LAYER_MAX]
    firsts = select_first_appearances(spine_rows, period, LAYER_MAX - len(canon))
    if web_by is None:
        web_by = load_web_layer()
    return append_web_layer(period["id"], firsts + canon, web_by)


def source_link(text):
    """URL only when it is already an OpenStax page, the ICS chart, or a canon path."""
    if "stratigraphy.org/chart" in text:
        return {"label": "ICS Chronostratigraphic Chart", "url": "https://stratigraphy.org/chart"}
    m = _OPENSTAX.search(text)
    if m:
        return {"label": "OpenStax", "url": m.group(0).rstrip(".,;")}
    m = re.search(r"evo-novel/canon/\S+", text)
    if m:
        return {"label": m.group(0).split("/")[-1], "url": m.group(0)}
    label = text.split(" — ")[0].strip() if " — " in text else text
    return {"label": label, "url": None}


def o2_badge_for(src_keys):
    """False when the only source behind the oxygen figure is the ICS chart."""
    return not (list(src_keys) == ["ics"])


def fix_boundary_age(pid, eco):
    """Replace a wrong period-boundary number inside the essay. Nothing else."""
    pair = BOUNDARY_AGE_FIX.get(pid)
    if not pair or not eco:
        return eco
    old, new = pair
    eco = dict(eco)
    for key in ("detail_zh", "detail_en"):
        text = eco.get(key)
        if isinstance(text, str) and old in text:
            eco[key] = text.replace(old, new)
    return eco


def load_spine():
    if not os.path.isfile(SPINE_PATH):
        raise SystemExit("clade_spine.json missing")
    data = json.load(open(SPINE_PATH, encoding="utf-8"))
    if not isinstance(data, list):
        raise SystemExit("clade_spine.json must be a list")
    return data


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
    spine_rows = load_spine()
    canon_by = canon_layer_by_period(periods)
    web_by = load_web_layer()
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
        eco = fix_boundary_age(pid, ecology_map.get(pid))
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
            "o2_badge": o2_badge_for(s["src"]),
        }
        if eco:
            rec["ecology"] = eco
        rec["layer_zh"] = build_layer(p, spine_rows, canon_by.get(pid, []), web_by)
        rec["sources_link"] = {src: source_link(src) for src in rec["sources"]}
        out_periods.append(rec)

    extinction_events = []
    for e in EXTINCTIONS:
        rec = dict(e)
        rec["sources"] = [SOURCES[k] for k in e["src"]]
        del rec["src"]
        extinction_events.append(rec)
    ext_by_period = {}
    for e in extinction_events:
        ext_by_period[e["period_before"]] = {
            "name_zh": e["name_zh"],
            "genus_loss_pct": e["genera_pct"],
            "species_loss_pct": e["species_pct"],
            "source": "；".join(e["sources"]),
        }
    for rec in out_periods:
        ext = ext_by_period.get(rec["id"])
        if ext:
            rec["extinction"] = ext

    payload = {
        "meta": {
            "generator": "gen_earth_state.py",
            "note": "Per-period planetary STATE schematic (atmosphere/climate/sea/continents/ice/biota). "
                    "Not paleogeography or fossil imagery. CO2/O2 are order-of-magnitude model values. "
                    "extinction_events are the Phanerozoic 'Big Five' only (pre-540Ma losses unquantified). "
                    "layer_zh is a separate sourced aside; rows with url and quote come from period_layer_sources.json and follow the canon and spine lines. "
                    "o2_badge is false when the only source is the ICS chart. "
                    "periods[].extinction repeats the Big Five loss ranges on the ending period.",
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
    empty = [p["id"] for p in out_periods if not p.get("layer_zh")]
    off = [p["id"] for p in out_periods if p.get("o2_badge") is False]
    print("layer_zh empty:", ", ".join(empty) or "(none)")
    print("o2_badge false:", ", ".join(off))
    if missing:
        print("WARNING missing science for:", missing)


if __name__ == "__main__":
    main()
