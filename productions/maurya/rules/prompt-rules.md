# Prompt rules (learned from S37-S46)

Evidence: 16 images were generated for 10 shots (S37-S46); the 6 redos were all location, camera or crowd problems, never character faces. The rules below target exactly those.

## Structure (fixed order)
1. Style prefix: "One single photorealistic live-action cinema film still, 16:9, ancient India (4th century BCE), 35mm lens, subtle film grain, natural skin and cloth texture, warm afternoon light, restrained natural grade. Not 3D, CGI, previs or illustration. Full-bleed single frame, no text, captions, watermark or border. The narrator never appears."
2. Identity line: "Every named character appears exactly once and matches his reference sheet in face, hair and clothing; never copy reference-sheet backgrounds or extra views."
3. LOCATION line with the place reference (a sheet or place element), plus an explicit camera position.
4. CHARACTER lines, each with its sheet token and 5-8 words of visible description (age, hair, cloth colours).
5. SHOT line: shot size, angle, movement, ONE action, screen direction (who looks left or right), foreground and background.
6. Negatives: who is NOT in the frame.

## Rules
- Cite the boulder sheet whenever the boulder is seen whole at a distance; text alone produced a rectangular block (S48 draft 1).
- Never cite a past still that has the same camera. The model copies composition (S41 first draft was a copy of S37). If a past still is cited, label it "LOOK ONLY, do not copy its composition, camera or people" and prefer a place sheet instead.
- Identity comes from character sheets. Place comes from place sheets. Past stills only for costume and light.
- Reference budget: cost grows with references. Observed estimates: 2 refs ~7 credits, 3 refs ~9, 4-5 refs ~12, 7 refs ~19. Use at most 4.
- One named character per close-up.
- Always state screen direction. Standing convention for the tree scene: headman's son frame left of the boulder, potter's son frame right, Chanakya at the left edge; in dialogue cut-aways the potter's son looks left, the headman's son looks right, the boy king looks left (to the headman's son) when speaking.
- Give ages and proportions explicitly. The headman's son drifts older and plumper than "about ten"; say "child of about ten, rounder face, not a heavy or adult face".
- Costume colour rule: only the headman's son wears rust-red/ochre and gold; every other child wears undyed cream, pale grey or earth-brown, no gold.
- Boulder: one low, flat-topped, weathered grey-brown boulder, only waist high to a child, at the foot of the tree.
- The path must be shown open and visible whenever Chanakya arrives or walks.
- Different shots at the same location need different camera positions.
- Default sheet templates of ScreenWeaver say "3D previs". Replace them with the photorealistic live-action wording before generating a sheet (done for GUARDIAN; other sheets not yet checked).

- Interior sheets before the 1st century CE: state "no statues, idols or religious images" (the study room sheet added a Buddha figure). State the same in exterior shots with monumental buildings (S71 shows doubtful figures by the entrance).

- A child "charging in anger with a sword" was rejected by the image safety filter (S63, no charge). Word it as a supervised practice lesson with blunt wooden practice swords, opponents apart.
- State a hand prop's shape (sword guard) and small prop colours (pebbles) in every shot that shows them (S63/S64 sword, S68/S70 pebbles drifted).

- State a sword as "plain ancient Indian iron sword, broad blade, no crossguard"; unstated swords come out medieval European (S77, S78).
- In a retreat or march, state which way the men move relative to the landmark behind (S76 men ran toward the city).
- For an unnamed group that recurs, restate its dress and weapons in every shot (S73-S75 drifted from S72).

- A place sheet cited without a camera warning is copied: same layout in every wide (Scene 15). State "LOOK ONLY, do not copy its composition or camera" on all but one master shot.
- A character sheet with a sheathed sword adds it to the shot; state "no sword, no sheath" when the hands or hips must be bare (S178, S184).

- Writing "no black bars, no letterbox, no strip" did not remove a top strip and produced bars (S197 redo). Do not name bars in prompts; crop a thin strip in the edit.

- A close-up with no BACKGROUND line gets an invented place (S204: tents, helmets). State the location in words in every shot, close-ups included.

## Cost per image (observed)
Reference sheet (place) 5; character sheet 3; shot draft 7-12 depending on references; 19 with seven references.
- When a cart wheel is held or refitted, state "no other loose wheel or part anywhere on the ground" (S49 draft 1 added a third wheel).
- An edit prompt did not move a staff to the other hand (S58). Regenerate with new blocking instead of editing hand swaps on distant figures.
- In a hand insert, state "exactly one hand in the whole picture, the other hand outside the frame" (S82 draft 1 added a second hand).
- Name the side of any wound ("bruise on his RIGHT cheek"); in a profile that shows the other side, state that the visible cheek is clean (S87 moved the bruise).
- An edit prompt did not move a bruise to the other cheek on a distant face (S78); remove the mark in one edit or regenerate.

- Never put several similar unnamed rulers in one frame (S3A: three near-identical kings, action unreadable). One ruler per shot, distinct age, build, colour, place and a visible task.
- New-shot panels were generated straight into the shot nodes (16 panels, 2026-12-12), against the draft-node step in workflow.md. Draft first; apply only after approval.
- Video audio block (S1, ScreenWeaver, Seedance 2.5, task cgt-20261213180021-2gbrk: "output audio may be related to copyright restrictions"; 0 credits kept). Cause not proven; likely generated music. Write audio as a plain field recording of named ambient sounds "and nothing else", and exclude music, score, instruments, drums and chanting.

## Crowd and army shots (owner ruling 2026-12-20, "Approve rules")
Evidence: S137 (escalator crowd, robotic faces) and S145 (near-still army, fake river) look like AI slop on MAGI-2 and on a HappyWan retry with the same panel and prompt, so panel and prompt decide the motion, not the model. Good Scene 2 crowd shots (S6, S7, S10, S12) had a camera move, a large foreground subject or strong natural motion, and a short motion-first prompt.
1. Panels: a crowd or army panel has a large foreground group or subject, varied poses and headings, overlapping figures and visible motion cues (dust, wind, banners, water). No grids, no evenly spaced single-file lines, no thousands of tiny uniform figures.
2. Camera: every wide crowd or army shot gets a slow move (pan, dolly or crane). No "camera static" on a wide multi-person shot.
3. Prompts: lead with the motion and use specific verbs and named dynamic elements (water speed, banners snapping, riders cantering). One action per group; never "stand still" or one generic action for the whole crowd.
4. Test first: one test clip per shot type (crowd, army, aerial), viewed by the director, before the rest are generated.
5. Cutting: a wide establishing shot that cannot be made lively is kept to 3-4 s and covered with a closer, livelier shot.
Open: S137, S143 (clip judged acceptable by director; owner's view pending), S145 and the ungenerated wide shots S148, S150, S156, S157, S158 (app labels) need review against these rules before generation.
