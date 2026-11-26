#!/usr/bin/env bash
# Usage: deploy.sh <site-dir> <worker-name>
# Publishes the static site as its own Cloudflare Worker (static assets) on the "new-account" account,
# whose workers.dev subdomain is already tally-founder-coach. Never touches the subdomain.
# URL: https://<worker-name>.tally-founder-coach.workers.dev
# Ships only index.html and asset files at the site root; workflow/, review/ and score/ stay home
# (review/.bd-capture.json holds a Better Design upload token).
set -euo pipefail
SITE="$(cd "$1" && pwd)"; NAME="$2"
ACCOUNT=a40802fd815a3a30d2435c74a6d79634
SUB=tally-founder-coach
D="${TMPDIR:-/tmp}/lp-deploy-$NAME"
rm -rf "$D"; mkdir -p "$D/public"
find "$SITE" -maxdepth 1 -type f \( -name '*.html' -o -name '*.svg' -o -name '*.png' -o -name '*.jpg' -o -name '*.webp' -o -name '*.css' -o -name '*.js' -o -name '*.woff2' -o -name '*.txt' \) -exec cp {} "$D/public/" \;
cat > "$D/wrangler.jsonc" <<EOF
{ "name": "$NAME", "compatibility_date": "2026-11-01", "workers_dev": true, "assets": { "directory": "./public" } }
EOF
# Guard: the account must already have its subdomain, so Wrangler cannot register a new one.
TOKEN="$(jq -r .oauth_token "$HOME/Library/Preferences/cloudflare/config/default.json")"
HAVE="$(curl -s -H "Authorization: Bearer $TOKEN" "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT/workers/subdomain" | jq -r '.result.subdomain // empty')"
if [ "$HAVE" != "$SUB" ]; then echo "STOP: account subdomain is '$HAVE', expected '$SUB'. Not deploying." >&2; exit 2; fi
cd "$D"
CLOUDFLARE_API_TOKEN="$TOKEN" CLOUDFLARE_ACCOUNT_ID="$ACCOUNT" wrangler deploy 2>&1 | grep -v -i token | tail -8
URL="https://$NAME.$SUB.workers.dev"
# A brand-new hostname can fail TLS for a few minutes while its certificate is issued: poll.
for i in $(seq 1 40); do
  CODE="$(curl -s -o "$D/served.html" -w '%{http_code}' "$URL/" || true)"
  if [ "$CODE" = 200 ] && cmp -s "$D/served.html" "$SITE/index.html"; then echo "LIVE $URL (200, byte-identical index.html)"; exit 0; fi
  sleep 15
done
echo "NOT VERIFIED: $URL last code $CODE" >&2; exit 1
