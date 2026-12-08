#!/bin/sh
# Pull the vault and rebuild https://ytaivid.star7gaurav.in when HEAD changed. Run by cron; "-f" forces a build.
# Setup: python3 -m venv ~/.venvs/ytaivid-docs && ~/.venvs/ytaivid-docs/bin/pip install mkdocs==1.6.1 mkdocs-material==9.7.6
set -eu
export NO_MKDOCS_2_WARNING=1
cd "$(dirname "$0")/.."
LIVE=/home/ubuntu/var/www/ytaivid-site
STAMP="$HOME/.cache/ytaivid-site.head"

GIT_SSH_COMMAND="ssh -o BatchMode=yes" git pull --ff-only -q || echo "pull failed, building local state"
head=$(git rev-parse HEAD)
[ "${1:-}" != "-f" ] && [ "$(cat "$STAMP" 2>/dev/null)" = "$head" ] && exit 0

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
"$HOME/.venvs/ytaivid-docs/bin/python" tools/site_build.py "$work"
# build succeeded: only now touch the live site
rsync -a --delete --delay-updates --chmod=D755,F644 "$work/site/" "$LIVE/"
mkdir -p "$(dirname "$STAMP")"
echo "$head" > "$STAMP"
