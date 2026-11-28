#!/usr/bin/env python3
"""Say whether a design package is READY, PARTIAL or BLOCKED.

  package_check.py FOLDER [--selftest]

READY needs every required file, a CHECKS.json written by someone other than
the maker, and every required check passed. A failed or unknown required check
is PARTIAL. A missing package file, or evidence recorded on a different build
than the one in MANIFEST.json, is BLOCKED. This is plain code on purpose: no
model can talk it into READY.
"""
import json, os, sys, tempfile

FILES = ["START_HERE.md", "BRIEF.md", "DECISIONS.md", "PROTOTYPE.md", "FLOWS.md", "GALLERY.html", "HANDOFF.md", "CHECKS.json", "MANIFEST.json"]


def judge(folder):
    missing = [f for f in FILES if not os.path.isfile(os.path.join(folder, f))]
    if missing:
        return "BLOCKED", ["missing file: " + m for m in missing]
    checks = json.load(open(os.path.join(folder, "CHECKS.json")))
    manifest = json.load(open(os.path.join(folder, "MANIFEST.json")))
    why = []
    if checks.get("producer", "maker") in ("maker", "", None) or checks.get("producer") == manifest.get("maker"):
        return "BLOCKED", ["CHECKS.json was not written by an independent evaluator"]
    if checks.get("build_sha256") != manifest.get("build_sha256"):
        return "BLOCKED", ["evidence was recorded on a different build than the one handed over"]
    required = [c for c in checks.get("checks", []) if c.get("required", True)]
    if not required:
        return "BLOCKED", ["no required checks listed"]
    for c in required:
        if c.get("result") not in ("pass", "not_applicable"):
            why.append(f"{c.get('id')}: {c.get('result', 'unknown')}")
        elif c.get("result") == "pass" and not c.get("evidence"):
            why.append(f"{c.get('id')}: passed with no evidence named, counted as unknown")
    return ("PARTIAL", why) if why else ("READY", [])


def selftest():
    d = tempfile.mkdtemp()
    assert judge(d)[0] == "BLOCKED"
    for f in FILES:
        open(os.path.join(d, f), "w").write("x")
    put = lambda name, obj: json.dump(obj, open(os.path.join(d, name), "w"))
    put("MANIFEST.json", {"build_sha256": "a", "maker": "m"})
    put("CHECKS.json", {"producer": "m", "build_sha256": "a", "checks": [{"id": "x", "result": "pass", "evidence": "e"}]})
    assert judge(d)[0] == "BLOCKED"
    put("CHECKS.json", {"producer": "eval", "build_sha256": "b", "checks": [{"id": "x", "result": "pass", "evidence": "e"}]})
    assert judge(d)[0] == "BLOCKED"
    put("CHECKS.json", {"producer": "eval", "build_sha256": "a", "checks": [{"id": "x", "result": "unknown"}]})
    assert judge(d)[0] == "PARTIAL"
    put("CHECKS.json", {"producer": "eval", "build_sha256": "a", "checks": [{"id": "x", "result": "pass"}]})
    assert judge(d)[0] == "PARTIAL"
    put("CHECKS.json", {"producer": "eval", "build_sha256": "a", "checks": [{"id": "x", "result": "pass", "evidence": "e"}]})
    assert judge(d)[0] == "READY"
    print("selftest ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest(); sys.exit(0)
    status, why = judge(sys.argv[1])
    print(status)
    for w in why:
        print("  " + w)
    sys.exit(0 if status == "READY" else 1)
