#!/usr/bin/env python3
"""Small checks for the outline-grid budget and keyword mapping.

  python3 evo-novel/graph/web/data/test_budget_outline_v2.py
"""
from __future__ import annotations

import budget_outline_v2 as bud


def check(cond, msg):
    if not cond:
        raise SystemExit(msg)


def test_apportion():
    check(bud.largest_remainder([1, 1, 1], 2, [0, 0, 0]) == [1, 1, 0], "tie break")
    repaired = bud.largest_remainder([1, 1, 1], 2, [0, 0, 1])
    check(sum(repaired) == 2 and repaired[2] >= 1, repaired)
    check(bud.largest_remainder([100, 1, 1], 3, [1, 1, 1]) == [1, 1, 1], "clamp")
    check(bud.round_half_up_ratio(30, 65, 100) == 20, "V01 share")
    check(bud.round_half_up_ratio(110, 35, 100) == 39, "V07 38.5")
    check(bud.round_half_up_ratio(90, 35, 100) == 32, "V08 31.5")
    check(bud.round_half_up_ratio(50, 65, 100) == 33, "32.5")
    check(bud.round_half_up_ratio(85, 1, 2) == 43, "42.5")
    check(bud.round_half_up_ratio(110, 55, 100) == 61, "60.5")
    check(bud.round_half_up_ratio(115, 7, 10) == 81, "80.5")
    check(sum(row[1] for row in bud.VOLUME_PLAN) == 835, "volume sum")


def _row(title, era, science, pov="物种POV"):
    return {
        "old_id": "ch000",
        "old_volume": 1,
        "title": title,
        "era": era,
        "science": science,
        "pov": pov,
    }


def test_keywords():
    ctx = bud.load_context()

    def slot(title, era, science, pov="物种POV"):
        return bud.propose_row(_row(title, era, science, pov), ctx)

    trilobite = slot("三叶虫原型", "寒武纪初", "门类爆发/感官军备")
    check(trilobite["proposed_slot"] == "L07@cambrian" and trilobite["confidence"] == "high", trilobite)

    chordate = slot("脊索影子", "寒武纪初", "门类爆发/感官军备")
    check(chordate["proposed_slot"] == "L09@cambrian", chordate)

    generic_cambrian = slot("寒武纪开门", "寒武纪初", "门类爆发/感官军备")
    check(generic_cambrian["proposed_slot"] == "L07@cambrian" and generic_cambrian["confidence"] == "low", generic_cambrian)

    fish_dev = slot("辐鳍鱼", "泥盆纪", "鱼类")
    check(fish_dev["proposed_slot"] == "L11@devonian", fish_dev)
    bare_sil = slot("鱼类", "志留纪", "鱼类")
    check(bare_sil["proposed_slot"] == "L09@silurian", bare_sil)
    shark = slot("鲨鱼", "志留纪", "软骨鱼")
    check(shark["proposed_slot"] == "L10@silurian", shark)
    jaw = slot("有颌", "志留纪", "颌")
    check(jaw["proposed_slot"] == "L09@silurian", jaw)

    dino = slot("三叠纪恐龙崛起", "三叠纪", "恐龙/鸟/开花植物")
    check(dino["proposed_slot"] == "L14@triassic" and dino["confidence"] == "high", dino)
    mammal = slot("哺乳动物换地图", "古近纪", "哺乳/灵长/草原")
    check(mammal["proposed_slot"] == "L13@paleogene", mammal)
    plant = slot("第一株上岸植物", "志留纪", "植物/节肢/鱼类/四足")
    check(plant["proposed_slot"] == "L04@silurian" and plant["confidence"] == "high", plant)
    fungi = slot("真菌", "元古宙晚", "真菌")
    check(fungi["proposed_slot"] == "L05@tonian", fungi)

    mito = slot("线粒体契约", "元古宙中", "真核/有性/群体遗传")
    check(mito["proposed_slot"] == "L03@orosirian", mito)

    extinction = slot("灭世", "二叠纪", "大灭绝")
    check(extinction["proposed_slot"] == "L13@permian", extinction)
    bug = slot("二叠纪末·灭世", "二叠纪", "高氧巨虫/大灭绝")
    check(bug["proposed_slot"] == "L07@permian", bug)

    tie = slot("植物/节肢/鱼类/四足·1幕-2", "志留纪", "植物/节肢/鱼类/四足")
    check(tie["proposed_slot"] == "unplaced" and tie["confidence"] == "unplaced", tie)


def test_build_once():
    first = bud.build()
    second = bud.build()
    check(bud.dump(first[0]) == bud.dump(second[0]), "budget drift")
    check(bud.dump(first[1]) == bud.dump(second[1]), "mapping drift")
    budget, mapping = first
    grid = [v for v in budget["volumes"] if v["kind"] == "grid"]
    want = {
        "V01": (6, 24, 30, "ch001–ch006"),
        "V02": (36, 19, 55),
        "V03": (33, 17, 50),
        "V04": (50, 50, 100),
        "V05": (45, 45, 90),
        "V06": (43, 42, 85),
        "V07": (39, 71, 110),
        "V08": (32, 58, 90),
        "V09": (61, 49, 110),
        "V10": (81, 34, 115),
    }
    for vol in grid:
        primary, side, total = want[vol["id"]][:3]
        check(vol["primary_chapters"] == primary, vol)
        check(vol["side_chapters"] == side, vol)
        check(vol["total"] == total, vol)
    ranges = {vol["id"]: vol["primary_id_range"] for vol in grid}
    check(ranges == {
        "V01": "ch001–ch006",
        "V02": "ch007–ch042",
        "V03": "ch043–ch075",
        "V04": "ch076–ch125",
        "V05": "ch126–ch170",
        "V06": "ch171–ch213",
        "V07": "ch214–ch252",
        "V08": "ch253–ch284",
        "V09": "ch285–ch345",
        "V10": "ch346–ch426",
    }, ranges)
    check(sum(v["total"] for v in grid) == 835, "grid")
    by_id = {rec["id"]: rec for rec in budget["slots"]}
    check(by_id["L00@hadean"]["budget"] == 0 and by_id["L00@hadean"]["chapter_ids"] == [], by_id["L00@hadean"])
    check(by_id["L00@eoarchean"]["chapter_ids"] == ["ch001", "ch002"], by_id["L00@eoarchean"])
    check(by_id["L01@siderian"]["chapter_ids"] == ["ch005", "ch006"], by_id["L01@siderian"])
    check(by_id["L01@rhyacian"]["chapter_ids"][0] == "ch007", by_id["L01@rhyacian"]["chapter_ids"][:3])
    check(by_id["L07@cambrian"]["spotlight"] == 3, by_id["L07@cambrian"]["spotlight"])
    check(by_id["L14@jurassic"]["spotlight"] == 3, by_id["L14@jurassic"]["spotlight"])
    check(by_id["L14@triassic"]["budget"] == 18, by_id["L14@triassic"]["budget"])
    check(by_id["L14@jurassic"]["budget"] == 22, by_id["L14@jurassic"]["budget"])
    check(by_id["L14@cretaceous"]["budget"] == 22, by_id["L14@cretaceous"]["budget"])
    check(by_id["L04@silurian"]["budget"] == 4, by_id["L04@silurian"]["budget"])
    check(by_id["L04@carboniferous"]["budget"] == 6, by_id["L04@carboniferous"]["budget"])
    check(by_id["L07@carboniferous"]["budget"] == 6, by_id["L07@carboniferous"]["budget"])
    v05_side = [rec for rec in budget["slots"] if rec["volume"] == "V05" and not rec["primary"]]
    v06_side = [rec for rec in budget["slots"] if rec["volume"] == "V06" and not rec["primary"]]
    check(sum(rec["budget"] for rec in v05_side) == 45, "V05 side")
    check(sum(rec["budget"] for rec in v06_side) == 42, "V06 side")
    check(sum(rec["budget"] for rec in v05_side if not rec["override"]) == 41, "V05 remainder")
    check(sum(rec["budget"] for rec in v06_side if not rec["override"]) == 30, "V06 remainder")
    v07_side = [rec for rec in budget["slots"] if rec["volume"] == "V07" and not rec["primary"]]
    v08_side = [rec for rec in budget["slots"] if rec["volume"] == "V08" and not rec["primary"]]
    check(sum(rec["budget"] for rec in v07_side) == 71, "V07 side")
    check(sum(rec["budget"] for rec in v08_side) == 58, "V08 side")
    check(sum(rec["budget"] for rec in v07_side if not rec["override"]) == 31, "V07 remainder")
    check(sum(rec["budget"] for rec in v08_side if not rec["override"]) == 36, "V08 remainder")
    check(by_id["L05@ordovician"]["spotlight"] == 2, by_id["L05@ordovician"]["spotlight"])
    check(by_id["L02@paleoarchean"]["budget"] >= 1, "fork floor")
    side = {lane["lane"]: lane["budget"] for lane in budget["side_lanes"]}
    check(sum(side.values()) == 409, side)
    check(side["L13"] == 0, side["L13"])
    check("L01" not in budget["meta"]["v01"]["side_lanes_with_budget"], budget["meta"]["v01"])
    check(len(mapping["rows"]) == 835, "rows")
    check(len(mapping["aside"]) == 165, "aside")
    check(mapping["aside"][0]["new_id"] == "as-xeno-001", mapping["aside"][0])
    check(mapping["aside"][69]["new_id"] == "as-xeno-070", mapping["aside"][69])
    check(mapping["aside"][70]["new_id"] == "as-frame-001", mapping["aside"][70])
    check(mapping["aside"][-1]["new_id"] == "as-frame-095", mapping["aside"][-1])
    check(mapping["aside"][-1]["old_id"] == "ch1000", mapping["aside"][-1])


if __name__ == "__main__":
    test_apportion()
    test_keywords()
    test_build_once()
    print("ok")
