"""Turn score.mjs measurements into auto.json (machine rubric checks) and judge/ images.

Usage: python3 -I report.py <out-dir>
"""
import json, sys, os, glob
from PIL import Image, ImageChops, ImageDraw, ImageFont

OUT = sys.argv[1]
M = json.load(open(os.path.join(OUT, "measure.json")))
J = os.path.join(OUT, "judge"); os.makedirs(J, exist_ok=True)
F = os.path.join(OUT, "frames")
try:
    FONT = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 22)
except Exception:
    FONT = ImageFont.load_default()


def side_by_side(a, b, out, la="ours", lb="scrawl.kitlangton.com"):
    if not (os.path.exists(a) and os.path.exists(b)):
        return None
    A, B = Image.open(a).convert("RGB"), Image.open(b).convert("RGB")
    h = max(A.height, B.height)
    C = Image.new("RGB", (A.width + B.width + 40, h + 44), (40, 40, 46))
    C.paste(A, (0, 44)); C.paste(B, (A.width + 40, 44))
    d = ImageDraw.Draw(C); d.text((12, 10), la, fill=(255, 255, 255), font=FONT); d.text((A.width + 52, 10), lb, fill=(255, 255, 255), font=FONT)
    C.save(out); return out


def sheet(paths, labels, out, cols=3, w=640):
    paths = [p for p in paths if os.path.exists(p)]
    if not paths:
        return None
    ims = [Image.open(p).convert("RGB") for p in paths]
    ims = [im.resize((w, int(im.height * w / im.width))) for im in ims]
    ch = max(im.height for im in ims) + 36
    rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * (w + 12) + 12, rows * ch + 12), (24, 24, 28))
    d = ImageDraw.Draw(S)
    for i, (im, lab) in enumerate(zip(ims, labels)):
        x, y = 12 + (i % cols) * (w + 12), 12 + (i // cols) * ch
        d.text((x, y), lab, fill=(230, 230, 235), font=FONT); S.paste(im, (x, y + 32))
    S.save(out); return out


def diff_ratio(a, b):
    A, B = Image.open(a).convert("L"), Image.open(b).convert("L")
    if A.size != B.size:
        B = B.resize(A.size)
    D = ImageChops.difference(A, B).point(lambda v: 255 if v > 16 else 0)
    return sum(D.histogram()[255:]) / (A.width * A.height)


# ---------- images for the judge ----------
side_by_side(f"{OUT}/ours-1440.png", f"{OUT}/scrawl-1440.png", f"{J}/compare-1440.png")
side_by_side(f"{OUT}/ours-390.png", f"{OUT}/scrawl-390.png", f"{J}/compare-390.png")
ST = (M.get("desktop") or {}).get("stage") or {}
chs = ST.get("chapters", [])
for w in ST.get("worlds", []):
    labs = [f"{i+1} {c['label']}  t={M['frameTimes'][i]}  (no caption shown)" for i, c in enumerate(chs)]
    sheet([f"{F}/d-{w}-ch{i}.png" for i in range(len(chs))] + [f"{F}/d-{w}-payoff.png"], labs + ["payoff"], f"{J}/story-{w}-desktop.png", cols=3, w=720)
    sheet([f"{F}/m-{w}-ch{i}.png" for i in range(len(chs))], [f"{i+1} {c['label']}" for i, c in enumerate(chs)], f"{J}/story-{w}-390.png", cols=len(chs), w=300)

# ---------- cue sync ----------
cues = []
for w in ST.get("worlds", []):
    for k, c in enumerate(ST.get("cues", [])):
        a, b = f"{F}/cue-{w}-{k}-a.png", f"{F}/cue-{w}-{k}-b.png"
        if os.path.exists(a) and os.path.exists(b):
            r = diff_ratio(a, b)
            cues.append({"world": w, "t": c["t"], "sound": c["sound"], "what": c.get("what"), "changed": round(r, 4), "ok": r >= 0.0015})
pairs, labels = [], []
for c in cues:
    k = [x["t"] for x in ST["cues"]].index(c["t"])
    pairs += [f"{F}/cue-{c['world']}-{k}-a.png", f"{F}/cue-{c['world']}-{k}-b.png"]
    labels += [f"{c['world']} {c['sound']} @{c['t']}s BEFORE", f"AFTER: {c['what']} (diff {c['changed']})"]
sheet(pairs, labels, f"{J}/cues.png", cols=2, w=560)

# ---------- automatic checks ----------
D, P, H, PT = M.get("desktop") or {}, M.get("phone") or {}, M.get("hero") or {}, M.get("playthrough") or {}
checks = {}


def put(k, ok, why):
    checks[k] = {"pass": bool(ok), "why": why}


put("1-runs-clean", not M["errors"] and P.get("overflowX", 1) <= 0 and not P.get("smallTargets") and not D.get("leftoverSlots"),
    f"errors={M['errors'][:5]} overflowX={P.get('overflowX')} smallTargets={P.get('smallTargets')} leftoverSlots={D.get('leftoverSlots')}")
bright = D.get("brightButtonsInFirstViewport", [])
one_action = len(bright) == 1 or (len(bright) == 0 and D.get("cmdPillInFirstViewport"))
put("2-first-viewport", one_action and D.get("stageTopInFirstViewport") is not None and D["stageTopInFirstViewport"] < 900 and D.get("headlineLines") == 1,
    f"bright={bright} cmdPill={D.get('cmdPillInFirstViewport')} stageTop={D.get('stageTopInFirstViewport')} headlineLines@1440={D.get('headlineLines')} (judge also checks compare-1440.png)")
put("3a-copy-shape", 2 <= D.get("headlineWords", 0) <= 6 and D.get("headlineEndsWithStop") and 12 <= D.get("ledeWords", 0) <= 22 and D.get("ledeLines", 9) <= 2 and not D.get("bannedFound"),
    f"headline='{D.get('headline')}' ({D.get('headlineWords')}w) lede {D.get('ledeWords')}w/{D.get('ledeLines')} lines banned={D.get('bannedFound')}")
put("4-hero-interaction", H.get("ok"), json.dumps(H))
n = len(chs)
lens = [((chs[i + 1]["start"] if i + 1 < n else ST.get("END", 0)) - c["start"]) for i, c in enumerate(chs)]
sk = M.get("seek") or {}
mach = (4 <= n <= 6 and all(3 <= l <= 8.5 for l in lens) and 20 <= ST.get("END", 0) <= 40 and PT.get("ended") and M.get("reduced", {}).get("ok")
        and abs(sk.get("tAfterClick", -9) - sk.get("want", 0)) < .15 and not M["beforeGesture"]["sounds"] and M["beforeGesture"].get("autoplaying"))
put("5-demo-machinery", mach, f"chapters={n} lens={lens} END={ST.get('END')} endcard={PT.get('ended')} reduced={M.get('reduced')} seek={sk} autoplayMuted={M['beforeGesture']}")
tg = M.get("toggle")
put("6-platforms", (len(ST.get("worlds", [])) < 2 or (tg and all(x["ok"] for x in tg))),
    f"worlds={ST.get('worlds')} toggle={tg} (judge confirms the list matches every platform in the brief)")
log = [x for x in PT.get("soundLog", []) if not x.get("hero")]
times = [x["t"] for x in log]
gaps = [b - a for a, b in zip(times, times[1:])]
want = [c["t"] for c in ST.get("cues", []) if not c.get("world") or c.get("world") == ST.get("worlds", [""])[0]]
on_time = all(any(abs(x["t"] - w) <= .12 for x in log) for w in want)
put("7-sound", (M["beforeGesture"]["audioCreated"] is None and PT.get("audioCreatedAfterGesture") and len(log) <= 14 and len(log) >= 3
                and (not gaps or min(gaps) >= .25) and len(log) <= ST.get("END", 30) / 2 + 1 and on_time and all(c["ok"] for c in cues)),
    f"audioBeforeGesture={M['beforeGesture']['audioCreated']} fired={len(log)} minGap={min(gaps) if gaps else None} onTime={on_time} cueSync={[ (c['t'], c['changed']) for c in cues if not c['ok']] or 'all changed'}")
cs = M.get("cardSeek") or []
put("11a-how-seeks", D.get("howCards", 0) >= 3 and cs and all(x["ok"] for x in cs), f"cards={D.get('howCards')} seeks={cs}")
auto = {"url": M["url"], "at": M["at"], "checks": checks, "cues": cues,
        "assist": {"numbersOnPageOutsideStage": D.get("pageNumbers"), "numberSamples": D.get("pageNumberSamples"),
                   "numbersPerFrame": {k: len(v) for k, v in (M.get("frameNumbers") or {}).items()}, "frameNumbers": M.get("frameNumbers"),
                   "phone": P, "sectionTitles": D.get("sectionTitles"), "title": D.get("title"), "lede": D.get("lede"), "notes": M.get("notes")},
        "judgeImages": sorted(glob.glob(f"{J}/*.png"))}
json.dump(auto, open(os.path.join(OUT, "auto.json"), "w"), indent=2)
failed = [k for k, v in checks.items() if not v["pass"]]
print(json.dumps({"auto_pass": len(checks) - len(failed), "auto_total": len(checks), "failed": failed}, indent=1))
for k in failed:
    print(f"- {k}: {checks[k]['why']}")
