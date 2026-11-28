---
description: Quality check with the design sidecar before presenting work. Read-only
argument-hint: <artboard name or link, or path to the render>
---

Check before presenting: $ARGUMENTS

Follow `~/.buzz/REPOS/product-team-skills/agents/product-designer/checks/SIDECAR.md`. Read-only.

1. Export each state as HTML into `<folder>/states/` and list the color pairs in `<folder>/pairs.json`.
2. `node checks/gates/render_gate.mjs <folder>` to measure the render.
3. If the work has behavior, write its steps as JSON and run `node checks/gates/interact.mjs <prototype> --steps steps.json --out <folder>/interaction`. A step that is `not_found` or `not_run` is reported, never assumed.
3a. `python3 checks/sidecar.py <folder> --surface <surface> --questions q.json` to run the code rules.
4. Ask Jev each question in `q.json`, giving it facts taken from the render, never your own description of the screen. Save the probabilities as `a.json`.
5. `python3 checks/sidecar.py <folder> --surface <surface> --answers a.json` and paste its output.
6. For the five worst failures only, say where on the screen and what fixed looks like.

Reply with the score out of 100, whether it is blocked, the failed rules worst first with each rule's id and source, and the low-confidence rules as "look at". Say how many rules applied and how many were live. A score is a list of probable rule breaks, not a verdict on the design.
