# From a loose brief to an engineer handoff

**A derivative of the Shape contract `/Product/Designer Corpus/instructions/END_TO_END.md`, version `file-version_7232117b-f348-4fe5-89a7-a9914512de72`. Shape is the authority. If this copy disagrees with Shape, say so and regenerate it; do not pick.**

## The loop

1. **Frame.** One compact brief: person, job, success condition, core flows, adverse states, constraints, exclusions, assumptions. Say where each requirement came from.
2. **Study.** A few relevant mechanisms. Say what transfers and what does not, and how you observed it.
3. **Explore.** Distinct alternatives for the one important open decision. Pick with a concrete tradeoff.
4. **Build.** A working prototype with fixture data and recovery. An action that only logs a click, or shows a success message the data does not back, fails.
5. **Verify.** Record every core flow on the build you will hand over. Each required check is pass, fail or unknown. Never silently omitted.
6. **Critique.** An independent evaluator reads the artifact and the evidence, not your reasoning.
7. **Revise.** Fix the findings and record fresh evidence for what changed. Five rounds at most.
8. **Hand off.** The package below.

Ask only when an unresolved choice changes the product, a permission, an irreversible action or a locked design. Keep working on what does not depend on the answer.

## What a functional prototype is

- Core actions change state through the test service, and the result survives a reload when the brief says it is saved.
- For each core flow: start state, actions, resulting state, where it is stored, failure, retry, exit.
- Fixed fixture data, scripted responses and a fixed clock. Simulated behavior is labeled as simulated.
- Each core flow has a stable `flow_id` that follows it from the brief to the scenario, the recording and the handoff.
- Keyboard works. Narrow and zoomed layouts work.

## The package

One task folder. Its `START_HERE.md` is the review surface.

- `BRIEF.md`: person, job, observable success, scope, assumptions, source authority.
- `DECISIONS.md`: what was chosen, the decisive reason, what was rejected, what is open.
- `PROTOTYPE.md`: how to run the exact build, its scenarios, and what is simulated.
- `FLOWS.md`: each `flow_id` with start, actions, end state, recovery and keyboard behavior.
- `GALLERY.html`: one GIF per core flow, cut from the real recording, with the observed outcome in words and the source video.
- `HANDOFF.md`: components and tokens, data shapes, events, permission rules, responsive rules, state transitions, accessibility behavior, engineering seams, acceptance cases.
- `CHECKS.json`: required checks with evidence, each pass, fail or unknown, written by the independent evaluator.
- `MANIFEST.json`: input versions, build hash, tool versions, artifact hashes.

## Tools

- `checks/gates/record_flow.mjs`: records each flow against the test service: video, trace, GIF, poster, a result per step.
- `checks/gates/probe.mjs`: overflow, unnamed controls, Tab reach, focus mark, small targets and low contrast at each width.
- `checks/package_check.py`: says READY, PARTIAL or BLOCKED from the package. An unknown required check is never READY.

## Done

The package is present, the prototype runs, each core flow works under its scenarios, the evidence matches the build, and the limits are written down. If something could not be run, deliver the rest and name the gap. A confident score never replaces a check that did not run.
