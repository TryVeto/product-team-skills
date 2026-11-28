# Checks and evaluations

**Three layers, cheapest first: code gates decide what can be counted, Failproof AI records and scores every session, and people decide taste.** A screen that fails a cheaper layer never reaches a dearer one.

Status: the copy, contrast and markup gates, the sidecar and the interview check pass their own self tests. The render gate was run on two sample screens in headless Chromium and found the planted faults. The policy file was run against sample tool calls with the published `failproofai` package (version 1.0.17), not on a live agent. No evaluation, query or dashboard below has been created in Failproof AI Cloud.

## Layer 1: code gates (every edit, no model)

- `gates/copy_gate.py`: claim words only in negative copy, no retired artifact names, no exclamation points, no filler words.
- `gates/contrast_gate.py`: WCAG contrast for a text and background pair.
- `gates/markup_gate.py`: eleven static checks on HTML and CSS, such as unnamed buttons, unlabelled fields, removed focus outlines and `transition: all`.
- `gates/render_gate.mjs`: opens each state in a headless browser at each supported width and measures rendered text size, hit areas, contrast against the real background, sideways scroll and cut-off text. Saves a screenshot per state.
- `sidecar.py`: runs all of the above against `kb/rules.json` and prints one score.
- To add next: kit tokens only (a lint), and alignment (the `gridlines` probe, after its code is read).

A gate shows the floor was met. It says nothing about whether the screen is good.

## Layer 2: Failproof AI (every session)

One section per area of the product. Commands are from the Failproof docs as read on 2026-11-27. Environment label: `design`.

### Sessions

- Use: the full record of one design run. Start every investigation here.
- Watch: sessions that ended in error or timeout, and sessions with more than five rounds.
- Command: `fp sessions --env design --since 24h`, then `fp sessions --status error,timeout --env design`.

### Live events

- Use: confirm a new machine is reporting, and watch a long run for a stall or a repeated action.
- Watch: the same tool called again and again with no new render between calls.
- Command: `fp events --env design --event-type tool_use,error --limit 100`.

### Read a trace

- Use: find the first wrong turn in a bad session. Read forward from it, not back from the last error.
- Command: `/design-trace <session id>`.
- Rule: separate model time, tool time, hook time and time waiting on a person before deciding what was slow.

### Models

- Use: compare maker and judge models on latency, tokens and how full the context gets.
- Watch: context near full before the make step. A crowded context skips rules.
- Command: `fp events --event-type model_request,model_response --env design --since 24h`.

### Hooks

- Use: what the Entire and Failproof hooks cost per edit.
- Watch: hook latency rising after a gate is added. A slow gate gets switched off by tired people.
- Command: `fp events --event-type hook_triggered,hook_completed --env design --since 24h`.

### Policy decisions

- Use: what `failproof/design-policies.ts` checked, would have blocked, and blocked.
- Watch: a would-block on a harmless action. Fix the rule before enforcing it.
- Command: `fp events --search "deny" --env design --since 24h`, and `failproofai config --status` for the machine.

### Tools

- Use: which design tools are slow, failing or overused.
- Watch: a reference server that fails often (the agent then designs without references), and renders that take long enough to be skipped.
- Command: `fp list tools`, then `fp events --event-type tool_use,tool_result --env design --since 24h`.

### Errors

- Use: repeated failures grouped by type.
- Watch: the top group each week. One alert per group that returns.
- Command: `fp errors --aggregate --env design --since 7d`.

### Metrics

- Use: numbers with units. Cost per accepted screen, time per round, tool calls per session.
- Command: no dedicated command yet. `fp --json evals --since 24h`, or a saved query.

### Dashboards

- Use: one dashboard, built to answer one question: is the designer getting better week over week?
- See `failproof/queries-and-dashboards.md`.

### Queries

- Use: the saved SQL under every dashboard tile and audit.
- Rule: run `fp query schema` before writing any SQL. No field name in this folder was taken on faith.
- See `failproof/queries-and-dashboards.md`.

### Evaluations and audits

- `failproof/evaluations.md` lists each evaluation: code where the thing can be counted, a decision model where the answers can be listed, a judge where a reason is needed.
- One recurring audit: sessions where a person interrupted or corrected the agent. That population is where taste is learned.

## The sidecar

`SIDECAR.md` specifies a pre-flight check that routes the knowledge base's rules to code, Jev or a judge and returns a score with the failed rules. It sits across layers 1 and 2 and advises only.

## Layer 3: people

- Sebastian reviews work that passed both gates, and the best version when rounds run out.
- Blind pairs against the reference, with a second judge. See `evals/README.md`.
- Tasks with representative users, when a surface is close to shipping.

## What each layer may claim

- Gates: the condition held on the input given.
- Failproof evaluations in code: the count is what it is.
- Decision models and judges: a model's estimate. Calibrate against people before trusting a threshold.
- People: what they saw, on the outputs they saw.

## Added on 2026-11-27

- `gates/interact.mjs`: drives a prototype through a written list of steps by pointer and keyboard and records focus, live regions and what changed. It reports `not_found` and `not_run`; it never guesses. It does not measure animation.
- `review_controller.py`: six decision rules from the designer contract (a missing required check is untested, never passed; an accepted house choice is not a defect; a summary cannot hide a blocker).
- `state_model_check.py`: walks a small state machine and prints the shortest path to a state that must never be reached.
- `kb/exceptions.json` and the sidecar's detector notes: findings from a taste detector are listed, never scored, and waived when they match an accepted house choice.
- `ADAPTERS.md`: the optional outside tools and what each may and may not decide.
