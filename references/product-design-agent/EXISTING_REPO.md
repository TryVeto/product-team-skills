# Existing repository audit

Read-only audit, 2026-11-27. Repository: [TryVeto/product-team-skills](https://github.com/TryVeto/product-team-skills), observed HEAD `3eef238e7fa328246b0103f4a4f1cbb851c7fe6f`. This snapshot precedes saving the research documents. No implementation changes or runtime executions were performed.

## What is already present

| Existing capability | Comparison | Analyst action |
| --- | --- | --- |
| Emil's complete `skills/` subtree | All **29 upstream files**, including **20 SKILL.md entries**, match upstream Git blob SHAs at `emilkowalski/skills@64eb3deb9a5fbfa041faf783e0bc3fd635872e9c` | Reuse. No refresh or duplicate import needed at this snapshot. |
| `emil-design-eng`, `break-ui`, `learn-taste` | Fetched complete entry contents also compare byte-for-byte equal to upstream | These are existing capabilities, not proposed new additions. |
| Ibelick `baseline-ui`, `improve-ui`, `fixing-motion-performance` | All **5 upstream files** in these imported subtrees match `ibelick/ui-skills@49289efa4ce27c3c174f9c90731c6ce4013830eb` | Reuse selectively; reconcile scope/defaults. |
| Jakub's full collection | None of its current entry paths exists in the observed tree | Selected imports would be new. Verify no renamed equivalent before installation. |
| `product-design-rauno-freiberg` | Existing custom synthesis with its own sources and Palomar/Tatem precedence | Retain as a specialist reference; reconcile absolute rules and role. |
| Maker/evaluator loop | Exists in Markdown and authoritative YAML | Extend existing workflow rather than introduce a new agent bureaucracy. |

Emil's imported skills include `animate`, `animate-expo`, `animation-performance`, `animation-vocabulary`, `apple-design`, `ask-emil`, `ask-sonner`, `break-ui`, `choreograph`, `emil-design-eng`, `find-animation-opportunities`, `gestures`, `improve-animations`, `learn-taste`, `mobile-native`, `pick-ui-library`, `prototype`, `remove-animations`, `review-animations`, `write-swift`.

There is an adjacent LICENSE for each imported Emil skill. No adjacent Ibelick license or top-level LICENSE/NOTICE/source-import manifest was found in the inspected tree. Before redistributing the composition, preserve Ibelick's MIT notice and create a clear upstream manifest. This is a record of observed files, not a legal compliance determination.

## Existing workflow to preserve

Sources: [product-design.md](https://github.com/TryVeto/product-team-skills/blob/3eef238e7fa328246b0103f4a4f1cbb851c7fe6f/workflows/product-design.md), [product-design.yaml](https://github.com/TryVeto/product-team-skills/blob/3eef238e7fa328246b0103f4a4f1cbb851c7fe6f/workflows/product-design.yaml).

Named roles are **Product designer agent** as maker, **Jev/TypeSafe System One** for rule judgments, **Tatem check** on inbox work, **Better Design** for additional review, a vision model or Sebastian for taste, and plain-code control for loop routing. Evaluators never edit; makers never grade their own work. Default maximum is five rounds, then escalation; Sebastian reviews passing work.

The flow already preserves prior artboards, evaluates beside a locked reference, uses real escrow-shaped sample content, and requires difficult states, visible counterparts to gestures, and non-color-only status. These are valuable existing mechanics.

Its house checks—Palomar tokens, dark mode, one primary action, and named locked references—are product-specific constraints. They should live in the project layer, not define a universal product design agent. The whole-agent research may broaden methods while preserving existing surface-specific accepted decisions.

## Reconciliation needed for Hobday/Layers

1. **Resolve contradictory ownership records.** The [practitioner index](https://github.com/TryVeto/product-team-skills/blob/3eef238e7fa328246b0103f4a4f1cbb851c7fe6f/references/practitioner-index.md) calls Kit Langton the locked product-design reference and Rauno secondary. The loop invokes Rauno as maker. Its YAML contains an obsolete comment that Rauno's skill is not on main, although it is. New identity/method documents must name clear ownership and retain the special Tatem inbox layout rule.
2. **Put Layers/Hobday before surface execution.** Insert or route conceptual-model, domain, user-task and observed-behavior analysis before make when the problem needs it. A visual reference should guide execution after the task is understood; a reference requirement alone cannot replace product framing. Do not force the full framing process on a small polish change.
3. **Reconcile current conflicting craft defaults.** `baseline-ui` forbids custom easing unless asked; Emil recommends custom curves. Baseline requires AlertDialog for destructive actions; Rauno supports release/hold/undo; the right protection depends on consequence and recoverability. Rauno's custom synthesis caps every motion at 200ms and transform/opacity while also describing resizing morphs. Choose task-scoped ownership rather than loading all three as equal authorities.
4. **Separate judgment from measured verification.** The workflow calls model probability gates quantitative, but a probability about an artboard description is still a model judgment. Check actual source/render/runtime for observable conditions. Keep judgments visible as judgments. The existing final-mile record already reports score drift, including a fresh re-judge lowering the old design's score; compare alternatives in a fresh matched review rather than using a historical score as ground truth.
5. **Preserve approved taste memory.** `learn-taste` already exists and is current. Wire it into the existing workflow instead of building a duplicate preference module. Hobday advice is source guidance; user corrections are preference evidence; neither should silently overwrite the other.
6. **Avoid additional permanent agents.** [FEWER_AGENTS.md](https://github.com/TryVeto/product-team-skills/blob/3eef238e7fa328246b0103f4a4f1cbb851c7fe6f/lessons/FEWER_AGENTS.md) records Sebastian's November 27 decision: add an agent only when an existing owner cannot take the job; keep one owner per responsibility. The proposed whole product designer should integrate existing ownership. It should not instantiate AgentsORG's thirteen specialists as a new team.

## Narrow next implementation

Keep the existing imported capabilities and maker/evaluator loop. Add a small neutral agent contract, Hobday reasoning references, the audited Layers routing methods, selected nonduplicate Jakub capabilities, source/preference precedence, an upstream license manifest, and an output-quality benchmark. The work is integration and evaluation, not recreating a motion library or inventing another review loop.
