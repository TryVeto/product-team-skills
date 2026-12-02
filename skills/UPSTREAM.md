# Upstream skills

**Skills copied from other authors, each pinned to one commit and left unedited.** Our opinions go in `agents/product-designer/`, never in these folders. To update one, copy the new commit over the folder and change its line here.

Each folder carries the upstream `LICENSE`. Every source pinned below is MIT.

## Jakub Krehel, `jakubkrehel/skills`

- Commit `672ae44ace6aaed65b86cbb1e2fd6fbea0e79578` (2026-11-18). MIT, copyright 2026 Jakub Krehel.
- Pinned 2026-11-27, byte-identical to upstream: `better-accessibility`, `better-colors`, `better-interface`, `better-layout`, `better-motion`, `better-typography`, `better-ui`, `better-writing`, `interface-review`, `state-machine`, `variant`.
- The research corpus's import manifest selects three of these (`better-interface`, `better-ui`, `better-colors`) and marks the other craft skills as not fully audited. The rest are pinned because `better-interface` routes to every `better-*` skill and cannot run without them. Treat them as present, not yet owners: `better-motion` in particular is not the motion owner.
- Left out on purpose: `afk` and `upskill` (broad autonomous commands), `build-design` (a fidelity workflow that leaves missing states to defaults), `explain-interface` (fetches pages with shell commands), `break` (the repo already has `break-ui` for that job).

## Jamie Mill, `jamiemill/layers-skills`

- Commit `a201dc8c2011940b9d93934abb0f40c3b226c7ca` (2026-05-30). MIT, copyright 2026 Jamie Mill.
- Pinned 2026-11-27, byte-identical to upstream: all nine `layers-*` skills.
- Use: route to one only when that product decision is open. Not for a spacing fix.

## Jakub Krehel, `jakubkrehel/make-interfaces-feel-better`

- Commit `6d9f2f1df10e8ce2ae1708598a73b0506fb98794` (2026-11-17). MIT, copyright Jakub Krehel. A separate repo from `jakubkrehel/skills`.
- Pinned 2026-11-28, byte-identical to upstream: `make-interfaces-feel-better`, with the upstream `LICENSE` added beside it.
- Use: a polish pass over animation, icons, surfaces, typography and performance. Present, not an owner. The project's design file outranks any value it suggests, and it overlaps `better-*` on purpose; compare before naming an owner.

## Julien Thibeaut (Ibelick), `ibelick/ui-skills`

- Commit `49289efa4ce27c3c174f9c90731c6ce4013830eb`. MIT, copyright 2026 Julien Thibeaut.
- Already in the repo: `baseline-ui`, `improve-ui`, `fixing-motion-performance`.
- Pinned 2026-11-28 at the same commit, byte-identical: `fixing-accessibility`, with the upstream `LICENSE`. It overlaps `better-accessibility`. Neither is the accessibility owner until a matched comparison on one screen.
- Left out on purpose: `component-canvas`, `create-canvas`, `create-design-md`, `device-frames`, `filming-software`, `photographing-software`, `fixing-metadata`. These are not this agent's jobs, or they overlap Wonder. The missing `LICENSE` was added to each on 2026-11-27. The skill files were not touched.

## Emil Kowalski, `emilkowalski/skills`

- Commit `cdc447ac47ade70daa931b5134a56f9ba0b26e95` (2026-11-29). MIT, copyright 2026 Emil Kowalski. Each folder carries the upstream `LICENSE`.
- Re-pinned 2026-12-02, byte-identical to upstream: all 20 skills, `animate`, `animate-expo`, `animation-performance`, `animation-vocabulary`, `apple-design`, `ask-emil`, `ask-sonner`, `break-ui`, `choreograph`, `emil-design-eng`, `find-animation-opportunities`, `gestures`, `improve-animations`, `learn-taste`, `mobile-native`, `pick-ui-library`, `prototype`, `remove-animations`, `review-animations`, `write-swift`.
- Changed since `64eb3deb`: `gestures` and `pick-ui-library` now default drawers and bottom sheets to Base UI's Drawer instead of Vaul, and keep Vaul where a project already uses it. The other 18 were already identical.
- Overlap: `emil-design-eng` is the same author's design-engineering skill installed elsewhere; the motion skills overlap `better-motion` and `make-interfaces-feel-better`. Present, not owners, until a matched comparison.
- Not pinned: the repo root's `ui-cheatsheet.md`, `performance-cheatsheet.md` and `.claude-plugin/`, which sit outside the skill folders.
- Checked: Markdown only, no scripts. `animate-expo` names `npx expo install` for the reader's own project; nothing downloads on its own.

## Considered and not pinned, 2026-11-28

- `vercel-labs/agent-skills` `web-design-guidelines`: MIT. Used as a rule source in `agents/product-designer/improvement/SOURCES.md`, not pinned as an owner. Its update steps download with curl.
- `raphaelsalaja/userinterface-wiki`: MIT. A rule source, one rule per file. Not pinned.
- `detaildotdesign/skill`: no license stated, so it is not copied into this public repo. Linked as a source only.
- `arvindrk/extract-design-system`: MIT, but it ships a TypeScript CLI and overlaps Taste Engine. On hold.

## What was checked before pinning

- Every pinned Jakub and Layers folder holds only Markdown and one `agents/openai.yaml`. No scripts.
- A search for shell downloads, installers and instructions aimed at the agent found none in the pinned folders.
- Not done: a full read of every reference file, and any run of the skills.

## Considered and not pinned, 2026-12-02

- `raphaelsalaja/skills`: MIT, commit `80c0b852733da6a1b992ee0da72f2784c5797eee` (2026-11-29). A rule source in `agents/product-designer/improvement/SOURCES.md`. Not pinned: `product-shot`, `package-my-work` and others run Node scripts and record the screen, and the principle skills overlap `better-*` without a matched comparison.
- `GoogleChrome/modern-web-guidance`: Apache 2.0, version 1.0. A rule source, not pinned. It installs with `npx` and is a platform reference rather than a design owner.

## Anthropic, `anthropics/skills`

- Commit `6e83444ffacecd38b93d1be8381967de84a427f6` (2026-12-01). Apache 2.0, see `skills/frontend-design/LICENSE.txt`.
- Pinned 2026-12-02, byte-identical to upstream: `frontend-design`.
