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

## First message in any new session
    Read CLAUDE.md and continue as Director. Active production: maurya. State the current scene, last approved shot and pending approvals.

## Daily rules (also in CLAUDE.md)
- Show drafts before applying anything in ScreenWeaver; state credits before generating.
- After every approval, ruling or change: vault first, then ScreenWeaver, then `python3 -I tools/compile_prompts.py --prod <slug> --check` and `python3 -I tools/lint.py productions/<slug>/specs/scene-NN.json`, then commit and push.
- `git pull` at session start, `git push` at session end, so any machine continues from the same state.

## Carry forward (2026-12-13; supersedes all older video, credit and next-step notes below)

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
