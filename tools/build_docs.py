#!/usr/bin/env python3
"""Generate scenes/scene-NN.md from specs/scene-NN.json.

Usage: python3 -I tools/build_docs.py specs/scene-04.json scenes/scene-04.md
"""
import json
import sys


def build(src, dst):
    spec = json.load(open(src, encoding="utf-8"))
    lines = [
        f"# Scene {spec['scene']}: {spec['title']}",
        "",
        "Generated from the spec file. Edit the JSON, not this file.",
        "",
        "| Shot | Location | Size | Camera | Characters | Status | Media |",
        "|---|---|---|---|---|---|---|",
    ]
    for s in spec["shots"]:
        media = s.get("panel_media") or s.get("draft_media") or ""
        lines.append(
            "| {id} | {loc} | {size} | {cam} | {chars} | {status} | {media} |".format(
                id=s["id"],
                loc=s.get("location", ""),
                size=s.get("shot_value") or "",
                cam=s.get("camera") or "",
                chars=", ".join(s.get("characters", [])),
                status=s.get("status", ""),
                media=media,
            )
        )
    lines.append("")
    open(dst, "w", encoding="utf-8").write("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: build_docs.py SPEC.json OUT.md")
    build(sys.argv[1], sys.argv[2])
