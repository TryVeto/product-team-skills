# Kit Langton motion: measured rules

Every value was measured on 2026-11-26 from page CSS, JS bundles and per-frame sampling on scrawl.kitlangton.com, kitlangton.com, anoma.ly/hex, skulk.kitlangton.com, effect.institute and rolling.kitlangton.dev. Evidence and per-site tables are in `/Users/seb/.buzz/RESEARCH/KIT_LANGTON_MOTION.md`. Where this file and the motion table in reference.md disagree, this file wins; it is measured.

Use the numbers and patterns. Write your own code, demo and content.

## 1. Tokens

```css
:root {
  --ease-out: cubic-bezier(.22, 1, .36, 1);          /* entrances, content moves, island, diff lines */
  --ease-pop: cubic-bezier(.22, 1.35, .36, 1);       /* presses, pills, tab press, keycap release */
  --ease-thumb: cubic-bezier(.22, 1.25, .36, 1);     /* segmented / toggle thumb, 2% overshoot */
  --ease-panel: cubic-bezier(.2, .8, .2, 1);         /* disclosures, chevrons, sheets */
  --ease-squash: cubic-bezier(.12, .9, .25, 1);      /* key-down squash */
  --ease-ui: cubic-bezier(.4, 0, .2, 1);             /* color-only hovers (Mono mode) */
  --spring-crit-500: linear(0 0%, 0.01891 2.083%, 0.06608 4.167%, 0.1302 6.25%, 0.2032 8.333%,
    0.2796 10.42%, 0.3554 12.5%, 0.4281 14.58%, 0.4963 16.67%, 0.5591 18.75%, 0.6161 20.83%,
    0.6672 22.92%, 0.7127 25%, 0.7529 27.08%, 0.7881 29.17%, 0.8188 31.25%, 0.8454 33.33%,
    0.8685 35.42%, 0.8883 37.5%, 0.9053 39.58%, 0.9199 41.67%, 0.9323 43.75%, 0.9429 45.83%,
    0.9519 47.92%, 0.9596 50%, 0.966 52.08%, 0.9715 54.17%, 0.9761 56.25%, 0.98 58.33%, 0.9833 60.42%,
    0.986 62.5%, 0.9883 64.58%, 0.9902 66.67%, 0.9919 68.75%, 0.9932 70.83%, 0.9943 72.92%, 0.9953 75%,
    0.9961 77.08%, 0.9968 79.17%, 0.9973 81.25%, 0.9978 83.33%, 0.9981 85.42%, 0.9985 87.5%,
    0.9987 89.58%, 0.9989 91.67%, 0.9991 93.75%, 0.9993 95.83%, 0.9994 97.92%, 1 100%);  /* exact stops copied from rolling.kitlangton.dev: critically damped k400 c40; use over 500ms */
}
```

| Use | Duration | Curve |
|---|---|---|
| Color-only hover | 150ms (Mono), 160-200ms (Product) | ease or `--ease-ui` |
| Pill CTA hover lift (−1px) / press (scale .98) | 150ms | ease |
| Copy-button press (scale .96) | 120ms | ease-out |
| Tab or toggle press (scale .96) | 240ms | `--ease-pop` |
| Big glass pill hover (scale 1.035) / press (.96) | 320ms | `--ease-pop` |
| Segmented thumb slide | 380ms | `--ease-thumb` |
| Disclosure open / close (grid rows 0fr→1fr) | 400ms / 300ms; opacity 250 / 200ms | `--ease-panel` |
| Block enter (opacity, rise 4px) | 260ms | `--ease-out` |
| Pop-in (scale .96→1) | 180-200ms, 40ms delay for inner content | `--ease-out` |
| Sheet or card enter (rise 4px, scale .985) | 360ms, stagger 85ms | `--ease-out` |
| List or diff line enter (rise 2px) | 220ms, stagger 34ms | `--ease-out` |
| Hero swap (blur 10px ↔ 0, scale .96 → 1 → 1.03) | 650ms | `--ease-out` |
| Stage fade-in on mount | 250ms | ease-out |
| Thumbnail hover zoom 1.05 | 300ms | ease-in-out |

## 2. Springs

Write springs as **duration + bounce** and convert with mass 1: `stiffness = (2π/duration)²`, `damping = 2·(1−bounce)·√stiffness`.

| Moment | Duration / bounce | ≈ stiffness / damping |
|---|---|---|
| Status badge lands | 0.55s / 0.14 | 130 / 19.7 |
| Button row settles | 0.5s / 0.10 | 158 / 22.6 |
| Row or height change | 0.5s / 0 | 158 / 25.1 |
| Pin or marker drop | 0.34s / 0.22 | 341 / 28.8 |
| Rolling digits, any value tween | 500ms, critically damped | 400 / 40 (as `--spring-crit-500`) |
| Column or scroller snap | — | 260 / 32 |
| Rotating word swap | 0.5s visual / 0 | — |

- In a group change, stagger the parts **badge → rows → buttons by 120ms**.
- Make springs and tweens **retargetable**: start the new animation from the current mid-flight value, never from the old start.
- Rolling numbers: each digit is a vertical reel, `translateY` over 500ms with `--spring-crit-500`. Cross-fade a blurred "smear" copy under the sharp one while it moves. On change, pop the number to 1.5 (up) or .85 (down) over 350ms on `cubic-bezier(.16,1,.3,1)` and flash the color white, then ease back to ink over 1800ms.

## 3. Demo playback pattern (the stage)

1. **One clock.** Render the whole stage as a pure function `render(t)` of one millisecond clock. Keep the beat times in one table, for example `{keys:2000, record:3600, pin1:7600, finish:13900, copied:14600, paste:15200, submit:15700, fix:[18300,19300], end:21300}`. Derive everything from it: the cursor position, ink progress, island state, terminal lines and sounds.
2. **Chapters** are named start times (Scrawl: 0, 1.8, 3.6, 13.7 and 16.6s, about 21s in all). Each scrubber segment's `flex-grow` is its length in ms, and its fill is `scaleX(progress)` with `transform-origin:0`, linear with the clock.
3. **Scrub** sets `t` to the chapter start: a hard cut with no crossfade, and play continues. **Replay** sets `t=0`. **Pause** freezes `t`. Because state comes from `t`, every jump is exact.
4. **End card**: a dim layer `rgba(6,6,10,.36)` fades in over 350ms ease, with two glass pills: "↻ Replay" and one next step.
5. **Cursor**: move between timed waypoints `{t, at:[x,y], arc}` on cubic in-out. Bend the path sideways by `arc·min(240,dist)·4u(1−u)`, with arc between −0.07 and +0.07, so it never travels in a ruler line. Dwell 70-160ms before and after each click. A cross-stage move takes about 1.3s. On press the arrow scales to .88 for 90ms (ease-out), held from click−60ms to click+140ms. Click ripple: 460ms, radius `6+16·easeOutCubic(p)`, opacity `0.5·(1−p)²`.
6. **Ink and typing**: draw strokes point by point on cubic in-out (an ellipse in about 1.5s, an arrow shaft in 0.7s, each head wing in 175ms). Reveal narration word by word on recorded word times, about 3 words/s: each word takes 240ms, rising 3px and losing 1.5px of blur. A clause swap takes 280ms. Pasting into a prompt happens in 4 visible stages at +90, +160 and +230ms. Streamed tokens fade from .4 to 1 over 220ms. Spinners step every 40ms, and "thinking" verbs change every 80ms. A text cursor blinks every 1.06s with `steps(1)`. Terminal scrolling glides on a critically damped spring of about 420ms.
7. **Payoff**: when the fix lands, the badge springs in from (−60px, −8px), then the rows and the button row 120ms later. A light sheen sweep (620ms, intensity .16) and a .14 diff tint mark the change.
8. **Start**: show a frosted "▶ Play with sound" pill on the still stage. Sound comes from Web Audio on the same timeline, and it plays only after the visitor chooses it.
9. **Visibility**: loop clocks advance by rAF `dt`, capped at 100ms. They run only while at least 35% of the element is visible and the tab is not hidden.
10. **Test seam**: expose `window.__stageAt(t)` (Skulk exposes `__eyesAt` and `__flowAt`) so screenshots and reviews can freeze any moment.

Object hero variant (Hex): on key-down, squash the keycap to `scaleX(1.035) scaleY(.935)` in 45ms on `--ease-squash`. Bloom the glow to scale 1.22 over 220ms. Release over 110ms on `--ease-pop`. The story beats then play on timers, for example 2.1s, 4.6s and 7.1s, to a payoff, and the result card lands about 2s later.

## 4. Loops and ambient motion

- Marquee: duplicate the content, then animate x from 0 to −50% linearly and forever, at about **100px/s** (60s for one half of the strip). Fade 30px at each edge with a `mask-image`. Separator glyphs spin 360° every 2-3s, in opposite directions.
- "Live" or REC dot: opacity 1 ↔ .72 on a 1.6s ease-in-out loop, plus a halo that scales from .4 to 1 while it fades over 1.6s.
- Breathing glows use sines, such as `.8+.2·sin(t/900)`, plus a faint flicker. Mascot blinks close in 70ms and open in 90ms, about once per 12s cycle.
- Karaoke narration (Effect Institute): unspoken words at .3, the current word at 1, emphasized words with a soft yellow glow `0 0 8px rgba(255,255,100,.7)`, and spoken words settling back down.
- A pause control stops every loop instantly, with no ease-out.

## 5. Reduced motion

- Springs keep their durations but drop to bounce 0. Word rise, blur and sheen go to 0.
- Entrances become a 200ms fade. Toggles, pills and islands lose transform transitions; the island keeps a 200ms opacity change.
- Stages and loops do not autoplay. Each shows a meaningful frozen frame: the fixed state, open eyes, or the settled diagram.

## 6. Check

Run the `motion-vision` skill on the built page and on the reference, then compare each interaction's `motion_end_ms` and curve. Pass when every animation uses a duration and curve from this file, within one frame (17ms), and the demo jumps exactly on scrub and replay.
