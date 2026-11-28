#!/usr/bin/env python3
"""Talk to the Product Lead agent in Agenta from your terminal or from Claude Code.

  product-lead "your message"     send a message, continuing the current conversation
  product-lead --new "message"    start a fresh conversation
  product-lead --link             print the Agenta link to the current conversation

Needs AGENTA_API_KEY (Agenta > Settings > API keys). The agent runs in Agenta with its
own files, tools and memory; this script only sends messages and prints the reply.
Standard library only.
"""
import json, os, sys, uuid, urllib.request, urllib.error

HOST = os.environ.get("AGENTA_HOST", "https://us.cloud.agenta.ai")
WORKSPACE = "01a22014-38eb-7122-a2f0-fb3d3ce24c82"
PROJECT = os.environ.get("AGENTA_PROJECT_ID", "01a22014-3910-7131-8f50-29482f5ab373")
AGENT = "01a2201a-e645-7801-9c35-210548a76b0c"           # the Product Lead agent
VARIANT = os.environ.get("PRODUCT_LEAD_VARIANT", "01a2201a-e768-7462-a9e6-686cfc2b3579")  # always its latest version
STATE = os.path.expanduser("~/.product-lead/session.json")


def link(sid):
    return f"{HOST}/m/w/{WORKSPACE}/p/{PROJECT}/sessions/{sid}?agent={AGENT}"


def load(new):
    if not new and os.path.exists(STATE):
        return json.load(open(STATE))
    return {"session_id": "cc-" + uuid.uuid4().hex, "messages": []}


def main():
    args = sys.argv[1:]
    new = "--new" in args
    args = [a for a in args if a != "--new"]
    st = load(new)
    if args == ["--link"]:
        print(link(st["session_id"])); return
    text = " ".join(args) if args else sys.stdin.read()
    if not text.strip():
        sys.exit(__doc__)
    key = os.environ.get("AGENTA_API_KEY")
    if not key:
        sys.exit("Set AGENTA_API_KEY first (Agenta > Settings > API keys).")
    msgs = st["messages"] + [{"role": "user", "content": text}]
    body = {"session_id": st["session_id"],
            "references": {"workflow_variant": {"id": VARIANT}},
            "data": {"inputs": {"messages": msgs}},
            "tags": {"client": "claude-code"}}
    req = urllib.request.Request(f"{HOST}/services/agent/v0/invoke?project_id={PROJECT}",
                                 data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"ApiKey {key}", "Content-Type": "application/json",
                                          "Accept": "application/json", "x-ag-messages-transcript": "last"})
    try:
        with urllib.request.urlopen(req, timeout=1800) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Agenta returned {e.code}: {e.read().decode()[:400]}")
    out = (res.get("data") or {}).get("outputs") or {}
    sid = res.get("session_id") or st["session_id"]
    reply = "\n".join(m["content"] for m in out.get("messages", [])
                      if m.get("role") == "assistant" and isinstance(m.get("content"), str)).strip()
    print(reply or "(no text reply)")
    if out.get("stop_reason") == "paused":
        p = out.get("pending_interaction") or {}
        print(f"\n[Paused: the agent is waiting for an approval ({p.get('tool') or p.get('kind')}). Answer it in Agenta: {link(sid)}]")
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    json.dump({"session_id": sid, "messages": msgs + ([{"role": "assistant", "content": reply}] if reply else [])},
              open(STATE, "w"))


if __name__ == "__main__":
    main()
