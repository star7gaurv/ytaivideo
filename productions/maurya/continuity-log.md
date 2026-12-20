# Continuity log

Open issues first, then newest entries at the bottom. Entries before 2026-12-10: [[continuity-log-archive]].

## Open issues (carried from the archive; not re-checked at archiving)
- Narration estimated longer than the shots: Scene 5 about 10 s, Scene 6 about 9 s, Scene 7 about 12 s. No voice test.
- Scene 16 narration dates the Brahmi breakthrough to 1837; NCERT Class 12 gives 1838. Owner to decide.
- Not verified for the period: Takshashila stone architecture; walls, shields, arms, dress (including the village mother's).
- Check mounted shots other than S168 for stirrups.
- Minor image points: S71 small white figures that may read as statues; S73-S75 dress and face variation; S63 stick has no guard; S70 shoulder cloth not on sheet; S50, S58 action text differs from the approved frame.
- No dusk location sheet (S59-S61). No fort captain sheet (Scene 8).
- Panel prompts of S1-S36 mostly unchecked; sheet and panel prompts not all exported to `prompts/`; sheet templates differ in model and wording.
- Channel name, niche, audience and length not set.

## Entries
- 2026-12-10 WARNING: S168 redo shows stirrups (not used in 3rd century BCE India); check other mounted shots; owner to rule.
- 2026-12-10 BLOCKER (Scene 15): S178 shows two blades, S184 shows a sword after it was dropped; WARNING: S176, S186 repeat the sheet camera. Redo pending.
- 2026-12-10 RESOLVED (Scene 15): S178, S184 sword continuity and S176, S186 repeated camera fixed by redo.
- 2026-12-10 BLOCKER (Scene 16): S195 shows Mahendra and Sanghamitra leaving the boat, not boarding. WARNING: S196 bare shoulder, S197 top strip. Redo pending.
- 2026-12-10 (Scene 16): S195, S196 fixed by redo. WARNING: S197 redo has letterbox bars; owner decision pending.
- 2026-12-10 BLOCKER (Scene 17): S204 background is not the parade ground and the sword is off the belt; redo pending.
- 2026-12-10 RESOLVED (Scene 17): S204 fixed by redo.
- 2026-12-11 Readiness audit, Scenes 1-2: panels, sheet citations and compile check pass; S10 has no stirrups. WARNING: ScreenWeaver durations differ from `shots/` (S10 19 s, S9 2.3 s, S2 1.3 s); S1, S3 architecture reads later than 4th c. BCE; S9 Porus not distinct from the second elephant rider; S17 Alexander faces screen-right although he turns back west. No video generators yet. Owner decision pending.
- 2026-12-11 RESOLVED (Scenes 1-2): owner approved the draft timing and video prompts ("Approve draft"); durations synced in ScreenWeaver and `shots/`. S1, S3, S9 panel points and the video model remain open.
- 2026-12-11 (Scene 1): MAGADHA and AVANTI sheets redone without domes or arches (16 credits); owner to approve before the S1, S3 panels. S18 uses MAGADHA: check.
- 2026-12-11 RESOLVED (Scene 1): owner approved the new sheets; S1, S3 panels redone without domes or arches (16 credits). WARNING (Scene 3): S18 still shows the old domed Magadha (same image as the old S1, media 5aa47642); proposed to set the new S1 image (e058571e) as its panel, free. Owner decision pending.
- 2026-12-11 RESOLVED (Scene 3): S18 panel redone as a closer palace view (8 credits). Voice-over check by word count (audio not heard): Scenes 1-2 at 2.0-2.5 words/s, acceptable. WARNING (Scene 3): Dhananda line S28 4.6 words/s, Chanakya vow S31-S33 3.0, plea S24-S25 2.8; ScreenWeaver durations also differ from shots/scene-03.md. No durations changed; owner decision pending.

- 2026-12-11: S1 video node added in the Scene 1 Production group (aiVideoGen-92dc65e8-b131-43ed-b6ba-07997c15a653): Seedance 2.5, 1080p, 5 s, audio off, S1 panel as start frame, prompt from prompts/video-paste-scene-01-02.md. Not generated yet; the UI shows no credit estimate. Balance before: 21,582.
- 2026-12-11: S1 video generated (media vid-8ed0bf60-ef43-4b4b-8eba-54a14f4945db, 574 credits). NOT REVIEWED: player shows "Offline / could not be loaded" after reload. Node audio setting read ON after generation (set OFF before it); verify on playback.
- 2026-12-11: S1 clip still "Offline". Browser request for the .mp4 on ScreenWeaver storage (firebasestorage.googleapis.com) ends net::ERR_ABORTED (canceled), no HTTP status; images load. Cause unknown. No regeneration; further video generation on hold.
- 2026-12-11: Owner replaced the S1 video node (now aiVideoGen-28205dd2-cffe-4779-b3d0-32c323d2f97e). Set: Seedance 2.5, 720p trial, 5 s, audio off, "My Higgsfield account" (owner: use Higgsfield video credits), S1 panel as start frame via the handle picker (no dragging). Not generated.
- 2026-12-11: S1 trial node references: start frame = S1 panel; reference image = MAGADHA storyboard sheet (added one prompt sentence "Use ... only as the architecture reference for the Magadha capital"). Owner: the already generated voice-over must come with the video; plan: pair clip with it in the Storyboard sound timeline after generation (not wired to the model audio input). Not generated.
- 2026-12-11: S1 node: owner asked for all references. Added @#ad-text (style) and voice-over sound-eabda372 as reference audio; prompt now cites style token and "No new speech" replaces "Ambient sound only, no speech". UI warning: "Reference images are ignored while a start frame is connected" (Magadha sheet unused). Narration line spans S1-S5. Awaiting owner on start frame mode. Not generated.
- 2026-12-11: S1 node fixed (owner: "fix it properly"): start-frame link removed; S1 panel and MAGADHA sheet are both reference images, panel cited as opening composition. Ignore warning gone, verified with get_group. Style text and voice-over sound-eabda372 stay connected. Not generated.
- 2026-12-11: S1 node audio on, sound sentence changed to ambient river/boats/birds. Node then seen "Generating..." (720p, 5 s, My Higgsfield account; not clicked by the agent). ScreenWeaver balance 21,008 -> 20,998, cause not verified. Result pending.
- 2026-12-11: S1 trial generated and playable (owner confirmed): vid-75681d5f-d814-4e37-8141-cde4e03a4eca, Seedance 2.5, 720p, 5 s, Higgsfield account. Node shows "Inputs changed since last run" (which input: unverified; audio in clip to be confirmed). Approval pending.

- 2026-12-11: S2-S5 video nodes added and set up on Scene 1 canvas (owner: "Approve setup"). References, prompts, durations 4/5/7/6 s, 720p, audio on verified by get_group; credit source switched to My Higgsfield account in the UI. Nothing generated.
- 2026-12-11: S2 720p generation started (owner: "Generate S2 only"), node aiVideoGen-c8d2df5a, Higgsfield. Output not yet received.
- 2026-12-11 ISSUE (Scene 1 audio audit, read-only): S2 clip (4.04 s) matches its panel but carries generated speech (owner: other language). Likely cause: full-scene voice-over wired as reference audio with audio generation on (agent setup error, same on S1 and S3-S5 nodes). Storyboard sound holds two voice-over clips (23.9 s + 17.7 s = 41.6 s) against one script line and 24.7 s of shots; second clip is probably an extra take (not heard). Scene 2: 4 lines, 4 audio nodes. Proposed fix awaits owner.

- 2026-12-11 RULING (owner): "from every video generation want background audio not voice over audio." Video clips carry background sound only; narration lives only in the timeline.
- 2026-12-11 Scene 1 S1-S5 video nodes: voice-over reference removed from all five prompts and edges (verified with get_group); explicit "no narration, no voice-over, no spoken words" added; audio ON; 720p 16:9; durations 5/4/5/7/6 s; credit source "My Higgsfield account". "market murmur" removed from S3 to avoid voices. Nothing generated. Existing S1 and S2 clips predate the change (S2 has speech; S1 audio not checked).
- 2026-12-11 Scene 1 shot check: S1 clip is one continuous crane rise that starts low on the river and ends on the panel composition. S5 panel: teacher's long tuft not visible (script and shot text require it) - OPEN. S4 panel: crested helmets at left edge look Roman - OPEN, minor. S1 panel: palace roofs read East Asian - OPEN, minor. Storyboard sound timeline still holds two voice-over clips (41.6 s vs 24.7 s of shots) - OPEN.
- 2026-12-11 ISSUE (Scene 1, S5): "Higgsfield refused this video under its content policy" (node aiVideoGen-4306219d, 8 s on the node, was 6 s at setup). Likely cause, not confirmed: reference sheet of BOY CHANDRAGUPTA (6ce470a9), a photorealistic bare-chested child from four angles. Proposed: remove that sheet from the S5 video node (panel already shows the boy small, from behind). Owner decision pending. Same risk for any video node citing a child sheet.
- 2026-12-11: get_group shows outputs on S1-S4 video nodes (S2 vid-e1b87fe1, 2 versions; S3 vid-1fced63c; S4 vid-e83dc317). Not reviewed.
- 2026-12-11 RULING (owner, S5 video): "no i don't want to remove boy Chandragupta reference sheet". Sheet stays referenced. Proposed instead: second, video-only boy sheet with a plain cotton upper cloth (same face and hair). Owner decision pending.
- 2026-12-11 S5 refusal checked in Higgsfield (connector): no S5 job and no charge. Two attempts each uploaded 3 of the node's 4 images (panel with the boy, kingdoms sheet, Chanakya sheet); the BOY CHANDRAGUPTA sheet is missing both times, so it was almost certainly rejected at upload. No reason text is exposed.
- 2026-12-11 ISSUE: the background-only S2 job (6cf1723d) was flagged "nsfw" and refunded, although it is a landscape (filter false positive). No background-only S2 clip exists on Higgsfield.
- 2026-12-11 S5: clothed boy sheet made (media a61339c2-0aaf-487a-b6a1-bb9474bb4581-0, node 6ce470a9-...-prod-gen, 8 credits); same face and hair, upper cloth. S5 video node now cites it instead of the bare-chested sheet (original unchanged). S5 video not generated. Node duration still 8 s (setup 6 s).
- 2026-12-11 S5 video accepted by Higgsfield with the clothed boy sheet (all 4 images uploaded; job 9d876744, 8 s, 56 Higgsfield credits). In progress, not reviewed.
- 2026-12-11 S5 clip completed (8.04 s, 1280x720, has audio track; speech not checked by ear). 4 frames viewed: dolly-out starts close behind the two and ends near the panel composition; boy bare-backed as in the panel and consistent; staff and cities consistent; teacher's knot reads in the close opening. Owner approval pending.
- 2026-12-11 RULING (owner): "Approve S5". S5 video approved (Higgsfield job 9d876744, 8 s; trim to 5.9 s in the edit).
- 2026-12-11 RULING (owner): "approved them as well". S3 and S4 videos approved (jobs ecacf2fd 5 s, 937aa6e9 7 s). 4 frames each viewed: both consistent with their panels; S4 cranes up from a high angle without sky and ends on the panel framing; crested Roman-like helmet at left remains (minor, accepted with approval). Audio not checked by the agent.
- 2026-12-11 RULING (owner): "scene one i completed". Scene 1 video is complete: S1-S5 accepted. S1 (job 075db33e) and S2 (job 57809d78) were generated with the voice-over audio reference, before the background-audio ruling; kept, not to be regenerated. Check their sound in the edit and mute if narration is audible.

## 2026-12-12 - Scene 2 video setup (S6-S11)
- Owner: "start scene 2 video"; scope "Yes, S6-S11" (S12-S17 deferred: credits).
- Six Seedance 2.5 video nodes added in the Scene 2 production group (browser), prompts from `prompts/video-paste-scene-02.md` applied via connector, all tokens resolved.
- Nodes/durations: S6 aiVideoGen-13c634a8 7 s; S7 aiVideoGen-56836f7c 6 s; S8 aiVideoGen-e9bedb81 4 s; S9 aiVideoGen-17b93b26 12 s; S10 aiVideoGen-9a651ea6 10 s; S11 aiVideoGen-b5c78352 8 s. 720p, 16:9, audio on.
- Cost S6-S11: 329 Higgsfield credits (balance 397). S12-S17 need 336 more.
- Not generated. Owner selects "My Higgsfield account" and presses Generate.
- 2026-12-12 live check (ScreenWeaver + Higgsfield): S6-S12 videos generated (jobs S6 5c35dd60, S7 04cceb5d, S8 8e33dc40, S9 80690ac7, S10 ba830271, S11 0cfbf820, S12 0cccf52d), 720p; not viewed or heard. S13-S17 not generated. Higgsfield balance 40.
- 2026-12-12 ISSUE (S12): node aiVideoGen-fc35aaf2 prompt holds only reference tokens: no motion instruction, no no-speech/no-music rules. Check the clip before accepting. An empty video node (aiVideoGen-88c7d838) is also on the Scene 2 canvas.
- 2026-12-12: Video nodes set up, not generated (Seedance 2.5, 720p, 16:9, audio on, background sound only). S12 prompt completed and set to 11 s (its existing 4 s output vid-35bcc955 predates the motion rules); S13-S17 (Scene 2) and S18, S19, S19A, S19B, S19C, S20 (Scene 3) created with prompts from prompts/video-paste-scene-02.md and -03.md. S19-S19C set to 4 s (model minimum); trim in edit.
- 2026-12-12 live re-check: 18 scenes, 226 shots live (vault 227). Higgsfield balance 40; S6-S12 clips unchanged, S13-S20 not generated. S1 latest map draft 3b4d45b7 viewed: nine kings on thrones, nine distinct thrones, India fills the frame; not applied, owner decision pending.
- 2026-12-12 ISSUE: S8A is in shots/scene-02.md (panel apply recorded) but not in the live Scene 2 (19 shots). Cause unknown; nothing recreated.
- 2026-12-12 ISSUE: live framing/camera differ from the vault on S11A, S12A, S12B, S13A, S13B, S13C, S13D (list in vault file is the intent). Not changed.
- 2026-12-12 ISSUE: Scene 1-2 shots were split and panels redone after the videos were generated. S1 and S9 panels replaced; new durations differ from video nodes (S8 clip 4 s, shot now 6.5 s; S9 12 s vs 4 s; S11 8 s vs 2.8 s). Unmade nodes S13-S17 still carry the old durations.
- 2026-12-12 Scene 1 storyboard/VO audit (8 panels viewed, nothing changed): each narration clause maps to one shot; total 24.1 s matches the estimated read (51 words, not yet recorded). Issues: S1A-S3 are three similar aerial wides after the S1 aerial; S1A roofs read as East Asian; S1 map looks illustrated beside live-action panels; S5 boy bare-chested, action says cotton tunic. Proposed: draft new S1A, S2, S3 panels at lower, closer angles (about 25 credits, awaiting owner).

## 2026-12-12 - Director's review, Scene 2 (19 live panels viewed; nothing changed)
Sync (read time estimated at 2.4 words/s, VO not recorded):
| Narration paragraph | Words | Read s | Shots | Shot s | Result |
|---|---|---|---|---|---|
| 1 Indus, Ambhi, Porus | 40 | 17 | S6-S8 | 19.4 | fits |
| 2 Greeks, Hydaspes | 48 | 20 | S8A, S9, S10 | 20.5 (live 12.2) | BLOCKER: S8A not live |
| 3 Battle, captive Porus | 50 | 21 | S11-S13 | 22.2 | fits |
| 4 Beas, mutiny, turn west | 75 | 31 | S13A-S17 | 36.9 | fits |
- BLOCKER S8A: missing live, so the lines on Greece and the name Hydaspes have no picture.
- BLOCKER S13B: Magadha has tiered East Asian roofs (not 4th century BCE India); gold heap and throne read as game art.
- WARNING S9, S13A, S13D, S17: visibly different grade and texture from the other panels (different image size, 1824x1024); S17 turns from monsoon to a painterly orange sunset with no transition.
- WARNING S8 to S9: Porus has no mahout in S8 and has one in S9; gold hair ornament present in S12B, not in S12.
- WARNING S11: a distant melee; Greek and Indian sides cannot be told apart.
- WARNING S14-S16: same camp, same axis three times; S16 Alexander does not clearly look east across the river.
- WARNING S9: tall blue Roman/medieval-style banners on the Greek bank (also banners in S7).
- IDEA S13: returning a sword does not clearly say "kingdom returned"; IDEA S10: dark specks in the sky to clean.
- Reads well: S6, S7, S11A, S12-S13, S13C, S15.

## 2026-12-12 - Whole-film timing check (film-overview.md; text only, panels of Scenes 3-18 not reviewed)
- Totals: 227 vault shots, 1261 s of shots, about 1146 s of narration.
- Large surplus of shot time over narration, to check for dead stretches: Scene 3 (+24 s), 15 (+23 s), 14 (+19 s), 8 (+18 s), 9 (+16 s).
- Slight shortfall: Scenes 5, 6, 7 (-5 s each), 11 and 13 (-4 s each).

## 2026-12-12 - Observer's notes, whole film (full script read; panels of Scenes 1-2 only)
- Sync (vault): every narration and dialogue line of all 18 scenes is linked to a shot, in story order. The link is per paragraph; sentence-to-picture match is checked only for Scenes 1-2. Live: S8A missing. VO not recorded.
- WARNING Chanakya: after S128 (tuft tied again, 4 s) he is absent from Scenes 11-17 and the script never says what became of him, although the Scene 1 hook rests on him. The tying of the tuft, the vow's payoff, is not shown or narrated.
- WARNING Scene 17: the fall (232-185 BCE) is told in two sentences with no causes, for a film titled "Rise and Fall".
- WARNING Scenes 11, 12, 16: dates and scholar facts follow one another with little story or open loop; viewer drop risk.
- WARNING Scenes 8 and 14: very little narration (42 and 44 words) for 35 s and 37 s; Scene 8 carries the strategy payoff.
- IDEA: show Chanakya tying the tuft in Scene 10; add a hook at the end of Scene 10 for the second half. Script or story changes need owner approval.

## 2026-12-12 - Director's review, Scenes 3-18 panels (199 live panels viewed; nothing changed in ScreenWeaver, nothing generated)
Review ordered by owner: "Yes, view all". S205 has no panel (cut to black, intended); S210-S212 reuse S33, S56, S182.
Overall: Scenes 3-10 are largely strong (one photoreal look, consistent Chanakya and Chandragupta; Scene 7 is the best-directed block, Scene 15 the strongest of the second half). Scenes 10-18 are mostly a different panel batch (1376x768, muted grade; Scenes 3-9 mostly 1824x1024, warm).

BLOCKER
- S154: Junagadh inscription carries invented Cyrillic-like letters (should be Brahmi).
- S201: modern painted relief atlas; breaks the live-action style (film rule 2) and the period.
- S136, S137, S140: Greek army wears Roman-looking muscle cuirasses, red cloaks and standards, not 305 BCE Hellenistic kit.
- S134, S135, S139, S142: adult Chandragupta (turban, beard) reads as a different man from the long-haired youth of Scenes 7-9; no bridging shot.
- S143, S150, S151: black bars at frame edges. S197: grey band at the top.

WARNING
- Pataliputra identity changes: S18 (stepped stone base, East Asian roofs), S22-S25 (Mughal/Rajput-style domed gatehouses through the doors), S30-S32 (another exterior), Scenes 9-17 (timber palisade, correct); S135 balcony is Mughal/Rajput carved stone.
- S19 to S25: throne moves from the end of the aisle to a side dais.
- S61, S71: Taxila with medieval battlement gate and Parthenon-like pediment.
- S97, S98: night almost black; unreadable on a phone. S115, S116: sudden deep-orange grade.
- S149: map of India assumes modern map knowledge (hand-drawn, less severe than S201).
- S175, S183, S189: near-identical lone-figure wides. S181: extreme mouth close-up (scripted) reads odd.
- S178-S188: Ashoka's moulded armour reads medieval/fantasy.
- S200: plain dusty throne unlike the golden one. S207: green flag reads modern; earlier banners saffron/red.
- Scenes 11-17: montage with few continuing characters; Chanakya absent after S128.

IDEA
- S128: show the tying of the tuft, not only the smile with tied hair.
- S206: the dropped circlet echoes S163 well; keep.

Proposed fix order (none approved): 1) Scene 2 (S8A, S13B); 2) S154, S201, S143, S150, S151, S197; 3) Greek kit S136, S137, S140; 4) adult Chandragupta S134-S142; 5) Pataliputra and gate identity S18, S22-S25, S135. A panel redraw is about 8 credits and needs approval; cropping the bars needs no generation.

## 2026-12-12 - Scene 2 fix drafts ("Scene 2 first")
- Live check: S8A confirmed absent (19 shots in Scene 2, 226 in project; its panel 663c6d3d is on no shot). S13B panel 33aabd10 confirms the BLOCKER.
- Drafts in `prompts/scene-02-fix-drafts.md`: restore S8A after S8 (no generation); redraw S13B (about 8 credits). Owner approval pending; nothing changed in ScreenWeaver.

## 2026-12-12 - Scene 2 fixes, part applied (owner: "Yes, both")
- S8A restored after S8 with panel 663c6d3d (0 credits). Live Scene 2 now 20 shots, 227 in project; paragraph 2 narration (Greece, Hydaspes) is back. Live labels after it shift by one (vault S8A shows as S9 in the app).
- S13B: one draft d5e0e6d8 (5 credits, total 2817). Not applied; awaiting approval. Details in `prompts/scene-02-fix-drafts.md`.
- Finding (WARNING): the MAGADHA KINGDOM reference sheet has tiered East Asian roofs and will pass them to any shot or video that cites it.
- Finding (WARNING): live framing of continuation shots comes from the chain head; correcting S11A, S12A, S12B, S13A-S13D needs the continuation link cleared.
- Applied (owner: "Yes, apply it"): S13B panel d5e0e6d8, action text, extreme-long pan-right. S13C and S13D unlinked and set to vault framing. Still mismatched live: S11A, S12A, S12B, S13A. Still open: Magadha reference sheet roofs.

## 2026-12-13 - Scene 2 live framing matched to vault
- Owner: "Yes, fix framing". S11A, S12A, S12B, S13A unlinked from their chains and set live: medium dolly-in, close-up dolly-in, close-up dolly-in, extreme-long crane. No credits.
- Verified with list_shots: all 20 Scene 2 shots match the vault's framing, camera movement and duration. Supersedes the "Still mismatched live" note.
- Open: Magadha reference sheet roofs.

## 2026-12-13 - Magadha sheet redraw drafted
- Draft b0aa5baf (prompts/magadha-sheet-draft.md), 5 credits, awaiting approval.
- Finding (WARNING): approved panels S1A and S26 show the same tiered palace as the old sheet.
- Sheet applied (owner: "Yes, apply, redraw"). S1A and S26 drafts awaiting approval. Two video nodes still link to the old sheet node; not changed.
- Applied (owner: "Yes, apply both"): S1A panel = b0aa5baf; app S26 (vault S18) panel = e13e8fd0; both panel prompts now custom photoreal. Scene 1 video not checked for the old palace.

## 2026-12-13 - Greek kit fix started
- Notes and sheet prompt in prompts/greek-kit-fix.md; S142 added to the affected shots. Owner approval pending; nothing generated.
- Seleucus sheet draft 1 = cf070b9f (3 credits), bearded; awaiting owner decision. Not applied.
- Seleucus sheet draft 2 = d535c99e (3 credits), recommended; awaiting approval. Not applied.
- Seleucus sheet d535c99e applied to the element. Drafts S136/S137/S140/S142 made (22 credits), none applied; S140 needs a redraw.
- Applied S136, S137, S142 Greek kit panels. S140 redraft 747790d4 awaiting approval.
- Applied S140. S138 draft e5364f25 awaiting approval. WARNING: S139 background is a flat wide river, unlike the mountain frontier in S138 and S140.
- Applied S138; Greek kit fix (S136-S138, S140, S142) complete. Open: S138 action line still says "bronze and red"; S139 river background differs from the frontier.
- S138 action line changed to "Greek bronze and blue" (story, shots, ScreenWeaver script and shot). Owner approved.

## 2026-12-13 - Fix batch: labels, bars, S154 draft
- Vault to app labels (app = vault + 8): S143=S151, S150=S158, S151=S159, S154=S162, S197=S205, S201=S209. This log uses vault labels.
- Applied (owner: "Yes, both"): black bars cropped off S150 and S151; panels replaced in ScreenWeaver.
- S154: Brahmi redraw draft 69b23cb7 (7 credits), awaiting approval. Supersedes the 2026-12-09 acceptance of a8f4a163, which carries Cyrillic-like letters.
- WARNING: S149 map insert shows the modern outline of India; redraw not approved.
- IDEA: the S153 lake panel is paler than its warm neighbours; grade in the edit.
- WARNING: two sessions used the village draft node at the same time. The S154 draft was made on node aiImageGen-df564cbf in the same group; the village node's S25 prompt was restored.
- Still open from the batch: S143 (bars), S197 (grey band), S201 (painted relief atlas).
- Applied (owner: "Apply the draft"): S154 panel = 69b23cb7; the script BLOCKER is closed. Accepted: two missing anusvara dots, letter forms older than about 150 CE.
- 2026-12-13 Scene 1 and 2 finalisation review (28 live panels viewed; owner wants a short video of both): proposed redraws S1 (game-art map), S2 (Greek pediment in Gandhara), S5 (boy bare-chested), S9 (Athens Parthenon). Owner chose S1 only ("Only S1 map"). Draft 6d71dbd3-eda4-42f1-8081-8a930a43ca89-0 awaiting approval; live S1 unchanged (3b4d45b7).
- 2026-12-13 RULING (owner) on S1 draft 6d71dbd3: "this does not show anciant india map". Rejected. S1 must show the map of ancient India. Earlier map drafts 591d7945 and 26f3ef8b shown again for choice; live S1 unchanged.
- 2026-12-13 S1 APPROVED and applied: photoreal India map d45d5421-52c4-4b3f-806a-8400d8124a66-0 replaces the nine-kings map 3b4d45b7 (still in panel history). Owner had asked for clearer borders, then ruled to apply it as it is. S1A panel generator and two video nodes read the S1 panel: existing S1 clips are out of date.
- 2026-12-13 S1 video regenerated from map panel d45d5421 (owner: "create video of shot 1"): Higgsfield job 8f3033b0-81f9-4e3b-adff-0741850ee7f2, Seedance 2.5, 720p, 5 s, background sound only, 35 credits, balance 5. Agent checked 4 frames: map and borders hold; Sri Lanka leaves the bottom edge in the last frame; audio not heard. Generated outside ScreenWeaver (not on the canvas). Awaiting owner approval.
- 2026-12-13 RESOLVED: S1 video job 8f3033b0 approved by the owner. In the edit: hold the last frame to 5.1 s and check the sound. The ScreenWeaver canvas still holds the old S1 clip. S1A video should also move gently downward.
- 2026-12-13: owner asked to import S1 video job 8f3033b0 into ScreenWeaver. Not done: import_media takes only PDF/images, and no video upload control was found on the Production canvas (quick look only; drag-and-drop not tried). Owner to drag the file in.
- 2026-12-13: Owner asked for a separate S1 video node. Added "Video (5)" (aiVideoGen-5a2d388b-533e-4921-b49b-e329fba114ec) to the Scene 1 production group: approved S1 video prompt with @#ad-text and the new S1 map panel, Seedance 2.5, 16:9, 720p, 5 s, audio on. Not generated; the node holds no clip (the approved clip is still to be imported by hand). The old node "Video" is unchanged.
- 2026-12-13 Scenes 1-2 finalised for video (owner: "finalize ecerything in scene 1 and scene2 for video production"). Added 11 video nodes, set 14 prompts and the lengths of all 18 clips to be generated (prompts/video-final-scene-01-02.md); read back from ScreenWeaver, all references resolved. No credits spent. BLOCKER: Higgsfield balance 5, about 630 needed (665 with S1 inside ScreenWeaver).
- WARNING: S1 node "Video" still holds the old river-capital clip and prompt; the approved S1 clip (job 8f3033b0) is not on the canvas. Use of "Video (5)" would regenerate it (35 credits).
- WARNING: S5 node prompt says backs to camera; the panel shows teacher and boy three-quarter front. Clip approved; check it against the panel in the edit.
- WARNING: Scene 1 storyboard sound holds two voice-over clips (41.6 s against 24.7 s of shots); not heard. Kept S6, S7, S10, S11, S12 clips are not viewed or heard.
- RESOLVED: the empty Text node (text-7e050711), added to Scene 1 production by a misclick, was deleted on 2026-12-13 (owner: "Yes, delete it").
- 2026-12-13 Video preparation (owner: "complete it and rename video names as per shot name ... prepare all the things for video generation"). Renamed all 29 video nodes on the Scene 1 and 2 canvases to shot labels: "Video (5)" is now "S1", the old "Video" is now "S1 OLD - do not use". No credits spent.
- Clip check (first frame against current panel; motion and sound not checked): S2, S3, S6, S7, S11, S12 match. S4 and S10 were made from panels since redrawn: moved to regenerate. S5 differs but the clip is approved and kept. Supersedes the earlier "not viewed" note for S6, S7, S10, S11, S12.
- Applied: S4 node length 7 to 5 s; S10 node length 12 to 4 s and prompt states Porus is seen from behind; S5 node prompt corrected to the panel framing (closes the S5 prompt warning).
- BLOCKER: Higgsfield balance 5; 693 needed for 99 s (728 with S1 regenerated inside ScreenWeaver).
- RESOLVED 2026-12-13: node "S1 OLD - do not use" (aiVideoGen-28205dd2) deleted on request; its clip vid-75681d5f remains in the Generation Center. Closes the old-clip S1 warning; the approved S1 clip (job 8f3033b0) is still not on node "S1". No credits spent.
- OPEN 2026-12-13 (BLOCKER for video): the ScreenWeaver Library lists the video runs as "Failed, 0 cr", including an S1 run seen running on 2026-12-13 (234 credits held, then returned). Failure reason not read; no successful ScreenWeaver-credit video run is confirmed. Who started the S1 run is UNCONFIRMED.
- 2026-12-13: S1 node (5a2d388b) read with output vid-8a2c5887, model "happywan", 8 s, 720p, audio on (vault spec: Seedance 2.5, 5 s). Credits UNCONFIRMED; clip not yet reviewed or approved. The new audio wording is still unproven on Seedance 2.5.
- 2026-12-13 First full cut, Scenes 1-2 (owner: "I do not want to go further"): voice-over audio exists (Scene 1 24.1 s; Scene 2 19.3 + 20.5 + 22.2 + 30.9 s) and matches the shot durations (24.1 s and 94.7 s). Open: S25 has no clip; S4, S8, S10, S14 clips are outdated; motion and sound of the other clips not reviewed. ScreenWeaver timeline has a Render button; render cost and clip-audio handling UNCONFIRMED. Assembly route awaits owner decision.
- 2026-12-13 RESOLVED: S25 now has a clip (HappyWan, vid-9535f8e6), so all 28 Scene 1-2 nodes have output. Owner accepts S4, S8, S10, S14 (see rulings); this closes the open points in the entry above. Still open: S8 4 s vs 7 s discrepancy not re-checked by playback; assembly in ScreenWeaver untested.

## 2026-12-13 First full cut rendered: Scenes 1-2 (ScreenWeaver, Final edit)
- Owner: "you do final seembly in  final edit in screenweaver".
- Timeline `videoTimeline-6d1f1ca9-2d98-4703-8728-adb3829a3f1f`: 28 clips in story order, 5 Hindi voice-over files, clip sound track at 27%. Render 1:58.7, 1280x720, 0 credits; in the ScreenWeaver library as "Timeline render". Persisted after page reload (timeline); not downloaded.
- Voice-over starts: 0, 24.1, 43.4, 63.9, 86.1 s. The 25.1 s file in the Scene 2 group (Magadha / Nanda line) is not used. Scene 2's first narration file sits in the Scene 1 group.
- Open: S8 clip is 4 s against a 6.5 s shot, so S9 starts about 2.3 s before its narration and S10 about 1.6 s early; in sync from S11. S6 is 0.4 s short, S7 0.6 s long. About 1.7 s of picture runs after the narration ends.
- UNCONFIRMED: sound has not been listened to; only sample frames were viewed (about 27 s and 115 s).

## 2026-12-13 Scene 2 voice nodes after the dialogue change
- Shot text S12, S15, S16, S17 (ScreenWeaver labels) updated; the battle passage is split across narrator, ALEXANDER, PORUS, narrator.
- Current nodes: sound-683c52d7 (narrator lead-in) and sound-542b4d05 ("Dialogue: ALEXANDER, PORUS, Voice-over"; no voices assigned yet; owner adds them).
- Open: sound-752b7717 holds hand-pasted text with speaker names (would be read aloud). sound-542b4d05 and sound-21c5824c both carry the Beas paragraph (would be heard twice). Nothing deleted. Final edit audio and render still use the old narration.

## 2026-12-13 Dialogue delivery tags
- Owner approved adding tags ("Yes, add tags"). Voice node sound-b127fa36 (replaces sound-542b4d05): Alexander "[calm] [curious]" (voice Callum), Porus "[long pause] [deep voice] [slowly, proud]" with "..." after "जैसा एक राजा" (voice David), closing narration "[warmly]" (Ranbir). Beas paragraph untagged. Verified after reload. Nothing generated by the agent.
- Tags are in the voice node only, not in script or shot text; a voice re-sync may overwrite them (UNCONFIRMED).
- Owner's earlier untagged takes (45.4 s, 45.8 s) are in the library. Take with tags not yet generated or heard.

## 2026-12-14 Alexander/Porus dialogue removed (owner)
- Scene 2 Porus exchange is narration again in the script and in shot text S12, S15, S16, S17 (ScreenWeaver labels), vault and ScreenWeaver. सिकंदर kept in the closing line.
- Voice nodes not edited; canvas not checked (browser tab unavailable). The dialogue node with Alexander/Porus lines and delivery tags is out of date and must not be used.
- Final edit audio still says विजेता: regenerate that narration before the final render, or the owner reverts the word.
- S12 (2.8 s) carries the whole 50-word passage; it runs on over S13 to S17, as before.

## 2026-12-14 New shots S147A-C, S148A, S149A (drafts, not approved)
- Owner asked for shots for the lines from "अब साम्राज्य पश्चिम में हिंदूकुश…" to "…अधिकारी नियुक्त किए गए।", continuing from app shot 154 ("Create and draft"). ScreenWeaver labels: S155-S157 (Scene 11), S159 and S161 (Scene 12); later shots moved up by 5.
- Narration split so each new shot carries its own line; app S158, S160 and S162 shortened to match.
- WARNING S147B and S147C: thin black bar at the frame edge (S147B top and bottom, S147C top).
- WARNING S149A: Chandragupta reads about 30, not the mature 40 of the court shots; the face reference sheet shows a young man.
- WARNING S148A: symmetrical throne hall repeats the composition of the approved court shot (app S152 area).
- WARNING S147A-C are scripted as the start of Scene 12 but sit at the end of Scene 11 in the app and vault.
- WARNING app S162 still carries about five sentences on a 6 s shot.
- Open: app shot 60 (vault S52) is blank.

## 2026-12-14 Shots after app shot 154 (owner)
- Owner: "i need a shot for this ... and insert it after shot154. one shot continues fo rlong and it looks ver boring".
- Added S147D (western frontier secured) and S147E ("और अब समय था…", missed in the earlier batch) after app S154; new app labels S155 and S156, later shots +2. S147A-C are now app S157-S159; S148A app S161; S149A app S163.
- Megasthenes to Jones narration split from app S151 across S151-S154; S154 shortened to 4 s.
- WARNING app S152 (9 s) and S153 (11 s) may now run longer than their lines; durations not changed.
- S147D and S147E draft panels generated 2026-12-14 (15 credits); awaiting owner approval.
- 2026-12-14 owner: "Approve both" - S147D (app S155) and S147E (app S156) panels approved. S147A-C, S148A, S149A still awaiting approval.

## 2026-12-14 Dhamma shots S194A-C (drafts, not approved)
- Owner asked for more shots for "दया, सत्य, बड़ों का आदर और सभी पंथों का सम्मान।" ("Create and draft"). Healer shot S194 carries "दया,"; narration split one phrase per shot across Scene 16.
- WARNING S194A: too many hands (merchant, helper, woman, foreground holders); hands hold the weighing pan, which weakens "honest measure". Redo recommended.
- WARNING app order places the healer S194 directly after S190; vault follows the app.

## 2026-12-14 Vault synced to the owner's app edits (Scene 11)
- The city shot (vault S147, app shot_id 451804f6, media in git history of specs/scene-11.json) is no longer in ScreenWeaver; removed from the vault.
- OPEN: "और इससे प्राचीन भारत की तिथियाँ तय करने में बड़ी सहायता मिली।" has no shot of its own.
- Durations taken from the app for S138, S141, S142, S146, S147B, S147E.

## 2026-12-14 Scene 18 narration: Mundaka Upanishad sentence added (owner)
- Owner: "yes this is better. now go and make chnage in script". Added after "…मुंडक उपनिषद से लिया गया है।": "अथर्ववेद से जुड़ा यह प्राचीन ग्रंथ भारत के प्रमुख उपनिषदों में गिना जाता है, जो सत्य और आत्मज्ञान का मार्ग बताता है।" (script and app S221 text).
- OPEN: Scene 18 audio must be regenerated; shot durations need about 8 s more; no shot shows the emblem with the motto.
- WARNING app order: the child shot (S223) now precedes the three memory shots; vault order differs.

## 2026-12-14 S151 (app label; Megasthenes at court) panel redone (owner)
- Owner: Megasthenes must stand in the aisle right in front of the king, bowing. Shot 416a42da, new media 4cf64cf7-b878-4bdf-97eb-76e8fe415bf7-0 (previous 96a2ad23-92e0-44b3-84e6-a6eaa5d2752b-0 stays in history). Approval pending.
- Blocking: centre aisle, facing the throne, three-quarter back view, whole body visible. WARNING: the bow is shallow.
- 2026-12-14 owner rejected 4cf64cf7: "HE IS STILL STANDING AT WRONG ANGLE." Redone: seen from directly behind, on the aisle centre line, square to the throne, bowing. Current media 54cc6e6d-71ce-471d-b7a1-c6b6c03e8899-0, approval pending.

## 2026-12-15 Scene 3 video nodes named to shot labels; durations set (owner)
- ScreenWeaver Scene 3 production row now reads S26, S27, S27A, S27B, S27C, S28, S29-S38 (the six older nodes renamed from "Video"/"Video (1-5)", owner approved). Durations: S26 5 s, S28 5 s, S29 7 s, S32 7 s, all others 4 s (Seedance 2.5 minimum 4 s; shorter shots are trimmed in the edit). Nothing generated.
- WARNING speaking shots S32, S33, S36, S38: prompts let lips move and add no spoken words; the Hindi lines are added separately by the owner (ruling: owner adds character audio). Film rule 5 sync OPEN: the S32 line (about 25 words) is likely longer than its 7 s; the S36 line (about 18 words) longer than its 3.7 s; S33 continues the S32 speech in 3.8 s; S38 has no line quoted in its action. Owner to decide: lengthen or split the shots, or trim the lines. No script or shot changed.

## 2026-12-15 Scene 3 video nodes S39-S44 created (owner: "i dont see video node for the shots 39-44")
- Six Seedance 2.5 video nodes added in the Scene 3 production group, named S39-S44, prompts and reference edges set, durations set 8/4/4/6/8/10 s (same method and authority as S29-S38). Nothing generated.
- WARNING (film rule 5, open): S39 line (about 35 Hindi words) is long for 8 s; S40 and S41 carry the same speech off-screen/continued in 3.4 s and 2.6 s shots (nodes held at the 4 s minimum); S42-S44 voice-over (about 60 words, hushed) spans 6+8+10 s and needs a read-time check. Script not changed; owner to rule (lengthen/split shots or trim lines).
- lint.py not run: specs/scene-03.json does not exist.

## 2026-12-15 Scene 3 pre-generation check (S26-S44)
- Read-only check of all 22 Scene 3 video nodes: Seedance 2.5, 720p, audio on, every reference resolved, no orphan @# tokens, no empty prompts, no outputs yet. Durations: S26 5, S27/S27A/S27B/S27C 4, S28 5, S29 7, S30/S31 4, S32 7, S33-S38 4, S39 8, S40/S41 4, S42 6, S43 8, S44 10 s.
- Technically ready to generate. Film rule 5 sync warning (S32, S33, S36, S38, S39-S44 speech and voice-over length) still open; owner to rule or accept before generation. Generation is by the owner in ScreenWeaver (credits).

## 2026-12-16 Scene 4 video nodes: 16 of 24 set, S61-S68 empty (live check)
- Scene 4 (app labels S45-S68): all 24 video nodes exist and are named. S45-S60 have prompts and resolved references. S61-S68 have no prompt and no references. Nothing generated.
- Cause: ScreenWeaver set_prompt returned "unavailable, nothing was written" (project check took about 40 s, over the safe call limit) on every attempt for S61-S68. Drafts saved in prompts/video-pending-scene-04.md.
- WARNING: all 24 Scene 4 nodes are at 4 s; many shots are longer (S63 16.7 s, S64 13.4 s, S65 22.6 s).
- WARNING (film rule 5, open): Scene 4 narration-to-shot timing not yet checked.

## 2026-12-16 Scene 4 retry (owner: "Retry and set durations")
- S61 prompt and references written. S62-S68 still empty; no Scene 4 duration changed (all 4 s).
- Every later set_prompt and set_node_settings call was refused "unavailable, nothing written": the server's project check took 30-38 s.
- Seedance 2.5 allows 4-30 s, so no Scene 4 shot needs splitting. Target durations and the S62-S68 drafts are in prompts/video-pending-scene-04.md.

## 2026-12-16 Scene 4 video nodes complete, S45-S68 (not generated)
- S62-S68 prompts and references and all 24 durations set; S61 done earlier by MCP. Verified live by get_group: 24/24 nodes have a prompt, S62-S68 text matches the vault drafts, all durations match, no takes.
- Method: MCP writes still returned "unavailable, nothing written" (35-36 s); entered through the app in Chrome.
- Open before generation: Scene 4 narration-to-shot sync not checked (film rule 5). S63 (17 s) and S65 (23 s) are long single takes; drift risk. S45-S60 prompt text not re-reviewed against panels in this pass.

## 2026-12-16 Scene 4 narration-to-shot sync check (read-only; nothing changed)
- Audio clip lengths read in the app: 38.74 s (narration + the two sons), 31.92 s (boy verdict + narration), 85.06 s (remaining narration) = 155.7 s. Shot durations S45-S68 total 158.0 s. Sentence times are estimated by character share within each clip; audio not heard. Every sentence has a shot; the failures are timing.
- BLOCKER S50/S51: potter line about 31.2-34.7 s, its shot starts 33.1 s; headman line about 34.7-38.2 s, its shot is 1.1 s starting 37.1 s.
- BLOCKER S53: boy verdict about 8.4 s; shot 4.8 s and video node 5 s.
- WARNING: S49 (Chanakya stops) about 4 s after its sentence; S60 (points to cows) about 2.4 s late; name "Chandragupta" falls on Chanakya (S61/S62); S66 (coins) about 4 s late behind S65 (22.6 s); app order S67 then S68 reverses the script (looks back, then follows); "raises his hand for silence" has no app shot.
- PROPOSED (owner to approve): S49 6.1, S50 3.5, S51 4.0, S52 2.1 with matching silence before the verdict, S53 8.4 (node 9 s), S57 7.0, S65 18, S68 3.5; swap S67/S68. Picture and voice then both end near 156.8 s.
- Housekeeping: Scene 4 production group also holds a Scene 5 narration clip (sound-873f9422, 71.29 s) and a second 38.74 s take (sound-5c38e8a3). Storyboard sound timeline reads 3:18.29, 10 clips; contents not checked.

## 2026-12-16 S45 provider rejection (model setting only; nothing generated)
- Error on S45 (HappyWan): reference `chanakya_loose_hair.storyboard_reference` rejected by the provider, "it may show a real person".
- Change: S45 model set to Seedance 2.5 (vault spec; S46-S68 already on it). Prompt, references and 720p / 16:9 / 9 s unchanged.
- Not verified: whether Seedance 2.5 accepts the reference. Known only after the owner generates. The old red message stays on the node until then.
- If rejected again: do not remove the Chanakya sheet without owner approval (face drift risk).
- Incident: "S45" was typed into the script title by mistake during browser work; undone at once, verified by script search.

## 2026-12-16 S45 error still showing (checked live; nothing changed)
- Owner reports the same red message. Node: Seedance 2.5, no output, 0 versions; credits 16,006, unchanged.
- Not established: whether the message is left over from the HappyWan run or a new Seedance rejection. The model change alone did not clear it.
- The `chanakya_loose_hair` sheet is used by 12 Scene 4 nodes: S45, S49, S55, S57, S58, S60, S61, S62, S64-S67.
- Pending owner: one test Generate on S45, or a change to the reference.

## 2026-12-16 S45 generated on HappyWan (by owner)
- The "may show a real person" rejection did not recur; a 9 s video is on the node (owner screenshot). HappyWan is the owner's choice for lower credit use.
- Cause of the earlier rejection and why it passed now: not established. 11 other Scene 4 nodes use the same Chanakya sheet.
- Orange warning "upstream node has unapplied changes" (headman_s_son, potter_s_son sheets): a notice, not a failure. Both sheet images match prompts/sheets.md. Do not regenerate the sheets (face change, credits).
- S45 video not yet reviewed or approved.

## 2026-12-16 Scene 5 video nodes S69-S78 (set, not generated)
- Ten Seedance 2.5 nodes (720p, 16:9, audio on) named by shot, placed under their shots, prompts and references set. Verified on the server. Prompts: prompts/video-pending-scene-05.md. No credits spent.
- Durations: S69 24, S70-S74 4, S75 8, S76 5, S77 20, S78 8 s. Trim in edit to the shot length.
- shots/scene-05.md relabelled and reordered to the live app (old S62-S71). scenes/ and specs/ for Scene 5 and vault labels of later scenes are not yet renumbered.
- Narration against shots, estimated from text length (not measured): every sentence falls on or within about 3 s of the shot that shows it.
- Rename in the app: names set just before a reload were lost on S74-S78; set again one at a time and verified.
- WARNING: light goes pre-dawn (S70), morning (S71, S72), pre-dawn (S73). WARNING: S69 and S77 are long single takes (drift risk). WARNING: boy bare-chested in the S70, S73, S74 panels while the clothed sheet is cited.

## 2026-12-16 Scene 4 video nodes re-aligned (owner approved)
- S45-S68 moved directly under their shots (positions only; prompts, settings and outputs untouched). Verified after reload.
- 2026-12-16 (Scene 6): `shots/scene-06.md` synced to the app's labels, order and durations (S79-S85, 47.9 s); `scenes/`, `specs/` still carry the old labels and vault labels for Scene 7 onward are not renumbered. Video nodes S79-S85 created, named and placed under their shots; prompts in `prompts/video-pending-scene-06.md`. Not generated.
- 2026-12-16 NOTE (Scene 4): an S57 HappyWan generation was seen running in the app, not started by this session (credits 14,566 to 14,386).
- 2026-12-16 (Scene 6): owner: no panel or shot regeneration (credits low); video prompts rewritten to the voice-over, panels and order S79-S85 kept. Mapping: S79 line 1 (hasty attack), S80 lines 2-4, S81 lines 4-5, S82 line 6, S83 line 7, S84 line 8, S85 line 9.
- 2026-12-16 WARNING (Scene 6): narration timing is estimated from word counts; line 6 (no nearby lands taken) is carried by S82, which has no march of its own. S84, S85 sword shows a small crossguard, against the sword rule.
- 2026-12-16 (Scene 6): rewritten prompts are in the vault only; ScreenWeaver set_prompt timed out 4 times, so nodes S79-S85 still hold the earlier prompts. The position move of S80-S85 is also not confirmed saved.

## 2026-12-16 Scene 7 video nodes (complete; not generated)
- Video nodes S86-S97 created through the app's Video option (owner's route), named by shot label, placed under their shots.
- Prompts and references saved to all 12 nodes and confirmed by the server response; names and settings confirmed by get_group. Text: `prompts/video-pending-scene-07.md`.
- The shot panel is cited in each prompt as the opening composition (reference input); the start-frame input is not wired.
- Settings: Seedance 2.5, 720p, 16:9, audio on. Durations: S86 9, S87 4, S88 9, S89 4, S90 5, S91 4, S92 6, S93 4, S94 5, S95 8, S96 8, S97 8 s.
- Nothing generated; no credits spent (10,186 shown).
- Node positions not re-checked after a reload: the canvas did not redraw the node area in Chrome.
- ScreenWeaver set_prompt and set_node_settings failed repeatedly with "reading and checking the project took 46-50 s" before succeeding.
- `shots/scene-07.md`, `specs/`, `scenes/` still carry the old labels S79-S90 (app: S86-S97).
- WARNING: narration file 74.3 s, shots 66.6 s. WARNING: S91 (2 s) and S87 (3.1 s) are under the 4 s model minimum (trim in edit).

## 2026-12-17 Scene 8 video nodes (nodes exist; prompts NOT yet in ScreenWeaver)
- Live check: video nodes S98-S106 already exist in the Scene 8 Production group, named by shot label, Seedance 2.5, 720p, 16:9, audio on, 4 s each; prompts empty, no references, nothing generated.
- Prompts are in the vault only: prompts/video-pending-scene-08.md (S98-S106, written to the voice-over). set_prompt failed 4 times ("reading and checking the project took 47-49 s", nothing written), including a single-node call. Retry needed.
- Node positions under their shots not re-checked.
- Open: narration file 18.0 s against 35 s of shots (+18 s slack, see film-overview); a second NARRATOR audio node (16.6 s) sits in the group.

## 2026-12-17 ScreenWeaver support ticket SENT (chat + email)
- Sent 2026-12-17 by owner instruction: (1) screenweaver.ai in-app chat (Crisp), (2) email to hello@screenweaver.ai from mycellstuffofficial@gmail.com via browser Gmail. Subject: set_prompt / set_node_settings fail with "reading and checking the project took 47-49 s". Full text: docs/support-ticket-screenweaver-set-prompt.md. No reply yet.
- Scene 8 prompts S98-S106 remain unset in the app (vault: prompts/video-pending-scene-08.md). Next: retry set_prompt, or owner pastes by hand; then verify with get_group.

## 2026-12-17 set_prompt retry (owner request)
- 2 more calls (1 prompt, 3 prompts) failed: "reading and checking the project took 49-50 s", nothing written. Total failures today: 7. Waiting on ScreenWeaver support reply (ticket sent by chat and email). Scene 8 prompts remain in prompts/video-pending-scene-08.md only.

## 2026-12-17 ScreenWeaver support reply (Daniel, 1:42 PM, via Crisp email)
- Confirmed: no partial writes; Scenes 6, 7 and 8 unchanged by the failed calls.
- Cause: MCP calls have a 45 s limit; loading and checking the whole project (18 scenes, 232 shots) takes 47-49 s whatever the batch size. Smaller batches will not help.
- Passed to their technical team (slow check, time limit); no date given.
- Workarounds offered: (1) in-app Assistant (right dock, Ctrl+J) rewrites the S98-S106 prompts with the same tools and no MCP limit; uses credits, pay for actual use. (2) Edit each node by hand in the canvas (Production tab, Scene 8 group); free.
- Owner decision pending. No further MCP set_prompt retries until ScreenWeaver changes the limit.

## 2026-12-17 Reply sent to ScreenWeaver support (2:15 PM)
- Owner-approved reply sent in the same Crisp thread from mycellstuffofficial@gmail.com: Assistant unusable (low credits), hand edit too slow against the delivery date; asked for a fix to the slow project check / 45 s limit, compensating credits if delayed, progress updates and an interim limit increase for project ZV8ltFyMoY1z1myWrYu4; suggested an MCP for a cheaper video generation platform; praised the platform and the 2026-12-16 updates. Signed "Maurya production team".
- Scene 8 prompts S98-S106 still unset in the app. Awaiting reply.

## 2026-12-17 Scene 8 video nodes complete (S98-S106)
- Method: prompts typed by hand in the ScreenWeaver canvas through the browser (owner: "add by hand but you not me do all things"), because MCP set_prompt was timing out. Each prompt is the exact text of prompts/video-pending-scene-08.md; every node read back with get_group (fullPrompts), all references resolved and edges present: ad-text, the shot's storyboard panel, and 0329a686 (plus 25901db4 on S98, S102, S103; 70eab502 on S101). Nothing generated by the agent, no credits spent by the agent.
- Typing findings: tokens (@#...) resolve only if the next chunk waits 8-9 s after each token (3 s drops them); focus is lost after every token (re-click box, ctrl+End); chunks of about 150 characters; commit by clicking empty canvas near (800,310), never near the bottom toolbar; saved state lags the UI by 30-60 s and can show truncated text, so re-read before fixing; keep browser batches to about 12-15 actions. Never click a video node's preview area (opens the PC file picker); select a node by its title label.
- Owner-run generations (not by the agent): S98-S103 have outputs; S98-S103 changed to model happywan by the owner, S104-S106 still seedance-2.5. Credits fell 8,266 -> 7,786 over the session; each 4 s HappyWan clip cost 80 credits.
- 2026-12-17 ScreenWeaver support fixed the MCP timeout; verified the same day: set_prompt on S106 (exact vault text, 3 references resolved) and set_node_settings (dry run) returned at once. Owner sent the compensation reply (about 8,000 credits requested, plus a request to connect cheaper video platforms). Estimate basis: 127 shots left, about 80 credits per 4 s clip, 13,000-15,000 with regenerations, 7,700 in hand.
- OPEN WARNING: video nodes are not directly under their shots (Production group, spread horizontally); placement rule not met.
- OPEN WARNING: about 20 s of shots against two NARRATOR clips (18.026 s and 16.563 s); which clip is intended is unconfirmed.
- OPEN IDEA: start-frame input unwired on all Scene 8 nodes; wiring each storyboard panel to its node's start frame would tighten the match.
- OPEN: model standardisation (happywan vs seedance-2.5) for S104-S106.

## 2026-12-17 Live check of ScreenWeaver (director request: "check on live and update the stale information")
- Live: 18 scenes, 232 shots, all with panels. Vault overview says 236: Scene 4 (24 vs 25), Scene 15 (14 vs 16), Scene 17 (7 vs 8; vault S205 is the edit-only cut to black). Scene 4 and 15 differences not yet traced to specific shots. OPEN.
- Live video nodes: 112 in Scenes 1-8; all have outputs except S105 and S106 (seedance-2.5, 4 s, never generated). S104 now has an output and is happywan (older log said S104-S106 on seedance). Scenes 9-18 have no video nodes.
- STALE and corrected in docs/SERVER-HANDOFF.md: "20 clips to generate, about 4,630 credits" and "no Scene 3-18 videos recorded" (Scenes 1-7 and S98-S104 are generated).
- Not verified: credit balance, clip quality, motion and sound. Read by a Haiku subagent (read-only); no ScreenWeaver writes.

## 2026-12-17 Shot-count trace: vault 236 vs live 232 (director request)
- Method: compared vault `shots/scene-04.md`, `scene-15.md` with live list_shots (action text). Nothing changed in ScreenWeaver.
- Scene 4 (vault 25, live 24): vault S52 "boy raises his hand for silence" is not live. Order also differs: live plays potter's son (vault S39) after headman folds arms (S40); headman mends the cart (vault S49) comes before Chanakya's surprise (S46); live "follows down the path" (vault S61) comes before "looks back at friends" (S60). Live durations differ from vault (e.g. S45 8.4 s vs 7 s).
- Scene 15 (vault 16, live 14): vault S181 (Ashoka's lips tremble) and one of the two "people search for their own" shots (S177 or S186) are not live. Live order differs: "drums gone" (vault S183) comes right after the burnt homes, and the walk, child's call and sword drop follow the narration.
- Scene 17 (vault 8, live 7): vault S205 is the edit-only cut to black (known).
- Reading: live looks like a later, narration-driven restructure of Scenes 4 and 15; Scene 4 video nodes and clips exist against the live shots. The vault shot files and specs for those scenes are therefore stale, not the live project. Owner decision needed before the vault is rewritten to match live (and film-overview regenerated).

## 2026-12-17 Vault synced to live, Scenes 4 and 15 (owner: "Yes, sync vault")
- Matched by ScreenWeaver shot id (specs): `shots/scene-04.md`, `shots/scene-15.md` and `specs/scene-04.json`, `scene-15.json` now follow the live order, shot value, camera and duration (live durations are retimed to the voice-over: Scene 4 158 s, Scene 15 63 s). Vault labels kept (vault S37 = app S45; vault S174 = app S187).
- Not live, kept as records in a "Not live" section / `removed_from_live`: Scene 4 S52 (raises hand for silence), Scene 15 S181 (lips tremble) and S186 (second "people search" shot, confirmed by id; the duplicate was S186, not S177). Scene docs mark them removed.
- Checks: lint scene-04 0 errors; scene-15 0 errors, 1 warning (S179 same camera and characters as S177, copy risk, live order puts them two shots apart); compile_prompts --check 233 shots 0 errors; film-overview regenerated: 233 shots (232 live + S205 edit cut), 1289 s of shots, Scene 4 gap +0 s, Scene 15 +4 s (was +23 s).
- Open: Scene 15 shot time now 63 s against 60 s of narration; the earlier "+23 s dead stretch" warning no longer applies. Story paragraph-to-shot links not re-checked.

## 2026-12-17 Scene 9 video nodes created (owner: "make all the video nodes ... add prompts and with proper references")
- 27 aiVideoGen nodes S107-S133 added to the Scene 9 Production group via a Haiku subagent, then verified independently against the saved get_group output: 27 unique names, prompts identical to `prompts/video-pending-scene-09.md`, all references resolved (art style, own shot panel, character/place sheets), none has output. HappyWan, 720p, 16:9, audio on; durations = shot length rounded up (S109 9 s, S124 6, S125 7, S127 12, S128 5, S130 8, S131 14, S133 10; rest 4 s). Nothing generated, no credits spent.
- Model for Scene 9 chosen by the director (HappyWan, as Scenes 3-8); owner had named MAGI-2 only for S105/S106 (set to MAGI-2, 1080p; not generated).
- Sync: Scene 9 shots 107.6 s vs 93.7 s narration; S116 (1 s) carries VO2 narration, editor must hold it. Node placement below shots not controllable via MCP (grid layout): owner to arrange if wanted.
- Open: Scenes 10-18 video nodes (one scene per session); credit estimate and approval before generating any clip.

## 2026-12-17 Owner ruling: video node placement (owner: "video node must be just below every shot not like this")
- Owner screenshot shows Scene 8/9 video nodes in a grid, not under their shots. Cause: ScreenWeaver `add_nodes` has no position setting and always lays nodes out in a grid; no other MCP tool moves nodes.
- Scenes 10-18 (93 shots, S134 onward) NOT created: no node was added, so the layout is not made worse. Live shot data for Scenes 10-18 was read; prompts not yet written.
- Open: owner to choose prompts-only (nodes placed by hand) or grid nodes; request a position option from ScreenWeaver support; Scenes 8-9 nodes need hand placement.

## 2026-12-17 Scene 9 video prompts and missing sheets (WARNING/IDEA)
- Scene 9 video prompts drafted (`prompts/video-pending-scene-09.md`, 27 nodes, app labels S107-S133), not approved, no nodes created.
- Red names on shot nodes = element without a reference sheet: SAFFRON CLOTH, PATALIPUTRA BATTLE PLAIN, LAMP-LIT STAGE (NARRATOR is audio, none needed). Sheet prompts drafted in `prompts/sheets.md` ("Scene 9 missing sheets"). Owner instructed creation in ScreenWeaver (Pre-production > story elements). Browser run started; ScreenWeaver project open, Chrome tool then stopped responding (hook timeout) before any sheet was generated. Nothing generated, no credits spent.
- Video prompts for S116 and S133 omit the missing sheets; add them back once approved sheets exist.

## 2026-12-17 Scene 9 missing sheets generated (correction to the entry above)
- The Chrome tool recovered after the owner's "Retry browser". Prompts from `prompts/sheets.md` were set on each `<id>-story-gen` node (set_prompt, no references; the moodboard description link dropped), then Generate was clicked on each element card in Pre-production. 3 x 7 credits = 21 (7,498 -> 7,477). Model nano-banana-2, 16:9, 1K. No video node touched, nothing else generated.
- Media ids: SAFFRON CLOTH 31c64d72-abe5-410b-aabe-1d5827a23783-0; PATALIPUTRA BATTLE PLAIN e5e6d0e2-782c-4f45-b4c6-c3da9e3dfb3a-0; LAMP-LIT STAGE 91cfa63e-d491-4409-b5f3-45c94275d382-0. `list_entities` now shows hasReferenceSheet true for all three.
- WARNING (cloth): sheet colour is a burnt orange-ochre, darker than saffron, linen-like weave; the hanging view looks larger than 2 x 1 m. Acceptable as a reference; owner may ask for a regenerate.
- WARNING (battle plain): sheet shows a plain timber palisade, two square towers and gently rolling dusty ground. The approved S110 panel shows a heavier wall with multi-tier roofed towers, crimson banners and elephants. Video prompts say "keep its architecture as shown", so the panel wins; the plain sheet is used for ground and light only.
- Lamp-lit stage: matches the brief (two timber pillars, geometric curtain, lamp row, reed mats, empty, no idols); dark, which fits S133.
- Owner approval of the three sheets still pending. S116 and S133 video prompts (draft) now cite the cloth and stage sheets. Battle plain not added to the field-shot prompts (panel architecture differs).

## 2026-12-17 Scene 9 video prompts approved by owner
- Owner approved the 27 prompts in `prompts/video-pending-scene-09.md`. The 27 video nodes (S107-S133, happywan 720p audio on; S107 is magi-2 1080p with an existing output) already existed from the parent session; live prompts were compared with the vault: 26 identical, S133 lacked the stage-sheet citation. S133 updated via set_prompt (no credits); live now matches the vault (27/27).
- Durations stay as set on the nodes (18 x 4 s, others 5-14 s). S107 is magi-2 (not happywan): model standardisation still open. No video generated by this session.
- Still open for the owner: S107-S110 order, Chandragupta sheet (adult vs young), narration version (7 versions on one node), start-frame wiring, model, cost.

## 2026-12-17 Scenes 10-18 video prompts drafted, nodes NOT created (owner: "ok do it", prompts-only option)
- 93 prompts S134-S226 written to `prompts/video-pending-scene-10.md` ... `-18.md` (form of Scene 9: shot value, camera, light, one bloodless action beat, `@#ad-text`, own panel `@#shot-<id>-story-gen`, up to two entity sheets `@#<id>-story-gen` where a sheet exists, plain field-recording audio, no music/VO/lip-sync). Entities without a reference sheet are not cited (panel carries them). Source: live `list_shots` (all 93 panels exist).
- Node plan: HappyWan 720p, 16:9, audio on, node length = shot length rounded up, min 4 s. Totals (shot s / node s): Sc10 40.7/49, Sc11 113.6/119, Sc12 79.6/87, Sc13 78.2/81, Sc14 25.2/31, Sc15 63.3/73, Sc16 57.9/75, Sc17 28.0/34, Sc18 40.1/46.
- No ScreenWeaver node was created: `add_nodes` and `configure_node` have no position control (owner ruling: node directly below its shot). Owner places nodes by hand, or approves grid nodes later.
- Director notes: WARNING sync not measured against narration audio for Scenes 10-18 (voice-over durations not read); check before any generation. WARNING Scene 11 is the longest montage (16 shots, 114 s) with six scenes of different places and historical-scholar inserts (S153 Calcutta 1793; also S170 in 1905 and S212 Prinsep in Scene 12/16) that must stay photoreal, not documentary-engraving. WARNING S218-S219 (Brihadratha/Pushyamitra) keep violence implied only (hand to hilt, crown in dust). IDEA S221-S223 carry one long Hindi VO over 63 s of shots; hold S223 (16 s) as the closing image. Silent beats S190, S194-S197 intentional.
- Open: owner choice on placement; credit estimate and approval before any clip.

## 2026-12-18 Scenes 10-18 video nodes created (owner: "create grid nodes for scenes 10-18")
- 93 aiVideoGen nodes S134-S226 created in each scene's production group (Haiku subagent): Sc10 9, Sc11 16, Sc12 12, Sc13 9, Sc14 7, Sc15 14, Sc16 13, Sc17 7, Sc18 6. HappyWan, 720p, 16:9, audio on, node length = shot length rounded up (min 4 s). Refs: @#ad-text, own panel, up to two sheets.
- First pass carried the sentence "Exactly the people named here are in the picture and no one else." (conflicts with crowd shots S136/S137 etc.). All 93 live prompts were rewritten to match the vault files (subagent report: 93/93 updated, no duplicates or missing names). Spot-checked live: Scene 10 (before rewrite) and Scene 14 (after: matches vault). Other scenes rest on the subagent report.
- Placement: nodes sit in the default grid (tools cannot position). Owner to drag each node below its shot, as for Scenes 8-9.
- Not generated; no credits spent. Open: sync check of shot length against narration audio (Scenes 10-18), credit estimate and owner approval before any clip.

## 2026-12-18 Narration sync check, Scenes 10-18 (totals, from live audio node durations)
- Distinct narration clips vs shot time (s): Sc10 39.9 vs 40.7; Sc11-13 together 271.5 vs 271.4 (clips span scene boundaries: 103.9 + 89.0 + 78.7); Sc14-17 together 172.0 vs 174.4; Sc18 39.9 vs 40.1. Film-level sync holds within 3 s per block. Not checked: sentence-by-sentence placement inside Scenes 11-13 and per-shot read length (needs the timeline).
- WARNING audio nodes sit one scene early in Scenes 14-16: the Kalinga clip (21.9 s, first shot S187) is in Scene 14; the Buddhist-turn clip (23.3 s) is in Scene 15 though its shots are in Scene 16; the 232 BC clip (22.7 s, first shot S214) is in Scene 16 though its shots are in Scene 17. Taken per scene: Sc14 audio 44.1 vs shots 25.2; Sc17 audio 6.2 vs shots 28.0. Owner to move the three nodes (or accept) before any timeline or video work.
- WARNING duplicate audio nodes (same media): Scene 10 clip dd8ccaec twice, Scene 12 clip 090eaffe three times, Scene 13 clip f46cb327 twice; 090eaffe also in Scene 11 and f46cb327 in Scene 12. Probably trims of one long clip; verify on the timeline so nothing plays twice.
- Silent stretches intended: S190, S194-S197.

## 2026-12-19 Crowd and multi-person shots look "AI slop" (S143, S145 app labels; Scenes 3-11)
- Owner report: crowd shots and shots with several people look artificial; figures move alike or mirror each other; armies look like statues.
- Vault review (read-only, no platform change log is available to the agent): the only recorded change in video generation is the model. Scenes 1-2 clips were made mainly on Seedance 2.5 (Scene 1: 4 Seedance, 4 HappyWan; Scene 2: 6 Seedance, 14 HappyWan). From S45 (2026-12-16) the owner moved to HappyWan 720p for lower credit use (about 80 cr per 4 s); Scenes 3-9 and the 93 nodes of Scenes 10-18 are HappyWan.
- Prompt wording did not change between eras (same structure). Likely causes, NOT proven: (1) model change; (2) panel wired as a reference image, not as start frame (the 2026-12-11 S1 trial used the start frame; Scene 8 start frame unwired on all nodes); (3) prompts say "the lines stand still" or give no per-person action, so identical motion is copied across figures; (4) 720p extreme-long crowds leave few pixels per person.
- S143 (vault S136) cause: four generals, one generic action; S145 (vault S138) cause: "the lines stand still". Redrafted prompts shown to owner, not applied.
- Proposed test (owner approval and credit estimate needed): S145 on Seedance 2.5 vs HappyWan, panel as start frame, redrafted prompt.

### 2026-12-19 (addendum) Scenes 10-11 vs Scenes 8-9: model theory withdrawn
Owner report: HappyWan good in Scenes 4-5, MAGI-2 good in Scenes 8-9, worse in Scenes 10-11. Read from ScreenWeaver (get_group Scenes 9, 10, 11):
- Generated Scene 10 (S134-S142) and Scene 11 (S143-S148) nodes are all MAGI-2, 1080p, same model and resolution as the good Scene 9 (26 of 27 MAGI-2). Model change is therefore NOT the cause.
- Structure identical to Scene 9: `@#ad-text` style, panel as `ref:image`, 0-2 entity refs, no startFrame/endFrame, same prompt template and audio block, prompt length about 850-1050 characters. References and style are NOT the cause.
- Differences found: (1) Duration. Scene 9 is 20 of 27 clips at 4 s (longest 14 s); the bad Scene 11 clips are 9, 9, 10, 7, 7, 9 s and Scene 10 has 9 s and 11 s clips. One action stretched over 9-10 s makes the model fill time with idle, mirrored or looping motion. (2) Content. Scenes 8-9 are mostly 1-3 person close/medium shots; S136, S137, S139 (street crowds), S143 (4 generals), S145 and S148 (armies) are multi-person shots whose prompts gave one generic action for the whole group. (3) Scene 10-11 prompts were rewritten 2026-12-18; Scenes 8-9 prompts shown now may differ from those used when generated (not verifiable).
- Not proven. Test proposed: regenerate S145 at 5 s with per-person action prompt, same MAGI-2, to separate duration/prompt from model. Not generated; awaits owner approval and credit estimate.
- Remaining ungenerated Scene 11 nodes S149-S158 are HappyWan 720p; S153 is set to 14 s, S149 and S152 to 9 s.

### 2026-12-20 S137 (app label, Scene 10) reviewed from owner's clip (4.24 s, MAGI-2 1080p, 4 s node)
Owner: crowd moves "like an escalator", people look like robots/zombies, nothing looks real. Frames extracted and viewed (contact sheet plus two 1.3x crops at t=1 s).
- Duration theory does NOT explain S137: clip is 4 s, same as the good Scene 9 clips. Model, style, references identical to Scene 9. Cause is content scale and the panel.
- Seen: (1) embankment line of about 15 figures, evenly spaced, same stride, single file, all same direction; (2) bridge crowd packed, all heading the same way at one pace, faces soft and similar, heads not turning; (3) marigold petals drift in the air over water without clear source; (4) camera move reveals more of the town; crowd stays a few pixels per figure at full frame.
- Likely causes (not proven): panel composition is the source (model copies the evenly spaced line and uniform flow); figures too small for the model to give individual gait; prompt has one generic action ("People pour into the streets") with no direction, variation or individual action.
- Proposed (awaiting owner decision): rework the S137 panel (looser crowd, no single-file line, larger figures, varied heading and activity) before regenerating; rewrite the prompt with per-group actions. Nothing generated.

### 2026-12-20 S145 clip reviewed (10 s, MAGI-2); same result on HappyWan retry
Owner: river fake, soldiers stand still like robots; HappyWan retry with the same prompt and panel gives the same result.
- Frames at 0, 2, 4, 6, 8 s are almost identical: the clip is close to a still of the panel. Water, ranks and banners barely change.
- Same output on two models with the same panel and prompt means the model is not the cause; panel and prompt are.
- Panel S145: calm river, thousands of tiny, uniform figures in dense grids, no foreground subject, no motion cue. Camera static. Nothing for the model to animate.
- Good earlier crowd shots (Scene 2, Seedance): S6 (boats on river, slow pan right), S7 (dolly in), S10 (raging river, rain, Porus on elephant large in the foreground, pan left), S12 (crane up, surge, spray). They have a large foreground subject or strong natural motion, a camera move, and short motion-first prompts.
- Scene 10-11 wide crowd shots use "camera static" and generic actions on distant uniform panels.
- Proposed fix rules (awaiting owner approval, not yet rulings): crowd panels with large varied foreground figures and motion cues; camera move on every wide crowd shot; motion-first prompts with specific verbs; one test clip per shot type viewed before batching.

## 2026-12-20 S145 rework (owner: "S145 first", "Approve draft")
- Vault S138 (app S145): camera none -> pan-right, 9.2 s -> 5 s; new panel prompt (foreground soldiers in varied poses, loose ranks, two elephants, fast braided river, dust, pennants; no grids). New shot S138A (app S145A, 4.2 s, continuation) covers the rest of the narration line "दोनों शक्तियाँ आमने-सामने हो गईं" with a closer, livelier view.
- Applied in ScreenWeaver (no credits): S145 shot spec, S145 panel prompt (custom), S145 video prompt (motion first, no "camera static"), S145 node duration 5 s, S145A shot and panel prompt. S143 node duration restored to 9 s.
- NOT generated: S145 panel (old image still in place), S145A panel, S145 video, S145A video node (not created yet).
- WARNING: S145A inherits framing and camera from its chain head (extreme-long, pan-right); its closeness comes from the action text only. S145A panel model is nano-banana-3 while S145 is nano-banana-2; align before generating.
- Per rule 4 of the crowd rules, S145 is the test clip for army shots; view it before generating S148, S150, S156-S158.

## 2026-12-20 S145 and S145A panels generated (owner approved 19 credits)
- Place token removed from both panel prompts (the frontier place has no reference image, so the run was refused); setting is described in words. Panels: S145 `2b4a56ff-b8c1-4970-a401-9cea077f14a9-0` (nano-banana-2, 7 cr), S145A `246364d2-e52b-4500-995f-66a156f3b467-0` (nano-banana-3, 12 cr). Both awaiting owner approval; old S145 panel `e5364f25-...-0` kept as an earlier version.
- Director review: S145 meets the crowd rules (large varied foreground group, fast river with white water, elephants, dust, pennants); WARNING: the Greek block is a thin strip at top left, faces in the foreground are similar, palette is very warm. S145A: WARNING clean, slightly illustrated look versus S145; far-bank Greek ranks and spears are evenly spaced (grid-like); framing is not much closer than S145 (copy risk).

## 2026-12-20 S145A panel redone (owner: "Approve 8 credits")
- New S145A panel `18d5c50d-89fb-44c4-a8ed-60323d1cff06-0` (nano-banana-2, 8 cr; earlier nano-banana-3 version `246364d2-...-0` rejected as illustrated and grid-like). Awaiting owner approval.
- Director review: photoreal, clearly closer than S145, three different men and one elephant, dust and pennants. WARNING: far-bank banners are red, not Greek blue (S145 has blue); the Greek block is not visible, only a distant dusty line. The video prompt should not mention the far bank. The elephant's head is cropped at the right edge.

## 2026-12-20 S145 video run on the WRONG panel (80 cr) - issue
- Owner approved 80 cr; clip `vid-e34ffe6d-8798-423d-b470-ccd828467e1a` (5 s) was generated. Frames show the OLD high-angle composition (dense uniform ranks, tiny figures), not the approved panel. Cause (proved by get_group): after "run_generations" on a shot panel that already had an image, the node's selected output stayed on an older version (`f0de396a-...-0`); the video node cites the selected output. Same risk for S145A.
- Fix applied (free): `set_shot_panel` selected the approved panels, S145 `2b4a56ff-...-0` and S145A `18d5c50d-...-0`.
- The 80 cr clip is NOT a valid test of the new panel and is not judged against the crowd rules. A new run needs a new estimate and approval.
- Lesson: after regenerating a panel, always read back the selected output (get_group) and compare with the approved media id BEFORE any video run.

## 2026-12-20 S145A video node created and run (80 cr)
- Owner: "add next video node for s145a and generate ... with proper reference and elements"; "Approve 80 credits". Panel selection read back before the run: `18d5c50d-...-0`. Job `2d292ffd-1f70-478b-a4eb-9f3f81b60dc6`. No entity exists for Mauryan soldiers or elephants and the frontier place has no sheet image, so refs are art style + panel only. S145 video NOT rerun (owner order).

## 2026-12-20 S145A video approved
- Clip `vid-2d292ffd-...` viewed (contact sheet): three soldiers with different, staggered actions, elephant and mahout natural, pennants and river moving. Passes crowd rules 1-4 (first army/crowd test clip). Warnings: elephant enters from the right edge instead of being in frame at start; mahout scrambles late; faint regular ranks on the far bank haze (do not cut to it). Trim to 4.2 s at the timeline.
- Rule 4 result: foreground-group panel plus motion-first prompt works on MAGI-2. S145 video still has no valid clip (80 cr clip was on the wrong panel).

## 2026-12-20 OPEN ISSUE: S145 video not rerun (owner ruling)
- Owner: "i dont want to rerun S145". The S145 node holds the 80 cr clip made on the stale panel (old high-angle grid look, static). It is NOT approved. Decide later: keep it, cover S145 with S145A and a cutaway, or rerun on the approved panel (about 80 cr).

## 2026-12-20 OPEN ISSUE: prompt review of the 78 video nodes not yet generated (S149-S226, Scenes 11-18; Scenes 1-10 have none open)
Read-only review, nothing changed in ScreenWeaver. Findings:
- Every prompt is one short sentence of action; none has the S145A standard (specific verbs, one different action per person or group, named secondary motion such as dust, cloth, water, pennants).
- BLOCKER (crowd rules 2-3, "static" or "still" wide multi-person shots): S154, S156, S157, S158, S160, S164, S166 (hand-to-hand chain, escalator risk), S177, S182 (whole crowd lowers sticks together), S187 (armies collide, tiny uniform figures), S189, S193, S216 (tired soldiers "stand").
- WARNING (single-file or ranked lines, check the panel): S150, S217, S181.
- WARNING (speech vs "no lip-sync" line): S201 (monk speaks), S168, S185 (whispering), S194 (child calls). Use closed-mouth gestures instead.
- WARNING (named character without its sheet): S201 (Ashoka after Kalinga), S209 (Mahendra), S210 (Sanghamitra).
- WARNING (abstract or transition effects risk a graphic look): S215 (map provinces fade), S222 (wheel dissolves into chakra).
- WARNING (long clip, little change): S169 18 s, S223 17 s, S179 15 s, S153 14 s, S170 14 s, S212 13 s.
- WARNING (model): S149+ use HappyWan 720p, S143-S148 use MAGI-2 1080p, so Scene 11 changes quality mid-scene. Owner decision.
- Too much action for the clip length: S154 (4 s).

## 2026-12-20 S149 (vault S142) video prompt rewritten and applied; not generated
- Prompt: open riverside canopy (the old "tent interior" contradicted the panel), staggered timed beats for Seleucus and Chandragupta, different actions for each officer and guard, named environment motion, closed lips. Camera field none -> dolly-in (shot 7144c41c). Panel unchanged. Node aiVideoGen-b4fec522 still HappyWan 720p, 9 s; MAGI-2 1080p suggested for faces, owner decision pending. No credits spent.
- Template for the remaining 77 prompts; next: S150-S158 (S156/S157/S158 crowd and army rules).

## 2026-12-20 S150 (vault S143) video prompt rewritten and applied; not generated
- Node aiVideoGen-5aa0953f, HappyWan 720p, 7 s, pan-left unchanged. Prompt: varied pace so gaps open and close, different action per mahout, elephant and escort soldier, named pennant, dust and footfall motion, closed lips.
- OPEN WARNING: panel elephants look to face screen-right (toward camera) while the shot text says they walk west, right to left; panel is evenly spaced and has black bars top and bottom (crop in timeline, free). Panel redraw about 8 credits if owner wants the direction changed.
- S149 prompt owner-approved ("149 prompt is good"); S149 not generated (estimate 180 credits, awaiting approval).

## 2026-12-20 S154 (vault S147D) video prompt rewritten and applied; not generated
- Node aiVideoGen-8855bdcf, HappyWan 720p, 4 s. Camera static -> dolly-in (shot 058cfd3d). Prompt follows the panel (warm afternoon, dry hills; old text said "clear daylight"), a different action for each of four guards, envoy, porters and camels, closed lips. Panel unchanged. No credits spent.
- Skipped so far in order: S151, S152, S153 (owner chose S154).

## 2026-12-20 S155 (vault S147E) video prompt rewritten and applied; not generated
- Node aiVideoGen-7fed5ff5, HappyWan 720p, 6 s. Camera static -> dolly-in (shot 4c853487). Prompt starts from the panel's end pose (sword already at table edge), separate beats for each hand, gaze, curtain, wavering lamp light, closed lips. Panel unchanged. No credits spent.

## 2026-12-20 S156 (vault S147A) video prompt rewritten and applied; not generated
- Node aiVideoGen-ca3b0f9d, HappyWan 720p, 4 s. Camera static -> dolly-in (shot 4ff8c322). Old "still and watchful" removed (crowd rule 3); four guards each with a different action, drifting mist, blowing snow, creeping light. Panel unchanged. No credits spent.

## 2026-12-20 S157 (vault S147B) video prompt rewritten and applied; not generated
- Node aiVideoGen-0c88351c, HappyWan 720p, 4 s (narration 2.1 s). Camera static -> pan-left (shot d99c328b). Four foreground soldiers with different actions, boats at different speeds, net, egrets, smoke. Panel unchanged (black bars, crop in timeline). No credits spent.

## 2026-12-20 S159 (vault S148, Scene 12) video prompt rewritten and applied; not generated
- Node aiVideoGen-c6445d6f, HappyWan 720p, 8 s, camera crane unchanged. River boats at different speeds, smoke, carts, porters, field workers; no new structures. References: art style, panel, city sheet. No credits spent.
- S158 rewrite offered and declined by owner; original prompt kept (static, generic crowd) - still a BLOCKER-class crowd shot if generated as is.

## 2026-12-20 Scene 12 video prompts S160-S170 rewritten and applied; not generated
- Nodes S160-S170 (HappyWan 720p, audio on, references unchanged). Each prompt: staggered different actions per person, named environment motion, lips closed, plain field-recording audio. No credits spent.
- Camera fields: S160/S162/S163/S168/S169/S170 dolly-in; S161/S164/S166 pan-right; S165 pan-follow and S167 pan-right unchanged. Owner approved S160's change; the others followed "update all" and are reversible.
- OPEN WARNING S167 (10 s, carved letters): the model may rewrite the lettering; prompt says letters never change; check the clip before use and consider 5-6 s.
- CORRECTION (owner 2026-12-20: shot lengths follow the voiceover): S169 (18 s) and S170 (13.3 s) shots in ScreenWeaver are voiceover-timed, so the 18 s and 14 s nodes are correct and must NOT be trimmed. The vault shots/scene-12.md durations for S156/S157 (12 s / 9 s) are out of date versus ScreenWeaver and need a sync check. Long clips with little change remain a cost risk, not a trim.
- OPEN WARNING S161 (4 s node vs 3.3 s shot), S162 (4 s node vs 2 s shot), S163 (4 s node vs 2 s shot): the nodes are longer than the shots; trim in the timeline.
- OPEN WARNING S168: whisper shown by a cupped hand over the mouth to avoid lip-sync; audio set to street ambience only.
- Panels S166 (crowd) and S164 (grain line) have no soldier/worker entities; panel is the only appearance reference.

## 2026-12-20 S184 (vault S171) panel prompt amended; not regenerated
- Defect: a crowned figure stood behind the princes in the selected panel (653df8bc-...-0), wrong after the king's death. Added to the panel prompt: "The late king is dead: no throne, no seated or standing king and no crowned figure anywhere in the frame; behind the princes only the red and ochre curtains and the empty dais."
- Video node b6fd0627 keeps its old prompt until the panel is redone and approved. A video prompt cannot remove a figure that is in the panel.
- S184 panel prompt reworded 2026-12-20 per owner: empty throne must stay visible on the dais between the curtains; no crowned figure anywhere. Estimate for panel redo 9 credits (max 11), awaiting owner approval.

## 2026-12-20 S185 (vault S172) panel prompt rewritten; not regenerated
- Defect: the three ministers in the selected panel (ce86ae71-...-0) share one face, age, build and expression. Panel prompt now describes three different men (about 65 white-bearded thin; about 45 heavy clean-shaven round-faced, ochre; about 35 lean moustached, grey-green turban) with three different expressions. Estimate for redo about 9 credits, awaiting owner approval.
- Video node fd1522f5 keeps its old prompt until the new panel is approved; draft video prompt (dolly-in, staggered whisper/listen actions, hand over mouth) is in the chat history only.
