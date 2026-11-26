# Landing page rubric

Twelve pass/fail checks plus one side-by-side score against scrawl.kitlangton.com. Each check comes from Kit Langton's sites (Scrawl, Hex, Skulk) or from Sebastian's review of the Tally sample (2026-11-26). A page ships only when **all 12 pass and the score is 9.5 or higher**.

`auto` checks are measured by `scripts/score.sh` (results in `score/auto.json`). `judge` checks are decided by an independent judge (see [judge.md](judge.md)) from the images in `score/judge/`. Some checks are both: the script measures what it can and the judge decides the rest.

| # | Check | How | Pass when |
|---|---|---|---|
| 1 | **Runs clean** | auto | Zero page errors and `console.error` calls across load, every chapter of every world, the hero drag, a full play-through with sound, reduced motion and the 390 phone load. No sideways overflow at 390. Every control outside the stage is at least 44 x 44 at 390. No leftover `SLOT:`, `TODO` or lorem text. |
| 2 | **First viewport** | auto + judge | At 1440 x 900: hero object, headline on one line, lede, exactly **one** bright primary action (a white pill, or for a CLI a copyable command pill), and the top of the stage are visible. Nothing else competes (squint at `compare-1440.png`: the headline and the button win). |
| 3 | **Copy in Kit's voice** | auto + judge | Headline 2-6 words, a sentence ending in a full stop, says the user's outcome. Lede 12-22 words on at most 2 lines at 1440, names the literal mechanism (keycap, gesture or command) in order, ends on the result. No selling words (the script's list). Section titles are plain nouns. At most one dry wink on the page, in the footer or a card. **Competitor swap:** put a rival's name in the headline and lede; if they still read true, they fail. Better Design `check-comprehension` has no critical or serious finding on the hero, How it works and Install sections. |
| 4 | **Hero object you can play with** | auto + judge | The hero object is a lit, tilted object that stands for the product's idea (not an app tile, not an emoji). Dragging it moves it, releasing springs it back with visible overshoot and settles within 1.5 s; a click does a small product-specific moment; both make one small sound. |
| 5 | **Demo machinery** | auto | 4-6 chapters, each 3-8.5 s, 20-40 s total. Autoplays muted once in view, with a "Play with sound" pill on top. Chapter buttons jump exactly to the chapter start. The end card shows Replay and one next step. With reduced motion the stage does not autoplay and holds the payoff frame. |
| 6 | **Every platform** | auto + judge | One world per platform the brief lists (Mac, iPhone, terminal, CI...). With two or more, a segmented toggle switches worlds, and every world tells the **same** chapters with its own device. The judge checks the brief's platform list against `worlds`. |
| 7 | **Sound: opt-in, sparse, synced** | auto | No AudioContext and no sound before a visitor gesture. During a full play-through with sound: 3-14 cues, never two within 250 ms, no more than one per 2 s on average, none for typing, each fired within 120 ms of its declared time. At every cue the stage visibly changes (`cues.png`: before/after pixel change of at least 0.15% of the stage). |
| 8 | **One story** | judge | Muted test on `story-<world>-desktop.png` (captions are not in the images): the judge can write the story as one sentence naming one person and one concrete bad moment. Chapter 1 shows that moment as it happens to them; every chapter has one change you could point at; the last chapter shows **the same moment** handled. A feature tour, a dashboard tour, or a montage of unrelated wins fails. |
| 9 | **No slop** | judge (script assists) | No stacked fake-precise numbers: no frame or section shows three or more statistic tiles or figures side by side ("4h 05m", "97% focus", "5 of 5 kept"), and every number on the page is one the story needs (a time on a clock, a count that changes in front of you). No invented testimonials, logos or user counts. No gradient text, no emoji icons, no stock illustration. `assist.numbersPerFrame` and `assist.numberSamples` in `auto.json` point at suspects. |
| 10 | **Demo fidelity** | judge | The fake device looks like the real one at true sizes: macOS 13px UI, 28px menubar, real window chrome; iOS 17pt body in a real phone frame; terminal in a mono font with a prompt. Sample data is specific and invented (names, times, file names, IDs), never placeholder. On the 390 sheet, the stage text is readable (the Mac world zooms to each chapter's focus rectangle). |
| 11 | **How it works carries the story** | auto + judge | At least 3 cards. Each card is one chapter of the same story, uses the same person and data, has a mini diagram that re-stages that moment (not an icon), and its button jumps the stage to that chapter (auto: `11a-how-seeks`). |
| 12 | **Holds up next to Scrawl, and Better Design is clean** | judge + tools | On `compare-1440.png` and `compare-390.png` ours does not look like the weaker sibling: same quiet hierarchy, type scale, spacing rhythm, hairline cards and a hero object rendered with the same care. Better Design `get-review-rules` checked, `inspect-spacing` at 1440, 1728 and 390 with no critical or serious finding outside `#stage` (overlapping windows inside the fake desktop are expected and accepted). |

## The score

The judge gives the page a **side-by-side score** out of 10 against Scrawl, which is 10. It is the mean of five sub-scores, each in half points:

| Sub-score | 10 means |
|---|---|
| Hero and first viewport | As calm and sure as Scrawl's: one object, one sentence, one button, the stage peeking in. |
| Demo story | You understand the product and feel the bad moment with the sound off, in one play. |
| Demo craft | The fake device is as rich and true as Scrawl's Pulse + OpenCode desktop. |
| Sections below | Cards, controls and install as tight and specific as Scrawl's. |
| Phone | At 390 the page and the stage read as well as or better than Scrawl's. |

Calibration: Scrawl is 10. The first Tally sample (`/Users/seb/.buzz/OUTBOX/founder-coach-site/review/compare-1440.png`), which Sebastian sent back for a feature-tour demo, loud sound, stacked stats, a static hero mark and a missing iPhone, is about 7. A typical template SaaS page is about 4. A 9.5 means a stranger would believe Kit made it.

**Reported score** = the lower of the side-by-side score and `10 x passed checks / 12`. So a page with one failed check can never report above 9.2, and the gate (all 12 pass, score at least 9.5) cannot be met by a high taste score alone.

## Writing the result

`score/scorecard.md`: a table of the 12 checks (pass/fail, one line of evidence each, image path), the five sub-scores, the reported score, and for anything below 10 the one change that would raise it. Keep every scorecard; name them `scorecard-<iteration>.md`.
