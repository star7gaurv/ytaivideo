---
name: scene-wrapup
description: Close out a scene or section of a video production. Use when all shots of a scene are approved, when the user says a scene is done or finished, or before moving on to the next scene.
---

# Scene wrap-up

1. Confirm every shot in specs/scene-NN.json is approved with panel media and that ScreenWeaver shows the same panels (list_shots / view_media). Report any mismatch; never claim a fix that a tool result does not show.
2. Run `python3 -I tools/compile_prompts.py --prod <slug> --check` and `python3 -I tools/lint.py productions/<slug>/specs/scene-NN.json`; fix errors.
3. Regenerate scenes/scene-NN.md with tools/build_docs.py.
4. Update continuity-log.md (open issues, resolved), credits.md (credits spent this scene), prompt-rules.md or studio/lessons.md (new failures and causes), and the Status line in CLAUDE.md.
5. Director's review of the whole scene in at most five lines: continuity, pacing and shot variety, realism, hook or story risk, setup needed in later scenes.
6. Commit and push with an attribution line, then report status, Director's notes and the one decision needed.
