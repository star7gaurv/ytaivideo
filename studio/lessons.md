# Lessons learned (apply to all productions; newest first)
- Never cite a past still showing the same camera angle as the new shot; the model copies it.
- ScreenWeaver default reference-sheet templates say "3D Animated Film Previs"; replace with photorealistic wording for live-action productions.
- Sheet templates differ by model (nano-banana-2 vs gpt-image-2.5-sunburst); add the period/setting line to every place sheet.
- Draft cost scales with references: about 7 credits with 2, 9 with 3, 12 with 4-5, 19 with 7 (1 credit = $0.005).
- Verify facts (clothing, architecture, history) before putting them in rules or prompts; unconfirmed claims stay labelled.
- ScreenWeaver shot labels are numbered across the whole project. Insert a new shot as a continuation of the preceding shot (label S3A) or every later label shifts. A continuation inherits that shot's size and camera, so state the framing in its action text.

- ScreenWeaver timeline edits by page script: `triggerNodeChanges` changes the screen only and is lost on reload. Use the app's `onUpdateNodeData(nodeId, {clips})`, then reload and re-check before reporting.
- ScreenWeaver narrator dialogue box: each line must read NARRATOR: “text”, one script line per row, taken from the script and never pasted from a shot description (the raw @# ID gives "unknown reference"). Do not delete the NARRATOR prefix or quotes; unquoted or unprefixed text is not voiced.

- Crowd and army shots: when a retry on another model with the same panel and prompt gives the same near-still, uniform result, the cause is the panel and prompt, not the model. Give wide crowd panels a large foreground subject, varied figures and motion cues, add a slow camera move, write motion-first prompts with specific verbs, and test one clip per shot type before batching (Maurya S137, S145; owner-approved 2026-12-20).

## ScreenWeaver: regenerated panel may not become the selected panel (2026-12-20)
Regenerating a shot panel that already has an image adds a version but the selected output can stay on an older one; video nodes read the selected output. Before estimating a video, read the panel node (get_group) and confirm its output mediaId equals the approved panel; if not, call set_shot_panel (free). Cost of missing this: 80 credits.
