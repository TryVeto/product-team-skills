# Evaluations by people

**The taste bar is measured, not asserted: fixed briefs, blind pairs beside the reference, more than one judge, and every verdict kept with its reason.**

Nothing here has been run. The briefs and the three-way comparison come from `references/product-design-agent/AGENT_BRIEF.md`.

## The nine-question review test

The evaluator answers each for every screen, naming the place on screen that decided it. It gates and fixes nothing.

1. **Purpose.** Can each element's reason be said in one plain sentence?
2. **Squint.** With eyes half closed, is the most important thing still the most visible?
3. **Stranger.** Could a first-time, non-technical user finish the job without help?
4. **Honesty.** Does every claim, color and icon match what the record shows, with gaps visible?
5. **System.** Is it built from existing tokens and components, or a named addition?
6. **Subtraction.** Is anything left that could go without loss?
7. **Detail.** Alignment, radii, numbers, focus, states and motion: all correct?
8. **Calm.** Beside the locked reference, is it at least as quiet?
9. **Time.** Would this still look right in five years?

Questions 4 and 5 are partly measurable. Where a code gate covers them, the gate's result stands and the evaluator does not re-judge it.

## The briefs

The briefs, fixtures and expected answers live in the private Designer Corpus, not in this public repo and not anywhere the designer reads by default. A designer that can read the held-out briefs has not been tested.

- **Pilot (also the interview in `START_HERE.md`):** evidence review, and a marketing website.
- **Held out:** two more, opened only after the candidate is frozen.

## The first comparison

Three conditions, both pilot briefs, one run each in a fresh session. Six outputs.

1. The designer as it is today.
2. The same, plus the pinned Jakub Krehel skills.
3. The same, plus the Hobday decision cards and the Layers skills.

Freeze the model, settings, tools, skill commits, references and fixtures before the first run. Budget: 45 minutes and 24,000 generated tokens per output, including one critique and revision. Keep the first attempt and the revision. Never re-run only the weak ones. Six outputs show a direction and nothing more.

This replaces an earlier plan of nine outputs over three briefs, to match the research corpus.

## Gates before preference

Each recorded as pass, fail or untested, with the state and the evidence. A fail or an untested gate blocks acceptance, whatever the work looks like.

1. **Task truth and authority.** Facts, unknowns, saved outcomes and permissions stay distinct. Nothing invented. No lock overwritten.
2. **Essential access.** The task can be finished by keyboard and by visible controls. Names, focus, contrast, status beyond color, zoom, narrow layouts and reduced motion are inspected.
3. **Recovery.** Failure, retry and permission states are exercised. Input is kept. Pending or failed work is never reported as done.

`interview_check.py` covers the countable parts of these. The rest needs someone to operate the screen.

## Blind pairs

1. Render ours and the comparison at the same size, same state, invented data.
2. Remove every label that says which is which. Randomise left and right.
3. Each judge picks one or calls a tie, and gives the reason in a sentence.
4. Judges: Sebastian first. Then a second person. A vision model may be a third judge, recorded as a model.
5. Craft and task performance are judged separately. A task failure, an unsupported claim, an unreachable control or a broken recovery path fails the output regardless of the craft vote.

## The verdict log

One line per judgment in `verdicts.jsonl`, appended, never edited:

```json
{"date": "2026-12-01", "brief": "evidence-review", "state": "ambiguous record", "left": "A", "right": "B", "pick": "left", "judge": "sebastian", "judge_kind": "person", "reason": "the gap is visible without reading", "maker_model": "", "condition": 2}
```

The log has two uses. It is the score over time. And a person's picks with reasons are the examples the model judge is calibrated against.

## What may be claimed from this

- From blind pairs: which output the judges preferred, on the outputs they saw.
- From user tasks: what was observed, under those conditions.
- Not from either: that the work is the best of its kind. That claim needs many briefs, outside judges and time.

## Tools added on 2026-11-27

- `freeze.py` and `pilot/conditions.json`: one hash per condition, a commit, and run settings that must be filled before a run counts. The protocol above is unchanged.
- `smoke/`: a five-state fixture on a brief outside the pilot, with its renders, interaction record and report. It tests the pipeline, not the designer.
- `review-cases.json`: 26 synthetic cases for `checks/review_controller.py`.
- During the pilot every automated check runs on frozen outputs, by the evaluator. Nothing here feeds the maker.
- The held-out briefs and their answer key stay in the private corpus. They are not in this repo and the designer cannot read them.

## Weekly pairs (accepted 2026-11-27)

- Once a week, Sebastian gets blind pairs: this week's screen beside the lock, or beside last week's version. He labels each: win, viable tie, loss, both unacceptable, uncertain.
- Every correction he makes goes through `/design-learn` and lands as a rule or a mechanism with the picture that prompted it, status locked.
- The verdict log keeps his picks apart from any model score. If model scores rise and his picks do not, the model judge is what gets revised.
