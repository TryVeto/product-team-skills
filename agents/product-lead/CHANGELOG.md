# Changelog

## 2026-11-28
- Added `library/clients/claude-code/`: a `product-lead` command and a Claude Code skill that send messages to this agent in Agenta through the invoke API (always the latest version). Mirrored to `clients/claude-code/` on GitHub for installing.
- Accepted PR #5 (designer built from the research corpus: decision cards, knowledge router, `interact.mjs`, review controller, state model check, pilot freeze) and PR #7 (rules R-119 to R-122 live; Inter with tabular figures, monospace retired). Sebastian: "approved". Render gate gained V6 (form control under 40px or label under 14px, R-119) and V7 (monospace text, R-121); `formcheck.mjs` retired into the gate. Instructions and `design-check` updated (revisions 44 and 45).
- GitHub became a one-way mirror of this kit ("changes here are changes to the agent everywhere"). Imported the rest of the repo into `library/`, added the `agent/` config snapshot (revision 43), `mirror.py`, and a daily mirror schedule. Open PRs #4 to #7 closed as superseded; their content is here.
- Moved the kit from GitHub into Agenta at Sebastian's request ("agenta is where i will be"). Base: `main` at `bfddfa5`.
- Applied PR #4: SOUL.md principles, pinned `make-interfaces-feel-better` and `fixing-accessibility`, rule sources, proposed rules in `designer/kb/proposed/` (still proposals). Accepted by Sebastian for SOUL.
- Applied PR #6 to STACK.md: Effect UI for prototypes and new stateful screens. Accepted by Sebastian.
- Parked PR #5 (designer rebuilt from the research corpus) and PR #7 (forms, type and reference rules) in `proposed/`, unreviewed.
- MEMORY.md: Agenta is the source of truth; the "every skill is saved in this repo" decision is replaced.
- 2026-11-28: R-119/R-120 examples no longer show selects; R-122 rewritten (layout from Outlook, interactions from the best product, Fey the gold standard); conflict 1 closed. No new gate, by choice. Sebastian: "the gold standard is fey"; "i just think tatem is really good"; "if you just make common sense reasonable decisions you will amke something incredible".
- 2026-11-28, revision 52: Tester rebuilt from the Shape Tester Corpus (Bach and Bolton, Hendrickson, Krug); `/product-tester` skill; corpus and qualification harness in `kit/tester/`. Sebastian: "Can you please build the tester using what's on the repo as well as this".
