#!/usr/bin/env python3
"""Refuse to start a surface that has no active lock a maker can open.

  lock_check.py SURFACE [--image FILE]   exit 0 only when an active lock governs the surface
  lock_check.py --list

With --image it also checks the file is the locked image, by hash. A text
description of a reference is not a reference: the maker has to get pixels.
"""
import hashlib, json, os, sys
LOCKS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kb", "locks.json")))["locks"]

def find(surface):
    by = {l["surface"]: l for l in LOCKS}
    own = by.get(surface)
    if own and own.get("status") == "active":
        return own, "own lock"
    for l in LOCKS:
        if l.get("status") == "active" and surface in l.get("governs", []):
            return l, "governed by " + l["surface"]
    if own and own.get("inherits_shell_from"):
        parent = by.get(own["inherits_shell_from"])
        if parent and parent.get("status") == "active":
            return parent, "shell only, from " + parent["surface"]
    return None, "no active lock"

if __name__ == "__main__":
    if "--list" in sys.argv:
        for l in LOCKS:
            print(f"{l['surface']:22} {l.get('status')}")
        sys.exit(0)
    surface = sys.argv[1]; lock, how = find(surface)
    if not lock:
        print(f"BLOCKED: {surface} has no active lock. Ask Sebastian to name one, or start only the work that does not depend on it."); sys.exit(1)
    print(f"{surface}: {lock['name']} ({how}). Open it as an image before starting: {lock['image']['shape_path']}")
    if how.startswith("shell only"):
        print("  This locks the frame, type and tone. The surface itself has no lock yet; say so in the handoff.")
    if "--image" in sys.argv:
        got = hashlib.sha256(open(sys.argv[sys.argv.index("--image") + 1], "rb").read()).hexdigest()
        if got != lock["image"]["sha256"]:
            print("BLOCKED: that file is not the locked image."); sys.exit(1)
        print("  image matches the lock")
