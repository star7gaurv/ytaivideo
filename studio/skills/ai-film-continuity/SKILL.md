---
name: ai-film-continuity
description: Keep an AI-generated film or YouTube video consistent in ScreenWeaver. Use whenever writing or editing shot prompts, reference-sheet prompts, entity descriptions, shot lists or continuity checks, drafting a shot panel, or when the user mentions continuity, consistency, reference sheets, characters, props, locations, or shots drifting between frames. Vault rulings override this skill.
---

# AI film continuity (ScreenWeaver)

Video and image models are stateless: every shot is a fresh guess unless the prompt and references carry the look. Consistency comes from one canonical description per asset, reused unchanged, and from checking every shot against it. This skill borrows its method from the MIT-licensed `director-skills` suite (0xhughs) and adapts it to the vault and ScreenWeaver.

## Precedence
Production rulings (`productions/<slug>/rules/user-rulings.md`) override this skill, `studio/rules/`, and any third-party skill. If this skill and a ruling disagree, follow the ruling and log the conflict in continuity-log.md.

## Before writing any prompt
1. Read the production's rulings, prompt-rules, the shot's scene (story/, shots/), and the entity descriptions it cites (entities/).
2. List the shot's assets: characters (with state: e.g. hair tied or loose), costume, props, location, time of day.
3. Separate immutable anchors (face, build, costume, prop design, location layout) from mutable state (emotion, hair state, damage, light, position). Anchors live in entity descriptions and reference sheets; the shot prompt states only what changes.

## Writing a shot prompt
- Cite entities by their ScreenWeaver handle so the reference sheet carries identity; do not re-describe what the sheet already shows.
- One action per shot. State shot size, angle, camera movement, lens feel, light direction and quality, and the single beat of emotion.
- Never cite a past still that has the same camera angle as the new shot; the model copies it.
- Keep style words consistent with the production's style ruling; never add terms from its forbidden list.
- Put narration in the language the production sets, exactly as the owner wrote it; everything else in English.

## Reference sheets
- Create sheets before shots. Character sheets: four full-body views plus a face close-up, neutral pose, plain background. Place and prop sheets: single wide view or four views, empty, no people.
- Replace any default template wording that contradicts the production style (e.g. "3D animated previs" in a photoreal film).
- Add the period or setting line to every place sheet. Record each sheet prompt in the vault (prompts/).

## Check every draft before showing it
Continuity (hand holding props, hair state, costume, location), realism and period accuracy, framing versus the previous and next shot (eye-lines, direction of looks, variety of size and angle), and artefacts (extra fingers, text on image, narrator on screen). Report problems as BLOCKER, WARNING or IDEA with the shot id.

## When a draft fails
Diagnose one cause at a time (reference too weak, prompt contradicts reference, copied angle, ambiguous action). Fix the prompt or reference, regenerate once, and record the cause in prompt-rules.md or studio/lessons.md. Estimate credits and get approval before each generation.
