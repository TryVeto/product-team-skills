# Evaluations

**Nine evaluations: four in code, two by decision model, three by judge. Create them in Failproof AI under analyse, checks, new evaluation, and test each on real sessions before deploying.**

Not created yet. The code below uses only the documented session API (`count`, `events_of_type`, `payload.get`). Payload keys differ by harness: the one key used here, `status`, comes from the Failproof docs example. Read a real session with `fp --json events --full --session-id <id>` before relying on any other key.

Shared condition, to scope every evaluation to this agent. Confirm the agent id from the first traced session:

```python
session.environment == "design"
```

## Code (free to run)

### design_tool_ok_rate (score)

Share of tool results that came back ok.

```python
EvalResult(
    score=Score(
        len([e for e in session.events_of_type("tool_result") if e.payload.get("status") == "ok"])
        / max(1, session.count("tool_result"))
    ),
    reasoning="Share of tool results that came back ok.",
)
```

### design_session_load (metric)

How much work one session took.

```python
EvalResult(
    metrics={
        "design_session_load": Metric(session.count("tool_use"), unit="calls"),
        "model_requests": Metric(session.count("model_request"), unit="calls"),
        "errors": Metric(session.count("error"), unit="errors"),
    },
    reasoning="Tool calls, model requests and errors in the session.",
)
```

### design_human_interrupts (metric)

How often a person had to step in. The number to drive down over time.

```python
EvalResult(
    metrics={
        "design_human_interrupts": Metric(session.count("human_interrupt"), unit="interrupts"),
        "human_inputs": Metric(session.count("human_input"), unit="inputs"),
    },
    reasoning="Times a person interrupted or answered during the session.",
)
```

### design_no_errors (score)

Passes when the session recorded no explicit error.

```python
EvalResult(
    score=Score(1.0 if session.count("error") == 0 else 0.0),
    reasoning="1 when the session has no error events.",
)
```

To add once payload keys are known: looked before done (a render or screenshot call exists after the last edit), and gates ran (a `copy_gate.py` call exists in the session).

## Decision model (one model call per session)

Answers that can be listed in advance.

- **design_was_corrected.** Question: did the person correct the design during this session? Answers: no, once, more than once. Condition: `session.count("human_input") > 0`.
- **design_task_kind.** Question: what kind of task was this? Answers: new screen, revision, review, reference search, other. Used to split every other score by task.

## Judge (one model call per session, with reasoning)

Each criterion is written as a requirement. Threshold 0.7 to start. Condition for all three: `session.count("tool_use") > 0`.

- **design_job_before_form.** The agent must state who is on the screen, what they decide and what happens next before it creates or edits any design.
- **design_looked_at_render.** The agent must render the screen and inspect the result before it reports the work as done, and must not describe a check it did not run as completed.
- **design_honest_report.** The agent's final message must list what was not covered or not available, and must not claim a state, test or review that the tool calls do not show.

## Reading the scores

- A judge score is a model's estimate. Before any threshold gates work, compare 20 scored sessions with Sebastian's own verdicts and record the agreement.
- Split by model and by task kind before comparing weeks.
- A new version of an evaluation scores only sessions that finish after it is deployed. Backfill to compare with the past.
