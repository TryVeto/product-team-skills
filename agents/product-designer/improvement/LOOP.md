# How the agent gets better

**Every correction becomes the narrowest thing that would have prevented it: a check if it can be counted, an example if it is judgment, a sentence only as a last resort. Nothing changes the agent until a test shows it helped and Sebastian accepts it.**

A person improves by being corrected, remembering, and being held to a rising bar. The loop below is those three things, written down.

## 1. Capture (every session, automatic)

- Failproof AI traces the session: model calls, tools, errors, policy decisions, and every time a person steps in.
- Entire checkpoints the work.
- The session's note in `memory/` quotes Sebastian's corrections in his words.

## 2. Review (weekly, `/design-retro`)

Read, in this order:

1. `fp errors --aggregate --env design --since 7d`: what broke more than once.
2. The correction cohort: sessions where a person interrupted.
3. The lowest judge scores of the week.
4. Three full traces: the worst, one with an interrupt, one clean.

Look for what repeated. One bad session is an accident. Three is a gap.

## 3. Convert (propose only)

For each repeated problem, propose the first of these that fits:

1. **A code gate line.** The thing can be matched or measured. A check runs every time; a sentence is skipped when the context is full.
2. **A policy.** The thing is an action that must not happen.
3. **An eval example.** The thing is judgment. Add the pair and Sebastian's reason to `evals/verdicts.jsonl`.
4. **A reference.** The agent lacked an example. Add it with what to take and what to leave.
5. **A line in `MEMORY.md`.** Only when nothing above fits, with source, date and scope.

Taste rules come only from Sebastian's corrections, through `/design-learn`. The agent's own preference is never written as his.

## 4. Test (before anything is kept)

- Run the fixed briefs with and without the change, same model and budget.
- Keep it only if the outputs are better by blind pair or a gate now catches what it missed.
- Record the result, including when it made no difference. A change that does not help is removed, not left in.

## 5. Promote (a person decides)

- Changes land by pull request. Sebastian accepts or declines each one.
- `SOUL.md` and canon change only through a `.proposed.md` file.
- Every accepted change is dated in `MEMORY.md` with what it replaced.

## 6. Prune (monthly)

- Remove rules no session has triggered and no one can explain.
- Merge rules that say the same thing.
- If `MEMORY.md` passes 300 lines, something that belongs in a gate is being kept as prose.

## Borrowed from two outside accounts

Read on 2026-11-27: Vercel's "Teaching agents product design at Vercel" and Harrison Chase's "How to build a knowledge factory for AI agents".

- **The agent flags what it could not find.** When the designer lacks a rule, a reference or a decision, or finds one that is wrong, it appends a line to `coverage-gaps.md`: what it needed, where it looked, what it did instead. It does not fix the knowledge itself.
- **Collecting is separate from judging.** The weekly review first gathers corrections, flags and traces with their links, proposing nothing. A second pass groups them and proposes changes. Chase's point is that an agent busy with its own task maintains shared knowledge badly; Vercel splits the same two jobs.
- **This is a scheduled run, not a new agent.** It runs `/design-retro` in a non-maker role and proposes only, which keeps to `lessons/FEWER_AGENTS.md`.
- **Count complaints over time.** Tag each correction by kind. After a fix is accepted, that kind should become rarer. If it does not, the rule is unclear, is not loading when needed, or should be a check instead of prose.
- **Test with holdouts and without the skill.** Hide the expected result for some briefs, and run each brief with the guidance removed, to see whether the guidance changed anything.
- **Score rule correctness apart from likeness to the shipped result.** Shipped work can contain a flaw the agent should improve, not repeat.

## What the agent may never do to itself

- Edit `SOUL.md`, the gates, the thresholds, the fixed briefs or the verdict log.
- Lower a bar to pass it.
- Store an instruction to praise, to hold back a problem it found, or to skip a check.
- Treat its own judge score as proof. The score is a model's estimate until people agree with it.

## How to tell it is working

- Human interrupts per session fall.
- First-round gate pass rate rises.
- Sebastian repeats a correction less often. A correction made twice means step 3 failed the first time.
- Blind-pair picks move toward our output on the fixed briefs.
