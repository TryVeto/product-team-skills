---
name: growth-design-kit-langton
description: Growth design in Kit Langton's style. Run a whole product-site build end to end (Scrawl, Hex, Skulk) - brief, demo storyboard, copy, static build with a playable fake-desktop demo, motion and sound, side-by-side review against scrawl.kitlangton.com, and deploy to a live URL. Use when asked to make, ship or redo a product landing page "like Scrawl" or "the Kit Langton way", or for a one-page site for a Mac app or developer tool.
---

# Growth design: Kit Langton

Invoke as `/growth-design-kit-langton` (formerly `kit-langton-website-design`). Practitioner skills are named `/<discipline>-<best-practitioner>`; the index of open slots is `references/practitioner-index.md` in the product-team-skills repo (`~/.buzz/REPOS/product-team-skills`).

Before step 1, look at Kit's own work firsthand: [kitlangton.com](https://www.kitlangton.com/) and [scrawl.kitlangton.com](https://scrawl.kitlangton.com/). Note how fast a visitor sees the product working and what single action the page asks for.

Seven steps take one product idea to a live page. Each step has an owner role, inputs, one output file, and a **gate**: a pass/fail check. A step is done only when its gate passes. If a gate fails, fix the work and run the gate again; never carry a failed gate forward.

This skill is the *process*. The *look* lives in the `kit-langton-style` skill (`/Users/seb/.claude/skills/kit-langton-style/SKILL.md` and its `reference.md`). Read both before step 3. Another agent owns that skill; read it, never edit it from here.

Worked example of every step: `/Users/seb/.buzz/OUTBOX/founder-coach-site/` (Tally, a founder coach). Its `workflow/` folder holds one filled-in output per step.

## When to use

- Before asking for or adding a reference, check the gallery (REFERENCES_INDEX.json / veto-refs). When Sebastian sends one already there, reply with its gallery card instead of re-filing.
- A product, app, CLI or library needs a one-page site whose job is "show it working, then get the download".
- Someone says "like Scrawl", "Kit Langton style", or "a demo-first landing page".

Use a different route for multi-page marketing sites, pages with pricing tiers and sign-up forms, or an existing brand with its own design system (keep that brand).

## Run folder

Make `<site>/workflow/` beside the site. Every step writes its output there as `0N-<step>.md`. The file is the hand-off: the next owner reads only the files before it. One agent can play every role; with several agents, follow the hand-off rules in the `launch-assembly-line` skill.

## The steps

| # | Step | Owner | Inputs | Output | Gate (pass when...) |
|---|---|---|---|---|---|
| 1 | Brief | Product lead | The ask | `01-brief.md` from [templates/brief.md](templates/brief.md) | One named user, one problem, the old way they use today, and a one-sentence promise a stranger could repeat. No "and" joining two promises. |
| 2 | Story | Demo director | `01` | `02-story.md` from [templates/storyboard.md](templates/storyboard.md) | 4-6 named chapters, 3-7s each, 20-32s total; chapter 1 shows the problem and the last shows it fixed; each chapter has one visible change you could point at in a still frame; all sample data is invented and specific. |
| 3 | Copy | Copywriter | `01`, `02`, style §2 and reference §7 | `03-copy.md` | Headline 4-6 words, ends in a full stop, states the outcome. Lede is one sentence of 12-22 words with a keycap shortcut or a concrete verb. No selling adjectives (powerful, seamless, effortless, AI-powered). `check-comprehension` on the hero copy has no critical or serious finding. |
| 4 | Build | Front-end builder | `01`-`03`, style skill (Product mode, stage hero) | Static `index.html` (+ assets) | Opens from disk with no build step. Has, in order: nav, one hero object (icon), headline, lede, **one** white pill CTA with meta line, the stage with chapter transport, "How it works" 2x2 cards with mini diagrams, Controls keycap table, Install with copy buttons and an agent line, a one-row footer. Every control works; no console errors. See [stage-engine.md](stage-engine.md). |
| 5 | Motion and sound | Motion designer | Build | Changes in the build + `05-motion.md` listing every animation and sound | Every animation answers "what changed?". Entrances 180-320ms on `cubic-bezier(.22,1,.36,1)`; toggles use the overshoot curve. Only `transform`/`opacity` animate. Sound is off until the visitor presses "Play with sound" or the Sound pill. With `prefers-reduced-motion: reduce` the stage does not autoplay, shows a meaningful still chapter, and nothing slides. |
| 6 | Review | Reviewer (not the builder, when there are two agents) | Live local page | `06-review.md` + screenshots | Rendered with ego-browser at 1440 and 390 next to scrawl.kitlangton.com at the same sizes; every rubric dimension scores 8+ after fixes; Better Design `get-review-rules`, `check-comprehension`, `inspect-spacing` run with no open critical or serious finding. See [review.md](review.md). |
| 7 | Ship | Release owner | Reviewed build | `07-ship.md` with the URL | The public URL returns 200, shows the same build (check a unique string), and passes a 1440 + 390 render on the live URL. See [ship.md](ship.md). |

### Step notes the gates do not say

1. **Brief.** Write the promise as the outcome the user gets, then the mechanism: "Spend tomorrow on what matters, because tonight you see where today went." The brief also names the product, the platform, and what is imaginary (say so on the page if the product does not exist).
2. **Story.** Storyboard before copy: the demo is the argument, the copy only captions it. Scrawl's arc is Broken → Capture → Annotate → Handoff → Fix. Keep the shape: *problem → the tool acts → the tool's own UI → the payoff → the better state*. Sample data reads like a real person's day (names, ticket IDs, times, counts), never lorem ipsum and never a real person's private data.
3. **Copy.** Load the `kit-langton-writing-style` skill for the voice. Kit's product voice is short declaratives with full stops: the outcome first, then the exact mechanism. Section titles are plain nouns ("How it works", "Controls", "Install"). Card titles state a behaviour; card bodies are one short sentence (each section must pass `check-comprehension` under about 60 words). Keep the dry joke for the footer only.
4. **Build.** Start from the worked example's `index.html` when the product is a desktop app: replace the data and story, keep the stage engine. One file with inline CSS and JS is fine. Dark only, `color-scheme: dark`, system font stack. Support `?t=<seconds>` so every later step can screenshot an exact chapter.
5. **Motion and sound.** Synthesize sounds with Web Audio (no files to fail). One soft tick for cursor clicks and one two-note chime for the payoff moment is enough. Take durations, curves, springs and the one-clock demo pattern from `kit-langton-style/motion.md`. **Motion check:** run the `motion-vision` skill on the local page (toggle, a press, one scrub, replay and the payoff). Every measured `motion_end_ms` and curve must match a motion.md value within 17ms, and scrub and replay must jump exactly. Record the table in `05-motion.md`.
6. **Review.** Scores are honest or useless. Write what would make each dimension a 10 even when it scores 8.
7. **Ship.** Deploying a public page is an external publish. Do it only when the person who asked for the site asked for a deploy; otherwise stop at step 6 and hand over the local URL.

## Cold-start checklist

Copy this into `workflow/CHECKLIST.md` and tick it as you go.

```
[ ] Read kit-langton-style SKILL.md + reference.md (Product mode, Stage section)
[ ] Read the worked example: /Users/seb/.buzz/OUTBOX/founder-coach-site/index.html
[ ] 01 Brief written; gate passed
[ ] 02 Story: 4-6 chapters, 20-32s, problem first, fixed last; gate passed
[ ] 03 Copy: 4-6 word headline, one-sentence lede (keycap or concrete verb); check-comprehension clean per section
[ ] 04 Build: all sections in order; node --check on the inline script; every button, link and copy button works
[ ] 05 Motion: reduced-motion still frame; sound opt-in; transform/opacity only; motion-vision check matches motion.md
[ ] 06 Review: ego-browser 1440 + 390 of ours and Scrawl; scores all 8+
[ ] 06 Better Design: get-review-rules, check-comprehension, inspect-spacing; no critical/serious left
[ ] 07 Ship: deployed; live URL 200; unique string found; live 1440 + 390 renders saved
[ ] Report: URL, screenshot paths, final scores, any tool that failed and what happened
```

## Tool rules

- Browser: ego-browser only (`ego-browser skill` first). Never Playwright.
- Cloudflare: try the `cf` CLI first. Its static deploy failed on 2026-11-26; the working fallback (Wrangler using cf's login) is in [ship.md](ship.md).
- If a tool fails, write its name and the exact error in the step's output file and in the final report, then continue with whatever does not depend on it.

## Kit's own tools (installed 2026-11-26)
- `scrawl` skill + CLI: record the built page while narrating fixes; review captures in step 6.
- `effect-kitlangton` skill and `bunx effect-solutions show <topic>` (repo in ~/.buzz/REPOS/effect-solutions): any site code with logic (forms, merch checkout, Remotion glue) follows Effect patterns, per PRO-154.
- `skulk` (OpenCode only) and `2password` (1Password only) are installed but not part of this workflow; we use Buzz timers and Infisical.

## Lessons from Sebastian's review of the Tally sample (2026-11-26)
- The demo must tell one whole story: one person, one concrete problem, chapters on a scrubber, ending with the fix. A tour of features is not enough.
- Sound must be sparse, quiet and synced to visible events, or it is "way off".
- No stacked fake-precise stats ("4h 05m… Five of five promises kept"): that is slop.
- The hero mark needs an interaction (drag or click, spring, small sound).
- Show every platform the product runs on (a Mac / iPhone toggle).
- "How it works" cards must carry the same story, not stand alone.

## OG / link-preview images (required, learned from scrawl.kitlangton.com, 2026-11-26)
Every page must ship a 1200×630 `og.png`. Kit's Scrawl card is the reference: a dark ground, the app icon and name top-left, a big two-line headline (the product's one-sentence promise), the shortcut keycaps under it, and the real product UI on the right, mid-action (a red circle, an arrow, the spoken note).
Also ship a 1200×630 `og.mp4` (a 3–6 s loop of the demo's key moment) as `og:video`.
Tags: og:type, og:site_name, og:title (product + promise), og:description (one plain sentence), og:url, og:image + type/width/height/alt (the alt describes what's drawn), og:video (+secure_url/type/width/height), twitter:card=summary_large_image, twitter:creator, twitter:title/description/image/image:alt.
Every sub-page gets its own card, e.g. /credits shows the names. Check it with a real share in iMessage, Slack and X before calling the page done.
