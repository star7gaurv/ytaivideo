#!/usr/bin/env python3
"""Expand shots/scene-NN.md into the exact action texts ScreenWeaver receives.

Usage: python3 -I tools/compile_prompts.py [--prod SLUG] [--check] [scene numbers...]
  --prod   production folder under productions/ (default: maurya)
  --check  only validate (every handle known, every {{VO:...}} resolved), print counts.
Output (default): prints  label<TAB>expanded text  for each shot of the given scenes.
"""
import json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_slug = "maurya"
if "--prod" in sys.argv:
    _i = sys.argv.index("--prod")
    _slug = sys.argv[_i + 1]
    del sys.argv[_i:_i + 2]
ROOT = os.path.join(REPO, "productions", _slug)
IDS = json.load(open(os.path.join(ROOT, "entities", "ids.json"), encoding="utf-8"))
HANDLE = re.compile(r"@(characters|places|objects)\.([a-z0-9_]+)")
VO = re.compile(r"\{\{VO:([^}]+)\}\}")
EXTRA = {"[+ plains]": "@places.plains_and_palace_of_pataliputra",
         "[+ court-streets]": "@places.pataliputra_court_and_streets"}


def paragraphs(scene):
    text = open(os.path.join(ROOT, "story", f"scene-{scene:02d}.md"), encoding="utf-8").read()
    out = []
    for block in re.split(r"\n\s*\n", text):
        for line in block.split("\n"):
            line = line.strip()
            if line and not line.startswith(("#", "Scene id", "ACTION:")):
                out.append(re.sub(r"^[A-Z' ]+(\([^)]*\))*( \([^)]*\))?:\s*", "", line))
    return out


def expand(scene, body, errors):
    paras = paragraphs(scene)

    def vo(m):
        key = m.group(1).strip()
        hits = [p for p in paras if p.startswith(key)]
        if len(hits) != 1:
            errors.append(f"scene {scene}: VO key {key!r} matched {len(hits)} paragraphs")
            return m.group(0)
        return hits[0]

    def handle(m):
        kind, name = m.group(1), m.group(2)
        if name not in IDS[kind]:
            errors.append(f"scene {scene}: unknown handle @{kind}.{name}")
            return m.group(0)
        return f"@#{IDS[kind][name]}-story-element"

    for k, v in EXTRA.items():
        body = body.replace(k, v)
    return HANDLE.sub(handle, VO.sub(vo, body))


def shots(scene):
    text = open(os.path.join(ROOT, "shots", f"scene-{scene:02d}.md"), encoding="utf-8").read()
    for m in re.finditer(r"^## (S\d+[A-Z]?) \|([^\n]*)\n(.*?)(?=^## |\Z)", text, re.S | re.M):
        yield m.group(1), m.group(2).strip(), m.group(3).strip()


def main(argv):
    check = "--check" in argv
    scenes = [int(a) for a in argv if a.isdigit()] or list(range(1, 19))
    errors, total = [], 0
    for sc in scenes:
        for label, meta, body in shots(sc):
            total += 1
            text = expand(sc, body, errors)
            if not check:
                print(f"{label}\t{text}")
    print(f"{total} shots, {len(errors)} errors", file=sys.stderr)
    for e in errors:
        print("ERROR", e, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
