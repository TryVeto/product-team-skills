#!/usr/bin/env python3
"""Find what to open for the decision in front of you.

Usage:
  find.py "the save can time out and I don't know what to show"
  find.py --check        confirm every path and card in the catalog exists
  find.py --selftest     also replays router-cases.json

Prints the three best matches with the files to open. Plain keyword
matching: it routes, it does not judge. If nothing fits, say so in
coverage-gaps.md instead of guessing.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
STOP = set("a an the and or of to in on for is it i my with that this what how do can should not be".split())


def load():
    return json.load(open(os.path.join(HERE, "CATALOG.json"), encoding="utf-8"))["items"]


def stem(w):
    for end in ("ing", "ed", "es", "s"):
        if w.endswith(end) and len(w) - len(end) >= 4:
            return w[: -len(end)]
    return w


def words(text):
    return {stem(w) for w in re.findall(r"[a-z0-9']+", text.lower()) if w not in STOP}


def search(query, items=None, top=3):
    q = words(query)
    scored = []
    for it in items or load():
        keys = {stem(k) for k in it["keywords"]}
        score = 2 * len(q & keys) + len(q & words(it["need"]))
        if score:
            scored.append((score, it))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    return [it for _, it in scored[:top]]


def check():
    cards = open(os.path.join(HERE, "DECISION_CARDS.md"), encoding="utf-8").read()
    missing = []
    for it in load():
        for target in it["open"]:
            path, _, anchor = target.partition("#")
            if not os.path.exists(os.path.join(ROOT, path)):
                missing.append(f"{it['id']}: {path}")
            elif anchor and f"## {anchor} " not in cards:
                missing.append(f"{it['id']}: no card {anchor}")
    return missing


def main(argv):
    if argv == ["--check"]:
        missing = check()
        for m in missing:
            print("missing: " + m)
        print(f"{len(load())} items, " + ("every path opens" if not missing else f"{len(missing)} missing"))
        return 1 if missing else 0
    if argv == ["--selftest"]:
        ids = lambda q: [i["id"] for i in search(q)]
        assert "D03" in ids("the save can time out and I don't know what status to show")
        assert "D04" in ids("should deleting need a confirmation dialog or undo")
        assert "S-inbox" in ids("check this inbox list against tatem")
        assert ids("zzzz qqqq") == []
        assert "D07" not in ids("the user typed something and the network dropped")
        cases = json.load(open(os.path.join(HERE, "router-cases.json")))["cases"]
        wrong = [(q, want, ids(q)) for q, want in cases if want not in ids(q)]
        for w in wrong:
            print("misrouted:", w)
        assert not wrong
        print(f"{len(cases)} routing cases ok")
        print("selftest ok")
        return 0
    if not argv:
        print(__doc__)
        return 2
    hits = search(" ".join(argv))
    if not hits:
        print("nothing matched. Record the gap in coverage-gaps.md.")
        return 1
    for it in hits:
        print(f"{it['id']:10} {it['kind']:14} {it['need']}")
        for target in it["open"]:
            print(f"           open {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
