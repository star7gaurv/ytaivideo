# Maurya: Rise and Fall - film vault (agent rules)

This repository is the single source of truth for the AI short film "Maurya: Rise and Fall", produced in ScreenWeaver (project id `ZV8ltFyMoY1z1myWrYu4`). Read this file first in every session, then `rules/`, then the scene you work on. Update the vault after every approval, correction or new ruling, and commit.

## Read order
0. `rules/director-and-memory-protocol.md` - the director role and the vault update procedure.
1. `rules/user-rulings.md` - the owner's rulings, quoted. These override everything else.
2. `rules/prompt-rules.md` - how prompts are written and what went wrong before.
3. `rules/workflow.md` - approval flow, credits, ScreenWeaver mechanics.
4. `characters/`, `locations/`, `props.md` - canonical notes; `entities/` - verbatim ScreenWeaver descriptions and `ids.json`; `story/` - the script (Hindi narration and dialogue, never edited); `shots/` - every shot prompt.
5. `specs/scene-NN.json` (machine source) and `scenes/scene-NN.md` (generated, readable).
6. `continuity-log.md` and `credits.md`.

## Hard rules (summary; the quotes are in rules/user-rulings.md)
- Look: photorealistic live-action cinema. Never animated, 3D, CGI, previs or illustration. Historically sensible, ancient India, 4th century BCE. Settings look rich or advanced, not poor (the village: "a little bit rich", not grand).
- Language: Hindi only for narration and dialogue. Everything else (prompts, descriptions, notes) is English. Hindi lines are never changed and nothing is deleted without an explicit request.
- Approval: generate a draft in a separate node, show it to the owner, apply it to the shot only after approval. Free edits (prompts, descriptions, narrator links, framing, camera) are pre-approved: do them, report afterwards. A direct "generate" or "fix" counts as approval for one generation; always state the credits.
- Truth: no untrue information. Label uncertain or traditional items. The claim that clothes were "unstitched draped cloth" is NOT confirmed and must not be used in rules, descriptions or prompts.
- Narrator: never on screen, narration never written on the image.
- Chanakya: staff in the RIGHT hand in every shot. Tuft tied until the insult, loose after it. Back posture follows the reference sheet.
- Always tell the owner about any inconsistency you notice. Fix needed consistency in prompts and references yourself.
- Delete, rename or merge story elements only on explicit request, after a preview. Never restore deleted content unasked.
- Reply style: English, formal, direct, corporate, dense and structured. Answer to the point; give detail only when asked.

## Do not
- Do not cite a past still that shows the same camera angle as the new shot; the model copies it.
- Do not run `run_generations` with `maxCredits` before the estimate has been read.
- Do not claim a fix was applied unless the tool result shows it.

## Keep in sync
- Any prompt, description or script change goes into the vault first (story/, shots/, entities/), then into ScreenWeaver, then `python3 -I tools/compile_prompts.py --check` and `python3 -I tools/lint.py specs/scene-04.json`, then commit.
