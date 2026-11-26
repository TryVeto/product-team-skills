# Build on the starter

`templates/starter/index.html` is a working page (a sample product, "Hush") with the whole engine: clock, chapters scrubber, Play with sound pill, end card, device toggle, cursor, Web Audio sounds, hero spring, phone focus zoom, reduced motion, `?t=` / `?world=` and `window.__stageAt` for review. Copy it to `<site>/index.html` and replace every `SLOT:` region. **Never edit the ENGINE script.** If the engine cannot do something the story needs, change the starter in the skill folder (and note it in `workflow/skill-changes.md`), not one page.

Before styling, call Better Design `get-ui-principle` (topic `hierarchy`) and `get-ux-principle` (topic `microcopy`); the Kit look comes from `kit-langton-style` (read `reference.md` §1-3 and `motion.md` §1-3).

## The STORY contract

| Field | What to write |
|---|---|
| `worlds` | `[{id, label, icon}]`, one per platform. Icons: `mac`, `iphone`, `terminal`, `cloud`, `watch`. The first is the default. One world hides the toggle. |
| `chapters` | `[{label, start, caption}]` from the storyboard. |
| `end`, `payoffT` | Total length; the single frame that best explains the product (reduced motion and review use it). |
| `cues` | `[{t, sound, what, world?}]`. Sounds: `click` (cursor click), `tap` (finger tap), `tick` (small arrival), `pop` (panel opens), `swish` (something moves away), `thud` (the bad moment lands), `chime` (the payoff; use once). `world` limits a cue to one world when the other world has no change at that time. |
| `cursor` | `{mac: [[t, x, y, 'click'?], ...]}` in world pixels. Hold still before and after clicks; a cross-stage move takes about 1.3 s. Omit for worlds without a pointer (iPhone uses taps: draw them with a `.ring` you toggle in `render`). |
| `focus` | Per world, one `[x, y, w, h]` per chapter: where a 390 px phone zooms. Mac: frame the one change of that chapter (about 440-640 wide). iPhone: the phone itself, taller than wide. |
| `hero.pokeClass` | Class added to `#mark` for 900 ms on a click: give it a product-specific moment in CSS (the brush leaves a stroke, the clip drops a card, the eyes blink). |

`render(t, prev, world, h)` derives **everything** from `t`: `h.set(el, 'on', h.on(t, a, b))`, `h.prog(t, a, b)` for eased progress, `h.typed(text, t, a, cps)` for typing. No timers, no state, no `setTimeout`: then scrub, replay, pause and the review stills are exact for free.

## Worlds

Lay each world out once at 1200 x 720 inside `.world[data-world=...]`, with every element the story needs already placed; `render` only toggles classes. Use the starter's macOS pieces (`.menubar`, `.win`, `.bar`, `.lights`) and iOS pieces (`.phone`, `.screen` at a true 393 x 852 scaled .763, `.island`, `.status`). Real sizes: 13px macOS UI, 12px mono rows, 17px iOS body, 34px iOS large titles. Windows overlap like a real desktop.

Fidelity that separates a 9.5 from an 8: real window titles and file names, a sidebar with counts, avatars as initials on a gradient circle, status dots, SF-style 16px line icons, one or two windows that belong to the person's real day (Slack, Zoom, Linear, Xcode, a PR) next to the product's own UI.

## Hero object

A free-floating object, 100-130 px, tilted -15 to -30 degrees, built from 3-6 SVG layers: a radial-gradient body (highlight at 30% 25%), one crisp white specular arc at 70% opacity, a contact shadow, and the `.glow` behind it in the accent color. It stands for the idea (Scrawl: a paintbrush; Hex: a character on a keycap; Skulk: glowing eyes). Draw a 26 px version for the nav brand and the footer. The engine handles drag, spring, the press glow and the sound.

## How it works cards

3-4 cards, each `data-chapter` = a chapter index, in story order. The `.art` area is a **mini diagram of that chapter's moment**, built from the same world pieces at small scale with the same names and data, and animated once when the card gets `.in` (entrances 260 ms on `--ease-out`, list items staggered 34 ms). Never an icon or a stat. The `.seek` button reads "<n> Watch it in the demo" and jumps the stage there.

## Below the cards

- **Controls** (only if the product has shortcuts): the keycap table from `kit-langton-style/reference.md` §2.
- **Install**: the primary button again, then copy blocks (Homebrew or download; for dev tools a `For agents` block with a skill or `llms.txt` line).
- **Footer**: one row, brand left, one dry line right. If the product is a concept, the footer says so plainly.

## CLI pages

The primary action is a command pill instead of the white button:

```html
<div class="cmd-pill"><span><span class="p">$ </span>npx lockcheck <span class="f">--base</span> <span class="s">main</span></span><button class="copy-btn" data-copy="npx lockcheck --base main" type="button">Copy</button></div>
```

## Before you score

1. `node --check` on the extracted inline scripts (one duplicate `let` once killed a whole demo while the page still looked fine).
2. Open `?t=<payoffT>` and each chapter's `?t=` in ego-browser at 1440 and read the screenshots yourself.
3. Check the 390 view of every chapter: the focus rectangle must frame that chapter's change.
