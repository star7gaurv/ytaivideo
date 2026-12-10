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

## Current state (handoff 2026-12-09)
- Production `maurya` (ScreenWeaver `ZV8ltFyMoY1z1myWrYu4`): storyboard panels done and approved for Scenes 1-16 (S1-S199); specs and scene docs built for Scenes 4-11. Scenes 14-15 (S167-S189) approved 2026-12-10; Scene 16 approved; Scene 17 prompts set, awaiting generation; Scenes 17-18 (S200-S213) remain. Credits 1851 (about $9.26). Method from 2026-12-09: prompts set directly on shot panel generators with real references (city shots cite the Pataliputra masters and city sheet); one scene per run in batches of about six. See `rules/audit-2026-12-09.md`.
- Credits spent: 1851 (about $9.26), see `productions/maurya/credits.md`.
- Ashoka (`productions/ashoka/`): story script draft 3 awaiting owner approval; no ScreenWeaver project yet.

### Today (2026-12-09)
- Drafted S95, S96, S99 (3 credits each, no references: the place sheet shows ruined walls). Redid S99 once (draft 1 had shrine-like domes). Redid S97 twice (draft 1 had a crossguard; draft 2 looked Roman; draft 3 fixed the captain's dress).
- All drafts are logged in `credits.md`, `continuity-log.md` and `prompts/scene-08-plan.md`. Latest media ids: S95 `c8680efe-addd-4d53-83ef-496dce29d906-0`, S96 `7b2a53ef-eaf3-4f4b-8bd2-d8028196c53e-0`, S97 `3d7cf7e4-6b86-4a08-b950-91f6de56a254-0`, S99 `0f4a692b-2be3-43f1-914d-b239a949c2fe-0`; S91-S94, S98 ids are in `credits.md`.
- Vault committed and pushed; compile check 213 shots, 0 errors; lint scene-08 0 errors.

### Next step
1. Scene 12 next (9 shots, about 70 credits), then 13-18 one scene at a time. Re-check S100, S115, S118, S119, S125 for Pataliputra drift. Pending owner approval: merge sheetless Pataliputra entities (see audit).
2. Scene 8 open points: no fort captain sheet; S97 keeps a small disc sword guard (accepted); banners plain ochre cloth; message is a palm-leaf slip.
3. Procedure notes: the draft node cites the character sheet by its image node (`<entityId>-story-gen`); the `-story-element` token does not resolve on a draft node. Each run overwrites the node output, so record the media id straight after every run.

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
