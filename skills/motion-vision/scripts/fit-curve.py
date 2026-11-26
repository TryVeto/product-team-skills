#!/usr/bin/env python3
"""Turn sampler series into motion numbers: duration, overshoot, best spring, best cubic-bezier.

  python3 -I fit-curve.py <shot-dir>/samples.json [--key substring] [--min-delta 0.5]

For every numeric series that moves, prints one JSON line:
  key, from, to, start_ms (from series start), duration_ms (to within 2% of the final value),
  motion_end_ms (until the value stops changing: the exact CSS duration; bezier is fitted over it,
  override with --duration ms),
  t50_ms, overshoot_pct, oscillations, spring {stiffness, damping, mass:1, err},
  bezier {cubic-bezier(...), err}, verdict ("spring"/"bezier"/"linear"/"steps").
Text series (e.g. rolling numbers) print their distinct values with times instead.
Fits assume a single move from rest to rest. "reliable": false means a gap over 50ms inside the
move (the page stalled, often a WebGL page still loading): wait longer in "before" and rerun. Split multi-move series with --window a,b (ms).
"""
import json, sys
import numpy as np

def arg(name, default=None, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default

data = json.load(open(sys.argv[1]))
dur_override = arg("--duration", None, float)
keyf = arg("--key"); min_delta = arg("--min-delta", 0.5, float); window = arg("--window")

def spring_curve(t, k, c, m=1.0):
    # unit step response of a damped spring from rest at 0 to target 1; t in seconds
    w0 = np.sqrt(k / m); z = c / (2 * np.sqrt(k * m))
    if z < 1:
        wd = w0 * np.sqrt(1 - z * z)
        return 1 - np.exp(-z * w0 * t) * (np.cos(wd * t) + (z * w0 / wd) * np.sin(wd * t))
    if z == 1:
        return 1 - np.exp(-w0 * t) * (1 + w0 * t)
    r1 = -w0 * (z - np.sqrt(z * z - 1)); r2 = -w0 * (z + np.sqrt(z * z - 1))
    return 1 - (r2 * np.exp(r1 * t) - r1 * np.exp(r2 * t)) / (r2 - r1)

def bezier_curve(x1, y1, x2, y2, u):
    s = np.linspace(0, 1, 400)
    bx = 3 * (1 - s) ** 2 * s * x1 + 3 * (1 - s) * s ** 2 * x2 + s ** 3
    by = 3 * (1 - s) ** 2 * s * y1 + 3 * (1 - s) * s ** 2 * y2 + s ** 3
    return np.interp(u, bx, by)

NAMED = {"ease": (.25, .1, .25, 1), "ease-out": (0, 0, .58, 1), "ease-in-out": (.42, 0, .58, 1), "ease-in": (.42, 0, 1, 1),
         "linear": (0, 0, 1, 1), "expo-out(.16,1,.3,1)": (.16, 1, .3, 1), "quint-out(.22,1,.36,1)": (.22, 1, .36, 1),
         "material(.4,0,.2,1)": (.4, 0, .2, 1), "overshoot(.22,1.35,.36,1)": (.22, 1.35, .36, 1), "back-out(.34,1.56,.64,1)": (.34, 1.56, .64, 1)}

def fit(ts, vs):
    v0, v1 = vs[0], vs[-1]; delta = v1 - v0
    p = (vs - v0) / delta  # normalized progress
    moving = np.where(np.abs(vs - v0) > abs(delta) * 0.005)[0]
    if len(moving) == 0:
        return None
    i0 = max(0, moving[0] - 1); t_start = ts[i0]
    off = np.where(np.abs(p - 1) > 0.02)[0]
    t_end = ts[off[-1] + 1] if len(off) and off[-1] + 1 < len(ts) else ts[-1]
    dur = max(t_end - t_start, 1e-3)
    still = np.where(np.abs(vs - v1) > max(abs(delta) * 1e-4, 1e-6))[0]
    t_rest = ts[still[-1] + 1] if len(still) and still[-1] + 1 < len(ts) else ts[-1]
    full = max(t_rest - t_start, dur)  # time until the value stops changing at all
    if dur_override: full = dur_override
    tt = (ts[i0:] - t_start); pp = p[i0:]
    over = max(0.0, float((pp.max() - 1) * 100))
    crossings = int(np.sum(np.diff(np.sign(pp - 1)) != 0))
    t50 = float(tt[np.argmax(pp >= 0.5)]) if (pp >= 0.5).any() else None
    # spring grid (mass 1)
    best_s = (1e9, None)
    sec = tt / 1000.0
    for k in np.concatenate([np.arange(20, 200, 10), np.arange(200, 2001, 25)]):
        for c in np.arange(2, 101, 1.0):
            e = float(np.mean((spring_curve(sec, k, c) - pp) ** 2))
            if e < best_s[0]:
                best_s = (e, (float(k), float(c)))
    # bezier: named first, then grid, over the measured duration
    u = np.clip(tt / full, 0, 1); mask = tt <= full * 1.0001
    best_b = (1e9, None, None)
    for name, b in NAMED.items():
        e = float(np.mean((bezier_curve(*b, u[mask]) - pp[mask]) ** 2))
        if e < best_b[0]:
            best_b = (e, b, name)
    for x1 in np.arange(0, 1.01, .05):
        for x2 in np.arange(0, 1.01, .1):
            for y1 in np.arange(0, 1.81, .1):
                for y2 in np.arange(0, 1.41, .1):
                    e = float(np.mean((bezier_curve(x1, y1, x2, y2, u[mask]) - pp[mask]) ** 2))
                    if e < best_b[0] * 0.8:
                        best_b = (e, (round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2)), None)
    lin = float(np.mean((u[mask] - pp[mask]) ** 2))
    # the sampler records only changes, so a big gap inside the move means the page stalled
    inmove = tt[(tt >= 0) & (tt <= full)]
    gap = float(np.max(np.diff(inmove))) if len(inmove) > 1 else 1e9
    verdict = "linear" if lin < 5e-4 else ("spring" if best_s[0] < best_b[0] * 0.7 or (crossings >= 3 and best_s[0] < best_b[0] * 1.5) else "bezier")
    k, c = best_s[1]
    return {
        "from": round(float(v0), 3), "to": round(float(v1), 3), "start_ms": round(float(t_start)), "duration_ms": round(float(dur)), "motion_end_ms": round(float(full)),
        "t50_ms": None if t50 is None else round(t50), "overshoot_pct": round(over, 1), "oscillations": crossings,
        "spring": {"stiffness": k, "damping": c, "mass": 1, "zeta": round(c / (2 * np.sqrt(k)), 3), "err": round(best_s[0], 5)},
        "bezier": {"curve": "cubic-bezier(%s)" % ",".join(str(round(x, 2)) for x in best_b[1]), "named": best_b[2], "err": round(best_b[0], 5)},
        "linear_err": round(lin, 5), "verdict": verdict, "samples": int(len(tt)),
        "max_gap_ms": round(gap), "reliable": bool(gap <= 50),
    }

for key, pts in data["series"].items():
    if keyf and keyf not in key:
        continue
    if window:
        a, b = map(float, window.split(","))
        pts = [p for p in pts if a <= p[0] <= b]
    if len(pts) < 2:
        continue
    def num(v):
        try: return float(str(v).replace("px", "").replace("deg", ""))
        except (TypeError, ValueError): return None
    numeric = [[t, num(v)] for t, v in pts if num(v) is not None]
    if not all(isinstance(p[1], (int, float)) for p in pts) and len(numeric) >= max(3, len(pts) // 2):
        pts = numeric  # numeric CSS strings such as css:scale "1.05" or css:width "120px"
    if not all(isinstance(p[1], (int, float)) for p in pts):
        vals = []
        for t, v in pts:
            if not vals or vals[-1][1] != v:
                vals.append([round(t), v])
        print(json.dumps({"key": key, "text_changes": vals[:80], "n": len(vals)}))
        continue
    ts = np.array([p[0] for p in pts], float); vs = np.array([p[1] for p in pts], float)
    if abs(vs[-1] - vs[0]) < min_delta and np.ptp(vs) < min_delta:
        continue
    if abs(vs[-1] - vs[0]) < min_delta:  # round trip (e.g. press scale): report extent only
        print(json.dumps({"key": key, "round_trip": True, "min": float(vs.min()), "max": float(vs.max()),
                          "t_min": float(ts[vs.argmin()]), "t_max": float(ts[vs.argmax()]), "t_first": float(ts[0]), "t_last": float(ts[-1])}))
        continue
    r = fit(ts, vs)
    if r:
        print(json.dumps({"key": key, **r}))
