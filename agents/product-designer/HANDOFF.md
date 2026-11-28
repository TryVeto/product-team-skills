# Handoff, 2026-11-27

**The designer now has an entry skill, project context, the 18 decision cards, a router, an interaction check, a review controller and a frozen-condition tool. The six-output pilot is unchanged and has not been run.**

## Built

- `skills/product-designer/SKILL.md`: the entry point. It keeps the house authority, Wonder as the canvas and the maker and evaluator loop as they were.
- `PROJECT_CONTEXT.md`, `knowledge/DECISION_CARDS.md`, `knowledge/CATALOG.json`, `knowledge/find.py`.
- `checks/gates/interact.mjs`, `checks/review_controller.py`, `checks/state_model_check.py`, `checks/ADAPTERS.md`, `kb/exceptions.json`, detector notes in `checks/sidecar.py`.
- `evals/freeze.py`, `evals/pilot/conditions.json`, `evals/review-cases.json`, `evals/smoke/`.
- Reconciled: one stale comment removed from `workflows/product-design.yaml`. Nothing else in the loop changed.

## Ran, with results

- Smoke fixture, five states: copy gate pass, markup gate pass, contrast pass, render gate pass at 1280, 640 and 390.
- Interaction check: 11 of 11 steps ok, by keyboard, and again with reduced motion. A missing target reports `not_found`, then `not_run`, exit 1.
- Sidecar on the smoke fixture: 100 of 100, not blocked, 21 of 21 code rules passed, 12 Jev rules not asked.
- Interview check on the smoke fixture: floor met, 8 of 8.
- Review controller: 26 of 26 corpus cases match. It was written to the stated contract, so this is conformance, not calibration.
- State model check: the safe model passes; the mutant reaches "recorded" by submit then timeout.
- Router: 42 items, every path opens. 20 of 20 routing cases land in the top three, after a cold test found 5 of 14 realistic questions misrouted or unanswered.
- Impeccable 4.11.1 on the smoke fixture: 5 findings, all the house typeface, all waived by `kb/exceptions.json`.
- Freeze: three condition hashes print; `--ready` correctly fails while run settings are empty.

## What the checks missed

Looking at the smoke renders found two flaws every gate passed: a status line that wrapped into a narrow column, and copy that pointed the wrong way. Both fixed. The gates are a floor; someone still has to look.

## Trial run, 2026-11-27 (evening)

- Added: `END_TO_END.md`, `checks/gates/record_flow.mjs`, `checks/gates/probe.mjs`, `checks/package_check.py`, and a fifth FailProof policy that refuses a ready status past the evidence (20 of 20 local backtest cases).
- Ran twelve maker sessions (six pilot outputs, three interview pairs). Results, deviations and the unrun list are in Shape at `/Product/Designer Corpus/results/2026-11-27/RESULTS.md`. The calendar package is at `/Product/Design Work/calendar-v1/`.
- Trial packets, the test service's sample data and the answer keys are in Shape only, not in this repo.

## Before taking work samples

- Start the agent with `skills/product-designer/SKILL.md` and nothing else. It should open `SOUL.md`, `MEMORY.md` and `PROJECT_CONTEXT.md` unprompted. If it does not, that is the first finding.
- Give it one brief and one locked reference. A sample without a locked reference tests nothing the loop promises.
- Ask for the folder, not the picture: `states/`, `pairs.json`, the prototype, its steps and the report. Then run `/design-check` on it yourself.
- If these samples are the pilot, use `evals/freeze.py` first and keep the gates away from the maker. If they are not, do not use the two pilot briefs.

## Untested

- The six-output pilot. No output from any condition exists.
- Anything on a real Palomar or Veto screen, in Wonder, or with a live agent session.
- Failproof Cloud: the policies loaded locally in an earlier session; the hosted evaluations, queries and dashboard SQL need a signed-in `fp`.
- The 12 Jev questions: uncalibrated, so they can show "look" and cannot fail.
- The judge step of the sidecar: not built.
- The corpus's own model probe: not run. Its finding was reproduced with `state_model_check.py`, which is a different program.
- TASTE scorer, taste-skill, Taste Labs adherence check: not run. Board to rules: not built.
- Screen readers, real fonts (renders used the system fallback) and animation timing.
- The held-out briefs: deliberately not in this repo.

## Left alone on purpose

- `TOOLS.md`, `improvement/SOURCES.md` and `skills/UPSTREAM.md`: an open pull request touches them.
- The maker skill and the rule-check node: both are proposals in `DECISIONS.proposed.md` and wait for the pilot.
