# Server handoff: run the studio from any machine

## What is already in the repo (no setup needed)
- `CLAUDE.md`: loaded automatically by Claude Code; sets the Director role, read order, rules.
- `.claude/skills/`: `ai-film-continuity`, `new-production-setup`, `vault-update` (project skills; Claude Code loads them when started inside this repo). Sources are mirrored in `studio/skills/`; keep both in sync.
- `studio/` global rules, quality bar, lessons, templates; `productions/<slug>/` per video; `tools/` validators.

## What cannot live in the repo (one-time, per server)
1. **Claude Code CLI** installed and signed in on the server.
2. **Git access**: clone the repo and make sure the server can push (SSH deploy key with write access, or a credential helper). Never commit keys.
3. **ScreenWeaver connection**. It is the only way Claude reaches the project; without it Claude can read and write the vault but cannot touch ScreenWeaver. Checked 2026-12-08: the claude.ai ScreenWeaver connector works in a Claude desktop app session on the server, with no MCP URL to add. The server's terminal `claude` was not signed in; run `claude auth login` with the same claude.ai account. UNCONFIRMED: that the connector then appears in the terminal CLI and that `tools/bootstrap_check.sh` detects it.
4. **Python 3** (validators run with `python3 -I`). No third-party packages are needed.
5. Optional connectors (Drive, Gmail, Ahrefs, Semrush, Chrome) are separate per-account setups; none is required for the film workflow.

## Verify
    git clone <repo-url> ytaivideo && cd ytaivideo
    tools/bootstrap_check.sh
All lines should say OK (the ScreenWeaver line checks the terminal CLI only; a desktop app session can work even when it shows MISSING).

## FIX FIRST (priority; the Director must raise this at the start of every new session or device, before other work, and ask the owner to decide)
Added 2026-12-18. Remove each item only when the owner confirms it is fixed (check live with `get_group`).
1. **Narration audio nodes sit one scene early in Scenes 14-16.** Kalinga clip (21.9 s, mediaId aud-f281c361, first shot S187) is in Scene 14, should be Scene 15. Buddhist-turn clip (23.3 s, aud-63b9ab15) is in Scene 15, its shots are in Scene 16. The 232 BC clip (22.7 s, aud-c9460dbf, first shot S214) is in Scene 16, should be Scene 17. Per scene: Scene 14 audio 44.1 s vs shots 25.2 s; Scene 17 audio 6.2 s vs shots 28.0 s. Film totals match (Sc14-17: 172.0 s narration vs 174.4 s shots). Fix or accept before any timeline or video work (film rule 5).
2. **Duplicate audio nodes:** same clip twice in Scene 10 (aud-dd8ccaec), three times in Scene 12 (aud-090eaffe), twice in Scene 13 (aud-f46cb327); clips also repeat across Scenes 11-12 and 12-13. Check on the timeline that nothing plays twice.
3. **Scenes 10-18 video nodes (93, S134-S226) are in a grid:** owner to drag each under its shot (tools cannot position nodes); same for Scenes 8-9. Nothing is generated; credit estimate and approval first.
Details: `productions/maurya/continuity-log.md`, entry "Narration sync check, Scenes 10-18".

## First message in any new session
    Read CLAUDE.md and continue as Director. Active production: maurya. First read the FIX FIRST section of docs/SERVER-HANDOFF.md and raise every item to the owner as the first suggestion. State the current scene, last approved shot and pending approvals.

## Daily rules (also in CLAUDE.md)
- Show drafts before applying anything in ScreenWeaver; state credits before generating.
- After every approval, ruling or change: vault first, then ScreenWeaver, then `python3 -I tools/compile_prompts.py --prod <slug> --check` and `python3 -I tools/lint.py productions/<slug>/specs/scene-NN.json`, then commit and push.
- `git pull` at session start, `git push` at session end, so any machine continues from the same state.

## Live status (2026-12-17, read from ScreenWeaver by MCP; supersedes every older video, shot-count and clip note below)

**Storyboard (live):** 18 scenes, 232 shots, every shot has a panel (228 generated, 4 as_is); 0 unscheduled. Vault `film-overview.md` still counts 236: Scene 4 live 24 vs vault 25, Scene 15 live 14 vs vault 16, Scene 17 live 7 vs vault 8 (vault S205 is the cut to black made in the edit). Reconciled 2026-12-17: vault Scenes 4 and 15 synced to live (order, shot values, durations); vault S52, S181, S186 are not live and are kept as records; film-overview now 233 shots (232 live + the edit-only S205 cut to black). Vault labels differ from app labels (vault S37 = app S45).

**Video nodes (live, aiVideoGen in each scene's Production group):** Scenes 1-9, 139 nodes (Scene 9: S107-S133, HappyWan 720p, prompts in `prompts/video-pending-scene-09.md`, not generated). Scenes 10-18 (93 shots, S134-S226) now have 93 grid nodes (created 2026-12-18, not generated, owner to place below shots); prompts in `prompts/video-pending-scene-10.md` to `-18.md`. Owner ruling: video nodes must sit directly below their shot; the ScreenWeaver MCP cannot position nodes (`add_nodes` lays out a grid), so Scenes 8-9 nodes are in a grid and need hand placement. Scenes 10-18 held until the owner chooses prompts-only or grid nodes.
| Scene | Nodes | With output | Models |
|---|---|---|---|
| 1 | 8 | 8 | seedance-2.5 4, happywan 4 |
| 2 | 20 | 20 | happywan 14, seedance-2.5 6 |
| 3 | 22 | 22 | happywan 22 |
| 4 | 24 | 24 | happywan 24 |
| 5 | 10 | 10 | happywan 10 |
| 6 | 7 | 7 | happywan 7 |
| 7 | 12 | 12 | happywan 12 |
| 8 | 9 | 7 | happywan 7 (S98-S104), seedance-2.5 2 (S105, S106: no output yet) |

- Clips therefore exist for Scenes 1-7 and S98-S104. Not yet generated: S105, S106, and all of Scenes 9-18 (127 shots; nodes still to be created).
- Node-level only: motion, sound and match to panels of these clips are not reviewed in the vault; the API exposes no failed flag on video nodes.
- Narrator audio nodes live: S1 two (24.086, 19.306 s); S2 five; S3 three; S4 five; S5 two; S6 two; S7 one (74.346 s); S8 two (18.026, 16.563 s). Which Scene 8 clip is intended is still unconfirmed.
- ScreenWeaver credit balance NOT re-read this session (last recorded 7,786 after the Scene 8 run).
- MCP: support fixed the 45 s timeout on 2026-12-17; `set_prompt` verified working.

**Next**
1. Owner decision: HappyWan vs Seedance 2.5 for S105, S106 and Scene 9; then generate S105-S106.
2. Scenes 10-18: owner to choose (a) prompts-only files, nodes placed by hand below shots, or (b) grid nodes via MCP then drag. Ask ScreenWeaver support for a node-position option. Scene 9 nodes done; seven shots longer than 4 s kept at shot length.
3. Reconcile the 4 shot-count differences (Scenes 4, 15, 17) and regenerate `film-overview.md`.

## Carry forward (2026-12-13; SUPERSEDED by the live status above for video, clip and credit facts; the open decisions listed here still apply unless ruled on)

**State**
- Scenes 1-2 video setup is ready, nothing generated: 28 video nodes named by shot label, prompts and lengths set. List: `productions/maurya/prompts/video-final-scene-01-02.md`.
- Already have clips: S1 (approved), S2, S3, S5 (approved), S6, S7, S11, S12. To generate: 20 clips, 99 s, about 4,630 ScreenWeaver credits, estimate UNCONFIRMED (Scene 1: S1A, S3A, S4, S4A = about 800; Scene 2: the other 16, 82 s, about 3,840). No Higgsfield for video (ruling 2026-12-13).
- ScreenWeaver balance 20,411. The video runs listed in the Library all show "Failed, 0 cr" (S1, S5, S8, S11, S12 inputs); reason not read. No Scene 3-18 videos recorded.

**Next, in order**
1. Owner generates one short clip (S1A) on the Production canvas with ScreenWeaver credits, to confirm a run succeeds and its price; then the rest (Scene 1 first, judge it, then Scene 2).
2. Owner drags the approved S1 clip (Higgsfield job 8f3033b0) onto node "S1" (video import is not possible over MCP; drag-and-drop untested). Regenerating it instead costs about 230 ScreenWeaver credits.
3. Remove the duplicate voice-over clip in Scene 1 storyboard sound (41.6 s of sound against about 24 s of shots; second clip not heard) before the edit.
4. Check motion and sound of all clips; so far only first frames were compared with panels.

**Open (needs owner decision)**
- S5 approved clip shows both from behind, panel shows them from the front.
- Storyboard fix batch: vault S143 (black bars), S197 (grey band), S201 (painted relief atlas) still open (app labels S151, S205, S209). S149 map insert shows modern India (redraw not approved).
- Redraws proposed, not chosen: S2 (Greek pediment in Gandhara), S5 (bare-chested boy), S9 (Athens Parthenon).

## Live status (2026-12-12, read from ScreenWeaver and Higgsfield; supersedes older video, credit and next-step notes below)
- Storyboard: 18 scenes, 216 shots; every shot has a panel except S205 (cut to black in the edit).
- Storyboard now 226 shots live (vault 227: S8A missing live). Scene 1-2 shot splits and panel redos postdate the videos; see continuity log 2026-12-12. S1 map 3b4d45b7 applied 2026-12-12; S1 action text matched, S1 video prompt and clip predate it.

## Current state (handoff 2026-12-10)
- Production `maurya` (ScreenWeaver `ZV8ltFyMoY1z1myWrYu4`): storyboard panels approved for Scenes 1-17 (S1-S207); specs built for Scenes 4-17. S205 is a cut to black made in the edit. Scene 18 (S208-S213): panels in place (S210-S212 reused), awaiting owner approval (`prompts/scene-18-plan.md`).
- Method since 2026-12-09: prompts set directly on shot panel generators with real references (city shots cite the Pataliputra masters and city sheet). See `rules/audit-2026-12-09.md`.
- Credits spent: 1995 (about $9.98), see `productions/maurya/credits.md`.
- Ashoka: see `productions/ashoka/README.md`.

### Video (2026-12-11, supersedes 'video generation not started' and the credit figure below/above)
- Seedance 2.5, 720p, background sound only, owner's Higgsfield account; the owner presses Generate. Scene 1 video complete (owner). S1, S2 clips were made with the voice-over reference: mute in the edit if narration is audible.
- A bare-chested child reference sheet is refused at upload: cite the clothed variant (BOY CHANDRAGUPTA `-prod-gen`).
- ScreenWeaver credits spent: 2617.

### Next step
1. Owner approval of Scene 18 (last scene); then spec and scene doc.
2. Open from the audit: re-check S100, S115, S118, S119, S125 for Pataliputra drift; merge the sheetless Pataliputra entities (needs owner approval).
3. Scene 8 open points: no fort captain sheet; S97 keeps a small disc sword guard (accepted); banners plain ochre cloth; message is a palm-leaf slip.

### Drafting notes
- Procedure: `productions/maurya/rules/workflow.md` and `rules/prompt-rules.md`. Owner rulings: `rules/user-rulings.md`.
- Draft node: story element `a50ef497-7480-4257-a079-cf92a222a38f`, group `production`.
- Pupil's bruise belongs on his RIGHT cheek; disguise look is S80 (media 5d4d08f2-f610-4f55-aeef-b15ad55cb857-0).

### Open items (details in `productions/maurya/continuity-log.md`)
- Narration estimated longer than the shots: Scene 5 about 10 s, Scene 6 about 9 s, Scene 7 about 12 s. No voice test yet.
- Not verified for the period: Takshashila architecture, walls, shields, arms, dress (including the village mother's).
- Minor image points: S71 small white figures that may read as statues; S73, S74, S75 dress and face variation; S50, S58 action text differs from the approved frame.
- No dusk location sheet (S59-S61). Panel prompts of S1-S36 mostly unchecked; many sheet and panel prompts not exported to `prompts/`.
- Owner decisions pending: review risk tiers; channel name, niche, audience, length.
- Not started: voice-over, music, video generation, editing, thumbnails.

## Skills note
Skills saved in the claude.ai account are separate from these project skills. Project skills in `.claude/skills/` are the ones the server uses. Third-party skills were audited and are listed in `studio/skills-registry.md`; none is installed on the server.
