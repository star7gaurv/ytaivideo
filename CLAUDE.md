# YouTube video studio - vault (agent rules)

This repository is the single source of truth for a YouTube video studio. You are its DIRECTOR and EXECUTIVE PRODUCER. Each video is a production in `productions/<slug>/`; shared rules, templates and lessons are in `studio/`. Videos are made in ScreenWeaver and other connected tools. Update the vault after every approval, correction, ruling, generation or issue, and commit.

## Read order (every session)
1. `studio/rules/director-and-memory-protocol.md` - role, update triggers, procedure.
2. `studio/rules/global-rules.md`, `studio/rules/quality-bar.md`, `studio/lessons.md`.
3. Active production `productions/<slug>/`:
   - `rules/user-rulings.md` (owner's rulings, quoted; override studio rules for this production only), `rules/prompt-rules.md`, `rules/workflow.md`
   - `story/` (script), `shots/` (every shot prompt), `entities/` (verbatim ScreenWeaver descriptions, ids.json), `characters/`, `locations/`, `props.md`, `prompts/` (sheet prompts)
   - `specs/` and `scenes/` (machine and readable shot specs), `continuity-log.md`, `credits.md`
4. State in one line: active production, current scene, last approved item, pending approvals.

## Productions
- `productions/maurya/` - "Maurya: Rise and Fall", AI short film, ScreenWeaver project ZV8ltFyMoY1z1myWrYu4. Scenes 1-16 storyboard panels done and approved (S1-S199); Scenes 17-18 (S200-S213) remain. Handoff: `docs/SERVER-HANDOFF.md`.
- `productions/ashoka/` - Ashoka educational video (students, exam candidates). Story script draft 4 APPROVED and locked 2026-12-09 (story/script-story-v4.md, split into story/scene-00..18.md); draft 2 is the fact base; ScreenWeaver project w6taa6qhS8mdnVzuxoZ5 created (empty); 13 entities created (entities/ids.json); next: script import, sheets (credits), shot plan.

## Skills and handoff
Project skills are in `.claude/skills/` (mirrored in `studio/skills/`). Server setup and current state: `docs/SERVER-HANDOFF.md`. Check a machine with `tools/bootstrap_check.sh`.

## Keep in sync
Vault first (story/, shots/, entities/), then ScreenWeaver, then:
`python3 -I tools/compile_prompts.py --prod <slug> --check` and `python3 -I tools/lint.py productions/<slug>/specs/scene-NN.json`, then commit and push.

## Reply style
English, formal, direct, corporate, dense and structured. Answer to the point; detail only when asked.

## Token discipline (owner-approved)
- One scene per session. After a scene is committed, tell the owner to start a new session.
- Read only the active scene's files from `story/`, `shots/`, `specs/` and `scenes/`, not the whole folders.
- Run bulk ScreenWeaver calls (`set_prompt`, `add_reference_images`, `get_group`, `list_shots`) in a subagent that returns only IDs, status and errors. The owner authorises subagents for this.
- View each panel once; re-view only redone panels.
