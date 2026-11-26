# Step 6: review

Two halves: a side-by-side taste review against Scrawl, then the Better Design checks. Both run on the rendered page in ego-browser (`ego-browser skill` first; never Playwright). Keep one TaskSpace for the whole review and `finish()` it at the end.

## A. Side-by-side with Scrawl

1. Serve the site (`python3 -m http.server 8787` in the site folder).
2. For each width, 1440 x 900 (dpr 1) and 390 x 844 (dpr 2, `mobile:true`), set `Emulation.setDeviceMetricsOverride` with `page.cdp`, then screenshot:
   - ours at `/?t=<payoff second>` (the still that best explains the product),
   - `https://scrawl.kitlangton.com` after 1.5s.
   Save into `<site>/review/`. Join each pair into one image with PIL (`compare-1440.png`, `compare-390.png`) and look at them together.
3. Screenshot every chapter of our stage with `?t=` at both widths. Read each image.
4. Score each dimension 1-10 in `06-review.md`. Fix anything under 8, re-render, re-score. Write the honest final number and one line on what a 10 would need.

| Dimension | 8 means |
|---|---|
| First viewport | Headline, lede, CTA and the top of the stage all visible at 1440; nothing else competes. |
| Hero object | A rendered, lit object that reads at 26px and at 112px; not an app-icon tile. |
| Copy and voice | Plain declaratives; a stranger can repeat the product after the lede; no selling adjectives. |
| Demo story | Muted, a viewer understands the product from the stage alone; every chapter has one pointable change. |
| Demo fidelity | Fake UI at true OS sizes with specific invented data; overlaps and shadows look like a real desktop. |
| Motion | Every animation explains a state change; reduced motion gives a still payoff frame. |
| Sound | Opt-in; distinct cues for typing, clicks, panels and the payoff; nothing plays before a click. |
| Phone (390) | Stage readable via the focus zoom; caption carries the story; no overflow; targets 44px. |
| Sections below | How it works diagrams play once; controls table; install with working copy buttons and an agent line. |
| Craft vs Scrawl | Side by side, ours does not look like the weaker sibling. |

## B. Better Design

Run all three. A tool failure goes in `06-review.md` with its exact error.

1. `get-review-rules` (category `all`). Check the build against each rule section. Rules that fight the Kit style need a decision, written down: the worked example kept Kit's look but obeyed `no-dot-joined-meta-lines` and `no-spaced-capital-labels` in page copy.
2. `check-comprehension` **per viewport-sized section**, not the whole page: hero + first stage caption, How it works, Install. The whole page in one call always fails the 60-word test. Pass `previousFindings` on re-checks.
3. `inspect-spacing`: the first call returns a capture script. Save it to a file (`review/.bd-capture.json`, never deployed: it holds an upload token), run it with `page.evaluate(script)` at 1440, 1728 and 390 on `/?t=<payoff>` with all `.reveal` elements forced to `.in`, then call again with the three `captureIds`. The result is large: read it with `jq`, grouping serious findings by `ruleId`.
   - Expected and accepted inside `#stage`: `text-over-layer` (windows overlap on a desktop; the red annotation ellipse sits over its text on purpose), `clipped-content` on `#stage`, window and banner shadows. Say so in the review; do not "fix" the desktop into a flat page.
   - Fix everything outside `#stage`: drop shadows on marketing buttons and frames, uneven sibling gaps, targets under 44px at 390.
4. Phone pass without Playwright: in ego-browser at 390 with `Emulation.setTouchEmulationEnabled`, `Network.setCacheDisabled` and `Network.emulateNetworkConditions` (2000ms latency, 50 KB/s), measure sideways overflow, visible controls under 44 x 44, and collected page errors with `page.evaluate`. Name any condition you could not apply.
5. Reduced motion: `Emulation.setEmulatedMedia` with `prefers-reduced-motion: reduce`; the stage must sit on the payoff chapter, paused.
6. Controls: click Play with sound, pause, a chapter button, each Copy button and the download button; read back the resulting state.
