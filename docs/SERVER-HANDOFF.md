# Server handoff: run the studio from any machine

## What is already in the repo (no setup needed)
- `CLAUDE.md`: loaded automatically by Claude Code; sets the Director role, read order, rules.
- `.claude/skills/`: `ai-film-continuity`, `new-production-setup`, `vault-update` (project skills; Claude Code loads them when started inside this repo). Sources are mirrored in `studio/skills/`; keep both in sync.
- `studio/` global rules, quality bar, lessons, templates; `productions/<slug>/` per video; `tools/` validators.

## What cannot live in the repo (one-time, per server)
1. **Claude Code CLI** installed and signed in on the server.
2. **Git access**: clone the repo and make sure the server can push (SSH deploy key with write access, or a credential helper). Never commit keys.
3. **ScreenWeaver MCP connection**. Add the ScreenWeaver MCP server to Claude Code on the server (`claude mcp add ...` or the server's MCP settings) using the URL and sign-in from your ScreenWeaver account. [fill: exact URL/auth, not stored here by design] It is the only way Claude reaches the project; without it Claude can read and write the vault but cannot touch ScreenWeaver.
4. **Python 3** (validators run with `python3 -I`). No third-party packages are needed.
5. Optional connectors (Drive, Gmail, Ahrefs, Semrush, Chrome) are separate per-account setups; none is required for the film workflow.

## Verify
    git clone <repo-url> ytaivideo && cd ytaivideo
    tools/bootstrap_check.sh
All lines should say OK (the ScreenWeaver line shows MISSING until step 3 is done).

## First message in any new session
    Read CLAUDE.md and continue as Director. Active production: maurya. State the current scene, last approved shot and pending approvals.

## Daily rules (also in CLAUDE.md)
- Show drafts before applying anything in ScreenWeaver; state credits before generating.
- After every approval, ruling or change: vault first, then ScreenWeaver, then `python3 -I tools/compile_prompts.py --prod <slug> --check` and `python3 -I tools/lint.py productions/<slug>/specs/scene-NN.json`, then commit and push.
- `git pull` at session start, `git push` at session end, so any machine continues from the same state.

## Current state (update on handoff)
- Production `maurya`: Scenes 1-3 done; Scene 4: S37-S46 approved and applied, S47-S61 pending (S59 uses the guardian; S50 hand decision unconfirmed).
- Open: S22 and S24 staff in left hand; S27 crown plate; AMBHI description still says "unstitched draped cloth" (proposed wording in continuity-log.md, awaiting approval); sweep of "3D previs" sheet templates; 24 reference-sheet prompts and all shot panel prompts not yet exported to prompts/.
- Channel: not created yet (fields in the studio Context are blank).

## Skills note
Skills saved in the claude.ai account are separate from these project skills. Project skills in `.claude/skills/` are the ones the server uses. Third-party skills were audited and are listed in `studio/skills-registry.md`; none is installed on the server.
