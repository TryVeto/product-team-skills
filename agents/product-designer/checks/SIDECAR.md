# The design sidecar

**Before the designer presents work, a fast assistant checks it against every rule in the knowledge base that applies, and returns a score with the rules that failed. The designer cannot make a thousand small decisions at once. A decision model can.**

Status, 2026-11-27: the code half is built and tested on sample screens. `sidecar.py` runs 21 code rules and scores a folder. The 12 Jev questions are written but none is calibrated, so none can fail or block yet; an answer below threshold shows as "look at". The judge step and live supervision are not built. Sebastian proposed the idea; this file says how to build it so the score means something.

## What it is

- **A knowledge base of rules.** What makes design best in class, written one rule at a time, each with its source.
- **A router.** Picks the rules that apply to this surface, component and state.
- **Three checkers.** Each rule goes to the cheapest one that can decide it.
- **A report.** A score out of 100, the failed rules worst first, and the blocking failures listed apart.

It advises. It never edits the work, and it is not the taste gate. The evaluator and Sebastian still decide whether the screen is good.

## The three checkers

1. **Code.** The rule can be counted or measured: contrast, text size, hit area, tokens, banned words, alignment. It runs in `gates/` and its answer is a fact.
2. **Jev (decision model).** The rule needs reading but its answers can be listed in advance. One question, two described answers, a probability back. Fast enough to ask many per screen.
3. **Judge (general model).** The rule needs an explanation. Used only on what Jev flagged, to say where and why.

A rule that code can decide is never sent to a model.

## A rule record

All rules are in `kb/rules.json` for now, one record each. Split it into files when it passes a few hundred. Fields:

- `id` and `title`.
- `rule`: one sentence, written as a requirement.
- `applies_to`: surfaces, components and states. This is what the router reads.
- `checker`: `code`, `jev` or `judge`.
- `question`: for Jev, the question with both answers described. For code, the gate and its arguments.
- `severity`: `blocking`, `serious` or `polish`.
- `threshold`: the probability that counts as a pass. Set per rule, from calibration.
- `source`: the link and what was read. Our own words; not a copy of the source.
- `examples`: at least two that pass and two that fail. Without these the rule is not live.
- `status`: `proposed`, `calibrating` or `live`.

A Jev question, in the documented form:

```json
{
  "instructions": "Does the screen have exactly one primary action, visually stronger than every other control?",
  "criteria": {
    "true": "One control is clearly the main action; all others are visually weaker",
    "false": "No control stands out as the main action, or two or more compete"
  }
}
```

## What the checkers are shown

This decides whether the score is worth anything.

- **Not the maker's description of the screen.** A model grading the maker's own account grades the account.
- **Facts taken from the render:** the accessibility tree, computed styles, the visible text by region, the token list actually used, and measurements from the gates.
- Whether Jev can read an image directly was not checked. Until it is, Jev gets extracted facts and the judge gets the image.

## Running it

```bash
node checks/gates/render_gate.mjs <folder>            # measure the render, write render.json
python3 checks/sidecar.py <folder> --questions q.json  # run code rules, write the Jev questions
# the loop asks Jev each question in q.json and saves {rule id: probability} as a.json
python3 checks/sidecar.py <folder> --answers a.json    # the full score
```

A rule with no evidence is untested, and an untested blocking rule blocks. Skipping the render gate therefore blocks.

## The score

- Each applicable rule passes or fails against its own threshold. Plain code compares; the model only estimates.
- Score = weighted share of applicable rules passed. Serious counts more than polish.
- **A blocking failure is never averaged in.** One blocking failure and the report says blocked, whatever the number.
- Reasons are the failed rules themselves, each with its source. Jev gives a probability and no explanation, so for the worst five the judge adds where on the screen and what fixed looks like.
- Rules with a low-confidence answer are listed as "look at this", not as failures.

Example of the report's shape:

```
Sidecar: 90 of 100. Not blocked. 42 rules applied, 38 passed.
1. serious  One primary action (R-014): two buttons compete in the header.
2. serious  Status has a word (R-031): the held state is color only in the list.
3. polish   Nested radius (R-077): card 10, inner button 8, padding 8.
4. polish   Tabular numbers (R-052): amounts shift in the right column.
Look at: R-090 empty state explains the next step (low confidence).
```

## Why not ask all thousand rules

- **Most rules do not apply to a given screen.** Route first. Expect dozens per screen, not thousands.
- **False alarms add up.** A rule that is right 95 times in 100 is still wrong 50 times across a thousand questions. The designer learns to ignore the report.
- **So every rule is calibrated before it is live:** run it on its pass and fail examples and on past screens Sebastian accepted and corrected. Keep it only if it separates them. `tatem-check` was calibrated this way.

## Where it runs

- **On demand:** `/design-check`, before presenting.
- **In the loop:** it replaces the rule check node's nine probability questions, with the countable ones moved to code.
- **Live, later:** as a concurrent supervisor in the way Foreman runs one beside a coding agent, steering during the work. Only after the on-demand version is trusted.

## Checking decisions against the knowledge base

The same mechanism works on decisions, not only screens. For each decision the designer records, Jev is asked whether it conflicts with an accepted decision in `MEMORY.md` or a belief in `SOUL.md`. A likely conflict is surfaced with both lines side by side. It is never resolved by the sidecar.

## Where the rules come from

1. Sebastian's corrections, through `/design-learn`. Highest authority.
2. The House Style and `SOUL.md`.
3. Hobday's concepts and safe rules, Mullet and Sano, Jakub Krehel's and Emil Kowalski's skills, the Vercel Web Interface Guidelines.
4. Collections of craft details such as detail.design. These are examples of good decisions more than rules. Use them as pass examples and as prompts for new rules, written in our own words with a link.
5. Gallery lists such as mkdir.directory. These lead to references, not rules.

Order of work: start with the rules Sebastian has already had to repeat. A hundred calibrated rules beat a thousand untested ones.

## What a score may claim

- It says which known rules the screen probably breaks.
- It does not say the screen is good. A screen can score 100 and be dull.
- If the score becomes the target, the designer will learn to pass it. That is why the fixed briefs, the blind pairs and Sebastian's review stay outside the sidecar.

## Not checked

- Jev's price per question, its latency at this volume, and whether it accepts images.
- How many rules the cited sources contain once duplicates are merged.
- detail.design was seen at its landing page only.
