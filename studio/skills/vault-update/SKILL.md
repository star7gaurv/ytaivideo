---
name: vault-update
description: Update the GitHub vault after any approval, correction, ruling, prompt change, generation or discovered inconsistency in a video production, and close out a scene when all its shots are approved. Use whenever the owner approves or rules on something, after changing a prompt, description, script line or ScreenWeaver item, or when a scene is done.
---

# Vault update

The vault is the single source of truth; chat is not.

| Trigger | Update |
|---|---|
| Approval of a shot or draft | specs, scenes, continuity-log, credits |
| Owner ruling or correction | user-rulings.md (verbatim quote and date), then affected rule or prompt |
| Prompt, description or script change | story/, shots/, entities/ first, then ScreenWeaver |
| Look of a character, place or prop changes | characters/, locations/, props.md, entities/ |
| Generation run | credits.md |
| Failure or redo | prompt-rules.md, and studio/lessons.md if general |
| Inconsistency found | continuity-log.md open issues, and tell the owner |

Procedure: edit the vault; apply to ScreenWeaver only if approved or a pre-approved free edit; run compile_prompts.py --check and lint.py; commit with what and why plus the attribution lines; push; report in one short block. Record only what the owner said or a tool proved, label uncertain items UNCONFIRMED, never edit the owner's narration, and never delete or restore story elements unasked.


## Scene wrap-up (when all shots of a scene are approved)

1. Confirm every shot in specs/scene-NN.json is approved with panel media and that ScreenWeaver shows the same panels (list_shots / view_media). Report any mismatch; never claim a fix that a tool result does not show.
2. Run `python3 -I tools/compile_prompts.py --prod <slug> --check` and `python3 -I tools/lint.py productions/<slug>/specs/scene-NN.json`; fix errors.
3. Regenerate scenes/scene-NN.md with tools/build_docs.py.
4. Update continuity-log.md (open issues, resolved), credits.md (credits spent this scene), prompt-rules.md or studio/lessons.md (new failures and causes), and the Status line in CLAUDE.md.
5. Director's review of the whole scene in at most five lines: continuity, pacing and shot variety, realism, hook or story risk, setup needed in later scenes.
6. Commit and push with an attribution line, then report status, Director's notes and the one decision needed.
