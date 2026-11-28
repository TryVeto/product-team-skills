#!/usr/bin/env python3
"""State model check. Explores a small state machine exhaustively.

This is the part of design that can be checked the way a proof is: for a
finite model of a flow, every path through the given events is tried.

Usage:
  state_model_check.py MODEL.json CHECKS.json
  state_model_check.py --selftest

MODEL.json   {"initial": "editing", "states": {"editing": {"on": {"SUBMIT": {"target": "saving"}}}, ...}}
CHECKS.json  {"events": ["SUBMIT", "TIMEOUT"], "never": ["recorded"], "reachable": ["unknown"],
              "no_dead_ends": true}

  events        the events to explore. Leave one out to ask "what if this never arrives".
  never         states that must not be reachable with those events
  reachable     states that must be reachable
  no_dead_ends  every reachable state is final or has a way out among ALL its events

Prints the shortest path to any violation. Exit 0 on pass, 1 on a violation.

It checks the model, not the screen. A model that passes says nothing
about whether the built interface follows it.
"""
import json
import sys
from collections import deque


def explore(model, events):
    """Breadth-first. Returns {state: shortest event path to it}."""
    paths = {model["initial"]: []}
    queue = deque([model["initial"]])
    while queue:
        state = queue.popleft()
        for event, tr in model["states"].get(state, {}).get("on", {}).items():
            if events is not None and event not in events:
                continue
            target = tr["target"] if isinstance(tr, dict) else tr
            if target not in paths:
                paths[target] = paths[state] + [event]
                queue.append(target)
    return paths


def check(model, checks):
    events = checks.get("events")
    paths = explore(model, set(events) if events else None)
    problems = []
    for state in checks.get("never", []):
        if state in paths:
            problems.append(f"reached '{state}' by {' > '.join(paths[state]) or 'start'}")
    for state in checks.get("reachable", []):
        if state not in paths:
            problems.append(f"cannot reach '{state}'")
    if checks.get("no_dead_ends"):
        for state in paths:
            node = model["states"].get(state, {})
            if node.get("type") != "final" and not node.get("on"):
                problems.append(f"dead end at '{state}' after {' > '.join(paths[state]) or 'start'}")
    return problems, sorted(paths)


SAFE = {"initial": "editing", "states": {
    "editing": {"on": {"SUBMIT": {"target": "saving"}}},
    "saving": {"on": {"TIMEOUT": {"target": "unknown"}, "ACK": {"target": "recorded"}}},
    "unknown": {"on": {"CHECK": {"target": "checking"}}},
    "checking": {"on": {"NOT_RECORDED": {"target": "editing"}, "ACK": {"target": "recorded"}}},
    "recorded": {"type": "final"}}}
CHECKS = {"events": ["SUBMIT", "TIMEOUT", "CHECK", "NOT_RECORDED"], "never": ["recorded"],
          "reachable": ["unknown"], "no_dead_ends": True}


def selftest():
    problems, seen = check(SAFE, CHECKS)
    assert not problems and seen == ["checking", "editing", "saving", "unknown"], (problems, seen)
    bad = json.loads(json.dumps(SAFE))
    bad["states"]["saving"]["on"]["TIMEOUT"]["target"] = "recorded"
    problems, _ = check(bad, CHECKS)
    assert "reached 'recorded' by SUBMIT > TIMEOUT" in problems, problems
    stuck = json.loads(json.dumps(SAFE))
    stuck["states"]["unknown"] = {}
    problems, _ = check(stuck, {"no_dead_ends": True})
    assert any("dead end at 'unknown'" in p for p in problems), problems
    print("selftest ok")


def main(argv):
    if argv == ["--selftest"]:
        selftest()
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 2
    problems, seen = check(json.load(open(argv[0])), json.load(open(argv[1])))
    print("states reached: " + ", ".join(seen))
    for p in problems:
        print("violation: " + p)
    print("pass" if not problems else f"fail: {len(problems)} violation(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
