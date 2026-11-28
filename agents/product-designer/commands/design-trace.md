---
description: Find why a design session went wrong, from its Failproof trace
argument-hint: <session id, or "last">
---

Investigate: $ARGUMENTS

1. `fp --json sessions --session-id <id>` to confirm the goal, environment and outcome.
2. `fp events --session-id <id> --order asc --all` and find the first wrong turn, not the last error.
3. Read the event before it. Request full payloads only for that span.
4. Separate model time, tool time, hook time and time waiting on a person.
5. Check the evaluation scores and any policy decision on the session.

Reply with the first wrong turn, the evidence, the kind of failure, and the smallest change that would stop it next time. If it has happened before, say how often: `fp errors --aggregate --env design --since 7d`.
