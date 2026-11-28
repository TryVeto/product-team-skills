# Upstream skills

**Skills copied from other authors, each pinned to one commit and left unedited.** Our opinions go in `agents/product-designer/`, never in these folders. To update one, copy the new commit over the folder and change its line here.

Each folder carries the upstream `LICENSE`. All three sources below are MIT.

## Jakub Krehel, `jakubkrehel/skills`

- Commit `672ae44ace6aaed65b86cbb1e2fd6fbea0e79578` (2026-11-18). MIT, copyright 2026 Jakub Krehel.
- Pinned 2026-11-27, byte-identical to upstream: `better-accessibility`, `better-colors`, `better-interface`, `better-layout`, `better-motion`, `better-typography`, `better-ui`, `better-writing`, `interface-review`, `state-machine`, `variant`.
- The research corpus's import manifest selects three of these (`better-interface`, `better-ui`, `better-colors`) and marks the other craft skills as not fully audited. The rest are pinned because `better-interface` routes to every `better-*` skill and cannot run without them. Treat them as present, not yet owners: `better-motion` in particular is not the motion owner.
- Left out on purpose: `afk` and `upskill` (broad autonomous commands), `build-design` (a fidelity workflow that leaves missing states to defaults), `explain-interface` (fetches pages with shell commands), `break` (the repo already has `break-ui` for that job).

## Jamie Mill, `jamiemill/layers-skills`

- Commit `a201dc8c2011940b9d93934abb0f40c3b226c7ca` (2026-05-30). MIT, copyright 2026 Jamie Mill.
- Pinned 2026-11-27, byte-identical to upstream: all nine `layers-*` skills.
- Use: route to one only when that product decision is open. Not for a spacing fix.

## Julien Thibeaut (Ibelick), `ibelick/ui-skills`

- Commit `49289efa4ce27c3c174f9c90731c6ce4013830eb`. MIT, copyright 2026 Julien Thibeaut.
- Already in the repo: `baseline-ui`, `improve-ui`, `fixing-motion-performance`. The missing `LICENSE` was added to each on 2026-11-27. The skill files were not touched.

## Emil Kowalski, `emilkowalski/skills`

- Commit `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c`, per `references/product-design-agent/EXISTING_REPO.md`. Already in the repo with a license beside each skill. Not re-checked here.

## What was checked before pinning

- Every pinned Jakub and Layers folder holds only Markdown and one `agents/openai.yaml`. No scripts.
- A search for shell downloads, installers and instructions aimed at the agent found none in the pinned folders.
- Not done: a full read of every reference file, and any run of the skills.
