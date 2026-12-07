# Maurya: Rise and Fall - film vault

Markdown vault and tooling for the AI short film "Maurya: Rise and Fall" (ScreenWeaver project `ZV8ltFyMoY1z1myWrYu4`).

- `CLAUDE.md` - rules for any Claude session; read first.
- `rules/` - owner rulings, prompt rules, workflow.
- `characters/`, `locations/`, `props.md` - canonical descriptions with ScreenWeaver ids.
- `specs/` - machine-readable shot specs; `scenes/` - generated tables.
- `tools/lint.py` - checks specs before credits are spent; `tools/build_docs.py` - regenerates `scenes/`.
- `continuity-log.md`, `credits.md` - running logs.

Usage:

    python3 -I tools/lint.py specs/scene-04.json
    python3 -I tools/build_docs.py specs/scene-04.json scenes/scene-04.md
