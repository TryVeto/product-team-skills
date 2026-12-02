#!/usr/bin/env python3
"""Design sidecar. Scores a folder of screens against the rule base.

Usage:
  sidecar.py FOLDER [--surface inbox,form] [--answers answers.json] [--questions out.json]
  sidecar.py --selftest

FOLDER may also hold impeccable.json (from `npx impeccable detect --json`).
Those findings are advisory: listed, never scored, and waived when they
match an accepted house choice in kb/exceptions.json.

FOLDER holds states/*.html, pairs.json (see START_HERE.md) and render.json,
which gates/render_gate.mjs writes. Without render.json the render rules
are untested, and an untested blocking rule blocks.

Code rules run here. Jev rules cannot run here: the model is reached from
the design loop. So this prints the questions to ask (--questions writes
them to a file), and reads the probabilities back with --answers, a JSON
object of rule id to probability of "true".

The model only estimates. This file compares each estimate with the
rule's own threshold. A blocking failure is reported apart from the
score and is never averaged into it.

Exit 0 when not blocked, 1 when blocked.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "gates"))
import copy_gate  # noqa: E402
import contrast_gate  # noqa: E402
import markup_gate  # noqa: E402

KB = os.path.join(HERE, "..", "kb", "rules.json")
WEIGHT = {"blocking": 5, "serious": 3, "polish": 1}
ORDER = {"blocking": 0, "serious": 1, "polish": 2}
MINIMUM = {"body": 4.5, "large": 3.0, "outline": 3.0}


def load_rules(path=KB):
    return json.load(open(path, encoding="utf-8"))["rules"]


def route(rules, surfaces):
    want = set(surfaces) | {"any"}
    return [r for r in rules if want & set(r["applies_to"])]


def code_findings(folder):
    """Run every gate once. Return {check key: [detail, ...]}."""
    found = {}
    sdir = os.path.join(folder, "states")
    names = sorted(f for f in os.listdir(sdir) if f.endswith(".html")) if os.path.isdir(sdir) else []
    for name in names:
        text = open(os.path.join(sdir, name), encoding="utf-8").read()
        for rule, word, _ in copy_gate.check(text):
            found.setdefault("copy:" + rule, []).append(f"{name}: '{word}'")
        for code, detail in markup_gate.check(text):
            found.setdefault("markup:" + code, []).append(f"{name}: {detail}")
    ppath = os.path.join(folder, "pairs.json")
    has_pairs = os.path.isfile(ppath)
    if has_pairs:
        for fg, bg, kind in json.load(open(ppath)):
            r = contrast_gate.ratio(fg, bg)
            if r < MINIMUM.get(kind, 4.5):
                found.setdefault("contrast", []).append(f"{fg} on {bg} ({kind}) {r:.2f}:1")
    rpath = os.path.join(folder, "render.json")
    has_render = os.path.isfile(rpath)
    if has_render:
        for f in json.load(open(rpath))["findings"]:
            found.setdefault("render:" + f["code"], []).append(f"{f['state']} @{f['width']}: {f['detail']}")
    return found, bool(names), has_pairs, has_render


def advisory(folder):
    """Detector findings (impeccable.json), minus accepted exceptions. Never scored."""
    path = os.path.join(folder, "impeccable.json")
    if not os.path.isfile(path):
        return None
    exc = json.load(open(os.path.join(HERE, "..", "kb", "exceptions.json")))["exceptions"]
    notes, waived = {}, {}
    for f in json.load(open(path)):
        rule, text = f.get("antipattern", "?"), (f.get("snippet") or "").lower()
        hit = next((e for e in exc if e["detector"] == "impeccable" and e["rule"] == rule and e["match"] in text), None)
        bucket = waived if hit else notes
        key = f"{rule}: {f.get('snippet', '')}" + (f"  (accepted: {hit['reason']})" if hit else "")
        bucket[key] = bucket.get(key, 0) + 1
    return {"notes": notes, "waived": waived}


def run(folder, surfaces=(), answers=None, rules=None):
    answers = answers or {}
    rules = route(rules or load_rules(), surfaces)
    found, has_states, has_pairs, has_render = code_findings(folder)
    results, questions = [], []
    for r in rules:
        item = {"id": r["id"], "title": r["title"], "severity": r["severity"],
                "source": r["source"], "checker": r["checker"], "detail": ""}
        if r["checker"] == "code" and r.get("status") != "live":
            item["status"] = "not built"
            item["detail"] = "accepted; gate line not built yet"
        elif r["checker"] == "code":
            kind = r["check"].split(":")[0]
            untested = {"contrast": not has_pairs, "render": not has_render}.get(kind, not has_states)
            hits = found.get(r["check"], [])
            item["status"] = "untested" if untested else ("fail" if hits else "pass")
            item["detail"] = "; ".join(hits[:3])
        elif r["checker"] == "jev":
            if r["id"] in answers:
                p = float(answers[r["id"]])
                ok = p >= r.get("threshold", 0.8)
                live = r.get("status") == "live"
                item["status"] = ("pass" if ok else "fail") if live else ("pass" if ok else "look")
                item["detail"] = f"p={p:.2f}, needs {r.get('threshold', 0.8):.2f}" + ("" if live else ", rule not calibrated")
            else:
                item["status"] = "not asked"
                questions.append({"id": r["id"], **r["question"]})
        else:
            item["status"] = "not asked"
        results.append(item)

    scored = [x for x in results if x["status"] in ("pass", "fail")]
    total = sum(WEIGHT[x["severity"]] for x in scored)
    passed = sum(WEIGHT[x["severity"]] for x in scored if x["status"] == "pass")
    score = round(100 * passed / total) if total else None
    blocked = [x for x in results if x["severity"] == "blocking" and x["status"] in ("fail", "untested")]
    return {"score": score, "blocked": bool(blocked), "results": results, "questions": questions,
            "advisory": advisory(folder),
            "applied": len(results), "decided": len(scored)}


def report(out):
    r = out["results"]
    fails = sorted((x for x in r if x["status"] == "fail"), key=lambda x: ORDER[x["severity"]])
    head = "no rule could be decided" if out["score"] is None else f"{out['score']} of 100"
    print(f"Sidecar: {head}. {'BLOCKED' if out['blocked'] else 'Not blocked'}. "
          f"{out['applied']} rules applied, {out['decided']} decided, "
          f"{sum(x['status'] == 'pass' for x in r)} passed.")
    for i, x in enumerate(fails, 1):
        print(f"{i}. {x['severity']:9}{x['title']} ({x['id']}): {x['detail']}  [source: {x['source']}]")
    for label, status in (("Untested", "untested"), ("Look at", "look"), ("Not asked", "not asked"),
                          ("Gate not built", "not built")):
        ids = [f"{x['id']} {x['title']}" for x in r if x["status"] == status]
        if ids:
            print(f"{label}: " + "; ".join(ids))
    adv = out.get("advisory")
    if adv:
        for label, group in (("Detector note (advisory)", adv["notes"]), ("Waived by an accepted house choice", adv["waived"])):
            for key, n in group.items():
                print(f"{label}: {key}" + (f"  x{n}" if n > 1 else ""))
    print("A score lists probable rule breaks. It is not a verdict on the design.")


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    os.mkdir(os.path.join(d, "states"))
    good = ("<meta name='viewport' content='width=device-width'><button>Record decision</button>"
            "<p>Matched to source row 4. Open gap retained.</p>")
    open(os.path.join(d, "states", "loaded.html"), "w").write(good)
    json.dump([["#f4f4f5", "#080808", "body"]], open(os.path.join(d, "pairs.json"), "w"))
    assert run(d)["blocked"]   # no render.json: render rules untested
    json.dump({"findings": []}, open(os.path.join(d, "render.json"), "w"))
    out = run(d)
    assert out["score"] == 100 and not out["blocked"], out
    assert len(out["questions"]) == 27
    new_code = [r for r in load_rules() if r["id"] in {f"R-{i:03}" for i in range(52, 62)}]
    pending = {**next(r for r in new_code if r["id"] == "R-060"), "status": "calibrating"}
    out = run(d, rules=[pending])
    assert out["results"][0]["status"] == "not built" and not out["blocked"], out
    assert run(d, ("form",), rules=new_code)["score"] == 100
    sample = os.path.join(d, "states", "failing.html")
    open(sample, "w").write("""
        <style>html.dark{background:#000}select{border:0}.sheet{transition:height 200ms;font-size:16px}</style>
        <p>Saving...</p><button onclick="location.assign('/settings')">Settings</button>
        <img src="map.png" alt="Route map"><input name="email"><select aria-label="Filter"></select>
        <div class="modal-portal">Confirm</div><button class="danger" autofocus>Delete case</button>
    """)
    out = run(d, ("form",), rules=new_code)
    assert out["blocked"] and len(out["results"]) == 10 and all(x["status"] == "fail" for x in out["results"]), out
    os.remove(sample)
    out = run(d, answers={"R-101": 0.95, "R-103": 0.2})
    look = [x["id"] for x in out["results"] if x["status"] == "look"]
    assert look == ["R-103"] and not out["blocked"], look   # uncalibrated rule cannot block
    open(os.path.join(d, "states", "sent.html"), "w").write("<button><svg/></button><p>Veto verified it!</p>")
    out = run(d)
    ids = {x["id"] for x in out["results"] if x["status"] == "fail"}
    assert {"R-001", "R-003", "R-024"} <= ids and out["blocked"] and out["score"] < 100, ids
    json.dump({"findings": [{"code": "V2", "state": "sent.html", "width": 1440, "detail": "x: 16 by 16"}]},
              open(os.path.join(d, "render.json"), "w"))
    assert any(x["id"] == "R-041" and x["status"] == "fail" for x in run(d)["results"])
    json.dump([{"antipattern": "overused-font", "snippet": "Primary font: inter"},
               {"antipattern": "bounce-easing", "snippet": "cubic-bezier(.3,1.6,.6,1)"}],
              open(os.path.join(d, "impeccable.json"), "w"))
    adv = run(d)["advisory"]
    assert len(adv["waived"]) == 1 and len(adv["notes"]) == 1, adv
    os.remove(os.path.join(d, "pairs.json"))
    out = run(d)
    assert any(x["id"] == "R-010" and x["status"] == "untested" for x in out["results"]) and out["blocked"]
    print("selftest ok")


def main(argv):
    if argv == ["--selftest"]:
        selftest()
        return 0
    if not argv:
        print(__doc__)
        return 2
    opts = {}
    for flag in ("--surface", "--answers", "--questions"):
        if flag in argv:
            i = argv.index(flag)
            opts[flag] = argv[i + 1]
            argv = argv[:i] + argv[i + 2:]
    answers = json.load(open(opts["--answers"])) if "--answers" in opts else None
    surfaces = [s.strip() for s in opts.get("--surface", "").split(",") if s.strip()]
    out = run(argv[0], surfaces, answers)
    if "--questions" in opts:
        json.dump(out["questions"], open(opts["--questions"], "w"), indent=1)
    report(out)
    return 1 if out["blocked"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
