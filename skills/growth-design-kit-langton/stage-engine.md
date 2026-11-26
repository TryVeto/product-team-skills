# Stage engine: how to build the playable demo

Copy the engine from the worked example (`/Users/seb/.buzz/OUTBOX/founder-coach-site/index.html`, the `<script>` block and the `.stage` CSS). Replace the world and the story; keep the mechanics below. They are the parts that broke or nearly broke the first time.

## The world

- A fixed **1200 x 720** world (`.stage`) inside a frame (`.stage-wrap`, `aspect-ratio:1200/720`). JS sets `--s = frameWidth / 1200` and the world scales with `transform: scale(var(--s))`. Never lay the world out responsively: real macOS UI sizes (13px text, 28px menubar, 12px traffic lights) only look right at a fixed size.
- Mark the world `aria-hidden="true"`. The visible caption line under the transport carries the story in text, one sentence per chapter.

## Time is the only state

- One number `t` (seconds). `render(now, prev)` derives **everything** from it: active app, clock, typed text, which windows are open, counters, cursor position. Thresholds look like `el.classList.toggle('on', now >= 12.5)`.
- This makes pause, chapter jumps, replay and still frames free: `seek(x)` is `t = x; render(t)`. CSS transitions do the smoothing.
- One-shot effects (click rings, sounds) fire only when `prev < event <= now` and the step is small (`now - prev < .5`), so seeking never replays a burst of sounds.
- The cursor is a path of `[time, x, y]` keyframes with ease-in-out between them, in world coordinates. Read target positions off a screenshot at 1440, where the scale is exactly 1.

## Controls

- Transport: play/pause, restart, Sound pill (`aria-pressed`), one button per chapter with `flex-grow` = chapter length and a progress fill drawn with a pseudo-element (`::after`, `scaleX(var(--p))`). A real element there gets flagged as a misaligned icon by `inspect-spacing`.
- "Play with sound" frosted pill over the stage until the first interaction; it turns sound on and restarts at 0.
- End card with Replay and one next-step link.
- Autoplay muted when 40% of the frame is in view; pause when it leaves; never autoplay after the visitor paused.
- `?t=<seconds>` seeks and holds. Use it for every review screenshot; timed waits drift because screenshots are slow.

## Phones

Scaling the whole 1200px world into 390px makes 13px text 4px tall. Below 640px, give the frame a squarer aspect (`660/600`) and zoom to a per-chapter **focus rectangle** (`FOCUS(now)` returns `[x, y, width]`), transitioning `transform` over .6s. Scrawl does not do this; it is the one place to beat it.

## Sound

Web Audio, synthesized, no files: a 25ms high tick per typed character, a short tick per cursor click, a two-note pop when a panel opens, a two-note chime for the payoff. Create or resume the `AudioContext` inside the click handler that turns sound on.

## Gates the builder runs before hand-off

1. `node --check` on the extracted inline script. One duplicate `let` silently killed the whole demo in the worked example, and the page still "looked fine" at first glance.
2. In ego-browser, confirm the engine ran: the chapter buttons exist and `--s` is set on `.stage`.
3. Install an error collector with `Page.addScriptToEvaluateOnNewDocument` and confirm `window.__errs` is empty after a full play-through.
