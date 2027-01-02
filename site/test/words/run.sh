#!/bin/sh
# Test the title and description the server sends for /w/<headword> (functions/w/[[path]].js, brief §101).
#   sh site/test/words/run.sh        (needs node and npx; builds into a temporary folder)
# and, with PLAYWRIGHT set as for site/test/editor/run.sh, Back and Forward between words (back-test.js, brief §102).
set -e
REPO=$(cd "$(dirname "$0")/../../.." && pwd)
W=$(mktemp -d)
if curl -s -o /dev/null http://127.0.0.1:8789/; then echo "port 8789 is in use (an earlier test server?): stop it first"; exit 1; fi
ABHIDHANA_SITE_OUT="$W/dist" python3 "$REPO/tools/abhidhana_site.py" | tail -1
mkdir -p "$W/pg" && cd "$W/pg"
ln -s "$REPO/functions" functions && ln -s "$W/dist" dist
printf 'name = "abhidhana-words-test"\npages_build_output_dir = "dist"\ncompatibility_date = "2026-09-01"\n' > wrangler.toml
${WRANGLER:-npx --yes wrangler@4} pages dev --port 8789 > "$W/dev.log" 2>&1 & DEV=$!
stop() { for c in $(pgrep -P "$1"); do stop "$c"; done; kill "$1" 2>/dev/null || true; }   # with its children: npx leaves them running
trap 'stop $DEV' EXIT
i=0; until curl -s -o /dev/null http://127.0.0.1:8789/data/version.json; do i=$((i+1)); [ $i -gt 60 ] && { tail "$W/dev.log"; exit 1; }; sleep 2; done
node "$REPO/site/test/words/test.mjs" "$W/dist" http://127.0.0.1:8789
if [ -n "$PLAYWRIGHT" ]; then node "$REPO/site/test/words/back-test.js" http://127.0.0.1:8789; else echo "PLAYWRIGHT not set: the Back and Forward test was not run"; fi
