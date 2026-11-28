# Product design agent — analyst handoff

Research snapshot: 2026-11-27, America/Los_Angeles. Status: researched proposal; no agent implemented or output-quality benchmark run.

## Decision

Develop the **existing Product designer agent** around Anthony Hobday's published design judgment. Keep a neutral identity. Treat this as encoding a design practice through instructions, examples, tools and critique; it does not change model weights or confer the author's expertise automatically.

**Composition:** Hobday for judgment and reference selection; Jamie Mill's Layers for product decisions; Jakub Krehel for interface craft; existing Emil skills for motion, stress testing and taste memory; existing maker/evaluator loop for revision. Add Segun Adebayo's state-machine/component-API methods only where current capabilities are insufficient.

The new finding that changes the build: [Layers](https://layers.jamiemill.com/) already provides nine MIT-licensed product-design skills, and is directly connected to Hobday through [Complementary episode 81](https://podcasts.apple.com/us/podcast/81-the-layers-model-of-product-design-with-jamie-mill/id1671376839?i=1000772653732). Adapt its decision methods. It is not a proven autonomous designer.

## Accepted constraints

- Hobday is the principal contemporary teacher. His [visual concepts](https://anthonyhobday.com/sideprojects/visualconcepts/) are the reference map; the [visual-design book](https://anthonyhobday.com/books/visualdesign/) is the apprenticeship sequence. Keep other authors as complementary sources.
- [House Style: Rational Functionalism](HOUSE_STYLE_SOURCE.txt) remains authoritative for the project. The linked file preserves the supplied November 27 text; it is user doctrine, not a statement that every historical claim was independently verified. It is our house label, not a documented unanimous movement. Preserve current surface locks, including Tatem for the Palomar inbox, until explicitly reconciled.
- Locked taste anchors: Thiago Costa/Fey's actual product, Jakub's skills, Interfaces, Metalab. Do not substitute Fey's current letter page for product evidence.
- Extend the existing designer. The repository's [fewer-agents decision](../../lessons/FEWER_AGENTS.md) rules out adding a permanent team where existing owners can do the work.
- User task and current accepted constraints govern. Author heuristics are conditional; quotations, aesthetic preferences, and standards are different kinds of evidence.

## Implement the missing pieces

1. A short agent contract covering identity, constitution, preferences, capabilities, authority and completion evidence. Use [AGENT_BRIEF.md](AGENT_BRIEF.md); it is a proposal, not a replacement for accepted doctrine.
2. An on-demand Hobday reference layer: original decision notes with applicability, limits, linked examples and evaluation. Use [HOBDAY_CORPUS.md](HOBDAY_CORPUS.md). Do not mirror the website or load it all into every task.
3. Layers routing for the unresolved product decision; selected current Jakub capabilities. Inspect named paths and licenses in [REUSE_AUDIT.md](REUSE_AUDIT.md).
4. Explicit ownership when rules conflict. Example: existing baseline, Emil and Rauno rules disagree about easing, duration and destructive actions. Resolve by task and consequence, not by averaging constants.
5. Source/import notices, an example manifest, scoped taste memory, and the small evaluation set described in the brief.

**Already present and current:** every file in Emil's upstream skills subtree matches the existing repo at the checked commits: 29 files, including 20 skill entries. Ibelick's three imported skills also match. Do not duplicate or refresh these without a new diff. See [EXISTING_REPO.md](EXISTING_REPO.md) for exact snapshot, ownership drift and integration risks.

## Validate before expanding

First compare three conditions on the same three briefs: existing designer; existing designer plus selected Jakub; that same candidate plus Hobday and Layers. Hold model, tools, task data, reference access, budget and review procedure constant. Judge actual rendered, usable flows. Repeat where results disagree; a nine-output pilot is directional evidence, not proof of superiority.

Separate blocking failures from comparative quality: task failure, unsupported claims, inaccessible essential controls and broken state recovery cannot be averaged away by visual scores. Use blinded practitioner comparisons for craft and representative users for comprehension. Model critique is useful evidence, not a substitute for either.

Keep an addition only when it improves a decision or output enough to justify its complexity. Then test transfer on held-out briefs and across a small portfolio. The target is original work a strong practitioner would respect, not resemblance to a named person's portfolio.

## Read only what the next decision needs

| File | Open when |
| --- | --- |
| [AGENT_BRIEF.md](AGENT_BRIEF.md) | Defining agent behavior, routing, data records or evaluations. |
| [HOBDAY_CORPUS.md](HOBDAY_CORPUS.md) | Distilling the core corpus; all supplied dated articles are mapped. |
| [REUSE_AUDIT.md](REUSE_AUDIT.md) | Selecting imports; exact paths, commits, licenses and limitations. |
| [EXISTING_REPO.md](EXISTING_REPO.md) | Reconciling the current implementation before edits. |
| [PRACTICUM.md](PRACTICUM.md) | Building exercises and assessments from course material. |
| [NETWORK.md](NETWORK.md) | Books, examples, practitioner discovery, Product Hunt and X findings. |
| [SOURCES.json](SOURCES.json) | Machine-readable URL, role and review-status index. |

Research is sufficient to build and run the first comparison. Full Mullet/Sano text, paid course lessons, comprehensive historical Fey flows and expert-output benchmarks remain unreviewed. Acquire more material when a concrete design failure exposes a gap.
