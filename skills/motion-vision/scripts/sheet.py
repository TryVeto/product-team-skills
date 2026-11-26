#!/usr/bin/env python3
"""Contact sheets + diff-based keyframes for a folder of frames or a video.

  python3 -I sheet.py <shot-dir>                 frames from capture.mjs (uses frames.json times)
  python3 -I sheet.py <video.mp4|mov> --fps 15   extracts frames with ffmpeg into <video>.frames/
Options: --cols 6 --per-sheet 36 --width 360 --thresh 0.6 --crop x,y,w,h --only-keyframes

Writes in the folder:
  sheet-NN.jpg       labelled grid: "#n  t=virtual ms" (red label = keyframe)
  keyframes.json     every frame's diff score vs previous, changed-pixel bbox, and keyframe flags
  keyframes.txt      one line per keyframe: frame, time, score, bbox  (read this first)
  diff-strip.png     score over time as a bar strip, keyframes in red
"""
import json, os, subprocess, sys, glob
from PIL import Image, ImageDraw, ImageFont
import numpy as np

def arg(name, default=None, cast=str):
    if name in sys.argv:
        return cast(sys.argv[sys.argv.index(name) + 1])
    return default

src = sys.argv[1]
cols = arg("--cols", 6, int); per = arg("--per-sheet", 36, int); width = arg("--width", 360, int)
thresh = arg("--thresh", 0.6, float); crop = arg("--crop"); only_kf = "--only-keyframes" in sys.argv

if os.path.isfile(src):
    fps = arg("--fps", 15, float)
    out = src + ".frames"; os.makedirs(out, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"fps={fps}", "-q:v", "3", f"{out}/f%04d.jpg"], check=True)
    files = sorted(glob.glob(f"{out}/f*.jpg"))
    times = [round(i * 1000 / fps) for i in range(len(files))]
    d = out
else:
    d = src
    meta = json.load(open(os.path.join(d, "frames.json"))) if os.path.exists(os.path.join(d, "frames.json")) else None
    if meta:
        fr = [f for f in meta["frames"] if f.get("n", -1) >= 0]
        files = [os.path.join(d, f["file"]) for f in fr]
        times = [f["virtMs"] for f in fr]
    else:
        files = sorted(glob.glob(f"{d}/f*.jpg")) + sorted(glob.glob(f"{d}/f*.png"))
        times = list(range(len(files)))
if not files:
    sys.exit(f"no frames in {d}")

def load(p):
    im = Image.open(p).convert("RGB")
    if crop:
        x, y, w, h = map(int, crop.split(","))
        im = im.crop((x, y, x + w, y + h))
    return im

# diff scores on a 160px-wide grayscale proxy
prev = None; rows = []
for i, p in enumerate(files):
    im = load(p)
    g = np.asarray(im.convert("L").resize((160, max(1, int(160 * im.height / im.width)))), dtype=np.float32)
    if prev is None or prev.shape != g.shape:
        score, bbox = 0.0, None
    else:
        diff = np.abs(g - prev)
        score = float(diff.mean())
        ys, xs = np.where(diff > 12)
        sx = im.width / g.shape[1]
        bbox = None if len(xs) == 0 else [int(xs.min() * sx), int(ys.min() * sx), int((xs.max() + 1) * sx), int((ys.max() + 1) * sx)]
    rows.append({"i": i, "file": os.path.basename(p), "t": times[i], "score": round(score, 3), "bbox": bbox})
    prev = g

scores = np.array([r["score"] for r in rows])
# keyframe = start of motion after stillness, end of motion (settle), or a local peak above thresh
moving = scores > thresh
for k, r in enumerate(rows):
    start = moving[k] and (k == 0 or not moving[k - 1])
    settle = (not moving[k]) and k > 0 and moving[k - 1]
    peak = moving[k] and 0 < k < len(rows) - 1 and scores[k] >= scores[k - 1] and scores[k] >= scores[k + 1] and scores[k] > 3 * thresh
    r["kind"] = "start" if start else "settle" if settle else "peak" if peak else ""
    r["key"] = bool(r["kind"]) or k == 0
json.dump({"source": d, "thresh": thresh, "frames": rows}, open(os.path.join(d, "keyframes.json"), "w"), indent=1)
with open(os.path.join(d, "keyframes.txt"), "w") as f:
    for r in rows:
        if r["key"]:
            f.write(f"#{r['i']:04d} t={r['t']}ms {r['kind'] or 'first'} score={r['score']} bbox={r['bbox']}\n")

# diff strip
W, H = max(200, 4 * len(rows)), 80
strip = Image.new("RGB", (W, H), (12, 12, 14)); dr = ImageDraw.Draw(strip)
mx = max(scores.max(), 1e-6)
for k, r in enumerate(rows):
    h = int((H - 10) * r["score"] / mx)
    dr.rectangle([k * 4, H - h, k * 4 + 2, H], fill=(230, 60, 60) if r["key"] else (150, 150, 160))
strip.save(os.path.join(d, "diff-strip.png"))

# contact sheets
try:
    font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 13)
except Exception:
    font = ImageFont.load_default()
sel = [r for r in rows if r["key"]] if only_kf else rows
for old in glob.glob(os.path.join(d, "sheet-*.jpg")):
    os.remove(old)
for s in range(0, len(sel), per):
    chunk = sel[s:s + per]
    first = load(os.path.join(d, chunk[0]["file"]) if not os.path.isabs(chunk[0]["file"]) else chunk[0]["file"])
    th = int(width * first.height / first.width)
    n_rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * width, n_rows * (th + 20)), (10, 10, 11))
    dr = ImageDraw.Draw(sheet)
    for j, r in enumerate(chunk):
        im = load(os.path.join(d, r["file"])).resize((width, th))
        x, y = (j % cols) * width, (j // cols) * (th + 20)
        sheet.paste(im, (x, y + 20))
        dr.text((x + 4, y + 3), f"#{r['i']} t={r['t']}ms {r['kind']}", fill=(255, 90, 90) if r["key"] else (200, 200, 205), font=font)
    sheet.save(os.path.join(d, f"sheet-{s // per:02d}.jpg"), quality=85)
print(json.dumps({"dir": d, "frames": len(rows), "keyframes": sum(r["key"] for r in rows), "sheets": (len(sel) + per - 1) // per}))
