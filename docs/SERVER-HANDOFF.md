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

## Current state (handoff 2026-12-08)
- Production `maurya` (ScreenWeaver `ZV8ltFyMoY1z1myWrYu4`): storyboard panels done for Scenes 1-6 (S1-S78). Last approved: S73, S75-S78 ("Approve all five").
- Scene 7 (S79-S90): 11 approved and applied, S87 drafted. Spec `productions/maurya/specs/scene-07.json`, framing plan `prompts/scene-07-plan.md`.
- Credits spent: 881 (about $4.41), see `productions/maurya/credits.md`.

### Next step
ON HOLD (owner feedback 2026-12-08): fact-check and strengthen the script before drafting more images; script changes need owner approval. After that:
Owner decision on the bruise side (left in S77, S78; right in S80, S86, S90; see continuity-log.md), then on S87 draft 2 (media 1b556cc5-21b6-4cb7-9b53-0f4c8bb4c53a-0); the other 11 Scene 7 shots are applied. VILLAGE MOTHER and HUNGRY CHILD sheets approved.

### Drafting notes
- Procedure: `productions/maurya/rules/workflow.md` and `rules/prompt-rules.md`. Owner rulings: `rules/user-rulings.md`.
- Draft node: story element `a50ef497-7480-4257-a079-cf92a222a38f`, group `production`.
- Already in the draft node: Chanakya loose hair `@#aiImageGen-e6e98055-f376-4257-bf05-6660313a0789`, young Chandragupta `@#aiImageGen-882d61be-26f8-4962-bd57-6e120f2f5d03`.
- To add with `add_reference_images`: hut `65745a02-0ae1-43d8-a691-8d9bda092751-0`, khichdi plate `53c1f735-5b80-4f3b-b65f-bfaa0c9f0e65-0`, mother `b9f9d3f8-c988-4283-a7a3-78fb8ef4c4a3-0`, child `853e0c04-2a02-4be3-8148-4b09f1102929-0`.
- The hut sheet is exterior only: approve one interior frame (S81) first and use it as the look for S82-S85.

### Open items (details in `productions/maurya/continuity-log.md`)
- Narration estimated longer than the shots: Scene 5 about 10 s, Scene 6 about 9 s, Scene 7 about 12 s. No voice test yet.
- Not verified for the period: Takshashila architecture, walls, shields, arms, dress (including the village mother's).
- Minor image points: S71 small white figures that may read as statues; S73, S74, S75 dress and face variation; S50, S58 action text differs from the approved frame.
- No dusk location sheet (S59-S61). Panel prompts of S1-S36 mostly unchecked; many sheet and panel prompts not exported to `prompts/`.
- Owner decisions pending: review risk tiers; channel name, niche, audience, length.
- Not started: voice-over, music, video generation, editing, thumbnails.

## Docs site
- https://ytaivid.star7gaurav.in is an MkDocs Material site built from `productions/` and `studio/` by `tools/site_build.py`. It is public.
- Cron runs `tools/publish_site.sh` every 5 minutes: pull, rebuild if HEAD changed, copy to `/home/ubuntu/var/www/ytaivid-site` (nginx root). Force a rebuild with `tools/publish_site.sh -f`. Errors: `journalctl -t ytaivideo-site`.
- New productions and scene files appear automatically; commit them first. Server setup is in the script header. Previous nginx config: `/root/ytaivid.nginx.bak`.

## Skills note
Skills saved in the claude.ai account are separate from these project skills. Project skills in `.claude/skills/` are the ones the server uses. Third-party skills were audited and are listed in `studio/skills-registry.md`; none is installed on the server.
