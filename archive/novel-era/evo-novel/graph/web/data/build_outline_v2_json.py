#!/usr/bin/env python3
"""Build outline_v2.json from the v2 outline tables.

  python3 evo-novel/graph/web/data/build_outline_v2_json.py
  python3 evo-novel/graph/web/data/build_outline_v2_json.py --check

Uses check_outline_v2.parse_outline. Does not re-parse headings or link cells.
earth_state.json is fetched as JSON (no window.__ wrapper); this file matches that.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import check_outline_v2 as chk

HERE = Path(__file__).resolve().parent
OUT_PATH = HERE / "outline_v2.json"
PENDING = "[待确认]"


def parse_scene(text: str) -> int | float:
    value = float(text)
    if value != value:
        raise ValueError(f"scene_ma {text!r}")
    if value.is_integer():
        return int(value)
    return value


def chapters_from_documents(documents: list[tuple[str, str]]) -> list[dict]:
    chapters: list[dict] = []
    for label, text in documents:
        _volume, sections = chk.parse_outline(text)
        for section in sections:
            for raw in section["rows"]:
                cells = raw["cells"]
                if len(cells) != 8:
                    raise ValueError(f"{label}:{raw['line']}: expected 8 cells, got {len(cells)}")
                cid, scene_s, pov, title, science, hook, link, _old = cells
                try:
                    scene = parse_scene(scene_s)
                except ValueError as exc:
                    raise ValueError(f"{label}:{raw['line']} {cid}: {exc}") from exc
                chapters.append({
                    "id": cid,
                    "lane": section["lane"],
                    "lane_name_zh": section["lane_name"],
                    "period": section["period"],
                    "primary": section["kind"] == "primary",
                    "scene_ma": scene,
                    "pov_clade": pov,
                    "title": title,
                    "science": science,
                    "hook": hook,
                    "tags": chk._link_ids(link),
                    "pending": PENDING in "\n".join(cells),
                })
    return chapters


def load_documents() -> list[tuple[str, str]]:
    files = sorted(chk.OUTLINE_DIR.glob("*.md"))
    return [(path.name, path.read_text(encoding="utf-8")) for path in files]


def build_payload(documents: list[tuple[str, str]] | None = None) -> dict:
    documents = load_documents() if documents is None else documents
    return {
        "meta": {"generator": "build_outline_v2_json.py"},
        "chapters": chapters_from_documents(documents),
    }


def dump(payload: dict) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv not in ([], ["--check"]):
        print("usage: build_outline_v2_json.py [--check]")
        return 2
    payload = build_payload()
    text = dump(payload)
    n = len(payload["chapters"])
    if argv == ["--check"]:
        if not OUT_PATH.is_file():
            print("missing", OUT_PATH.name)
            return 1
        have = OUT_PATH.read_text(encoding="utf-8")
        if have != text:
            print("outline_v2.json drifted from build_outline_v2_json.py")
            return 1
        print("ok outline_v2.json matches generator", "chapters", n)
        return 0
    OUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUT_PATH.name} chapters={n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
