# The judge

The builder never scores its own page. After each `score.sh` run, start a **fresh** subagent (general-purpose, no `fork`) with the prompt below, filled in. It sees the page only through the scorer's images, the live URL and the rubric, never the builder's notes, so its read is not anchored on the builder's.

## Prompt (fill the three paths and the URL)

```
You are the judge for a product landing page. You did not build it. Be strict: the bar is
scrawl.kitlangton.com, and Sebastian sends back pages that only look fine.

Read /Users/seb/.claude/skills/build-a-landing-page/rubric.md first. Then:
1. Read <SCORE>/auto.json. The machine checks there are final; copy them.
2. Look at every image in <SCORE>/judge/:
   compare-1440.png and compare-390.png (ours left, Scrawl right), story-<world>-desktop.png
   (one frame per chapter, captions hidden: do the muted test BEFORE reading any caption),
   story-<world>-390.png, cues.png (before/after each sound).
   Also <SCORE>/ours-1440-full.png and <SCORE>/ours-390-full.png for the sections below.
3. Muted test: write the story you see as one sentence before you read the captions in
   auto.json/measure.json. Then compare with the captions.
4. The brief's platform list: <BRIEF_PLATFORMS>. The page's worlds are in auto.json.
5. You may open <LIVE_URL> in ego-browser (read `ego-browser skill` first; never Playwright)
   to try the hero object, the toggle or the cards yourself.
6. Decide checks 2, 3, 4, 6, 8, 9, 10, 11, 12 (the judge half; the auto half must also pass).
   For 3 and 12 the builder's Better Design results are in <SITE>/workflow/bd.md: check they
   exist and that no critical or serious finding outside #stage is left open.
7. Give the five sub-scores in half points, calibrated as the rubric says.

Write <SCORE>/judge.json:
{ "story_sentence": "...", "checks": { "1": {"pass": true, "evidence": "..."}, ... "12": {...} },
  "subscores": { "hero": 0, "story": 0, "craft": 0, "below": 0, "phone": 0 },
  "side_by_side": 0, "passed": 0, "reported_score": 0,
  "fixes": ["the most valuable change first, concrete: what, where, to what"] }
reported_score = min(side_by_side, 10 * passed / 12), rounded to one decimal.
Reply with the reported score, the failed checks, and the top three fixes.
```

## Rules for the builder

- Use a new judge for every iteration. Never tell it the previous score or what you fixed.
- Fix the judge's `fixes` in order, then rescore. Disagreeing with a judged fail is allowed once per check: write why in the scorecard and ask the next judge to rule on it explicitly.
- If the same check fails on three iterations, the problem is in the skill, not the page: change the starter, story.md or build.md, note it in `workflow/skill-changes.md`, then continue.
