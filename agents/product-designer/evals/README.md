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

## The fixed briefs

Held constant across runs so results can be compared. Do not use them as practice material.

1. **Evidence review.** A non-technical office user must tell apart recorded checks, unresolved gaps, who reviewed, and the office's recorded decision. One record is ambiguous. The screen must not imply that a check settles the payment's outcome.
2. **Recurring configuration.** A user schedules a report and sees its next occurrence. Include a failed save and a changed timezone.
3. **Dense, variable content.** A list and detail view with long names, unknown dates, none, one and many records, and a small window.

Add a held-out fourth brief that the agent has never seen before any claim about transfer.

## The first comparison

Three conditions, same model, tools, data, budget and review procedure:

1. The designer as it is today.
2. The same, plus the selected Jakub Krehel skills.
3. The same, plus the Hobday notes and the Layers methods.

Three briefs by three conditions gives nine outputs. Review all nine, not the best of each. Nine outputs show a direction. They do not show that one condition is better.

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
