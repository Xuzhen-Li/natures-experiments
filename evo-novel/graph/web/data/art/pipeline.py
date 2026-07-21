from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

from art import ART_VER
from art.primitives import (
    PACK_JSON, PACK_JS, DIR_MAPS, DIR_EV, DIR_EM, ART_MAPS, ART_EV, ART_EM,
    seed_for, upscale, save_dual, stamp_label,
)
from art.motifs_period import scene_period, scene_eon_fallback
from art.motifs_event import scene_event
from art.motifs_emblem import scene_emblem


def patch_pack(pack, period_files, event_files, emblem_files):
    maps = []
    for band in ("hadean", "archean", "proterozoic", "paleozoic", "mesozoic", "cenozoic"):
        maps.append({"band": band, "rank": "eon", "file": f"img/maps/map-{band}.png"})
    for pid, f in sorted(period_files.items()):
        maps.append({"band": pid, "rank": "period", "file": f})
    pack["maps"] = maps
    for ev in pack.get("events") or []:
        eid = ev.get("id")
        if eid and eid in event_files:
            ev["art"] = event_files[eid]
    for n in pack.get("tree_nodes") or []:
        nid = n.get("id")
        if nid and nid in emblem_files:
            n["thumb"] = emblem_files[nid]
            n["thumb_src"] = "pixel-emblem"
    meta = pack.setdefault("meta", {})
    meta["art"] = {
        "version": ART_VER,
        "generator": "art.pipeline",
        "periods": len(period_files),
        "events": len(event_files),
        "emblems": len(emblem_files),
        "note": "procedural pixel; not paleogeography",
    }
    return pack


def write_pack(pack):
    PACK_JSON.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")
    PACK_JS.write_text(
        "window.__NETWORK_PACK__ = " + json.dumps(pack, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )


def write_contact_sheet(pack, max_n=24):
    sample = []
    for want in ["luca", "bac", "arc", "plantae", "fungi", "aves", "mammalia", "homo", "dinosauria", "arthropoda"]:
        if any(n["id"] == want for n in pack["tree_nodes"]):
            sample.append(want)
    sample += [n["id"] for n in pack["tree_nodes"] if n.get("clade") == "plantae" and n.get("rank") == "genus"][:10]
    sample = list(dict.fromkeys(sample))[:max_n]
    cols, rows, cell = 8, 3, 128
    sheet = Image.new("RGB", (cols * cell, rows * cell), (18, 14, 10))
    for i, sid in enumerate(sample):
        safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in sid)
        p = DIR_EM / f"{safe}.png"
        if p.exists():
            im = Image.open(p).convert("RGB").resize((cell, cell), Image.Resampling.NEAREST)
            sheet.paste(im, ((i % cols) * cell, (i // cols) * cell))
    sheet.save(DIR_EM / "_contact-sheet.png", optimize=True)
    print("contact-sheet", DIR_EM / "_contact-sheet.png")


def run(only=None):
    only = set(only or [])
    pack = json.loads(PACK_JSON.read_text(encoding="utf-8"))
    periods = [p for p in (pack.get("periods") or []) if p.get("rank") == "period"]
    events = list(pack.get("events") or [])
    nodes = list(pack.get("tree_nodes") or [])

    period_files, event_files, emblem_files = {}, {}, {}

    do_p = not only or "periods" in only
    do_e = not only or "events" in only
    do_m = not only or "emblems" in only

    if do_p:
        for p in periods:
            pid = p["id"]
            rng = seed_for(f"period:{pid}")
            im = upscale(stamp_label(scene_period(pid, rng), pid), 800, 600)
            name = f"period-{pid}.png"
            save_dual(im, name, DIR_MAPS, ART_MAPS)
            period_files[pid] = f"img/maps/{name}"
            print("period", pid)
        for band in ("hadean", "archean", "proterozoic", "paleozoic", "mesozoic", "cenozoic"):
            rng = seed_for(f"eon:{band}")
            im = upscale(scene_eon_fallback(band, rng), 800, 600)
            save_dual(im, f"map-{band}.png", DIR_MAPS, ART_MAPS)
            print("eon", band)
    else:
        # keep existing paths in pack
        for m in pack.get("maps") or []:
            if m.get("rank") == "period":
                period_files[m["band"]] = m["file"]

    if do_e:
        for ev in events:
            eid = ev["id"]
            rng = seed_for(f"event:{eid}")
            im = upscale(stamp_label(scene_event(ev, rng), eid.replace("-", "")[:10]), 480, 360)
            name = f"ev-{eid}.png"
            save_dual(im, name, DIR_EV, ART_EV)
            event_files[eid] = f"img/events/{name}"
        print("events", len(event_files))
    else:
        for ev in events:
            if ev.get("art"):
                event_files[ev["id"]] = ev["art"]

    if do_m:
        for n in nodes:
            nid = n["id"]
            rng = seed_for(f"emblem:{nid}")
            im = upscale(scene_emblem(n, rng), 128, 128)
            bg = Image.new("RGB", im.size, (18, 14, 10))
            bg.paste(im, mask=im.split()[3] if im.mode == "RGBA" else None)
            safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in nid)
            name = f"{safe}.png"
            save_dual(bg, name, DIR_EM, ART_EM)
            emblem_files[nid] = f"img/emblems/{name}"
        print("emblems", len(emblem_files))
        write_contact_sheet(pack)
    else:
        for n in nodes:
            if n.get("thumb") and "emblems" in str(n.get("thumb")):
                emblem_files[n["id"]] = n["thumb"]

    # if partial run, fill missing from disk
    if not do_p:
        for p in periods:
            f = f"img/maps/period-{p['id']}.png"
            if (WEB := DIR_MAPS.parent.parent / "img" / "maps" / f"period-{p['id']}.png").exists() or (DIR_MAPS / f"period-{p['id']}.png").exists():
                period_files[p["id"]] = f
    if not do_e:
        for ev in events:
            if (DIR_EV / f"ev-{ev['id']}.png").exists():
                event_files[ev["id"]] = f"img/events/ev-{ev['id']}.png"
    if not do_m:
        for n in nodes:
            safe = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in n["id"])
            if (DIR_EM / f"{safe}.png").exists():
                emblem_files[n["id"]] = f"img/emblems/{safe}.png"

    pack = patch_pack(pack, period_files, event_files, emblem_files)
    write_pack(pack)
    print("patched", PACK_JSON)
    print("OK", ART_VER, len(period_files), len(event_files), len(emblem_files))


def main(argv=None):
    ap = argparse.ArgumentParser(description="EVO procedural pixel art pipeline")
    ap.add_argument("--only", default="", help="comma list: periods,events,emblems")
    args = ap.parse_args(argv)
    only = [x.strip() for x in args.only.split(",") if x.strip()]
    run(only=only or None)


if __name__ == "__main__":
    main()
