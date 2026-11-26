#!/usr/bin/env python3
"""Turn a capture.mjs shot folder into a real-time mp4 (frame durations from frames.json).
  python3 -I to-mp4.py <shot-dir> [--virtual]   -> <shot-dir>/<shot>.mp4
--virtual uses page time (slow-motion shots play at true speed); default is capture (real) time.
Feed the mp4 to `scrawl import <mp4> --out <dir>.scrawl` (put a `{}` .json beside it) for
`scrawl zoom`, or to Better Design watch-video. Gaps are held frames, not motion: check frames.json."""
import json, os, subprocess, sys
d = sys.argv[1].rstrip("/"); key = "virtMs" if "--virtual" in sys.argv else "realMs"
fr = [f for f in json.load(open(os.path.join(d, "frames.json")))["frames"] if f.get("n", -1) >= 0]
lst = os.path.join(d, ".concat.txt")
with open(lst, "w") as o:
    for a, b in zip(fr, fr[1:] + [None]):
        o.write(f"file '{a['file']}'\nduration {max(1, (b[key] - a[key]) if b else 300) / 1000:.3f}\n")
    o.write(f"file '{fr[-1]['file']}'\n")
out = os.path.join(d, os.path.basename(d) + ".mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-vf",
                "fps=20,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p", "-c:v", "libx264", out], check=True, cwd=d)
print(out)
