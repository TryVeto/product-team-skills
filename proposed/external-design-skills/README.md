# Proposed external product skills

Review-only snapshots for import into Product Lead in Agenta, the source of truth. Do not merge this branch to activate the skills; the mirror is generated from Agenta. Import reviewed skill directories there, preserving each directory's references, then verify that Agenta syncs them to the mirror. These files do not change the live workflow or permissions.

| Source | Exact revision | Skills | License |
| --- | --- | ---: | --- |
| [Jakub Krehel: Make Interfaces Feel Better](https://github.com/jakubkrehel/make-interfaces-feel-better) | [6d9f2f1](https://github.com/jakubkrehel/make-interfaces-feel-better/tree/6d9f2f1df10e8ce2ae1708598a73b0506fb98794) | 1 | MIT |
| [Jakub Krehel: Skills](https://github.com/jakubkrehel/skills), Interfaces 1.23.0 | [672ae44](https://github.com/jakubkrehel/skills/tree/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578) | 16 | MIT |
| [Diego Fernandes: Craft](https://github.com/diego3g/craft), 0.8.0 | [a61231f](https://github.com/diego3g/craft/tree/a61231f83f6c299663858a25369681643aa14a6e) | 8 | MIT |

All 25 names are distinct across the snapshots. Each folder retains its upstream license. The snapshots contain skill packages and referenced material, not plugin manifests, hooks, installers, or repository-wide settings.

## Activation review

- The existing product-design loop and team design skills stay in place. The interface review, motion, accessibility and visual design skills are candidates for opt-in use within that loop.
- Keep `afk` manual-only: it describes autonomous work and a dedicated Git branch. `upskill` uses prior agent-session content and may propose writing hooks; do not grant either permission implicitly.
- Craft's adapters describe optional external MCP and/or tool use. Connection, data scope, recipient and approval must be verified before use. Do not install Craft hooks or agents by importing these snapshots.
- Review all third-party instructions before activation. The import should grant no extra tool permissions, automatically install nothing, and change no live role until reviewed. Smoke-test one synthetic design review before broader use.
