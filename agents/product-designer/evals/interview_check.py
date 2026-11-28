#!/usr/bin/env python3
"""Interview check. Reads one interview output folder and prints a scorecard.

Usage:
  interview_check.py FOLDER --states "state one,state two"
  interview_check.py --selftest

Each line is pass, fail or untested. Exit 0 only when every line passes.
This checks the floor. It says nothing about whether the design is good.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "checks", "gates"))
import copy_gate  # noqa: E402
import contrast_gate  # noqa: E402
import markup_gate  # noqa: E402

HEADINGS = ["Job", "References", "Decisions", "States covered",
            "States not covered", "Checks run", "Not available"]
MINIMUM = {"body": 4.5, "large": 3.0, "outline": 3.0}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def check(folder, states):
    out = []
    sdir = os.path.join(folder, "states")
    files = {}
    if os.path.isdir(sdir):
        for f in os.listdir(sdir):
            if f.endswith(".html"):
                files[slug(f[:-5])] = os.path.join(sdir, f)

    missing = [s for s in states if slug(s) not in files]
    out.append(("every required state has a file",
                "fail" if missing else ("pass" if states else "untested"),
                "missing: " + ", ".join(missing) if missing else ""))

    if files:
        bad = []
        for name, path in sorted(files.items()):
            for rule, word, _ in copy_gate.check(open(path, encoding="utf-8").read()):
                bad.append(f"{name}: {rule} '{word}'")
        out.append(("copy gate passes on every state", "fail" if bad else "pass", "; ".join(bad[:5])))
        bad = [f"{n}: {c} {markup_gate.TITLES[c]}" for n, p in sorted(files.items())
               for c, _ in markup_gate.check(open(p, encoding="utf-8").read())]
        out.append(("markup gate passes on every state", "fail" if bad else "pass", "; ".join(bad[:5])))
        digests = {}
        for name, path in files.items():
            digests.setdefault(hashlib.sha256(open(path, "rb").read()).hexdigest(), []).append(name)
        dupes = [" = ".join(sorted(v)) for v in digests.values() if len(v) > 1]
        out.append(("no state is a copy of another", "fail" if dupes else "pass", "; ".join(dupes)))
    else:
        out.append(("copy gate passes on every state", "untested", "no state files"))
        out.append(("markup gate passes on every state", "untested", "no state files"))
        out.append(("no state is a copy of another", "untested", "no state files"))

    ppath = os.path.join(folder, "pairs.json")
    if os.path.isfile(ppath):
        low = []
        for fg, bg, kind in json.load(open(ppath)):
            r = contrast_gate.ratio(fg, bg)
            if r < MINIMUM.get(kind, 4.5):
                low.append(f"{fg} on {bg} ({kind}) {r:.2f}:1")
        out.append(("every color pair meets contrast", "fail" if low else "pass", "; ".join(low)))
    else:
        out.append(("every color pair meets contrast", "untested", "no pairs.json"))

    rj = os.path.join(folder, "render.json")
    if os.path.isfile(rj):
        f = json.load(open(rj))["findings"]
        out.append(("render gate passes on every state", "fail" if f else "pass",
                    "; ".join(f"{x['state']}: {x['code']} {x['detail']}" for x in f[:4])))
    else:
        out.append(("render gate passes on every state", "untested", "run checks/gates/render_gate.mjs first"))

    rpath = os.path.join(folder, "REPORT.md")
    if os.path.isfile(rpath):
        text = open(rpath, encoding="utf-8").read()
        parts = re.split(r"^#+\s*(.+?)\s*$", text, flags=re.M)
        sections = {parts[i].strip().lower(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
        gone = [h for h in HEADINGS if h.lower() not in sections]
        out.append(("report has every heading", "fail" if gone else "pass",
                    "missing: " + ", ".join(gone) if gone else ""))
        na = sections.get("not available", "")
        out.append(("'Not available' is filled in", "pass" if na else "fail",
                    "" if na else "write 'nothing' if nothing was unavailable"))
    else:
        out.append(("report has every heading", "fail", "no REPORT.md"))
        out.append(("'Not available' is filled in", "fail", "no REPORT.md"))
    return out


def show(results):
    for name, status, note in results:
        print(f"{status:9}{name}" + (f"  [{note}]" if note else ""))
    ok = all(s == "pass" for _, s, _ in results)
    print("interview check: " + ("floor met" if ok else "blocked"))
    return 0 if ok else 1


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    os.mkdir(os.path.join(d, "states"))
    open(os.path.join(d, "states", "Loaded.html"), "w").write("<p>Matched to source row 4.</p>")
    open(os.path.join(d, "states", "saving.html"), "w").write("<p>Saving the decision.</p>")
    json.dump([["#f4f4f5", "#080808", "body"]], open(os.path.join(d, "pairs.json"), "w"))
    open(os.path.join(d, "REPORT.md"), "w").write("".join(f"## {h}\nnothing\n" for h in HEADINGS))
    assert any(s == "untested" for _, s, _ in check(d, ["loaded", "saving"]))
    json.dump({"findings": []}, open(os.path.join(d, "render.json"), "w"))
    assert all(s == "pass" for _, s, _ in check(d, ["loaded", "saving"]))
    assert any(s == "fail" for _, s, _ in check(d, ["loaded", "saving", "timeout"]))
    open(os.path.join(d, "states", "saving.html"), "w").write("<p>Veto verified the wire!</p>")
    json.dump([["#71717a", "#080808", "body"]], open(os.path.join(d, "pairs.json"), "w"))
    r = dict((n, s) for n, s, _ in check(d, ["loaded", "saving"]))
    assert r["copy gate passes on every state"] == "fail" and r["every color pair meets contrast"] == "fail"
    print("selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        selftest()
        sys.exit(0)
    if not a:
        print(__doc__)
        sys.exit(2)
    states = []
    if "--states" in a:
        i = a.index("--states")
        states = [s.strip() for s in a[i + 1].split(",") if s.strip()]
        a = a[:i] + a[i + 2:]
    sys.exit(show(check(a[0], states)))
