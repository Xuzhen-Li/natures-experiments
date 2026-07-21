#!/usr/bin/env python3
"""Attach researched bilingual blurbs to periods + family+ taxa; patch pack.

Sources live in prompts/researched-prompts.json (written by this script if missing,
then re-read). Uncertain lines keep [待确认].
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # data/
PACK_JSON = ROOT / "network-pack.json"
PACK_JS = ROOT / "network-pack.js"
PROMPTS = ROOT / "art" / "prompts" / "researched-prompts.json"

import sys as _sys
_sys.path.insert(0, str(ROOT))
from art.motifs_emblem import emblem_kind as _emblem_kind  # noqa: E402

FAMILY_UP = {
    "ancestor", "domain", "kingdom", "phylum", "subphylum", "superphylum",
    "class", "subclass", "order", "suborder", "infraorder", "parvorder",
    "family", "superfamily", "subfamily", "division", "supergroup", "clade",
    "grade", "tribe",
}

# Feature intro per emblem silhouette (see art/motifs_emblem.emblem_kind).
# Group-level diagnostic traits (domain common knowledge, stated generally —
# not attributed to any single paper). Composed as "{label}（{rank}）：{trait}".
KIND_INTRO = {
    # mammals
    "cat": ("肉食性哺乳动物，可伸缩利爪、短吻强咬合、立体视觉的伏击捕食者。",
            "Carnivoran hunters with retractable claws, short powerful jaws, forward-facing eyes."),
    "dog": ("犬型食肉动物，长吻、善奔跑追逐、多为群居社会性捕食者。",
            "Dog-like carnivorans: long snout, cursorial runners, often social pack hunters."),
    "bear": ("体型粗壮的食肉目，跖行、杂食、力量型而非速度型。",
             "Bulky plantigrade carnivorans; omnivorous, powerful rather than fast."),
    "horse": ("奇蹄类，单趾承重、长腿善奔、以草料为食的大型植食动物。",
              "Odd-toed ungulates bearing weight on one toe; long-legged grazers."),
    "elephant": ("长鼻类，灵活长鼻、獠牙、柱状四肢支撑巨大体重。",
                 "Proboscideans with a muscular trunk, tusks, and pillar-like limbs."),
    "bovid": ("偶蹄类反刍动物，多具不分叉的洞角、复胃发酵消化。",
              "Even-toed ruminants, typically with unbranched horns and multi-chambered stomachs."),
    "deer": ("偶蹄类反刍动物，雄性多具周期性脱换的分叉鹿角。",
             "Ruminant artiodactyls; males usually grow branched, shed-and-regrown antlers."),
    "whale": ("完全水生的哺乳动物，流线体、鳍状肢与水平尾鳍，肺呼吸。",
              "Fully aquatic mammals: streamlined body, flippers, horizontal tail fluke, air-breathing."),
    "bat": ("唯一真正飞行的哺乳动物，前肢演化为翼膜，多具回声定位。",
            "The only truly flying mammals; forelimbs form wing membranes, often echolocating."),
    "rodent": ("啮齿类，一对持续生长的门齿，是最繁盛的哺乳动物类群。",
               "Rodents: ever-growing incisors; the most species-rich mammal group."),
    "rabbit": ("兔形类，长耳、强健后腿善跳，重摄食（食粪）以消化纤维。",
               "Lagomorphs: long ears, strong hind legs for leaping, re-ingest food to digest fibre."),
    "kangaroo": ("有袋类，育儿袋育幼，强大后腿与长尾适应跳跃移动。",
                 "Marsupials with a pouch; powerful hind legs and long tail for hopping."),
    "seal": ("水生哺乳动物，鳍状肢、厚脂肪层保温，陆上繁殖。",
             "Aquatic mammals with flippers and insulating blubber; breed on land."),
    "primate": ("灵长类，抓握手足、指甲代爪、发达视觉与较大脑。",
                "Primates: grasping hands/feet, nails not claws, strong vision and large brains."),
    "monkey": ("类人猿灵长类，多树栖、社会性强，许多具抓握或平衡用长尾。",
               "Simian primates: often arboreal and social; many have long grasping/balancing tails."),
    "ape": ("人猿类，无尾、肩关节灵活、脑容量大、行为复杂。",
            "Apes: tailless, mobile shoulders, large brains, complex behaviour."),
    "sloth": ("树栖异关节类，动作极慢、钩爪倒挂、代谢低。",
              "Arboreal xenarthrans: very slow, hook-clawed hanging, low metabolism."),
    "anteater": ("食虫的异关节/鳞甲类，长吻与黏长舌取食蚁白蚁。",
                 "Insect-eating mammals with a long snout and sticky tongue for ants/termites."),
    "mammal": ("哺乳动物，具毛发与乳腺、多为恒温、多数胎生哺乳。",
               "Mammals: hair and mammary glands, usually endothermic, mostly live-bearing."),
    # birds
    "raptor": ("猛禽，钩喙利爪、敏锐视觉的昼行性掠食鸟类。",
               "Birds of prey: hooked beak, taloned feet, keen eyesight."),
    "owl": ("多为夜行猛禽，面盘聚声、正视大眼、无声飞行。",
            "Mostly nocturnal raptors: facial disc, forward eyes, silent flight."),
    "waterfowl": ("水禽，扁喙、蹼足、防水羽毛，多滤食或啄食。",
                  "Waterfowl: flat bill, webbed feet, waterproof plumage."),
    "penguin": ("不会飞的海洋鸟类，鳍状翅膀游泳、黑白反荫蔽、耐寒。",
                "Flightless seabirds: flipper-wings for swimming, countershaded, cold-adapted."),
    "parrot": ("鹦形类，钩状喙、对趾足抓握，许多能仿声。",
               "Parrots: hooked bill, zygodactyl grasping feet, many are vocal mimics."),
    "woodpecker": ("攀禽，凿状喙啄木、硬尾支撑、长舌取食树皮下昆虫。",
                   "Bark-climbers: chisel bill, stiff tail prop, long tongue for wood-boring insects."),
    "hummingbird": ("极小型鸟，长喙悬停取食花蜜，翅高频振动。",
                    "Tiny birds hovering at flowers with a long bill and rapid wingbeats."),
    "ratite": ("走禽，体大不能飞、胸骨无龙骨突、强健长腿善奔。",
               "Ratites: large flightless birds, keel-less sternum, strong running legs."),
    "flamingo": ("涉禽，长颈长腿、弯喙倒置滤食，群居。",
                 "Waders: long neck and legs, downturned filter-feeding bill, colonial."),
    "heron": ("涉禽，长颈长腿、匕首状喙，浅水伏击鱼虾。",
              "Waders: long neck and legs, dagger bill, ambush fish in shallows."),
    "bird": ("鸟类，羽毛、喙、前肢成翼、恒温产卵。",
             "Birds: feathers, beak, wing-forelimbs, endothermic, egg-laying."),
    # reptiles / amphibians
    "turtle": ("龟鳖类，背腹骨甲包裹躯体，无齿角质喙。",
               "Turtles: bony shell enclosing the body, toothless horny beak."),
    "croc": ("鳄类主龙，长吻利齿、背部骨板、半水生伏击者。",
             "Crocodilian archosaurs: long toothy snout, armoured back, semi-aquatic ambushers."),
    "snake": ("有鳞类，无肢细长身、可张大颌吞食、化学感知发达。",
              "Squamates: limbless elongate body, expandable jaws, strong chemosensing."),
    "lizard": ("有鳞类，四肢外展、多具长尾（部分可自截），鳞被覆体。",
               "Squamates: sprawling limbs, often a long (sometimes sheddable) tail, scaly skin."),
    "frog": ("无尾两栖类，后腿强健善跳、皮肤裸湿可辅助呼吸。",
             "Tail-less amphibians: strong jumping legs, moist permeable skin."),
    "salamander": ("有尾两栖类，长身长尾、四肢短小、皮肤湿润。",
                   "Tailed amphibians: elongate body and tail, small limbs, moist skin."),
    "dino": ("中生代主龙类恐龙，直立步态；鸟类为其现存后裔。",
             "Mesozoic archosaur dinosaurs with erect gait; birds are their living lineage."),
    # fish / early chordates
    "shark": ("软骨鱼，软骨骨骼、多鳃裂、盾鳞与强嗅觉的掠食者。",
              "Cartilaginous fishes: cartilage skeleton, gill slits, denticles, keen smell."),
    "coelacanth": ("肉鳍鱼，肉质叶状偶鳍，与四足动物近缘的‘活化石’谱系。",
                   "Lobe-finned fishes with fleshy paired fins; a lineage close to tetrapods."),
    "lamprey": ("无颌类，圆形吸盘口、软骨骨骼、无成对偶鳍。",
                "Jawless fishes: round sucker mouth, cartilage skeleton, no paired fins."),
    "fish": ("鱼类，鳃呼吸、鳍游泳、体被鳞、变温水生脊椎动物。",
             "Fishes: gill-breathing, fin-swimming, scaled, aquatic ectothermic vertebrates."),
    # arthropods
    "beetle": ("鞘翅目，前翅硬化为鞘翅护体，是物种最多的动物类群。",
               "Beetles: forewings hardened into protective elytra; the most species-rich group."),
    "butterfly": ("鳞翅目，鳞片翅、虹吸口器，完全变态（卵-幼-蛹-成）。",
                  "Lepidopterans: scaled wings, coiled proboscis, complete metamorphosis."),
    "ant": ("膜翅目社会性昆虫，分工品级、触角膝状、集群营巢。",
            "Eusocial hymenopterans: castes, elbowed antennae, colonial nesting."),
    "bee": ("膜翅目，两对膜翅、传粉取蜜，许多为社会性。",
            "Hymenopterans: two pairs of membranous wings, pollinators, often social."),
    "fly": ("双翅目，仅一对飞行翅、后翅退化为平衡棒。",
            "Dipterans: a single pair of flight wings; hindwings reduced to halteres."),
    "dragonfly": ("蜻蜓目，两对独立控制的长翅、巨复眼，空中猎手。",
                  "Odonates: two pairs of independently driven wings, huge eyes, aerial hunters."),
    "grasshopper": ("直翅目，发达后腿善跳、多能摩擦发声。",
                    "Orthopterans: enlarged jumping hind legs, many stridulate."),
    "mantis": ("螳螂目，捕捉式前足、可转头，伏击性捕食昆虫。",
               "Mantises: raptorial forelegs, mobile head, ambush predators."),
    "roach": ("蜚蠊类（含白蚁），扁平体、长触角、适应力强。",
              "Roaches (incl. termites): flattened body, long antennae, hardy generalists."),
    "cicada": ("半翅类，刺吸式口器取食植物汁液（如蝉、蚜、蝽）。",
               "Hemipterans: piercing-sucking mouthparts feeding on plant fluids."),
    "spider": ("螯肢类，八足、螯肢与纺器，多为捕食性。",
               "Chelicerates: eight legs, fangs and spinnerets, mostly predatory."),
    "scorpion": ("螯肢类，钳状触肢与末端毒刺弯尾。",
                 "Chelicerates with pincer pedipalps and a stinging curled tail."),
    "crab": ("十足甲壳类，硬外骨骼、螯足、多横向爬行。",
             "Decapod crustaceans: hard exoskeleton, claws, often sideways walkers."),
    "shrimp": ("甲壳类，分节体、多对附肢，善游或底栖。",
               "Crustaceans: segmented body, many appendages, swimming or benthic."),
    "centipede": ("唇足类，每体节一对足、头具毒颚，捕食性。",
                  "Centipedes: one leg pair per segment, venomous forcipules, predatory."),
    "millipede": ("倍足类，每体节两对足、圆柱体，多食腐。",
                  "Millipedes: two leg pairs per segment, cylindrical, mostly detritivores."),
    "trilobite": ("已灭绝的三叶节肢动物，钙化背甲分三纵叶。",
                  "Extinct trilobed arthropods with a mineralised three-lobed carapace."),
    "bug": ("节肢动物，外骨骼、分节身体与附肢，多样化极高。",
            "Arthropods: exoskeleton, segmented body and limbs, hugely diverse."),
    # molluscs
    "snail": ("腹足纲，多具螺旋单壳、肌肉足与齿舌。",
              "Gastropods: usually a coiled single shell, muscular foot, radula."),
    "clam": ("双壳纲，两枚铰合壳、滤食、多埋栖或附着。",
             "Bivalves: two hinged shells, filter feeders, burrowing or attached."),
    "octopus": ("头足纲，发达头眼、腕足环口、喷水推进，智力高。",
                "Cephalopods: large head/eyes, arms around the mouth, jet propulsion, smart."),
    "chiton": ("多板纲，背覆八片壳板、宽足吸附岩面刮食藻类。",
               "Chitons: eight shell plates, broad clinging foot grazing algae on rock."),
    # echinoderms
    "starfish": ("棘皮动物，五辐对称、水管系统与管足。",
                 "Echinoderms: five-fold radial symmetry, water-vascular system, tube feet."),
    "urchin": ("棘皮动物，球形骨壳密布可动棘刺，口面向下刮食。",
               "Echinoderms: globular test with movable spines, mouth-down grazers."),
    "crinoid": ("棘皮动物海百合，柄固着、羽状腕滤食悬浮颗粒。",
                "Crinoid echinoderms: stalked, feathery arms filter suspended particles."),
    "seacucumber": ("棘皮动物海参，柔软管状体、口周触手，沉积食性。",
                    "Sea cucumbers: soft tubular body, oral tentacles, deposit feeders."),
    # cnidaria / basal
    "jelly": ("刺胞动物，辐射对称、刺细胞捕食，水母型多漂浮。",
              "Cnidarians: radial symmetry, stinging cells; medusae drift and hunt."),
    "coral": ("刺胞动物珊瑚，群体水螅体分泌骨骼，造礁生境工程师。",
              "Coral cnidarians: colonial polyps secreting skeletons; reef-building engineers."),
    "anemone": ("刺胞动物，柱状体顶端触手冠、刺细胞捕食，多固着。",
                "Cnidarians: columnar body crowned with stinging tentacles; mostly sessile."),
    "sponge": ("多孔动物，无真组织，水沟系统滤食悬浮颗粒。",
               "Sponges: no true tissues; filter feeding through a canal system."),
    # worms
    "flatworm": ("扁形动物，背腹扁平、无体腔，含自由生活与寄生类。",
                 "Flatworms: dorsoventrally flat, acoelomate; free-living and parasitic forms."),
    "worm": ("蠕虫状无脊椎动物，细长柔软身体，生态多样。",
             "Worm-like invertebrates: elongate soft body, ecologically diverse."),
    "earthworm": ("环节动物，身体分节、体腔发达，多为掘穴或底栖。",
                  "Annelids: segmented body, well-developed coelom; burrowers or benthic."),
    "leech": ("环节动物蛭类，扁平、两端吸盘，多吸血或捕食。",
              "Leeches (annelids): flattened, suckers at both ends, blood-feeders or predators."),
    "tardigrade": ("缓步动物，八足微型、能隐生耐极端环境。",
                   "Tardigrades: eight-legged micro-animals surviving extremes via cryptobiosis."),
    # plants
    "moss": ("苔藓类，无维管束或简单、依赖水受精，配子体世代显著。",
             "Bryophytes: non/weakly vascular, water-dependent fertilisation, dominant gametophyte."),
    "clubmoss": ("石松类，最古老维管植物之一，小型鳞叶与孢子囊穗。",
                 "Lycophytes: among the oldest vascular plants; small scale-leaves and cones."),
    "horsetail": ("木贼类，具节中空茎、轮生分枝、硅质表皮。",
                  "Horsetails: jointed hollow stems, whorled branches, silica-rich surface."),
    "fern": ("蕨类，维管无种子、以孢子繁殖，叶多为羽状复叶。",
             "Ferns: seedless vascular plants reproducing by spores; often pinnate fronds."),
    "cycad": ("苏铁类裸子植物，粗壮茎顶生硬质羽状叶，雌雄异株球果。",
              "Cycad gymnosperms: stout stem, stiff pinnate crown, cones on separate sexes."),
    "ginkgo": ("银杏，孑遗裸子植物，扇形二叉脉叶，落叶乔木。",
               "Ginkgo: a relict gymnosperm with fan-shaped dichotomous-veined leaves."),
    "conifer": ("松柏类裸子植物，多针/鳞叶、球果、常绿木本。",
                "Conifer gymnosperms: needle/scale leaves, cones, usually evergreen woody plants."),
    "flower": ("被子植物，具花与包被的种子（果实），传粉方式多样。",
               "Angiosperms: flowers and enclosed seeds (fruit); diverse pollination."),
    "grass": ("禾本类，纤维状叶、风媒小花、须根，草原优势植物。",
              "Grasses: fibrous leaves, wind-pollinated florets, dominate grasslands."),
    "palm": ("棕榈类单子叶木本，单干顶生大型羽/掌状叶。",
             "Palms: monocot woody plants with a crown of large pinnate/palmate leaves."),
    "orchid": ("兰科，高度特化的花与合蕊柱，多与真菌共生、种子微小。",
               "Orchids: highly specialised flowers and column, fungal symbiosis, dust-like seeds."),
    "cactus": ("仙人掌类，肉质储水茎、叶退化为刺，适应干旱。",
               "Cacti: succulent water-storing stems, spines instead of leaves, drought-adapted."),
    "waterlily": ("睡莲类，水生、浮叶与挺水花，属早期被子植物谱系。",
                  "Water lilies: aquatic, floating leaves and emergent flowers; early angiosperm lineage."),
    "tree": ("木本植物，次生加粗形成主干，多为壳斗类等产坚果乔木。",
             "Woody plants with secondary thickening; here nut-bearing trees such as oaks."),
    "seed": ("种子植物，以种子繁殖，胚珠受精后发育为种子。",
             "Seed plants: reproduce via seeds developing from fertilised ovules."),
    "leaf": ("陆生植物，光合自养，具适应陆地的组织与结构。",
             "Land plants: photosynthetic autotrophs with land-adapted tissues."),
    # algae / protists
    "redalga": ("红藻，含藻红蛋白呈红色，多海生，属古虫藻植物。",
                "Red algae: phycoerythrin gives red colour; mostly marine archaeplastids."),
    "greenalga": ("绿藻类，含叶绿素a/b，是陆生植物的近缘祖群。",
                  "Green algae: chlorophyll a/b; the lineage ancestral to land plants."),
    "diatom": ("硅藻，具二瓣硅质细胞壳，重要初级生产者。",
               "Diatoms: two-part silica cell walls; major primary producers."),
    "amoeba": ("变形虫类原生生物，以伪足运动与吞噬取食。",
               "Amoeboid protists: move and feed by pseudopods and phagocytosis."),
    # microbes
    "rod": ("细菌，无细胞核的原核生物，代谢多样、几乎遍布各生境。",
            "Bacteria: prokaryotes without a nucleus; metabolically diverse, near-ubiquitous."),
    "spiral": ("螺旋体等螺旋形细菌，借轴丝运动，部分致病。",
               "Spiral bacteria (e.g. spirochaetes): move via axial filaments; some pathogenic."),
    "coccus": ("球形细菌，常成簇或链排列，代谢与耐受多样。",
               "Coccoid bacteria: spheres often in clusters or chains; varied metabolism."),
    "cell": ("原核/基础细胞谱系，无复杂细胞器，是生命之树的深处支系。",
             "Prokaryotic/basal cell lineages without complex organelles; deep tree branches."),
    "mushroom": ("真菌，异养、几丁质细胞壁，以菌丝分解或共生。",
                 "Fungi: heterotrophs with chitin walls; decompose or form symbioses via hyphae."),
    "blob": ("基础动物/类群支架节点，身体形态简单或为分类框架。",
             "Basal animal / scaffold node: simple body plan or a classification framework."),
}

# ── Period blurbs (web-researched 2026-07-20) ───────────────────────
PERIODS = {
    "siderian": {
        "facts_zh": "古元古代早期；大气仍以缺氧为主，海洋中铁化学与条带状铁建造相关过程活跃 [待确认细节时间窗]。",
        "facts_en": "Early Paleoproterozoic; largely anoxic air; marine iron chemistry linked to banded iron formations [timing details 待确认].",
        "image_prompt": "Educational paleoillustration of early Paleoproterozoic ocean with rusty red iron-rich waters and dark anoxic sky, no animals, scientific reconstruction style, not a photo",
        "sources": ["https://en.wikipedia.org/wiki/Great_Oxidation_Event", "https://en.wikipedia.org/wiki/Siderian"],
    },
    "rhyacian": {
        "facts_zh": "古元古代；大氧化事件（GOE）相关时段附近，大气游离氧开始积累，过程可能呈振荡而非单次跃迁。",
        "facts_en": "Paleoproterozoic interval near the Great Oxidation Event; free O2 begins to accumulate, possibly oscillating rather than a single step.",
        "image_prompt": "Educational reconstruction of Paleoproterozoic Earth with cyanobacterial mats tinting shallow seas blue-green, thin oxygen haze, no land plants, scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Great_Oxidation_Event", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5338422/"],
    },
    "orosirian": {
        "facts_zh": "古元古代造山活跃期名称来源；大陆拼合与地壳增厚的构造背景 [景观细节待确认]。",
        "facts_en": "Paleoproterozoic 'mountain-building' interval; crustal thickening and assembly [landscape details 待确认].",
        "image_prompt": "Educational paleoillustration of rugged early Proterozoic continents, barren rocky coasts, no forests, muted sky, scientific reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Orosirian"],
    },
    "statherian": {
        "facts_zh": "古元古代晚期；稳定陆块与盖层沉积增多的过渡期 [待确认]。",
        "facts_en": "Late Paleoproterozoic; more stable cratons and platform cover [待确认].",
        "image_prompt": "Quiet Proterozoic craton landscape, red soils, microbial mats along tidal flats, educational scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Statherian"],
    },
    "calymmian": {
        "facts_zh": "中元古代；浅海盖层广布，真核生物逐渐重要但化石记录仍稀疏 [待确认]。",
        "facts_en": "Mesoproterozoic; widespread shallow-marine covers; eukaryotes rising but fossils still sparse [待确认].",
        "image_prompt": "Shallow Mesoproterozoic epicontinental sea with microbial mounds, educational reconstruction, no macroscopic animals",
        "sources": ["https://en.wikipedia.org/wiki/Calymmian"],
    },
    "ectasian": {
        "facts_zh": "中元古代；稳定台地与缓慢演化的微生物世界 [待确认]。",
        "facts_en": "Mesoproterozoic stable platforms and a slowly changing microbial world [待确认].",
        "image_prompt": "Wide calm Mesoproterozoic shelf sea, stromatolite patches, educational scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Ectasian"],
    },
    "stenian": {
        "facts_zh": "中元古代晚期；狭长造山带与超级大陆拼合背景 [待确认]。",
        "facts_en": "Late Mesoproterozoic; narrow orogenic belts and supercontinent assembly context [待确认].",
        "image_prompt": "Proterozoic mountain belt meeting barren plains and distant sea, educational paleoillustration",
        "sources": ["https://en.wikipedia.org/wiki/Stenian"],
    },
    "tonian": {
        "facts_zh": "新元古代早期；罗迪尼亚超大陆相关裂解开始，真核多样性上升前夜 [待确认]。",
        "facts_en": "Early Neoproterozoic; Rodinia breakup begins; prelude to rising eukaryotic diversity [待确认].",
        "image_prompt": "Tonian rift lakes and microbial coasts under reddish sky, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Tonian"],
    },
    "cryogenian": {
        "facts_zh": "「雪球地球」极端冰期（如斯特蒂安/马里诺）；全球海冰覆盖假说、冰期后盖帽碳酸盐岩沉积。",
        "facts_en": "Snowball Earth glaciations (e.g. Sturtian/Marinoan); near-global sea ice hypotheses and post-glacial cap carbonates.",
        "image_prompt": "Snowball Earth Cryogenian: planet almost covered in white ice sheets and sea ice, thin dark ocean cracks, educational scientific illustration not NASA photo",
        "sources": [
            "https://opengeology.org/historicalgeology/case-studies/snowball-earth/",
            "https://www.nature.com/articles/ngeo2632",
        ],
    },
    "ediacaran": {
        "facts_zh": "冰期之后；埃迪卡拉软躯体宏体生物群出现，动物辐射前的奇特底栖世界。",
        "facts_en": "Post-glacial Ediacaran; soft-bodied macroscopic biota; strange benthic world before classic animal radiation.",
        "image_prompt": "Ediacaran seafloor with quilted soft-bodied fronds and discs on sandy bottom, no trilobites yet, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Ediacaran", "https://opengeology.org/historicalgeology/case-studies/snowball-earth/"],
    },
    "cambrian": {
        "facts_zh": "动物门类快速辐射；布尔吉斯页岩式群落显示深水盆地、藻礁悬崖脚、三叶虫与软躯体节肢动物共存。",
        "facts_en": "Animal phyla radiate; Burgess Shale-type communities show basinal settings at reef escarpment toes, trilobites and soft-bodied arthropods.",
        "image_prompt": "Middle Cambrian seafloor educational reconstruction: trilobites on muddy bottom, soft arthropods, Anomalocaris silhouette in midwater, teal deep water, Cathedral Escarpment cliff in background, scientific illustration not photo",
        "sources": [
            "https://burgess-shale.rom.on.ca/science/the-burgess-shale/geological-background/palaeoenvironmental-setting/",
            "https://ucmp.berkeley.edu/cambrian/burgess.html",
        ],
    },
    "ordovician": {
        "facts_zh": "海洋生物多样性高峰；鹦鹉螺类、腕足、珊瑚礁扩张；末期大灭绝 [细节待确认]。",
        "facts_en": "Marine diversity peak; nautiloids, brachiopods, expanding reefs; ends in a major extinction [details 待确认].",
        "image_prompt": "Ordovician shallow sea with coiled nautiloids and coral-like reefs, educational paleoillustration",
        "sources": ["https://en.wikipedia.org/wiki/Ordovician"],
    },
    "silurian": {
        "facts_zh": "复苏的海洋与早期维管植物登陆；滨海湿地开始变绿 [待确认景观]。",
        "facts_en": "Marine recovery and early vascular plants on land; coastal wetlands begin to green [landscape 待确认].",
        "image_prompt": "Silurian coast with small cooksonia-like plants on mudflats and fish in clear water, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Silurian"],
    },
    "devonian": {
        "facts_zh": "「鱼类时代」与森林扩张；四足动物祖先相关的浅水脊椎动物辐射 [待确认]。",
        "facts_en": "Age of fishes and expanding forests; early tetrapod-related vertebrates in shallow waters [待确认].",
        "image_prompt": "Devonian scene: armored fish in river mouth, early trees and ferns on bank, educational scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Devonian"],
    },
    "carboniferous": {
        "facts_zh": "广阔热带煤沼泽；鳞木等石松类乔木与蕨类；埋碳使大气氧可能升至远高于现代水平。",
        "facts_en": "Vast tropical coal swamps; arborescent lycopsids and ferns; carbon burial may have driven O2 well above modern levels.",
        "image_prompt": "Carboniferous coal swamp educational reconstruction: giant lycopsid Lepidodendron poles, fern understory, giant dragonfly silhouette, humid misty green, scientific illustration",
        "sources": [
            "https://www.nationalgeographic.com/science/article/carboniferous",
            "https://en.wikipedia.org/wiki/Coal_forest",
            "https://www.palaeontologyonline.com/?p=1060",
        ],
    },
    "permian": {
        "facts_zh": "泛大陆干旱化加强；煤沼退缩；末期最大规模集群灭绝之一。",
        "facts_en": "Increasing Pangean aridity; coal swamps retreat; ends in one of the largest mass extinctions.",
        "image_prompt": "Permian dry redlands with sparse conifers and synapsid silhouette, educational paleoillustration",
        "sources": ["https://en.wikipedia.org/wiki/Permian"],
    },
    "triassic": {
        "facts_zh": "灭绝后复苏；早期恐龙与主龙类辐射；炎热、季节性强的陆地环境 [待确认]。",
        "facts_en": "Post-extinction recovery; early dinosaurs and archosaurs; warm, seasonal continents [待确认].",
        "image_prompt": "Early Triassic landscape with small bipedal dinosaurs among ferns and conifers, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Triassic"],
    },
    "jurassic": {
        "facts_zh": "温室气候、浅海扩张；针叶/苏铁/银杏与蕨类森林；蜥脚类等恐龙繁盛，鸟类祖先出现。",
        "facts_en": "Greenhouse climate, epicontinental seas; conifer–cycad–ginkgo–fern forests; sauropods abundant; early birds appear.",
        "image_prompt": "Jurassic educational reconstruction: sauropods among conifers and ferns, warm humid sky, pterosaur silhouette, scientific illustration not movie still",
        "sources": [
            "https://www.britannica.com/science/Jurassic-Period/Paleoclimate",
            "https://www.paleoplant.org/geologic/phanerozoic/mesozoic/jurassic",
            "http://palaeos.com/mesozoic/jurassic/jurassic.html",
        ],
    },
    "cretaceous": {
        "facts_zh": "被子植物崛起并在晚白垩占优势；恐龙多样化；末期与 K–Pg 灭绝相关。",
        "facts_en": "Angiosperms rise and dominate by Late Cretaceous; diverse dinosaurs; ends near the K–Pg extinction.",
        "image_prompt": "Late Cretaceous floodplain with flowering trees, hadrosaurs and a distant tyrannosaur silhouette, educational scientific illustration",
        "sources": [
            "https://en.wikipedia.org/wiki/Cretaceous",
            "https://www.annualreviews.org/content/journals/10.1146/annurev.earth.26.1.379",
        ],
    },
    "paleogene": {
        "facts_zh": "恐龙之后哺乳动物与鸟类辐射；气候由暖转冷的长期趋势开始 [待确认]。",
        "facts_en": "After dinosaurs, mammal and bird radiations; long-term cooling trend begins [待确认].",
        "image_prompt": "Paleogene forest with early mammals and birds, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Paleogene"],
    },
    "neogene": {
        "facts_zh": "草原扩张、哺乳动物适应开阔环境；人科演化相关背景 [待确认]。",
        "facts_en": "Grasslands expand; mammals adapt to open habitats; context for hominin evolution [待确认].",
        "image_prompt": "Neogene savanna with grazers and distant trees, educational scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Neogene"],
    },
    "quaternary": {
        "facts_zh": "冰期旋回与现代人类扩散；景观与生物群接近今日但仍剧烈波动。",
        "facts_en": "Glacial–interglacial cycles and spread of modern humans; biotas near-modern but strongly fluctuating.",
        "image_prompt": "Quaternary ice-age steppe with mammoth silhouette and sparse humans, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Quaternary"],
    },
}

# Keystone taxa with web-grounded blurbs
KEYSTONES = {
    "luca": {
        "facts_zh": "所有现存细胞生命的最后共同祖先（概念节点）；年代与性状多为重建，非单一化石种。",
        "facts_en": "Last universal common ancestor of extant cellular life (conceptual); age/traits are reconstructions, not a single fossil species.",
        "image_prompt": "Abstract educational emblem of a simple cell with DNA and membrane, dark background, scientific icon",
        "sources": ["https://en.wikipedia.org/wiki/Last_universal_common_ancestor"],
    },
    "bac": {
        "facts_zh": "细菌域：无细胞核的原核生物大支，含蓝菌、变形菌等；生态上覆盖几乎所有生境。",
        "facts_en": "Domain Bacteria: prokaryotes without nuclei, including cyanobacteria and proteobacteria; nearly every habitat.",
        "image_prompt": "Educational icon of diverse rod and spiral bacteria cells, glowing microscope style",
        "sources": ["https://en.wikipedia.org/wiki/Bacteria"],
    },
    "arc": {
        "facts_zh": "古菌域：原核但分子系统上与真核更近缘的一支；含产甲烷菌、极端环境类群等。",
        "facts_en": "Domain Archaea: prokaryotes closer to eukaryotes in molecular trees; methanogens and extremophiles among others.",
        "image_prompt": "Educational icon of archaeal cells near hydrothermal vents, scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Archaea"],
    },
    "euk": {
        "facts_zh": "真核域：具细胞核与细胞器；植物、真菌、动物及多样原生生物均属此域。",
        "facts_en": "Domain Eukarya: cells with nuclei and organelles; plants, fungi, animals, and diverse protists.",
        "image_prompt": "Educational cross-section of a eukaryotic cell with nucleus and mitochondria",
        "sources": ["https://en.wikipedia.org/wiki/Eukaryote"],
    },
    "cyanobacteria": {
        "facts_zh": "产氧光合作用的主要早期贡献者；与 GOE 及叠层石景观密切相关。",
        "facts_en": "Major early agents of oxygenic photosynthesis; tied to the GOE and stromatolite landscapes.",
        "image_prompt": "Cyanobacterial filaments and stromatolite mounds in shallow Archean sea, educational reconstruction",
        "sources": [
            "https://en.wikipedia.org/wiki/Great_Oxidation_Event",
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC5019231/",
        ],
    },
    "plantae": {
        "facts_zh": "胚胎植物（陆生植物主干）：从苔藓类到维管植物与种子植物的登陆辐射。",
        "facts_en": "Embryophytes (land-plant backbone): radiation from bryophyte-grade to vascular and seed plants.",
        "image_prompt": "Educational montage of moss fern and flowering plant silhouettes on green field",
        "sources": ["https://en.wikipedia.org/wiki/Embryophyte"],
    },
    "fungi": {
        "facts_zh": "真菌界：异养、常具几丁质细胞壁；分解者与共生体（菌根等）角色关键。",
        "facts_en": "Fungi: heterotrophs often with chitinous walls; key decomposers and symbionts (e.g. mycorrhizae).",
        "image_prompt": "Educational mushroom and hyphal network icon, forest floor mood",
        "sources": ["https://en.wikipedia.org/wiki/Fungus"],
    },
    "metazoa": {
        "facts_zh": "动物：多细胞异养、通常可运动；从海绵到脊索动物的宏体辐射。",
        "facts_en": "Animals: multicellular heterotrophs, often motile; radiation from sponges to chordates.",
        "image_prompt": "Educational silhouette parade of sponge cnidarian arthropod and vertebrate",
        "sources": ["https://en.wikipedia.org/wiki/Animal"],
    },
    "arthropoda": {
        "facts_zh": "节肢动物：外骨骼与分节附肢；昆虫、蛛形、甲壳等，物种数极高。",
        "facts_en": "Arthropods: exoskeleton and jointed limbs; insects, arachnids, crustaceans; immense species richness.",
        "image_prompt": "Educational icon combining beetle crab and spider silhouettes",
        "sources": ["https://en.wikipedia.org/wiki/Arthropod"],
    },
    "chordata": {
        "facts_zh": "脊索动物：在生活史某阶段具脊索；含脊椎动物主干。",
        "facts_en": "Chordates: notochord at some life stage; includes the vertebrate backbone of diversity.",
        "image_prompt": "Educational chordate icon showing fish amphibian bird mammal silhouettes",
        "sources": ["https://en.wikipedia.org/wiki/Chordate"],
    },
    "dinosauria": {
        "facts_zh": "恐龙总群（教材支架）：中生代陆地优势类群；鸟类为其现存支系。",
        "facts_en": "Dinosauria scaffold: dominant Mesozoic land clade; birds are living dinosaurs.",
        "image_prompt": "Educational sauropod and theropod silhouette under ferns, scientific illustration",
        "sources": ["https://en.wikipedia.org/wiki/Dinosaur"],
    },
    "aves": {
        "facts_zh": "鸟类：有羽毛、多数飞行的恒温脊椎动物；自兽脚类恐龙演化。",
        "facts_en": "Birds: feathered, usually flying endothermic vertebrates; evolved from theropod dinosaurs.",
        "image_prompt": "Educational bird silhouette with wing feather detail, sky blue background",
        "sources": ["https://en.wikipedia.org/wiki/Bird"],
    },
    "mammalia": {
        "facts_zh": "哺乳纲：毛发、乳腺等特征；新生代辐射为多样生态位。",
        "facts_en": "Mammals: hair, mammary glands, etc.; Cenozoic radiation into many niches.",
        "image_prompt": "Educational mammal silhouettes deer bat whale, warm earth tones",
        "sources": ["https://en.wikipedia.org/wiki/Mammal"],
    },
    "primates": {
        "facts_zh": "灵长类：立体视觉与抓握相关适应；含猴、猿与人科。",
        "facts_en": "Primates: grasping and visual adaptations; monkeys, apes, and hominids.",
        "image_prompt": "Educational primate silhouette ape and monkey, forest canopy mood",
        "sources": ["https://en.wikipedia.org/wiki/Primate"],
    },
    "homo": {
        "facts_zh": "人属：直立行走与石器文化相关的人科主干；智人属此。",
        "facts_en": "Genus Homo: bipedal culture-bearing hominins; includes H. sapiens.",
        "image_prompt": "Educational human ancestor silhouette with simple stone tool, not photoreal person",
        "sources": ["https://en.wikipedia.org/wiki/Homo"],
    },
}

CLADE_TEMPLATES = {
    "bac": (
        "{zh}（{rank}）：细菌域支架节点，多为原核、代谢类型多样。生态与化石细节 [待确认]。",
        "{en} ({rank}): bacterial-domain scaffold; prokaryotic, metabolically diverse. Ecology/fossil details [待确认].",
        ["https://en.wikipedia.org/wiki/Bacteria"],
    ),
    "arc": (
        "{zh}（{rank}）：古菌域支架节点；常见于极端或特殊代谢生态位 [待确认]。",
        "{en} ({rank}): archaeal scaffold node; often extreme or specialized niches [待确认].",
        ["https://en.wikipedia.org/wiki/Archaea"],
    ),
    "euk": (
        "{zh}（{rank}）：真核生物支架；含多样原生生物谱系 [待确认]。",
        "{en} ({rank}): eukaryotic scaffold including diverse protist lineages [待确认].",
        ["https://en.wikipedia.org/wiki/Eukaryote"],
    ),
    "fungi": (
        "{zh}（{rank}）：真菌支架；分解/共生角色常见 [待确认]。",
        "{en} ({rank}): fungal scaffold; often decomposer or symbiont roles [待确认].",
        ["https://en.wikipedia.org/wiki/Fungus"],
    ),
    "plantae": (
        "{zh}（{rank}）：陆生植物支架；光合作用自养为主 [待确认种级细节]。",
        "{en} ({rank}): land-plant scaffold; mostly photosynthetic autotrophs [species details 待确认].",
        ["https://en.wikipedia.org/wiki/Embryophyte"],
    ),
    "metazoa": (
        "{zh}（{rank}）：动物支架节点；多细胞异养 [待确认]。",
        "{en} ({rank}): animal scaffold; multicellular heterotroph [待确认].",
        ["https://en.wikipedia.org/wiki/Animal"],
    ),
    "arthropoda": (
        "{zh}（{rank}）：节肢动物支架；外骨骼与分节附肢 [待确认]。",
        "{en} ({rank}): arthropod scaffold; exoskeleton and jointed limbs [待确认].",
        ["https://en.wikipedia.org/wiki/Arthropod"],
    ),
    "aves": (
        "{zh}（{rank}）：鸟类支架；羽毛与飞行相关适应常见 [待确认]。",
        "{en} ({rank}): avian scaffold; feathers and flight-related traits common [待确认].",
        ["https://en.wikipedia.org/wiki/Bird"],
    ),
    "mammalia": (
        "{zh}（{rank}）：哺乳动物支架；毛发/乳腺等特征相关 [待确认]。",
        "{en} ({rank}): mammal scaffold; hair/mammary-related traits [待确认].",
        ["https://en.wikipedia.org/wiki/Mammal"],
    ),
    "primates": (
        "{zh}（{rank}）：灵长类支架；抓握与视觉适应 [待确认]。",
        "{en} ({rank}): primate scaffold; grasping and visual adaptations [待确认].",
        ["https://en.wikipedia.org/wiki/Primate"],
    ),
    "dinosauria": (
        "{zh}（{rank}）：恐龙支架节点；中生代陆地生态关键 [待确认]。",
        "{en} ({rank}): dinosaur scaffold; key Mesozoic terrestrial ecology [待确认].",
        ["https://en.wikipedia.org/wiki/Dinosaur"],
    ),
    "chordata": (
        "{zh}（{rank}）：脊索动物支架 [待确认]。",
        "{en} ({rank}): chordate scaffold [待确认].",
        ["https://en.wikipedia.org/wiki/Chordate"],
    ),
    "tetrapoda": (
        "{zh}（{rank}）：四足动物支架；登陆脊椎动物主干 [待确认]。",
        "{en} ({rank}): tetrapod scaffold; land-vertebrate backbone [待确认].",
        ["https://en.wikipedia.org/wiki/Tetrapod"],
    ),
    "amniota": (
        "{zh}（{rank}）：羊膜动物支架；爬行类/鸟/哺乳相关 [待确认]。",
        "{en} ({rank}): amniote scaffold; reptiles/birds/mammals [待确认].",
        ["https://en.wikipedia.org/wiki/Amniote"],
    ),
    "cnidaria": (
        "{zh}（{rank}）：刺胞动物支架；水母/珊瑚等 [待确认]。",
        "{en} ({rank}): cnidarian scaffold; jellies/corals etc. [待确认].",
        ["https://en.wikipedia.org/wiki/Cnidaria"],
    ),
    "porifera": (
        "{zh}（{rank}）：多孔动物（海绵）支架 [待确认]。",
        "{en} ({rank}): sponge scaffold [待确认].",
        ["https://en.wikipedia.org/wiki/Sponge"],
    ),
    "ctenophora": (
        "{zh}（{rank}）：栉水母支架 [待确认]。",
        "{en} ({rank}): ctenophore scaffold [待确认].",
        ["https://en.wikipedia.org/wiki/Ctenophora"],
    ),
    "homo": (
        "{zh}（{rank}）：人科/人属相关支架 [待确认]。",
        "{en} ({rank}): hominin-related scaffold [待确认].",
        ["https://en.wikipedia.org/wiki/Homo"],
    ),
    "mol": (
        "{zh}（{rank}）：生命之树早期支架节点 [待确认]。",
        "{en} ({rank}): early tree-of-life scaffold node [待确认].",
        ["https://en.wikipedia.org/wiki/Tree_of_life_(biology)"],
    ),
}

EVENTS = {
    "moon-impact": {
        "facts_zh": "大碰撞假说：早期原行星撞击促成地月系统；精确时间仍讨论中 [待确认]。",
        "facts_en": "Giant-impact hypothesis for Moon formation; exact timing still debated [待确认].",
        "image_prompt": "Educational illustration of proto-Earth hit by a Mars-sized body, magma spray, starfield, not photo",
        "sources": ["https://en.wikipedia.org/wiki/Hadean", "https://en.wikipedia.org/wiki/Giant-impact_hypothesis"],
    },
    "ev-goe": {
        "facts_zh": "大氧化事件：约 2.4–2.1 Ga 大气游离氧显著上升，可能呈振荡过程。",
        "facts_en": "Great Oxidation Event: atmospheric O2 rise ~2.4–2.1 Ga, possibly oscillatory.",
        "image_prompt": "Educational scene of cyanobacterial mats bubbling oxygen into a rusting Paleoproterozoic ocean",
        "sources": ["https://en.wikipedia.org/wiki/Great_Oxidation_Event", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5338422/"],
    },
    "stromatolites": {
        "facts_zh": "叠层石：微生物席层状沉积构造；太古宙–元古宙浅海常见景观。",
        "facts_en": "Stromatolites: layered microbial-mat structures; common in Archean–Proterozoic shallow seas.",
        "image_prompt": "Archean tidal flat with dome stromatolites in turquoise water, educational reconstruction",
        "sources": ["https://en.wikipedia.org/wiki/Stromatolite"],
    },
    "origin-of-life": {
        "facts_zh": "生命起源：最早证据窗口争议大（约 4.1–3.5 Ga 量级讨论），非单一事件钉 [待确认]。",
        "facts_en": "Origin of life: earliest-evidence window contested (~4.1–3.5 Ga discussions); not a single pin [待确认].",
        "image_prompt": "Abstract educational hydrothermal vent chemistry with organic foam, dark ocean",
        "sources": ["https://en.wikipedia.org/wiki/Abiogenesis"],
    },
}


def build_catalog(pack: dict) -> dict:
    taxa = {}
    for n in pack.get("tree_nodes") or []:
        is_genus = n.get("rank") == "genus"
        if n.get("rank") not in FAMILY_UP and not is_genus and n.get("id") not in KEYSTONES:
            continue
        nid = n["id"]
        if nid in KEYSTONES:
            taxa[nid] = {**KEYSTONES[nid], "rank": n.get("rank"), "clade": n.get("clade")}
            continue
        clade = n.get("clade") or "mol"
        zh_l = n.get("label_zh") or nid
        en_l = n.get("label_en") or nid
        rank = n.get("rank") or "?"
        tmpl = CLADE_TEMPLATES.get(clade) or CLADE_TEMPLATES["mol"]
        # Prefer a feature-specific intro keyed to the node's emblem silhouette
        # so the text matches the picture and reads specifically for the group.
        kind = _emblem_kind(n)
        intro = KIND_INTRO.get(kind)
        if is_genus:
            # genus: show the group trait as a representative example, flag that
            # genus-level specifics are not individually curated.
            base_zh = intro[0] if intro else tmpl[0].format(zh=zh_l, rank=rank, en=en_l)
            base_en = intro[1] if intro else tmpl[1].format(zh=zh_l, rank=rank, en=en_l)
            facts_zh = f"{zh_l}（属）：{base_zh}（代表属示意；具体属级特征[待确认]）"
            facts_en = f"{en_l} (genus): {base_en} (representative genus; genus-level details [pending])"
            src = list(tmpl[2]) + ["https://www.onezoom.org/"]
            sq = "C"
        elif intro:
            facts_zh = f"{zh_l}（{rank}）：{intro[0]}"
            facts_en = f"{en_l} ({rank}): {intro[1]}"
            src = list(tmpl[2]) + ["https://www.onezoom.org/"]
            sq = "B"  # group-level common knowledge + clade wiki
        else:
            facts_zh = tmpl[0].format(zh=zh_l, rank=rank, en=en_l)
            facts_en = tmpl[1].format(zh=zh_l, rank=rank, en=en_l)
            src = list(tmpl[2]) + ["https://www.onezoom.org/"]
            sq = "C"  # template + clade wiki
        taxa[nid] = {
            "facts_zh": facts_zh,
            "facts_en": facts_en,
            "image_prompt": (
                f"Educational taxonomic emblem for {en_l}, clear silhouette, "
                f"clade mood {clade}, gold scientific badge style, not a photo"
            ),
            "sources": src,
            "rank": rank,
            "clade": clade,
            "emblem_kind": kind,
            "source_quality": sq,
        }
    return {
        "meta": {
            "version": "1.0.0",
            "note": "Researched blurbs + prompts; illustration only; [待确认] marks uncertainty",
            "period_count": len(PERIODS),
            "taxon_count": len(taxa),
            "event_count": len(EVENTS),
        },
        "periods": PERIODS,
        "taxa": taxa,
        "events": EVENTS,
    }


def apply(pack: dict, cat: dict) -> dict:
    # periods
    for p in pack.get("periods") or []:
        if p.get("rank") != "period":
            continue
        entry = cat["periods"].get(p["id"])
        if not entry:
            continue
        p["blurb_zh"] = entry["facts_zh"]
        p["blurb_en"] = entry["facts_en"]
        p["note"] = entry["facts_zh"]
        p["sources_research"] = entry.get("sources") or []
        # prefer researched plate if present
        web = ROOT.parent  # graph/web
        researched = web / "img" / "maps" / "researched" / f"period-{p['id']}.png"
        if researched.exists():
            p["art"] = f"img/maps/researched/period-{p['id']}.png"

    # maps list: prefer researched period files
    maps = pack.get("maps") or []
    for m in maps:
        if m.get("rank") == "period":
            rid = m.get("band")
            rp = ROOT.parent / "img" / "maps" / "researched" / f"period-{rid}.png"
            if rp.exists():
                m["file"] = f"img/maps/researched/period-{rid}.png"
                m["art_src"] = "researched"

    # taxa family+
    by_id = cat.get("taxa") or {}
    n_upd = 0
    for n in pack.get("tree_nodes") or []:
        entry = by_id.get(n["id"])
        if not entry:
            continue
        n["detail_zh"] = entry["facts_zh"]
        n["detail_en"] = entry["facts_en"]
        n["card_zh"] = entry["facts_zh"]
        n["card_en"] = entry["facts_en"]
        n["sources_research"] = entry.get("sources") or []
        safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in n["id"])
        researched = ROOT.parent / "img" / "emblems" / "researched" / f"{safe}.png"
        if researched.exists():
            n["thumb"] = f"img/emblems/researched/{safe}.png"
            n["thumb_src"] = "researched"
        n_upd += 1

    # events
    for ev in pack.get("events") or []:
        entry = (cat.get("events") or {}).get(ev["id"])
        if not entry:
            continue
        ev["blurb_zh"] = entry["facts_zh"]
        ev["blurb_en"] = entry["facts_en"]
        if not ev.get("mechanism_zh"):
            ev["mechanism_zh"] = entry["facts_zh"]
        if not ev.get("mechanism_en"):
            ev["mechanism_en"] = entry["facts_en"]
        ev["sources_research"] = entry.get("sources") or []
        rp = ROOT.parent / "img" / "events" / "researched" / f"ev-{ev['id']}.png"
        if rp.exists():
            ev["art"] = f"img/events/researched/ev-{ev['id']}.png"

    pack.setdefault("meta", {})["research_blurbs"] = {
        "version": cat["meta"]["version"],
        "periods": cat["meta"]["period_count"],
        "taxa_family_up": n_upd,
        "events": len(cat.get("events") or {}),
    }
    return pack


def write_pack(pack: dict):
    PACK_JSON.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")
    PACK_JS.write_text(
        "window.__NETWORK_PACK__ = " + json.dumps(pack, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )


def main():
    pack = json.loads(PACK_JSON.read_text(encoding="utf-8"))
    cat = build_catalog(pack)
    PROMPTS.parent.mkdir(parents=True, exist_ok=True)
    PROMPTS.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
    pack = apply(pack, cat)
    write_pack(pack)
    print("wrote", PROMPTS)
    print(
        "OK periods",
        cat["meta"]["period_count"],
        "taxa",
        cat["meta"]["taxon_count"],
        "events",
        cat["meta"]["event_count"],
        "meta",
        pack["meta"].get("research_blurbs"),
    )


if __name__ == "__main__":
    main()
