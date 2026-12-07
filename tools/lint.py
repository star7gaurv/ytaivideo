#!/usr/bin/env python3
"""Lint scene specs before any credits are spent.

Usage: python3 -I tools/lint.py specs/scene-04.json
Exit code 1 if any ERROR is found. WARN lines are advisory.
"""
import json
import sys

CLOSE = {"close-up", "medium-close-up"}
HEAVY = {"extreme-wide", "long"}


def lint(path):
    spec = json.load(open(path, encoding="utf-8"))
    locations = set(spec.get("locations", []))
    banned = [t.lower() for t in spec.get("forbidden_terms", [])]
    errors, warns = [], []
    prev = None
    for s in spec["shots"]:
        sid = s["id"]
        if s.get("location") not in locations:
            errors.append(f"{sid}: unknown location {s.get('location')!r}")
        if s.get("staff_hand") not in (None, "right"):
            errors.append(f"{sid}: Chanakya's staff must be in the RIGHT hand")
        if s.get("shot_value") in CLOSE and len(s.get("characters", [])) > 1:
            errors.append(f"{sid}: close-up must have one named character")
        text = " ".join(str(s.get(k, "")) for k in ("camera", "notes")).lower()
        for term in banned:
            if term in text:
                errors.append(f"{sid}: forbidden term {term!r}")
        if s.get("shot_value") is None or s.get("camera") is None:
            warns.append(f"{sid}: shot size or camera not specified yet")
        if (
            prev
            and prev.get("location") == s.get("location")
            and prev.get("shot_value") == s.get("shot_value")
            and prev.get("camera") == s.get("camera")
            and prev.get("characters") == s.get("characters")
        ):
            warns.append(f"{sid}: same camera and characters as {prev['id']} (copy risk)")
        if (
            prev
            and prev.get("location") == s.get("location")
            and prev.get("shot_value") in HEAVY
            and s.get("shot_value") in HEAVY
        ):
            warns.append(f"{sid}: two wide shots in a row at {s.get('location')}")
        if s.get("status") == "approved" and not s.get("panel_media"):
            errors.append(f"{sid}: approved without panel_media")
        prev = s
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(spec['shots'])} shots, {len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: lint.py specs/scene-NN.json")
    sys.exit(lint(sys.argv[1]))
