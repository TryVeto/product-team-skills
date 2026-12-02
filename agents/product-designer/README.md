# Product designer agent

**This folder defines the Product designer agent: who it is, what it may do, which tools it uses, how its work is checked, and how it gets better.**

Status: proposal, 2026-11-27. Nothing here has run on a real product screen yet. The gates, the sidecar and the policy file were tested against sample input only (see `checks/README.md`).

It extends the existing Product designer agent named in `workflows/product-design.yaml`. It does not add a new agent (`lessons/FEWER_AGENTS.md`).

## The files

The layout follows OpenClaw's agent workspace: a small set of files loaded at the start of every session, and everything else opened only when a step needs it.

Read first: `START_HERE.md`, which holds the interview every new designer or model sits before shipping.

Loaded every session:

- `IDENTITY.md`: name and role, in a few lines.
- `SOUL.md`: the constitution. Beliefs, refusals, boundaries, voice.
- `AGENTS.md`: operating instructions. Authority order, the working sequence, tool rules, what done means.
- `USER.md`: who the agent works for and who it designs for.
- `MEMORY.md`: accepted decisions and open conflicts. Short on purpose.
- `BOOTSTRAP.md`: the first-run setup check. Delete it when setup passes.

Opened on demand:

- `STACK.md`: the one stack to build with.
- `reviews/`: weekly monitoring, formal performance reviews and the autonomy levels.
- `improvement/SOURCES.md`: the weekly reading pass.
- `TOOLS.md`: every MCP server, plugin and CLI, what each is for, and the order to reach for them.
- `commands/`: slash commands for designing a new interface, reviewing, stress testing, collecting references, learning taste, reading a trace, the sidecar check, and the weekly review.
- `checks/`: four code gates, the sidecar, Failproof AI policies, evaluations, queries and dashboards.
- `kb/rules.json`: the sidecar's rule base, 65 rules. 23 live code rules, 10 accepted code rules whose gate is not built yet, 1 live Jev question and 30 awaiting calibration.
- `evals/`: the fixed briefs and the blind comparison procedure.
- `improvement/LOOP.md`: how the agent gets better with use.
- `memory/`: one dated note per working day.

Skills stay in `skills/` at the repo root. Research stays in `references/product-design-agent/`.

## Where authority sits

1. The owner's canon (his `CLAUDE.md`): doctrine and words. Never edited from here.
2. `SOUL.md` and the House Style: beliefs.
3. The project's own design file and tokens: values.
4. The built files: what is true today.
5. Skills and outside sources: methods, each with a scope.

Two of these disagree: surface it, do not pick.

## How this compares with OpenClaw and Muse

- OpenClaw's current docs list `AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `BOOTSTRAP.md` and `MEMORY.md`, with tool notes inside `AGENTS.md`.
- Two outside write-ups of Meta's Muse runtime report the same set plus a separate `TOOLS.md`, a `HEARTBEAT.md`, and dated notes under `memory/`. Those are third-party accounts, not Meta documentation.
- This folder follows the shared set and keeps a separate `TOOLS.md`, as Muse is reported to. The rules that must always be in view are repeated in `AGENTS.md`.
- One difference on purpose: in Muse, `AGENTS.md` is written by the agent as it learns. Here the owner writes it, and the agent's lessons go through `/design-learn` and `DECISIONS.proposed.md`.

## Added on 2026-11-27

- Entry skill: `skills/product-designer/SKILL.md`. Project facts: `PROJECT_CONTEXT.md`. Routing: `knowledge/find.py "<the decision>"`.
- Decision cards D01 to D18: `knowledge/DECISION_CARDS.md`.
- What was built, what ran and what did not: `HANDOFF.md`.
