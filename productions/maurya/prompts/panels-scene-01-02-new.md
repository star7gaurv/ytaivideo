# Panel prompts for the letter shots of Scenes 1-2

Set as custom panel prompts in ScreenWeaver. The template cannot be used: it asks for a 3D previs and copies the preceding panel. Model nano-banana-2, 16:9, 1K. The changed original shots (S1, S5, S9, S13, S14, S17) keep their custom prompts, which read the action text directly.

Every prompt = HEAD + `ACTION: @#shot-<shotId>-shot.action_visual` + SHOT block below + TAIL.

HEAD: One single photorealistic live-action cinema film still, 16:9, ancient India (4th century BCE) unless the action says otherwise, 35mm lens, subtle film grain, natural skin and cloth texture, restrained natural grade. Not 3D, CGI, previs or illustration. Full-bleed single frame, no text, captions, watermark or border. The narrator never appears. Every named character appears exactly once and matches their reference in face, hair and clothing.

TAIL: Weapons are ancient: any sword is a plain iron sword with a broad blade and no crossguard. No statues, idols or religious images. No gore.

## S3A
SHOT: medium shot, eye level. One continuous wide interior with three pillared timber throne bays side by side, not a split screen. One king per bay, three different men in different colours (red, indigo, saffron), each with spear-armed guards in cotton wraps closing in. Warm lamp light, tense faces.

## S4A
SHOT: long shot, slightly high. LOCATION: dusty valley below a north-western mountain pass at dusk. Foreground cold fire pit and broken wooden wheel, hoofprints leading away to screen-left. No people, no animals.

## S8A
SHOT: extreme long shot, high. LOCATION: ancient Greece, not India: white-stone city with tiled roofs and columns, blue sea and wooden ships behind, bright midday sun. The column marches to screen-right. Soldiers in short tunics, bronze helmets, round shields, long spears, packed from foreground to the city gate. No elephants.

## S11A
SHOT: medium shot, eye level. LOCATION: muddy Jhelum riverbank after battle, grey monsoon sky. Porus kneels right of centre facing screen-left, wounded but head held up, the fallen war elephant behind. Bare-headed and helmeted Greek soldiers in short tunics ring him from screen-left with lowered spears. No Alexander.

## S12A
SHOT: close-up, head and shoulders, eye level. Alexander alone, looking screen-right. LOCATION: muddy Jhelum riverbank, river soft behind, grey monsoon light. No other person in frame.

## S12B
SHOT: close-up, head and shoulders, slightly low. Porus alone, looking screen-left, chin raised. LOCATION: muddy Jhelum riverbank, river soft behind, grey monsoon light. No other person in frame.

## S13A
SHOT: extreme long shot, high. LOCATION: the Beas camp bank, broad swollen river, overcast rain sky. A thin, tired column in soaked short tunics, bronze helmets, round shields and long spears walks away from the camera toward the river. No elephants.

## S13B
SHOT: extreme long shot, warm late light. Foreground: an open timber-pillared royal hall terrace with the king on a golden throne, small but clear, heaps of coin and vessels around. Background: across a broad river, the great walled timber city stretching to the horizon. Only one king.

## S13C
SHOT: extreme long shot, high, from behind two Greek scouts crouching in the foreground at screen-left. Ranks of Indian war elephants and infantry with long bows and spears in cotton wraps packed edge to edge to the horizon, dust haze, hard daylight.

## S13D
SHOT: close-up, eye level. One Greek soldier, bare-headed, soaked brown tunic, holding a small plain clay keepsake with no figure or face on it, exactly two hands. LOCATION: rain-soaked Beas camp, tent cloth and grey river soft behind.

## Status (2026-12-12)
All 16 panels generated, 134 credits (owner-approved cap 150). Each viewed once.
Passed: S4A, S5, S11A, S12A, S12B, S13, S13B, S13C, S14.
Redo, clear faults (not yet approved):
- S1: no subcontinent view, no borders dividing the land.
- S8A: flat 3D render, not photoreal; war elephants in Greece.
- S13A: column walks toward the camera, not away to the river.
- S13D: modern-looking clothing; keepsake reads as a phone.
- S17: Alexander faces screen-right, not screen-left toward the sunset.
Minor, owner's choice:
- S3A: black bar across the bottom of the frame.
- S9: second warrior-like rider on the foreground elephants.

## Proposed fixes (2026-12-12, awaiting owner approval, nothing applied)
S3A becomes three 1.2 s shots, one per kingdom, for "हर राजा केवल अपनी सत्ता बचाने में लगा था।" (S3B and S3C are new continuations).
- S3A: Magadha, @characters.dhananda, deep red, night, timber hall, leans over a floor sand tray with river lines, moving clay markers; two ministers kneel opposite. Looks screen-right.
- S3B: Gandhara, lean grey-bearded king, indigo, daylight stone rampart terrace, points to the mountain pass; two commanders with spears follow the line of his arm. Looks screen-left.
- S3C: Avanti, young clean-shaven heavy-shouldered king, saffron, late afternoon pillared hall, hands a sealed cord-tied message to a travel-dusted rider; treasurer with coin chests behind. Looks screen-right.
- S1: straight-down view from very high, whole Indian peninsula outline with sea on three sides and Himalaya at top, land broken into many patches by wide dark ravines, a walled city in each; no place sheet cited.
- S8A: live-action photograph wording; marching Greek infantry only, no elephants, no Indian characters; no previs reference.
- S13A: camera behind the column, only backs and backpacks visible, faces unseen, river ahead at top of frame.
- S13D: bare arms, coarse sleeveless ancient Greek wool tunic pinned at one shoulder, no straps, shirt or buttons; keepsake is a round palm-sized unglazed clay disc on a leather cord.
- S17: camera fixed; setting sun at frame LEFT edge; Alexander's horse in side profile with head to screen-left; army wheels left behind him.
- S9: one elephant in foreground carrying exactly two men: Porus and a bare-chested driver in plain cotton.

## Drafts (2026-12-12, draft node, awaiting owner approval, no shot changed)

The split of S3A was rejected; it stays one shot. Model gpt-image-2.5-sunburst, 26 credits. Prompts are in the ScreenWeaver draft-node history (node a50ef497-7480-4257-a079-cf92a222a38f-prod-gen).

| Shot | Draft mediaId | Open point |
|---|---|---|
| S3A | 3529b013-86ae-49bf-8358-a1ec7056e022-0 | - |
| S1 | 2cb02712-dc7c-48e3-b4c5-dbcd7bbf5238-0 | borders read as map lines, not ravines |
| S8A | cb6fdb76-41a9-4fd0-beea-fea9accad667-0 | ship prows look Viking-like |
| S13A | d1fd98d0-0294-4f20-a538-e77768db2b43-0 | - |
| S13D | f1d3455a-2069-4cdf-a6ee-41c2161e11f5-0 | - |
| S17 | ab919391-7fc9-4b81-af4c-0e9712e4698b-0 | Greek helmets and kit lean Roman |
| S9 | d04f0106-3337-405a-9666-8c23e1d61651-0 | Indian infantry on the right bank looks Greek/Roman |

### Update 2026-12-12
- Applied on owner approval ("Yes, do both"): S3A 3529b013, S1 2cb02712, S13A d1fd98d0, S13D f1d3455a (shot panels and panel prompts set; S3A action text rewritten).
- Redo drafts, not applied: S9 6719822a-22ff-4eee-9895-ba84cf7495ff-0; S17 9854525a-1eda-40f9-876c-6880a60a1769-0; S8A 43ec3cf2-308e-4356-9ca7-7b6d577185ac-0 (ships fixed; horsemen face the city gate, so the column reads as marching in).
- Applied 2026-12-12 ("Yes, both"): S9 6719822a, S17 9854525a. S8A second redo, not applied: 663c6d3d-0f8f-4ce8-883b-54bb8c3891c6-0 (column marches out of the gate).
- Applied 2026-12-12 ("Yes, apply"): S8A 663c6d3d-0f8f-4ce8-883b-54bb8c3891c6-0.
- S1 border redo draft, not applied: 591d7945-5cdb-4059-bb1f-bfca46ed8445-0.
- S1 city redo draft, not applied: 26f3ef8b-60e0-43cc-a408-f93e7e33d97a-0 (cities still mostly round).
- S1 kings-on-thrones map draft, not applied: 1d2ad936-f05b-4330-9899-bde73d0e3a8c-0.
- S1 kings map redo, not applied: 3b4d45b7-467e-4a5d-aa82-936663f66455-0 (d409d411 rejected: southern India cut off).
- Applied 2026-12-12 ("Yes, apply S1"): S1 3b4d45b7-467e-4a5d-aa82-936663f66455-0. S1 action text rewritten to match ("Yes, rewrite it"); panel prompt still the earlier custom text, so regenerating the panel would not reproduce it.
- S25 retreat draft, not applied: 905dcaf2-936d-42d8-b367-37e55aa3fdba-0.
- S25 retreat draft approved and applied 2026-12-13: 905dcaf2-936d-42d8-b367-37e55aa3fdba-0.
- 2026-12-13 S1 photoreal redraw draft (owner: "Only S1 map"), not applied: 6d71dbd3-eda4-42f1-8081-8a930a43ca89-0 (gpt-image-2.5-sunburst, 3 credits; aerial of five rival walled towns with banners and camps, replaces the kings-on-thrones map). Made on the unused production reference node of the KINGDOMS place (b2ea8ce8 prod-gen); its default prompt was restored, the draft stays as that node's output. Full prompt in that node's history.
- 2026-12-13 S1 new map draft (owner: "Draft a new map"), not applied: d45d5421-52c4-4b3f-806a-8400d8124a66-0 (gpt-image-2.5-sunburst, 3 credits, text-only prompt; photoreal India view from above, irregular thin golden borders). Same KINGDOMS prod-gen node, default prompt restored. Leftover disconnected Reference node aiImageGen-9ada23b1 (image 591d7945) in that group; delete only if the owner asks.
- 2026-12-13 Applied ("apply as it it"): S1 d45d5421-52c4-4b3f-806a-8400d8124a66-0. S1 action text rewritten to match; S1 panel prompt set to the text prompt of that draft.
