# Queries and dashboards

**One dashboard, six tiles, one question: is the designer getting better week over week?** Each tile is a saved query.

Not created yet. BLOCKED on a signed-in `fp` session, which this environment does not have.

No SQL is written here, for a stated reason: two Failproof sources disagree on the field names. The Cloud CLI docs use `agent_id`, `event_type` and `tool_use`. Failproof's own SQL how-to uses `agent`, `type` and `tool_call` over three tables, `events`, `sessions` and `evals`. Only `fp query schema` settles it.

The way through is `fp query compose`, which drafts SQL from a question against the real schema. Each tile below ends with the question to give it:

```bash
fp query schema
fp query compose "<question>" --run
```

Read the SQL it drafts before saving it.

## How to build each one

```bash
fp query schema
fp query create "<name>" --sql "SELECT ..."
fp query run <id>
fp dashboards create --name "product designer"
fp dashboards tiles add <dashboard> --query <id> --chart line --title "<title>"
```

Keep the environment filter explicit in every query (`design`), and keep a result limit while exploring.

## The six tiles

1. **Human interrupts per session, by week.** From `design_human_interrupts`. The headline number. Falling means the agent needs less correction. Compose: "Average number of human_interrupt events per session, by week, for environment design, last 8 weeks."
2. **Rounds to pass, by week.** Sessions grouped by how many make steps they took before both gates passed. Needs the loop to record the round number; it does not yet. Compose once the round number is recorded: "Distribution of sessions by round count, by week, environment design."
3. **First-round gate pass rate.** Share of sessions whose first render passed every code gate. Rising means rules are being learned, not just caught. Compose once gate results are recorded as events: "Share of sessions whose first copy_gate run passed, by week, environment design."
4. **Judge scores by model.** `design_job_before_form`, `design_looked_at_render` and `design_honest_report`, split by maker model. Compose: "Average score of design_job_before_form, design_looked_at_render and design_honest_report by model, last 30 days, environment design."
5. **Top error groups.** The five most frequent error types this week, with last week beside them. Compose: "Top 5 error types by count this week and last week, environment design."
6. **Cost and time per accepted screen.** Tokens and wall time for sessions Sebastian accepted. Needs an accepted flag recorded on the session. Compose once the accepted flag exists: "Median tokens and duration for accepted sessions, by week, environment design."

## Saved queries beyond the dashboard

- **Repeated tool calls.** Sessions calling the same tool many times in a row. Finds loops.
- **Designed without references.** Sessions with a make step and no call to a reference tool before it.
- **Would-block that was harmless.** Policy decisions in observe mode, for tuning a rule before it is enforced.
- **Correction cohort.** Sessions with a human interrupt in the last seven days. This is the population for the weekly audit and for `/design-learn`.

## Alerts

Two to start. More than that and they get ignored.

- An error group that returns after being resolved.
- `design_honest_report` below threshold on any session. An agent that overstates what it checked is the failure that matters most here.

## Owner and question

Owner: Sebastian. Response question: is the designer better than last week, and if not, which tile moved?
