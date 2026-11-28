# Optional adapters

**Outside tools the evaluator may run. None is a gate, none feeds the maker during the pilot, and none overrules an accepted house choice.**

## Impeccable detector

- What: `npx impeccable detect --json <folder>`, version 4.11.1, 62 rules. Turn telemetry off first: `npx impeccable telemetry off`.
- Use: save the output as `impeccable.json` in the design folder. The sidecar lists the findings as advisory notes.
- Limit: it scores against a general idea of taste. Where that disagrees with the house, add a line to `kb/exceptions.json` with who accepted it. Its commands and skills are not installed; only the detector is used.
- Status: run on the smoke fixture. Five findings, all the house typeface, all waived.

## TASTE scorer (purvanshi/taste)

- Use: a model judge. Record its pick in the verdict log with `judge_kind` set to `model`, beside Sebastian's pick on the same pair.
- Limit: agreement with Sebastian is the only thing that earns it weight. Until that is measured it decides nothing.
- Status: not run.

## Taste Labs adherence check

- Use: score a built page against our own extracted system, to catch drift between surfaces.
- Limit: it measures consistency with a reference, not quality. Calibrate on pages Sebastian has already accepted and rejected before reading its number.
- Status: not run. It needs a public address for our system.

## taste-skill (senlindesign)

- Use: build canon folders from references: tokens, trade-offs and principles per reference.
- Rules: choose "Skip" at export so it never appends to `CLAUDE.md`. Label every reason it writes as inferred, because the designers did not state them.
- Status: not run.

## Board to rules (the idea from ericseandevlin/taste-engine)

- Use: a board of images becomes Do and Don't rules. Each rule names the images it came from and carries one status: extracted, edited, locked or rejected.
- Rule: only a locked rule may enter `kb/rules.json`, and only Sebastian locks.
- Status: specified here, not built.
