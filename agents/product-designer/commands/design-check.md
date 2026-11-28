---
description: Quality check with the design sidecar before presenting work. Read-only
argument-hint: <artboard name or link, or path to the render>
---

Check before presenting: $ARGUMENTS

Follow `~/.buzz/REPOS/product-team-skills/agents/product-designer/checks/SIDECAR.md`. Read-only.

1. Extract facts from the render: visible text by region, tokens used, the accessibility tree, and the gate measurements. Do not use your own description of the screen as evidence.
2. Route: list the rules that apply to this surface, component and state.
3. Run code rules first, then Jev questions, then the judge on the five worst failures only.
4. Compare each answer with that rule's own threshold in plain code.

Reply with the score out of 100, whether it is blocked, the failed rules worst first with each rule's id and source, and the low-confidence rules as "look at". Say how many rules applied and how many were live. A score is a list of probable rule breaks, not a verdict on the design.
