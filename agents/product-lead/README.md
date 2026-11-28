# Kit

The Product Lead's working kit. **This folder in Agenta is the source of truth.** GitHub (`TryVeto/product-team-skills`) is a one-way mirror of it, pushed by `agent-files/.tools/mirror.py` after every change and daily. Edits made on GitHub are saved as drift in `proposed/` and then overwritten.

- `agent/`: snapshot of the agent's configuration (instructions, skills, config without secrets, revision number).
- `designer/`: doctrine (SOUL.md, MEMORY.md, START_HERE.md, STACK.md, USER.md), checks and gates, rule base (`kb/`), evals, reviews, improvement loop.
- `workflows/`: the design loop (`product-design.yaml`) and the ship-a-feature pipeline.
- `skills/`: the skill library the roles route to. `skills/UPSTREAM.md` records where third-party skills came from.
- `library/`: everything else from the old repo (references, lessons, automations, snippets, templates, assets, mcp, commands, root README).
- `proposed/`: changes waiting for Sebastian. Each has a README. Nothing here is in force.
- `CHANGELOG.md`: every accepted change, newest first.

| Kit | GitHub |
|---|---|
| `designer/` | `agents/product-designer/` |
| `skills/`, `workflows/` | same names |
| `library/` | repo root |
| `agent/`, `proposed/`, `CHANGELOG.md`, `README.md` | `agents/product-lead/` |
