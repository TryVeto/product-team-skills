---
name: motion-vision
description: Measure a live website's motion (durations, easings, springs, staggers, loops, demo timelines) from page truth and frame captures, then write a motion spec with evidence. Use when studying or copying how a site animates, when a style reference "feels springy" and you need the numbers, or when checking that a build's motion matches its reference.
---

# Motion vision

Screenshots hide motion. This skill gets it two ways and trusts them in this order:

1. **Page truth** (exact): what the page declares. Running animations, computed transitions, `@keyframes`, easing literals, and spring and timeline constants in its JS.
2. **Measured motion** (checks page truth and fills its gaps): per-frame element values sampled in the page, then fitted to a curve. Frames over time, read as contact sheets.

A rule is finished only when it has a number and evidence: a dump line, a bundle excerpt, or sample and frame numbers. A guess from a still frame does not count.

Browser: ego-browser only (`ego-browser skill` first). Never Playwright. The scripts drive ego-browser for you.

## Tools in `scripts/`

| Script | Runs | What it gives |
|---|---|---|
| `capture.mjs plan.json` | node, drives ego-browser | Loads the page at a fixed viewport, injects the time warp, runs shots (steps plus a screenshot burst plus the sampler), writes dumps, then calls `sheet.py` per shot |
| `dump-motion.js` | in page | `document.getAnimations()` (duration, delay, per-keyframe easing, iterations, target), grouped computed `transition`/`animation`, `@keyframes`, easing literals, reduced-motion rules, script URLs, library fingerprints |
| `css-rules.js` | in page | Every CSS rule that sets motion, including `:hover`/`:active` and reduced-motion variants. Replace `RE_PLACEHOLDER` with a selector regex, or with "" for all rules |
| `scan-bundles.mjs dump.json` | node | Greps the JS/CSS bundles (follows chunks one level) for springs (`stiffness`, `damping`, `bounce`, `visualDuration`), beziers, CSS `linear()` springs, durations, staggers and motion libraries, with context |
| `sampler.js` | in page | Value of chosen props on every animation frame: `tx ty scale sx sy rot opacity x y w h text attr:<name> css:<prop>` |
| `fit-curve.py samples.json` | python3 -I | Per series: from, to, start, `duration_ms` (to 2%), `motion_end_ms` (until it stops changing, which is the exact CSS duration), overshoot, and the best spring (stiffness/damping, mass 1) and best cubic-bezier. Text series print their change times |
| `sheet.py <shot-dir or video>` | python3 -I | Labelled contact sheets (`#frame t=ms`), `keyframes.txt` (motion start, peak, settle plus the changed bbox), `diff-strip.png` |
| `timewarp.js` | in page | Slow motion for JS motion: wraps `performance.now`, `Date.now`, rAF and timers. `capture.mjs` pairs it with CDP `Animation.setPlaybackRate` for CSS/WAAPI |
| `to-mp4.py <shot-dir>` | python3 -I | A timed mp4 of a shot, for `scrawl import` plus `scrawl zoom`, or Better Design `watch-video` |

## Steps

### 1. Survey: page truth first

Write a one-shot plan (format below) with a 3s `load` shot and run it. Then:

```bash
S=/Users/seb/.claude/skills/motion-vision/scripts
node $S/capture.mjs plan.json
node $S/scan-bundles.mjs <out>/dump-end.json > <out>/bundle-scan.json
```

Read `dump-end.json`: `computed` (the transition per element group), `animations`, `keyframes`, `easings` and `reducedMotion`. In `animations`, a CSS animation's `easing` reads `linear` because the real curve sits on each keyframe; read `keyframes[].easing`. Read `bundle-scan.json` for springs and timelines. When a hit looks like a tuning table (named springs, `P={...ms}` timelines, word timings), fetch the bundle and print about 1500 characters around it. Those tables are the most valuable evidence. Save the excerpt as `bundle-excerpts.txt`.

**Done when** you can list every interactive element's transition and every JS motion constant the bundles hold.

### 2. Measure each interaction

For each trigger (load entrance, hover, press, toggle, play, scrub, replay, loop), add a shot:

- `sample` the element that moves (thumb, reel, cursor, card) with the props that change.
- At `rate: 1` the sampler gives about 60 values per second. That is enough to fit any curve of 150ms or longer, and it is the most faithful run.
- Add a slowed shot (`rate: 0.1`-`0.25`) when you need frames of a fast move. Screenshots run at about 3-5 per second, so slowing time 10x gives about 40 frames per page-second.
- Clicks and hovers dispatch raw CDP mouse input (`click`, `hover`, `unhover`) so screenshots keep flowing. Use `egoClick`/`egoHover` only when the visible agent cursor matters.

- On heavy pages, use `"frames": false` for a sampling-only shot, so screenshots do not starve the page's frame loop.

Then `python3 -I $S/fit-curve.py <shot>/samples.json`. If a result says `"reliable": false` (a gap over 50ms inside the move), the page stalled. Wait longer in `before`, set `frames: false` or slow the rate, then rerun. Use `--window a,b` to cut one move out of a multi-move series. Use `--duration ms` when you know the declared duration.

**Done when** each measured `motion_end_ms` and curve agrees with page truth (within one frame, about 17ms, plus jitter), or the disagreement is written down with its reason.

### 3. Look at the frames

Read `sheet-00.jpg` and the following sheets with vision. Start from `keyframes.txt`. It lists motion start, peak and settle frames with the changed region. Describe what you see: what moves, in what order, and what the end state is. For a long demo, run `to-mp4.py`, put `{}` beside the mp4 as `<name>.json`, then run `scrawl import <mp4> --out x.scrawl` and `scrawl zoom x.scrawl --at <s> --span 2` for a dense sheet around a moment.

**Done when** every beat or state change has a frame number and a sentence.

### 4. Write the motion spec

One row per interaction. Put the spec in the research doc for the site.

| Trigger | Element and property | From → to | Duration | Easing or spring | Stagger | Reduced motion | Evidence |
|---|---|---|---|---|---|---|---|
| click iPhone tab | `.mode-thumb` translateX | 0 → 148px | 380ms | cubic-bezier(.22,1.25,.36,1), 2% overshoot | none | transition none | dump-load.json computed; toggle-to-iphone samples, motion_end 407ms |

Convert springs to one form so they compare. With mass 1: `stiffness = (2π/duration)²` and `damping = 2·ζ·√stiffness`, where `ζ = 1 − bounce` (the Apple and Motion `duration`/`bounce` form). For a demo, also write its **timeline**: the clock, the beat times, the chapters, and how scrub, replay and pause act on the clock.

**Done when** every row has a number in Duration and in Easing, and its Evidence cell names a file.

## Plan file

```json
{"space": null, "name": "motion-vision: site", "url": "https://example.com",
 "out": "/abs/evidence/dir", "viewport": [1440, 900], "dpr": 1, "reducedMotion": false,
 "shots": [
  {"label": "toggle", "reload": false,
   "before": [{"scrollTo": ".switch"}, {"wait": 800}],
   "rate": 1, "captureMs": 2500, "leadMs": 250, "clip": ".switch", "scale": 1, "fpsCap": 30, "frames": true,
   "sample": [{"sel": ".thumb", "props": ["tx", "sx"]}, {"sel": ".tabs button", "props": ["attr:class"], "all": true}],
   "steps": [{"click": ".tabs button:nth-of-type(2)", "holdMs": 60}],
   "after": [{"dump": "after-toggle"}]}
 ]}
```

Steps are `click`, `hover`, `unhover`, `egoClick`, `egoHover`, `mouse [x,y]`, `mouseClick [x,y]`, `press "Space"`, `wait ms`, `scroll y`, `scrollTo sel`, `eval "js"`, `dump name` and `rate r`. `clip` is a selector or `[x,y,w,h]` in viewport pixels. Set `space` to the id printed by a previous run to reuse the same ego TaskSpace. End the session with a final ego script that calls `task.finish({ keep: [] })`.

Run `reducedMotion: true` once per site and note what remains.

## Gotchas

- **Heavy WebGL/WebGPU pages** (3D heroes, shader backgrounds) cut screenshots to about 0.5-1 per second, and they stretch sampled durations on load. Trust declared values there. Use small clips, `scale` 0.4-0.5 and slowed shots, and look for the page's own clock hooks (for example `window.__flowAt(t)`) to render exact frames.
- The sampler records only changes. A long flat run is a hold, not dropped frames.
- Tailwind v4 animates the CSS `scale`/`translate` properties, not `transform`. Sample `css:scale`.
- `timewarp.js` affects only clocks read after it loads. `capture.mjs` installs it with `Page.addScriptToEvaluateOnNewDocument`, so it applies from the next navigation. The first `load` shot is covered.
- `getAnimations()` shows only what is running right now. Dump again during or just after each interaction (`{"dump": "name"}` in `steps`).
- CDP `Page.startScreencast` does not work through ego: `page.cdp` refuses the `sessionId` param that `screencastFrameAck` needs. `screencapture -v` records the user's whole screen, not the ego window. Use neither.
- Better Design `watch-video` returns ffmpeg commands when run remotely, and scene detection at 0.05 misses small UI changes. Use `sheet.py` diffs for UI. `render-video-frames` is for Remotion projects only.
- Related: `awwwards-motion-study` covers scroll-driven award sites through its own MCP. This skill measures without it.
