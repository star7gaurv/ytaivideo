# Workflow

## Approval loop (per shot)
1. Read the shot spec in `specs/scene-NN.json` and the rules.
2. Build the prompt from the spec (style prefix, location, characters, shot, negatives).
3. Generate a DRAFT in the draft node, never in the shot itself.
4. View the draft, check it against the spec (see checklist), show it to the owner with the credit cost and an honest list of problems.
5. On approval: `set_shot_panel` to the approved media, update the shot prompt (set the approved image as the base reference), update the spec status, log credits and any decision.
6. On rejection: change the prompt, not the references, first; regenerate only after the owner says go.

## Risk tiers (proposed 2026-12-07, pending owner decision)
- Tier A (low risk): close-ups or medium shots of one character with a locked sheet. Generate in batches, review on a labelled contact sheet, approve by number.
- Tier B (high risk): wide shots, multiple named characters, new locations, prop continuity (cart, staff hand, crown). Review one by one.

## Checklist for every draft
Characters present once each and matching sheets (hair, cloth colours, age); staff in the RIGHT hand; location is the one in the spec; camera differs from the previous shot at the same location; eyeline matches the spec; no text or narrator; costume colour rule; boulder size; path visible when required; photorealistic, not CGI.

## ScreenWeaver mechanics (project `ZV8ltFyMoY1z1myWrYu4`)
- Draft node: the village production node `a50ef497-7480-4257-a079-cf92a222a38f-prod-gen` (model gpt-image-2.5-sunburst, 16:9, 1K). Its output is overwritten by each run; old media ids stay available.
- `add_reference_images` adds a node and appends its token to the prompt. `set_prompt` then rewrites the prompt; tokens not cited in the new prompt are disconnected, so re-add references after a rewrite.
- `run_generations` without `maxCredits` returns only an estimate. Call it again with `maxCredits` (estimate plus margin) after the owner has agreed. Read the estimate first.
- Place sheets: set the sheet prompt (story-gen node) to a photorealistic wording before generating.
- Shot panel prompts set with `set_prompt` become custom and no longer follow the action text.
- Story-element tokens look like `@#<entityId>-story-element`; media tokens look like `@#aiImageGen-<id>`.

## Credits
Tracked in `credits.md`. 1 credit = $0.005. Disclose the cost of every generation.
