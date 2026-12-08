#!/usr/bin/env bash
# Verifies a fresh machine/server can work on the vault. Read-only; prints OK/MISSING.
cd "$(dirname "$0")/.." || exit 1
ok(){ echo "OK       $1"; }; miss(){ echo "MISSING  $1"; }
command -v git >/dev/null && ok "git" || miss "git"
command -v python3 >/dev/null && ok "python3" || miss "python3"
[ -f CLAUDE.md ] && ok "CLAUDE.md" || miss "CLAUDE.md"
for s in ai-film-continuity new-production-setup vault-update; do
  [ -f ".claude/skills/$s/SKILL.md" ] && ok "skill $s" || miss "skill $s"; done
python3 -I tools/compile_prompts.py --check 2>&1 | tail -1
git remote -v | head -1
git ls-remote --exit-code origin HEAD >/dev/null 2>&1 && ok "git remote reachable (read)" || miss "git remote not reachable"
command -v claude >/dev/null && { claude mcp list 2>/dev/null | grep -qi screenweaver && ok "ScreenWeaver MCP configured" || miss "ScreenWeaver MCP (see docs/SERVER-HANDOFF.md)"; } || miss "claude CLI"
