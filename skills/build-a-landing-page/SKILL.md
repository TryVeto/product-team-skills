---
name: build-a-landing-page
description: Build me a landing page for X - turns one sentence into a live, demo-first product page at Kit Langton's level (scrawl.kitlangton.com, Hex, Skulk) - one person's story played on a fake Mac/iPhone/terminal with a chapter scrubber, a hero object you can drag, sparse synced sound, Kit's voice - deployed to a live URL and scored by an independent judge until it passes. Use for "build me a landing page for...", "make a site for my app/CLI", or "a page like Scrawl".
---

# Build a landing page

One sentence in, one live URL out, at Kit Langton's level. The pipeline is fixed; the **review gate** at the end is what makes it reliable: the page is rendered in a real browser, its demo watched end to end, measured against [rubric.md](rubric.md), and judged next to scrawl.kitlangton.com by an agent that did not build it. Nothing is presented below the bar.

The look lives in `kit-langton-style` (`SKILL.md`, `reference.md`, `motion.md`) and the voice in `kit-langton-writing-style`. Read both before step 3. This skill is the process; the engine is [templates/starter/index.html](templates/starter/index.html).

## Run folder

`/Users/seb/.buzz/OUTBOX/landing-pages/<slug>/` holds `index.html` (the site), `workflow/` (one file per step) and `score/` (one folder per iteration). Run `git init` there and commit after every step so no work lives only in `/tmp`. Pick a Worker name now: `lp-<slug>`, unique per page.

## Steps

Each step ends on its gate. A failed gate is fixed before the next step starts.

1. **Brief.** Expand the sentence into the brief in [story.md](story.md) §1 → `workflow/01-brief.md`. *Gate:* one person, one bad minute you could film, one promise, every platform named.
2. **Story.** Storyboard 4-6 chapters and the sound cues, per [story.md](story.md) §2 → `workflow/02-story.md`. *Gate:* chapter 1 is the bad moment happening to the person, the last chapter is the same moment handled, every chapter has one pointable change, every cue names its visible change.
3. **Copy.** Kit's voice and the three copy tests, per [story.md](story.md) §3 → `workflow/03-copy.md`. *Gate:* `check-comprehension` clean on hero, How it works and Install.
4. **Build.** Copy the starter to `<site>/index.html` and fill every `SLOT:` per [build.md](build.md): worlds, `STORY`, `render`, the 3-4 story cards, install, footer. *Gate:* `node --check` passes; every chapter at `?t=` looks right at 1440 and 390 in ego-browser.
5. **Hero interaction.** Draw the hero object and its click moment (build.md, Hero object). *Gate:* you dragged it and clicked it in ego-browser yourself.
6. **Sound.** Fill `cues`: one per visible event that matters, a `thud` on the bad moment, one `chime` on the payoff, nothing for typing. *Gate:* fewer than one cue per 2 s; each `what` names a change you can see.
7. **Motion.** Use only the tokens in the starter (`--ease-out` 260 ms entrances, `--ease-pop` presses, `--ease-thumb` toggles; `transform` and `opacity` only). *Gate:* every animation answers "what changed?".
8. **Deploy.** `scripts/deploy.sh <site> lp-<slug>` → `https://lp-<slug>.tally-founder-coach.workers.dev`. It refuses to run if the account's workers.dev subdomain is not `tally-founder-coach`; never change that subdomain. *Gate:* the script prints `LIVE ... byte-identical`.
9. **Review gate** (loop until it passes):
   1. `scripts/score.sh <live-url> <site>/score/<n> lp-<slug>` (about 3 minutes; ego-browser, never Playwright). Fix any failed `auto` check before going on.
   2. Better Design on the live page → `workflow/bd.md`: `get-review-rules` (category `all`); `inspect-spacing` at 1440, 1728 and 390 on `?t=<payoffT>` (first call returns a capture script; save it outside the site folder, run it with `page.evaluate`, then pass the `captureIds`); `check-comprehension` per section. Fix every critical and serious finding outside `#stage`.
   3. Start a fresh judge with the prompt in [judge.md](judge.md). It writes `score/<n>/judge.json`.
   4. Write `score/scorecard-<n>.md` (rubric.md, "Writing the result").
   5. **Pass** = all 12 checks pass and the reported score is at least **9.5**. Otherwise fix the judge's `fixes` in order, redeploy, and start again at 9.1 with `n+1`.
   *Gate:* a passing scorecard. If a check fails three iterations running, fix the skill (judge.md, last rule) before iterating again.
10. **Report.** Present with the `presenting-your-work` skill: the live URL, the story in one sentence, the payoff still (`score/<n>/frames/d-<world>-payoff.png`), the reported score and iterations it took.

## Tool rules

- Browser: ego-browser only (`ego-browser skill` first). Never Playwright, never a wrapper around it.
- Cloudflare: `cf` cannot deploy a plain static folder (2026-11-26: `cf deploy` demands a dev server, `cf pages deploy` is legacy). `deploy.sh` uses Wrangler with cf's login and prints no token.
- `score/` and `workflow/` never deploy: `deploy.sh` ships only root-level site files.
- A tool that fails goes in the step's file with its exact error; continue with what does not depend on it. A failed Better Design call means the page is not reviewed: say so, never present it as passed.

- Rubric item: a link-preview card, as a 1200×630 og.png (plus og.mp4) in Kit's Scrawl format, with full og/twitter tags. See kit-langton-website-design → "OG / link-preview images".
