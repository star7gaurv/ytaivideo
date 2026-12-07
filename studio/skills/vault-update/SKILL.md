---
name: vault-update
description: Update the GitHub vault after any approval, correction, ruling, prompt change, generation or discovered inconsistency in a video production. Use whenever the owner approves or rules on something, or after changing a prompt, description, script line or ScreenWeaver item.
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
