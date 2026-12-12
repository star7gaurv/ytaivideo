# Scene 2 fixes, drafts (2026-12-12; both applied)

## Director's notes, before drafting
- BLOCKER S8A: the live scene skips Greece and Hydaspes (paragraph 2: about 20 s of narration against 12.2 s of live shots; 20.5 s with S8A). An approved panel already exists; restoring needs no generation.
- BLOCKER S13B: the city draws tiered East Asian roofs and the treasure heap reads as game art. It is the first view of Magadha in this scene and must match the timber Pataliputra of Scenes 9-17.
- Not covered here (open WARNINGs): grade jump on S9, S13A, S13D, S17; S14-S16 repeat one camp axis.

## S8A - restore after S8 (0 credits)
Extreme-long, pan-right, 8.3 s. Action text as in [[../shots/scene-02]]. Panel: 663c6d3d-0f8f-4ce8-883b-54bb8c3891c6-0 (approved 2026-12-12).
Note with this panel: helmet crests and strip cuirasses lean Roman, the same kit fault as Scene 11 (WARNING).

## S13B - redraw (about 8 credits, one draft)
Live check 2026-12-12 (media 33aabd10): tiered East Asian roofs, gold heaps, king posed to camera. Live framing is medium dolly-in; on apply set it back to extreme-long, pan-right.
New action text:
Extreme long shot: across a broad river, the great walled timber city of Magadha; in the foreground, on the timber terrace of his royal hall, @characters.dhananda, the Nanda king, sits on his throne beside chests of treasure, at @places.magadha_kingdom. The voice-over continues.

Panel prompt = HEAD + `ACTION:` token + SHOT + TAIL from [[panels-scene-01-02-new]]. SHOT block:

SHOT: extreme long shot, high, warm late-afternoon light, one continuous real location. Lower-left third: the open terrace of a timber palace hall with plain wooden pillars; the king, small but clearly recognisable, sits on a low carved wooden throne with gold fittings, facing screen-left; two attendants in plain cotton beside three open iron-bound chests of small flat punch-marked silver coins and a few bronze vessels. Beyond: a very wide silt-brown river with wooden boats, and across it the timber city stretching to the horizon behind a long wooden palisade with square watchtowers. Every roof is a broad straight-ridged gable or barrel vault of thatch or wooden shingle with straight eaves, one roof level per hall. Only one king.

## Result (2026-12-12, owner: "Yes, both")
- S8A restored (shotId 69e6f0ce-e3be-4b39-894c-862c392096f5), panel 663c6d3d as-is, 0 credits. The app appended the Indus place tag to the new shot; removed with update_shot.
- S13B draft: d5e0e6d8-fbcc-49f1-be1d-c6e802ac61c2-0 (gpt-image-2.5-sunburst, 1K, 5 credits), draft node a50ef497 prod-gen. NOT applied.
- Prompt change against the draft above: no @places.magadha_kingdom reference and no `ACTION:` token; Dhananda attached through the story-gen sheet node.
- Cause of the East Asian roofs: the MAGADHA KINGDOM reference sheet (52496fb3, story-gen) itself shows tiered roofs.
- Notes on the draft: faults of the live panel gone (silver coins, one king matching his sheet, timber city). WARNING: two small tiered pavilions on the far skyline; king looks screen-right, the prompt asked screen-left. IDEA: the gilt high-backed throne reads slightly European.
- On apply: set_shot_panel; new action text in shots/scene-02.md and live; live framing is inherited from the S13 chain (medium, dolly-in), so the continuation link must be cleared to set extreme-long, pan-right.

## Applied (2026-12-12, owner: "Yes, apply it")
- S13B (shotId 7e728914): panel d5e0e6d8; action text updated in vault and live; continuation link cleared; extreme-long, pan-right; shot panel prompt set to the draft prompt (custom).
- S13C and S13D unlinked too, or they would have inherited S13B's framing: now extreme-long crane and close-up static, as in the vault.
