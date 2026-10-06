#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Merge long detail_zh/en into period_ecology.json and regenerate earth_state.

Each period gets a multi-paragraph 「详细描述」 (≥280 ZH chars) covering
landscape, climate/atmosphere, ocean, biota, and what changes next.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent

# detail_zh target ≥280 chars; detail_en ≥320 chars.
DETAILS: dict[str, dict[str, str]] = {
    "hadean": {
        "zh": (
            "冥古宙（约 4567–4031 Ma）是地球刚成形的婴儿期。吸积与月球形成巨撞击之后，"
            "行星表面长期处于岩浆洋状态：熔融硅酸盐覆盖全球，撞击坑与火山喷发反复重置地壳。"
            "随着散热与分异，致密金属下沉形成地核，硅酸盐冷却结壳。约 4.4–4.3 Ga 的锆石暗示"
            "可能已有液态水，但全球稳定海洋是否存在仍不确定。大气富二氧化碳与水汽，几乎无氧，"
            "无臭氧层，地表紫外极强；温室效应使冷却过程漫长。此刻还没有确证的生命——若存在前生物"
            "化学网络，也只是分子尺度的试探。下一站太古宙，最古老岩石与最早生命迹象才会出现。"
            "贴图为示意岩浆洋，非实测古地理。"
        ),
        "en": (
            "The Hadean (≈4567–4031 Ma) is Earth’s infancy. After accretion and the Moon-forming "
            "impact, a long magma-ocean phase reset the surface with impacts and volcanism. "
            "As the planet cooled and differentiated, a metal core formed and silicate crust "
            "hardened. Zircons near 4.4–4.3 Ga hint at liquid water, yet a stable global ocean "
            "remains uncertain. Air was CO₂- and steam-rich, nearly oxygen-free, with no ozone "
            "and harsh UV. Life is not confirmed—any chemistry was still prebiotic. Archean rocks "
            "and earliest biosignatures come next. Globe textures here are schematic, not measured "
            "paleogeography."
        ),
    },
    "eoarchean": {
        "zh": (
            "始太古代（约 4031–3600 Ma）留下最古老的大陆岩石记录，如阿卡斯塔片麻岩所代表的小型陆核。"
            "格陵兰伊苏亚等地约 3.7–3.8 Ga 的碳同位素，被许多人解读为最早生命化学痕迹，但解释仍有争议。"
            "年轻太阳辐射偏弱，大气靠甲烷与二氧化碳保温，整体仍缺氧。陆地面积很小，多数过程发生在"
            "浅海与热液系统：还原性海水可能富含铁与其他金属离子，为原始代谢提供电子供体。"
            "若生命存在，也只是极简的微生物网络，化石记录天然稀疏。没有土壤植被，风化以物理与化学过程为主。"
            "这是「从岩石世界走向生命世界」的门槛纪元，证据稀薄但方向清晰。"
        ),
        "en": (
            "The Eoarchean (≈4031–3600 Ma) preserves Earth’s oldest continental rocks—tiny nuclei "
            "such as Acasta gneiss. Carbon isotopes near 3.7–3.8 Ga at Isua are widely read as "
            "earliest life chemistry, though interpretation is debated. A faint young Sun, "
            "methane–CO₂ greenhouse, and anoxic air define the climate. Land area was tiny; most "
            "action was in shallow seas and vents, with reduced, metal-rich seawater as a possible "
            "metabolic stage. If life existed, it was a minimal microbial network with a sparse "
            "record. No vegetated soils—weathering was physical and chemical. A threshold eon from "
            "a rock world toward a living world."
        ),
    },
    "paleoarchean": {
        "zh": (
            "古太古代（约 3600–3200 Ma）是确凿的微生物纪元。澳大利亚皮尔巴拉与南非巴伯顿约 3.48 Ga "
            "的叠层石、微生物席与微生物诱导沉积构造，证明浅海与潮坪已有持久群落。它们可能进行不产氧"
            "光合作用，把阳光与化学梯度变成生态工程：席状结构改变沉积界面与局部化学。海洋总体富铁、"
            "大气无氧；陆地仍是零星陆核与火山岛弧，没有维管植物。真正的「世界」在海底席与热液边。"
            "潮汐与风暴反复淹没又暴露这些席，叠层石因此成为可见的生态建筑。下一纪蓝细菌产氧的起源"
            "时间仍有争议，但微生物改造地球表面的能力已经确立。"
        ),
        "en": (
            "The Paleoarchean (≈3600–3200 Ma) is a firmly microbial age. Stromatolites, mats, and "
            "MISS near 3.48 Ga in Pilbara and Barberton prove persistent shelf and tidal communities. "
            "Anoxygenic photosynthesis was likely; mats engineered sediments and local chemistry. "
            "Oceans were iron-rich and air anoxic; land was scattered cratons and arcs without "
            "vascular plants. The living world was seafloor mats and vents. Tides and storms "
            "repeatedly flooded and exposed mats, building visible ecological architecture. When "
            "oxygenic cyanobacteria arise remains debated, but microbes already remade Earth’s "
            "surface."
        ),
    },
    "mesoarchean": {
        "zh": (
            "中太古代（约 3200–2800 Ma）叠层石分布更广，克拉通继续长大，浅海光合生态位扩大。"
            "产氧蓝细菌可能在此起源，但海洋中的铁与其他还原剂会迅速消耗氧气，大气整体仍缺氧——"
            "这是「看不见的产氧」阶段：氧或许在水中局部产生，却难在全球大气中累积。陆地扩大但仍荒芜，"
            "没有绿色陆地生物群；风化与沉积仍由微生物与无机过程主导。表面看起来平静，化学暗流已为"
            "后来的大氧化事件蓄力。请把这一纪读成漫长的准备期：生态工程在扩展，行星氧化开关尚未按下。"
        ),
        "en": (
            "In the Mesoarchean (≈3200–2800 Ma) stromatolites spread and cratons grow, widening "
            "photosynthetic shelf niches. Oxygenic cyanobacteria may originate here, yet iron and "
            "other reductants likely soak up oxygen so air stays anoxic—an age of “invisible oxygen” "
            "produced locally in water but not yet accumulated globally. Land expands but stays "
            "barren; weathering remains microbial and inorganic. The surface looks calm while "
            "chemistry tees up the Great Oxidation. Read this as a long preparation: ecological "
            "engineering expands, the planetary oxygen switch is not yet flipped."
        ),
    },
    "neoarchean": {
        "zh": (
            "新太古代（约 2800–2500 Ma）是克拉通化高峰：陆块更稳定、更大，造山与沉积盖层重塑大陆边缘。"
            "约 2.5 Ga 前后沉积记录中出现氧气「微涌」，说明蓝细菌已在局部产氧。全球大气仍未彻底氧化，"
            "但甲烷温室开始动摇，有氧与缺氧生境的镶嵌更明显。厌氧微生物仍占多数生态位，却已面临"
            "氧化胁迫的前奏。对演化叙事而言，这是大氧化事件扣下扳机的纪元：下一纪游离氧将真正改写"
            "海洋与大气化学，避难所逻辑将成为厌氧谱系的生存关键。陆地依旧无绿色植被。"
        ),
        "en": (
            "The Neoarchean (≈2800–2500 Ma) is a cratonization peak: larger, more stable landmasses "
            "and remade continental margins. Oxygen “whiffs” near 2.5 Ga show cyanobacteria already "
            "making oxygen locally. Global air was not yet oxidized, but the methane greenhouse "
            "began to fray and oxic–anoxic mosaics sharpened. Anaerobes still held most niches, yet "
            "faced the overture of oxidative stress. Narratively, the GOE trigger is cocked—free "
            "oxygen remakes ocean and atmosphere next, and refuges become critical. Land still lacks "
            "green vegetation."
        ),
    },
    "siderian": {
        "zh": (
            "成铁纪（约 2500–2300 Ma）紧接大氧化开端。游离氧开始在海洋与大气中积累，海水中的溶解铁"
            "会被氧化沉淀。条带状铁建造从太古宙到约 2.4 Ga（年代待确认）已经很多，体积最大的一段约在 "
            "2.5–2.4 Ga（年代待确认），大氧化之后大体停歇；约 1.88 Ga（年代待确认）另有一波，其后基本消失，"
            "成冰纪雪球时期曾短暂再出现（年代待确认）。氧化还原锋面移动，"
            "改变铁、锰与营养输送；缺氧深水与有氧表层可能分层并存。对厌氧世界，氧气已是剧变与毒药："
            "许多谱系被迫退入深水、沉积物或缺氧盆地等避难所。请记住此后氧不是单调上升，而是长期波动。"
            "陆地仍无绿色植被；陆源铁输入与海洋沉淀形成耦合。故事中的「氧气是毒药」正发生在这一阶段。"
        ),
        "en": (
            "The Siderian (≈2500–2300 Ma) follows Great Oxidation onset. Free oxygen begins to "
            "accumulate, and dissolved marine iron can oxidize and settle. Banded iron formations "
            "were already abundant from the Archean to about 2.4 Ga (age unconfirmed), with the "
            "largest volume near 2.5–2.4 Ga (age unconfirmed). They largely pause after the Great "
            "Oxidation, pulse again near 1.88 Ga (age unconfirmed), then mostly disappear, with a "
            "brief return in Cryogenian snowball times (age unconfirmed). Redox fronts remake iron, "
            "manganese, and nutrients; "
            "anoxic deep water may coexist with oxic surface layers. For anaerobes, oxygen is "
            "upheaval and poison: many lineages retreat into deep water, sediments, or anoxic "
            "basins. Oxygen will keep oscillating, not climb one-way. Land still lacks green "
            "plants. The story beat “oxygen as poison” lives here."
        ),
    },
    "rhyacian": {
        "zh": (
            "层侵纪（约 2300–2050 Ma）跨越大氧化核心时段附近。氧分压可能多次起伏，并与休伦大冰期等"
            "气候事件耦合（细节待确认）：冰期降低海平面、收缩陆架生态位，冰退后营养脉冲可能刺激生产力。"
            "氧化还原分层加剧，有氧微环境镶入海洋化学。微生物仍统治地球，但「无氧默认」正在被打破——"
            "氧成为必须面对的环境因子。陆地上冰川侵蚀与冰碛改变地貌，仍无维管植物。早期真核线索稀疏。"
            "能在氧化还原波动中存活的谱系被优先筛选，为后文更复杂的细胞生命铺路。"
        ),
        "en": (
            "The Rhyacian (≈2300–2050 Ma) sits near the GOE core. Oxygen levels may oscillate and "
            "couple to Huronian glaciations (details uncertain): ice lowers seas and shrinks shelf "
            "niches; post-glacial nutrient pulses may boost productivity. Redox stratification "
            "intensifies; oxic micro-niches enter ocean chemistry. Microbes still rule, but "
            "anoxic-by-default is breaking—oxygen becomes a lasting environmental factor. Glacial "
            "erosion remakes barren land; early eukaryotic signals stay sparse. Lineages that "
            "survive redox swings are preferentially filtered."
        ),
    },
    "orosirian": {
        "zh": (
            "造山纪（约 2050–1800 Ma）之名来自活跃的造山与大陆增厚：陆块拼合、地壳变厚，浅海与陆源"
            "沉积格局重组。造山带侵蚀把碎屑与营养送入陆架，改变浊度与沉积速率。氧已存在但水平仍低，"
            "大气远非现代；紫外与氧化还原仍是生命分布的强约束。生命依旧以微生物与早期真核线索为主，"
            "宏观动物尚未登场，演化主场在微观尺度缓慢推进。山地、冲积扇与干旱内陆可能并存（景观细节"
            "待确认），但没有森林涵养水源或固土。这是构造喧哗、生物仍「低声」的纪元。"
        ),
        "en": (
            "The Orosirian (≈2050–1800 Ma) is named for orogeny: continents thicken and assemble, "
            "remaking shelves and clastic systems. Erosion delivers debris and nutrients seaward. "
            "Oxygen exists but stays low; UV and redox still constrain life. Biotas remain microbial "
            "with early eukaryotic hints—no macroscopic animals yet. Mountains, fans, and arid "
            "interiors may coexist (landscape details uncertain), but without forests to hold soil "
            "or water. A loud tectonic age with a still-quiet biosphere."
        ),
    },
    "statherian": {
        "zh": (
            "固结纪（约 1800–1600 Ma）更像稳定下来的过渡：克拉通盖层沉积增多，大陆更连贯，台地"
            "碳酸盐与碎屑沉积记录「安静」的滨岸进退。真核生物的早期化石与分子线索开始变得重要，但"
            "记录仍稀疏。漫长的中元古代「无聊十亿年」即将拉开——表面平静的十亿年里，复杂生命在暗处"
            "积累条件。低氧、相对温和的气候缺少寒武式爆发的喧哗，却可能抑制大型活动动物的出现。"
            "微生物席与藻类线索仍是可见的生态主角；后生动物扰动构造几乎阙如。请把无聊读成巩固。"
        ),
        "en": (
            "The Statherian (≈1800–1600 Ma) is a settling interval: more platform cover, more "
            "coherent continents, quiet shoreline advances and retreats in carbonates and clastics. "
            "Early eukaryotic fossils and molecular clues matter more, yet stay sparse. The long "
            "Mesoproterozoic boring billion begins—complexity accumulates offstage under mild, "
            "low-oxygen climates that lack Cambrian drama and may suppress large active animals. "
            "Mats and algal clues remain the visible leads; metazoan bioturbation is nearly absent. "
            "Read boredom as consolidation."
        ),
    },
    "calymmian": {
        "zh": (
            "盖层纪（约 1600–1400 Ma）浅海盖层广布，阳光透亮的陆架成为微生物席与早期真核实验场。"
            "透光带广阔，初级生产以微生物与藻类为主；席状群落改变局部化学与沉积，却缺少后生动物"
            "扰动。化石仍少，细胞结构复杂度在暗中积累。陆地依旧是岩石荒漠，降雨直接冲刷入海；"
            "没有森林或土壤生物群。低氧温室下气候波动幅度相对显生宙偏小。大陆缓慢漂移，为后文"
            "罗迪尼亚拼合积蓄构造背景。生命在巩固而非喧哗——这是「无聊十亿年」前半段的典型面貌。"
        ),
        "en": (
            "The Calymmian (≈1600–1400 Ma) has widespread shallow covers: sunlit shelves host mats "
            "and early eukaryotic experiments. Primary production is microbial and algal; mats "
            "remake chemistry and sediments without metazoan bioturbation. Fossils stay scarce "
            "while cell complexity quietly builds. Land is rocky desert—rain washes straight to "
            "sea—with no forests or soil biotas. A low-oxygen greenhouse with milder swings than "
            "the Phanerozoic. Slow continental drift tees up Rodinia. Life consolidates rather "
            "than shouts—classic early boring-billion mood."
        ),
    },
    "ectasian": {
        "zh": (
            "延展纪（约 1400–1200 Ma）延续稳定台地与缓慢的微生物—藻类世界。没有寒武式爆发，却有"
            "持久的生态工程：席状群落长期改造潮坪与浅海沉积界面，留下层纹与微环境化学梯度。"
            "多样性在谱系树上可能悄悄增加，生态功能群却看起来差不多——这是「无聊」的视觉欺骗。"
            "陆地荒芜，缺少生物固土与根系工程；地貌演化缓慢。低氧、相对稳定的大气缺少大氧化或"
            "雪球那种断崖式切换。请记住：生态工程比物种爆发更早改写地球表面，巩固期本身就是故事。"
        ),
        "en": (
            "The Ectasian (≈1400–1200 Ma) continues stable platforms and a slow microbial–algal "
            "world. No Cambrian bang, but persistent engineering: mats remake tidal flats and "
            "shelf interfaces with laminae and chemical micro-gradients. Diversity may rise on "
            "the tree while functional guilds look alike—the visual trick of “boredom.” Land is "
            "barren without root engineering; landscapes change slowly. Low, stable oxygen lacks "
            "GOE- or Snowball-style cliffs. Ecological engineering precedes explosions; "
            "consolidation is itself the story."
        ),
    },
    "stenian": {
        "zh": (
            "狭带纪（约 1200–1000 Ma）出现狭长造山带，罗迪尼亚超大陆拼合进入高潮语境（细节待确认）。"
            "陆地面积扩大，造山带提供新鲜风化表面，营养脉冲进入边缘海；洋盆连通性与沿岸上升流格局"
            "重组。绿色植物尚未登陆，海洋仍是主舞台。低氧背景未变，但构造活跃使局部环境更异质。"
            "藻类与微生物主导；真核多样性蓄势，宏观动物革命仍需等待氧与生态位条件。超大陆的聚散"
            "将在后文直接牵动成冰纪冰期与真核—动物辐射的节奏——这一纪是构造伏笔。"
        ),
        "en": (
            "The Stenian (≈1200–1000 Ma) features narrow orogens marking Rodinia assembly (details "
            "uncertain). Land area grows; fresh orogenic surfaces weather into nutrient pulses for "
            "margins; basin connectivity and upwelling reorganize. Green plants have not colonized; "
            "oceans remain the stage. Background oxygen stays low, but tectonics increase local "
            "heterogeneity. Algae and microbes dominate; eukaryotic diversity builds while "
            "macro-animals wait on oxygen and niche conditions. Supercontinent cycles will later "
            "tug Cryogenian ice and eukaryotic–animal radiations—this age plants the tectonic fuse."
        ),
    },
    "tonian": {
        "zh": (
            "拉伸纪（约 1000–720 Ma）：罗迪尼亚开始裂解，裂谷与新洋盆改变洋流与营养输送。"
            "裂谷边缘可能出现局限盆地，氧化还原条件更易波动；藻类与早期复杂生命线索增多，"
            "真核多样性上升前夜。成冰纪的极端冰室尚未到来，但这是雪球前最后的相对温和篇章之一——"
            "温室气体与风化暂时平衡。陆地上断层崖、盆地与火山活动塑造荒芜景观，仍无森林。"
            "宏体动物尚未主导。构造撕裂正在为气候极端化与冰期后辐射铺路：下一纪，海冰可能逼近赤道。"
        ),
        "en": (
            "The Tonian (≈1000–720 Ma): Rodinia breaks up; rifts and new basins remake currents "
            "and nutrients. Restricted rift basins may swing redox; algal and early complex-life "
            "clues rise on the eve of eukaryotic diversification. Extreme Cryogenian icehouses "
            "are still ahead, but this milder chapter already tees them up—greenhouse gases and "
            "weathering in temporary balance. Fault scarps, basins, and volcanism shape barren "
            "land without forests. Macro-animals are not yet dominant. Tectonic tearing paves "
            "climatic extremes and post-glacial radiation: next, sea ice may reach low latitudes."
        ),
    },
    "cryogenian": {
        "zh": (
            "成冰纪（约 720–635 Ma）以雪球地球假说闻名：斯特蒂安、马里诺等冰期可能使海冰逼近赤道"
            "（全球冰封的完整程度仍有争议）。冰封限制光照与气体交换，初级生产力崩溃式下降；生命被"
            "挤进冰间水道、赤道暖池、冰下水体等避难所。大陆上广布冰盖或冷荒漠，风化与碳循环被打断；"
            "火山二氧化碳可能在冰盖下缓慢积累，直到温室突破引发快速回暖——盖帽碳酸盐岩记录这一反弹。"
            "幸存者多为微生物与早期真核/藻类线索；宏体动物尚未主导。极端筛选会重塑冰期后的演化路径："
            "下一纪，软躯体宏体生物群将铺满浅海与潮坪。球体贴图取 Scotese 约 600 Ma 近似，非精确雪球重建。"
        ),
        "en": (
            "The Cryogenian (≈720–635 Ma) is the Snowball Earth interval: Sturtian and Marinoan "
            "ice may have reached low latitudes (how complete remains debated). Ice limits light "
            "and gas exchange; productivity collapses; life squeezes into leads, equatorial warm "
            "pools, and sub-ice waters. Continents host ice sheets or cold deserts; weathering "
            "and carbon cycles stall. Volcanic CO₂ may build under ice until greenhouse breakthrough "
            "triggers rapid thaw—cap carbonates record the rebound. Survivors are mostly microbes "
            "and early eukaryotic/algal lineages. Extreme filters reshape post-glacial paths: next, "
            "soft-bodied macroscopic biotas carpet shelves. Globe uses ≈600 Ma Scotese as proxy, "
            "not a precise snowball reconstruction."
        ),
    },
    "ediacaran": {
        "zh": (
            "埃迪卡拉纪（约 635–538.8 Ma）是冰期之后的宏体生命前夜。盘状、叶状、袋状等软躯体生物"
            "铺满浅海与潮坪，形成奇特生物群；它们多数难归入现生动物门类，却清楚预告「可见的动物世界」。"
            "潮坪与浅海成为舞台，沉积物表面开始出现更复杂的痕迹化石；氧水平相对抬升（具体轨迹待确认）"
            "为更大体积提供可能。陆地仍无维管植物森林，海岸以席、潮坪与沉积地貌为主。"
            "气候从冰期极端转向更宜居的过渡态。下一纪寒武纪，硬壳、眼睛与主动捕食将改写生态规则——"
            "埃迪卡拉是革命前的彩排，不是终章。"
        ),
        "en": (
            "The Ediacaran (≈635–538.8 Ma) is the macroscopic prelude after ice. Soft-bodied discs, "
            "fronds, and bags carpet shelves and tidal flats in the Ediacaran biota—many resist "
            "modern phylum labels yet foreshadow a visible animal world. Trace fossils grow more "
            "complex; relatively higher oxygen (trajectory uncertain) may enable larger bodies. "
            "Land still lacks vascular forests; coasts are mats, flats, and sedimentary landforms. "
            "Climate shifts from glacial extremes toward a more habitable transition. Next, "
            "Cambrian shells, eyes, and predation rewrite the rules—the Ediacaran is rehearsal, "
            "not finale."
        ),
    },
    "cambrian": {
        "zh": (
            "寒武纪（约 538.8–485.4 Ma）常称寒武爆发：动物门类在较短地质时间内大规模辐射。"
            "三叶虫、奇虾类、海绵、腕足与各类带壳生物占据浅海；布尔吉斯页岩式特异埋藏保存了软躯体细节。"
            "眼睛、壳体与捕食迫使猎物演化防御与逃逸，食物网层级加深；掘穴扰动沉积，结束了漫长的"
            "「席状世界」默认态。生命几乎全在海洋，陆地仍几乎无维管植物覆盖。氧水平足以支持宏体动物"
            "代谢（细节待确认），气候整体偏暖。这是可见动物世界真正开幕的一幕，也是网状小说「寒武枢纽」"
            "的科学背景板——选线将从这里进入不同动物门类的演化故事。"
        ),
        "en": (
            "The Cambrian (≈538.8–485.4 Ma) hosts the so-called explosion: animal phyla radiate "
            "in a short span. Trilobites, anomalocaridids, sponges, brachiopods, and shelly taxa "
            "fill shelves; Burgess-type lagerstätten preserve soft parts. Eyes, shells, and "
            "predation deepen food webs; bioturbation ends the long mat-world default. Life is "
            "still almost wholly marine; land nearly lacks vascular plants. Oxygen supports "
            "macroscopic metabolism (details uncertain); climates are generally warm. The visible "
            "animal world opens—and the story’s Cambrian hub takes its scientific backdrop here."
        ),
    },
    "ordovician": {
        "zh": (
            "奥陶纪（约 485.4–443.8 Ma）海洋生物多样性冲上显生宙早期高峰：腕足、珊瑚礁、鹦鹉螺类、"
            "笔石与三叶虫等共同织成复杂食物网；礁与游泳捕食者推高营养级。广海与陆架生产力支撑"
            "多层次生态。陆地仍几乎无维管植物覆盖。末期冈瓦纳南极冰盖扩张，触发赫南特冰期两幕式"
            "大灭绝——降温、海平面下降与缺氧事件重创浅海，这是显生宙第一次全球级清场。"
            "幸存者将进入志留纪的复苏海；登陆序章也在远处响起。滑轨上的红菱形标记这场灭绝边界。"
        ),
        "en": (
            "The Ordovician (≈485.4–443.8 Ma) peaks early Phanerozoic marine diversity: "
            "brachiopods, reefs, nautiloids, graptolites, and trilobites weave complex webs; "
            "reefs and nektonic predators raise trophic levels. Land remains nearly bare of "
            "vascular plants. End-Ordovician Gondwanan ice triggers the Hirnantian double-pulse "
            "extinction—cooling, sea-level fall, and anoxia devastate shelves, the first "
            "Phanerozoic global wipe. Survivors rebuild in the Silurian; land’s overture nears. "
            "Red diamonds on the scrub mark this boundary."
        ),
    },
    "silurian": {
        "zh": (
            "志留纪（约 443.8–419.2 Ma）是复苏与登陆序章。海洋生态系统回暖重建，珊瑚礁再次扩张，"
            "腕足、珊瑚与鱼类谱系重新占位。早期维管植物与节肢动物开始染绿滨海带：潮上带不再空白，"
            "虽然真正的森林时代仍在泥盆纪前方。冰期后气候相对温和，海事宜礁、陆事宜定殖。"
            "若寒武与奥陶是海中动物的时代，志留纪第一次让你闻到陆地变绿的味道——海陆两条线同时推进："
            "海里修食物网，岸边试绿色。这对开放世界叙事意味着：可选的「征服陆地」支线开始有科学土壤。"
        ),
        "en": (
            "The Silurian (≈443.8–419.2 Ma) is recovery and land’s overture. Seas rebuild; reefs "
            "expand; brachiopods, corals, and fishes reclaim niches. Early vascular plants and "
            "arthropods green the coasts—the supratidal zone is no longer blank, though true "
            "forests await the Devonian. Post-glacial climates are relatively mild. If "
            "Cambrian–Ordovician were animal seas, Silurian first smells of greening shores: "
            "repair food webs at sea, test green on land. For the open-world story, the "
            "terrestrial fork now has scientific soil."
        ),
    },
    "devonian": {
        "zh": (
            "泥盆纪（约 419.2–358.9 Ma）常称鱼类时代：盾皮鱼、硬骨鱼辐射，几乎占满水层生态位；"
            "四足动物祖先在浅水湿地与冲积平原试探登陆。陆地森林扩张，根系与土壤出现，河流泥沙动态"
            "被生物改写；加速风化可能压低二氧化碳（机制待确认），气候反馈开始带上「生物引擎」。"
            "晚期多幕式灭绝打击礁与浅海，生态位被清空再分配。石炭纪巨型煤沼与高氧世界已在前方；"
            "羊膜卵的演化也在酝酿。这是水陆规则同时改写的纪元——故事若走四足/登陆线，泥盆是关键枢纽。"
        ),
        "en": (
            "The Devonian (≈419.2–358.9 Ma), Age of Fishes: placoderms and osteichthyans radiate "
            "through the water column; tetrapod ancestors test wetlands and floodplains. Forests "
            "expand; roots and soils appear; rivers are biologically rewritten. Accelerated "
            "weathering may draw down CO₂ (mechanism uncertain)—climate gains a biotic engine. "
            "Late multi-pulse extinctions hit reefs and shelves. Carboniferous coal swamps and "
            "high oxygen await; amniote eggs are brewing. Land and sea rewrite the rules "
            "together—a hub age for tetrapod/land storylines."
        ),
    },
    "carboniferous": {
        "zh": (
            "石炭纪（约 358.9–298.9 Ma）热带煤沼泽广布：鳞木等石松乔木与蕨类堆积巨量有机碳，"
            "把大气碳埋进地层。模型暗示大气氧或升至远高于现代，为巨型昆虫与活跃节肢动物提供背景"
            "（数值为近似）。暖水陆架与三角洲煤系共存；冈瓦纳南部有冰盖，全球同时存在湿热赤道与"
            "高纬冰室。羊膜动物出现，真正摆脱产卵必依开放水体——陆地脊椎动物辐射加速。"
            "二叠纪干旱泛大陆与大灭绝已在前方。煤沼泽是巨型碳汇，也是「高氧巨虫」想象的科学底座。"
        ),
        "en": (
            "The Carboniferous (≈358.9–298.9 Ma) is the age of tropical coal swamps: arborescent "
            "lycopsids and ferns bury vast organic carbon. Models suggest oxygen may far exceed "
            "modern levels—context for giant insects (approximate values). Warm shelves coexist "
            "with deltaic coal measures; southern Gondwana ice means humid tropics and high-latitude "
            "icehouse at once. Amniotes appear, freeing eggs from open water. Pangean aridity and "
            "mass dying await in the Permian. Coal swamps are giant carbon sinks and the scientific "
            "base for “high-O₂ giant arthropod” imagery."
        ),
    },
    "permian": {
        "zh": (
            "二叠纪（约 298.9–251.9 Ma）泛大陆聚合，内陆干旱加强，煤沼退缩，沙漠与红层景观更常见。"
            "浅海面积缩小，使海洋物种更易受全球扰动冲击。脊椎动物中兽孔类等谱系更迭，植物面貌转向"
            "耐旱类型；穴居与耐旱策略更重要。末期大灭绝之王（约 252 Ma）清空约八成以上海洋种，"
            "陆地亦遭重创——火山活动、升温、缺氧与化学扰动可能叠加（机制细节仍有争论）。"
            "三叠纪将在废墟上重新发明生态。滑轨红菱形标记这场「大灭绝之王」；灰色树色不是灭绝支系，"
            "而是现存谱系的祖先骨架。"
        ),
        "en": (
            "The Permian (≈298.9–251.9 Ma): Pangea assembles, interiors aridify, coal swamps "
            "retreat, redbeds and deserts spread. Shrinking epicontinental seas leave marine "
            "species exposed to global shocks. Synapsid lineages shuffle; floras turn "
            "drought-tolerant. The end-Permian Great Dying (~252 Ma) clears most marine species "
            "and devastates land—volcanism, warming, anoxia, and chemistry may stack (mechanisms "
            "debated). Triassic ecology must be reinvented from ruins. Red scrub diamonds mark "
            "this event; muted tree colours are ancestral stems of living tips, not extinct clades."
        ),
    },
    "triassic": {
        "zh": (
            "三叠纪（约 251.9–201.4 Ma）开局于大灭绝之后：生态系统从稀疏到重新复杂，海洋逐渐填满"
            "新的软体动物、鱼类与爬行类；陆地上早期恐龙与其他主龙类开始辐射。泛大陆仍连，气候炎热"
            "且季节性强（细节待确认），干旱到半干旱陆地为主，冲积平原与干谷是典型舞台。"
            "植被逐渐恢复。末期又一场灭绝清空生态位，为侏罗纪恐龙霸权让路——中生代真正的恐龙盛世"
            "即将到来。三叠纪是「废墟重建 + 新主角试镜」的纪元：谁能在炎热泛大陆站稳，谁就进入下一幕。"
        ),
        "en": (
            "The Triassic (≈251.9–201.4 Ma) opens after mass dying: ecosystems rebuild from sparse "
            "to complex; seas refill with new molluscs, fishes, and reptiles; early dinosaurs and "
            "other archosaurs radiate on land. Pangea still joined; climate hot and seasonal "
            "(details uncertain); arid to semi-arid floodplains and dry valleys dominate. Vegetation "
            "gradually recovers. Another end-Triassic extinction clears space for Jurassic dinosaur "
            "dominance. An age of ruin-rebuild and casting calls for Mesozoic leads."
        ),
    },
    "jurassic": {
        "zh": (
            "侏罗纪（约 201.4–145.0 Ma）是公众印象中恐龙世界最经典的中生代中段：温室、浅海广布，"
            "针叶、苏铁、银杏与蕨类构成陆地植被，蜥脚类等恐龙繁盛，需要广阔的初级生产力与迁徙空间；"
            "翼龙掠过天空，鸟类祖先出现。洋中脊扩张改变洋盆与环流；海生爬行类与多样鱼类占据水体。"
            "高二氧化碳维持温室，极地多无巨冰。被子植物尚未全面占优。白垩纪的开花植物革命与更高海平面"
            "仍在前方——侏罗纪是「经典恐龙画卷」本身。"
        ),
        "en": (
            "The Jurassic (≈201.4–145.0 Ma) is the classic mid-Mesozoic dinosaur tableau: greenhouse "
            "seas; conifer–cycad–ginkgo–fern floras; thriving sauropods needing vast primary "
            "production and range; pterosaurs aloft; early birds. Seafloor spreading remakes basins "
            "and currents; marine reptiles and fishes fill the water column. High CO₂, little polar "
            "ice. Angiosperms are not yet dominant. Cretaceous flowers and higher seas still ahead—"
            "the Jurassic is the iconic dinosaur canvas itself."
        ),
    },
    "cretaceous": {
        "zh": (
            "白垩纪（约 145.0–66.0 Ma）被子植物崛起并在晚期占优，传粉昆虫协同繁盛，花粉、果实与"
            "昆虫共同改写陆地食物网底层。恐龙高度分化，鸟类支系继续试验飞行与生态位；高海平面淹没"
            "大陆边缘，温暖浅海与浮游生物繁荣，海洋爬行动物与多样鱼类占据水体。整体高二氧化碳温室，"
            "极地多无巨冰。末期小行星撞击叠加火山背景，白垩纪末灭绝终结非鸟恐龙时代，食物链在短时间内"
            "崩溃——哺乳动物与鸟类的空位竞赛正式开赛。球体贴图取纪中段附近 Scotese 年龄，长纪会有"
            "数千万年偏差，属政策取舍。"
        ),
        "en": (
            "The Cretaceous (≈145.0–66.0 Ma): angiosperms rise to Late Cretaceous dominance with "
            "pollinating insects, rewriting terrestrial food-web bases via pollen, fruit, and "
            "insects. Dinosaurs diversify; bird lineages keep testing flight. High seas flood "
            "margins; warm shelves and plankton thrive; marine reptiles and fishes fill the seas. "
            "High-CO₂ greenhouse, little polar ice. An end-Cretaceous impact plus volcanism ends "
            "non-avian dinosaurs and collapses food webs—the vacancy race for mammals and birds "
            "begins. Globe textures use mid-period Scotese ages; long periods carry tens-of-Ma skew "
            "by policy."
        ),
    },
    "paleogene": {
        "zh": (
            "古近纪（约 66.0–23.03 Ma）：恐龙退场后，哺乳动物与鸟类迅速占据空出的生态位；灵长类祖先"
            "在树冠与林缘出现，树冠成为三维舞台。始新世极暖之后长期变冷，南极开始发育冰盖（节点细节"
            "待确认），气候带向赤道收缩；森林世界逐渐让出空间给更凉爽、更开阔的新生代景观。"
            "洋流随大陆配置重组，影响全球热量与营养输送。草原时代的种子已经埋下。对故事线而言，"
            "这是「K–Pg 幸存者 → 哺乳辐射 → 灵长」枢纽的地球背景：空位、降温与林缘共同塑造新主角。"
        ),
        "en": (
            "The Paleogene (≈66.0–23.03 Ma): after dinosaurs, mammals and birds fill vacated niches; "
            "primate ancestors appear in canopy and forest edge. After early Eocene warmth, long "
            "cooling begins and Antarctic ice grows (nodes uncertain); climate belts contract "
            "equatorward; forests yield cooler, more open landscapes. Currents reorganize with "
            "continents. Seeds of the grassland age are sown. For storylines, this is the Earth "
            "backdrop of K–Pg survivors → mammal radiation → primates: vacancy, cooling, and "
            "forest edges cast new leads."
        ),
    },
    "neogene": {
        "zh": (
            "新近纪（约 23.03–2.58 Ma）草原与开阔生境扩张，有蹄类、食肉类与早期人科在稀树草原与"
            "疏林镶嵌中演化。牙齿、消化与奔跑能力随食性改变共同演化；季风与季节性降水塑造开阔生境。"
            "大陆接近现代排布，洋流重组助推变冷，接近现代的上升流系统支持高生产力沿岸生态。"
            "冰室加强，气候变率加大，选择更灵活的行为与迁徙。第四纪冰期旋回的舞台已经搭好；"
            "人科在非洲镶嵌景观中出现两足与工具使用的前奏——地质时间即将变成考古时间。"
        ),
        "en": (
            "The Neogene (≈23.03–2.58 Ma): grasslands and open habitats expand; ungulates, "
            "carnivorans, and early hominins evolve in woodland–savanna mosaics. Teeth, guts, and "
            "running evolve with diet; monsoons and seasonal rains shape openness. Continents are "
            "near-modern; currents reinforce cooling; upwelling supports productive coasts. "
            "Icehouse intensifies; climate variability favors flexible behavior and migration. "
            "The Quaternary glacial stage is set; bipedalism and tools overture in African "
            "mosaics—geological time is about to become archaeological time."
        ),
    },
    "quaternary": {
        "zh": (
            "第四纪（约 2.58 Ma 至今）以冰期与间冰期旋回定义近今地球：冰盖进退改写海平面、河流与"
            "生物分布；陆架暴露与淹没反复改写海岸生态与人类迁徙通道。冰缘、苔原、温带与热带带状迁移；"
            "黄土、冰碛与河谷记录节奏。现代人在此扩散，农业与城市化在间冰期加速改写植被与地表。"
            "轨道周期驱动冰期旋回；工业时代温室气体叠加其上，正把气候推出全新世默认态。"
            "人类世命名仍有争议，但人类作为地质营力已清晰可见。你脚下的稳定感，只是间冰期的短暂窗口——"
            "气候变化从未真正离开舞台。"
        ),
        "en": (
            "The Quaternary (≈2.58 Ma–present) is defined by glacial–interglacial cycles: ice "
            "advances rewrite seas, rivers, and ranges; shelves expose and flood, remaking coasts "
            "and migration corridors. Ice-margin, tundra, temperate, and tropical belts migrate; "
            "loess, till, and valleys record the beat. Modern humans spread; agriculture and cities "
            "accelerate surface change in the interglacial. Orbital cycles drive ice ages; "
            "industrial greenhouse gases push beyond Holocene defaults. Anthropocene naming is "
            "contested, but humans as a geological force are clear. Today’s calm is a brief "
            "interglacial window—climate change never left the stage."
        ),
    },
}


def main() -> None:
    eco_path = HERE / "period_ecology.json"
    data = json.loads(eco_path.read_text(encoding="utf-8"))
    periods = data["periods"]
    missing = [pid for pid in periods if pid not in DETAILS]
    if missing:
        raise SystemExit(f"missing details for: {missing}")
    extra = [pid for pid in DETAILS if pid not in periods]
    if extra:
        raise SystemExit(f"orphan details: {extra}")

    for pid, d in DETAILS.items():
        zh, en = d["zh"].strip(), d["en"].strip()
        if len(zh) < 280:
            raise SystemExit(f"{pid} detail_zh too short: {len(zh)}")
        if len(en) < 300:
            raise SystemExit(f"{pid} detail_en too short: {len(en)}")
        periods[pid]["detail_zh"] = zh
        periods[pid]["detail_en"] = en

    data["meta"] = {
        **data.get("meta", {}),
        "version": "2.0.0",
        "updated": "2026-07-23",
        "note": "detail_zh/en = multi-paragraph era descriptions (≥280 ZH); summary/fields remain short hooks",
    }
    eco_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    zs = [len(periods[p]["detail_zh"]) for p in periods]
    print(f"wrote details for {len(periods)} periods; zh avg={sum(zs)//len(zs)} min={min(zs)} max={max(zs)}")

    # regenerate earth_state
    import gen_earth_state

    gen_earth_state.main()


if __name__ == "__main__":
    main()
