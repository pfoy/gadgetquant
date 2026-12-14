#!/bin/bash
# GadgetQuant publish pipeline: QA -> build -> dist QA -> Cloudflare Pages deploy -> live 200 checks -> IndexNow.
# Usage: bash desks/publish.sh <slug1> [<slug2> ...]
set -euo pipefail
cd "$(dirname "$0")/.."

SLUGS_CSV=$(IFS=,; echo "$*")

echo "== 0. Stamp publishedAt = now (UTC) on NEW slugs (not yet live); never back-date or future-date"
STAMP=$(date -u +%Y-%m-%dT%H:%M:00Z)
NEW_SLUGS=""
for slug in "$@"; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "https://gadgetquant.com/news/$slug/")
  if [ "$code" = "404" ]; then NEW_SLUGS+="$slug,"; fi
done
if [ -n "$NEW_SLUGS" ]; then
  python3 - "$STAMP" "$NEW_SLUGS" <<'PY'
import json, sys
stamp, slugs = sys.argv[1], set(filter(None, sys.argv[2].split(",")))
p = "src/data/news.json"
n = json.load(open(p))
for a in n:
    if a["slug"] in slugs:
        print(f"  stamped {a['slug']}: {a.get('publishedAt')} -> {stamp}")
        a["publishedAt"] = stamp
json.dump(n, open(p, "w"), ensure_ascii=False, indent=2)
PY
fi

echo "== 1. Pre-build QA"
if [ -n "$SLUGS_CSV" ]; then
  python3 desks/qa_news.py --slugs "$SLUGS_CSV"
else
  python3 desks/qa_news.py
fi

echo "== 2. Astro Build"
npm run build

echo "== 3. Post-build dist/ QA"
python3 desks/qa_news.py --dist

echo "== 4. Cloudflare Pages Deploy"
CI=true npx --yes wrangler@4 pages deploy dist --project-name gadgetquant --branch main --commit-dirty=true

echo "== 5. Live HTTP 200 Checks"
sleep 3
fail=0
for path in "" "news/" "news-sitemap.xml" "rss.xml"; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "https://gadgetquant.com/$path")
  echo "  $code /$path"
  [ "$code" = "200" ] || fail=1
done

URLS_JSON='["https://gadgetquant.com/news/","https://gadgetquant.com/news-sitemap.xml"'
for slug in "$@"; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "https://gadgetquant.com/news/$slug/")
  echo "  $code /news/$slug/"
  [ "$code" = "200" ] || fail=1
  URLS_JSON+=",\"https://gadgetquant.com/news/$slug/\""
done
URLS_JSON+="]"

echo "== 6. IndexNow Ping"
curl -sS -w "\n  IndexNow HTTP: %{http_code}\n" -X POST "https://api.indexnow.org/IndexNow" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d "{\"host\":\"gadgetquant.com\",\"key\":\"gq61e48b2d9a7c3f05e12b8a4d6c9f7e\",\"keyLocation\":\"https://gadgetquant.com/gq61e48b2d9a7c3f05e12b8a4d6c9f7e.txt\",\"urlList\":${URLS_JSON}}"

if [ "$fail" -eq 0 ]; then
  echo "PUBLISH OK"
else
  echo "PUBLISH WARNING: one or more live URLs did not return 200"
  exit 1
fi
