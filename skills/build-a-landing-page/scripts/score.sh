#!/usr/bin/env bash
# Usage: score.sh <url> <out-dir> <space-name>   (use lp-<slug> as the space so parallel runs never share a browser space)
# Renders <url> in ego-browser, watches the demo end to end, then writes:
#   <out>/measure.json   raw measurements
#   <out>/auto.json      the machine-checked rubric items (pass/fail with reasons)
#   <out>/judge/         the images the judge looks at (side by side with Scrawl, contact sheets, cue pairs)
set -euo pipefail
URL="$1"; mkdir -p "$2"; OUT="$(cd "$2" && pwd)"; SPACE="${3:-landing-page-score}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OUT"
CACHE="$HOME/.buzz/.scratch/landing-page-score-cache"
printf '{"url":"%s","out":"%s","space":"%s","cache":"%s"}' "$URL" "$OUT" "$SPACE" "$CACHE" > "$OUT/score-config.json"
sed "s#__CONFIG_PATH__#$OUT/score-config.json#" "$HERE/score.mjs" | ego-browser nodejs
python3 -I "$HERE/report.py" "$OUT"
