#!/usr/bin/env python3
"""Freeze the pilot's three conditions so a run can be tied to exact inputs.

  freeze.py            print one hash per condition and the commit
  freeze.py --write    also write evals/pilot/freeze.json
  freeze.py --check   compare the tree to freeze.json; exit 1 on any drift
  freeze.py --ready    exit 1 while any run setting is still empty

Hashes cover file paths and bytes. They say the inputs are the same, not
that the runs were fair.
"""
import hashlib, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CONF = os.path.join(HERE, "pilot", "conditions.json")
OUT = os.path.join(HERE, "pilot", "freeze.json")


def files(path):
    full = os.path.join(ROOT, path)
    if os.path.isfile(full):
        return [path]
    if not os.path.isdir(full):
        raise SystemExit(f"missing: {path}")
    found = []
    for base, dirs, names in os.walk(full):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        found += [os.path.relpath(os.path.join(base, n), ROOT) for n in sorted(names)]
    return found


def paths_of(conf, name):
    c = conf["conditions"][name]
    return (paths_of(conf, c["extends"]) if c.get("extends") else []) + c["paths"]


def digest(conf, name):
    h, count = hashlib.sha256(), 0
    for p in paths_of(conf, name):
        for f in files(p):
            h.update(f.encode() + b"\0" + open(os.path.join(ROOT, f), "rb").read() + b"\0")
            count += 1
    return h.hexdigest(), count


def snapshot(conf):
    try:
        commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = ""
    out = {"commit": commit, "conditions": {}}
    for name in conf["conditions"]:
        sha, count = digest(conf, name)
        out["conditions"][name] = {"sha256": sha, "files": count}
    return out


def main(argv):
    conf = json.load(open(CONF))
    snap = snapshot(conf)
    if "--check" in argv:
        old = json.load(open(OUT))
        drift = [n for n in snap["conditions"] if old["conditions"].get(n, {}).get("sha256") != snap["conditions"][n]["sha256"]]
        print("drift in: " + ", ".join(drift) if drift else "no drift since the freeze")
        return 1 if drift else 0
    if "--ready" in argv:
        empty = [k for k, v in conf["run_settings"].items() if not v]
        print("not ready, empty run settings: " + ", ".join(empty) if empty else "run settings filled")
        return 1 if empty else 0
    for name, c in snap["conditions"].items():
        print(f"{name}  {c['sha256'][:16]}  {c['files']} files  {conf['conditions'][name]['label']}")
    if "--write" in argv:
        json.dump(snap, open(OUT, "w"), indent=1)
        print("wrote evals/pilot/freeze.json")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
