#!/usr/bin/env bash
# Usage: exa.sh <search|findSimilar|contents|agent> <category> <label> '<json body>'
# Key: $EXA_API_KEY, else EXA_API_KEY line in ~/.codex/secrets.env. Never echoes the key.
set -euo pipefail
ep=$1; cat=$2; label=$3; body=$4
OUT=${FTB_OUT:-$HOME/.buzz/RESEARCH/FIND_THE_BEST}
if [ -z "${EXA_API_KEY:-}" ]; then
  set -a; source <(grep '^EXA_API_KEY=' "$HOME/.codex/secrets.env" 2>/dev/null || true); set +a
fi
[ -n "${EXA_API_KEY:-}" ] || { echo "No Exa key found (set EXA_API_KEY or add it to ~/.codex/secrets.env)" >&2; exit 2; }
mkdir -p "$OUT/raw/$cat"; raw="$OUT/raw/$cat/$label.json"
H=(-H "x-api-key: $EXA_API_KEY" -H 'content-type: application/json')
case $ep in
  search|findSimilar|contents) curl -s "https://api.exa.ai/$ep" "${H[@]}" -d "$body" > "$raw" ;;
  agent)
    id=$(curl -s https://api.exa.ai/agent/runs "${H[@]}" -d "$body" | python3 -c 'import json,sys;print(json.load(sys.stdin).get("id",""))')
    [ -n "$id" ] || { echo "agent run failed to start" >&2; exit 3; }
    for _ in $(seq 1 90); do
      curl -s "https://api.exa.ai/agent/runs/$id" "${H[@]}" > "$raw"
      st=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1])).get("status",""))' "$raw")
      case $st in completed|failed|cancelled|stopped) break;; esac; sleep 10
    done ;;
  *) echo "unknown endpoint $ep" >&2; exit 1 ;;
esac
python3 - "$raw" "$ep" "$cat" "$label" "$OUT/exa_calls.jsonl" <<'PY'
import json,sys,datetime
raw,ep,cat,label,log=sys.argv[1:]
d=json.load(open(raw))
cost=(d.get("costDollars") or {}).get("total")
open(log,"a").write(json.dumps({"ts":datetime.datetime.now(datetime.timezone.utc).isoformat(),"endpoint":ep,"category":cat,"label":label,"cost":cost})+"\n")
if d.get("error"): print("ERROR:",str(d)[:400]); sys.exit()
if ep=="agent":
    o=d.get("output") or {}
    print((o.get("text") or "")[:6000])
    for g in (o.get("grounding") or [])[:30]:
        for c in g.get("citations",[]) or []: print("-",c.get("url"))
else:
    out=d.get("output")
    if out: print("SYNTH:",json.dumps(out)[:2500])
    for r in d.get("results",[]):
        hl=" ".join(r.get("highlights") or [])[:300] or (r.get("summary") or "")[:300] or (r.get("text") or "")[:300]
        print(f"* {r.get('title')} | {r.get('url')} | {(r.get('publishedDate') or '')[:10]}\n  {hl}")
print(f"[cost ${cost}]")
PY
