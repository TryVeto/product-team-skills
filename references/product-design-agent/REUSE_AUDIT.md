# Reuse audit for the product design agent

Research date: 2026-11-27 (America/Los_Angeles). Read-only source inspection; no packages installed, third-party code executed, design benchmarks run, or repositories forked.

## Decision

Use original practitioner skills as a modular capability layer. Keep Hobday-derived judgment, user-approved preferences, product facts, and external standards in separate layers. No inspected project demonstrates an off-the-shelf designer whose output reliably matches the user's S-tier practitioners in blind portfolio review.

Read-only follow-up confirmed the existing user repository already contains all 29 files from Emil's current skills subtree, byte-identical by Git blob SHA, and all five current upstream files from Ibelick's three imported skill subtrees. No refresh is needed at this snapshot. Existing Rauno references and maker/evaluator workflows also exist. See [EXISTING_REPO.md](EXISTING_REPO.md) for confirmed inventory, ownership conflicts, and integration requirements.

### Ranked integration priorities

| Priority | Source | Decision | Incremental job |
| --- | --- | --- | --- |
| 1 | [Jakub Krehel full collection](https://github.com/jakubkrehel/skills) | Adopt selected original skills as baseline | Domain craft, evidence-backed cross-domain review, variation and verification |
| 2 | [Jamie Mill — Layers](https://github.com/jamiemill/layers-skills) | Adapt whole-product decision methods | Orientation, domain, needs, strategy, concepts, flows and surface; route only to the open decision |
| 3 | [Emil Kowalski](https://github.com/emilkowalski/skills) | Retain current existing imports | Motion, interruption, realistic stress cases, and capturing the user's approved taste |
| 4 | [Segun Adebayo](https://github.com/segunadebayo/design-eng-skills) | Add state-machine/component-API methods if absent | Behavioral modeling and maintainable interaction components; distinct from cosmetic polish |
| 5 | [Ibelick](https://github.com/ibelick/ui-skills) | Borrow evidence/documentation practices selectively | Reconstruct existing design contracts; prepare implementation plans without inventing intent |
| 6 | [Gustavo Fior Craft](https://github.com/gustavo-fior/craft) | Use demos and article-linked skill references; confirm license record before redistribution | Concrete, interactive teaching of individual craft decisions |
| 7 | [AgentsORG design-engineering](https://github.com/AgentsORG/design-engineering) | Borrow architecture and evaluation ideas, not whole default graph | Identity/POV separation, on-demand references, provenance, review episodes |
| 8 | [Impeccable](https://github.com/pbakaus/impeccable) | Borrow selected mode/review/harness concepts | Distinguish task software from expressive marketing, rendering workflow, test infrastructure |
| 9 | [Dammyjay interface-design](https://github.com/Dammyjay93/interface-design) | Secondary reference; skip as constitution | Practical intent/reuse prompts, with substantial aesthetic overreach |
| 10 | [olzn UI Craft](https://github.com/olzn/ui-craft) | Architecture reference only; skip default philosophy | Small skill ownership/routing; Hobday attribution alone does not establish faithful doctrine |

All nine Layers skill entries and its MIT license were reviewed; see [NETWORK.md](NETWORK.md) for that audit. These ranks are research decisions, not a measured output-quality leaderboard.

## 1. Jakub: prefer the full collection to stacking the standalone skill

The current collection includes seven craft owners (accessibility, layout, writing, typography, color, UI, motion), a coordinating review, change review, reference implementation, variants, explanation, and state/stress fixtures. The original standalone polish skill substantially overlaps; importing both creates needless competition.

The inspected [better-interface](https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/skills/better-interface/SKILL.md) distinguishes intentional preferences from defects, requires evidence appropriate to a rendering claim, consolidates shared root causes, and marks missing domain coverage. It prioritizes user impact and cheaper corrections. This is a stronger operational baseline than a large collection of taste maxims.

[better-ui](https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/skills/better-ui/SKILL.md) preserves established project conventions, puts interaction correctness above polish, and delegates concerns to other owners. Its surface recipes distinguish shadows from structural borders and preserve forced-colors edges. However, author-selected values remain recipes, not scientific laws.

The inspected [build-design](https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/skills/build-design/SKILL.md) is deliberately a fidelity workflow: it leaves unprovided states to defaults and reports accessibility/design conflicts rather than redesigning. It must not become the whole agent's default for greenfield product design. Whole-agent policy must cover missing states and resolve requirements explicitly.

Suggested import set: relevant `better-*` owners, `better-interface`, and the supported exploration/state helpers. Avoid importing broad autonomous or meta-skill commands merely because they share the repository. Explicit-only invocation rules should be integrated without inventing extra permission stops when the user's request already authorizes the work.

Inspected: README, `better-ui`, `better-interface`, `interface-review` (partially), `build-design`, surface recipes, review format, root license; standalone `make-interfaces-feel-better` entry. Did not read every domain reference or run the collection.

## 2. Emil: execution craft and taste memory

[learn-taste](https://github.com/emilkowalski/skills/blob/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/learn-taste/SKILL.md) is unusually relevant to preferences: a rule must trace to the user's correction or acceptance; inferred reasons must remain distinguished; project/class/universal scope is examined; prior rules and conflicts are checked. Reuse the provenance and narrow generalization, while respecting authorization already given in a session. Do not promote an agent's own aesthetic judgment into the user's memory.

[break-ui](https://github.com/emilkowalski/skills/blob/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/break-ui/SKILL.md) tests plausible or schema-bound content through the real data boundary. It includes empty/one/many, widths, zoom, supported RTL/themes, and keeps fixtures development-only. Its novelty is realistic content stress, not an invented overall design score.

[emil-design-eng](https://github.com/emilkowalski/skills/blob/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/emil-design-eng/SKILL.md) provides useful motion-frequency reasoning, interruptibility, gesture, and component techniques. Some absolute statements are broader than the context justifies: keyboard-triggered actions are not always high-frequency; duration and press-scale values are starting conventions. Prefer narrow applicable skills and an explicit project contract over installing this as overriding doctrine.

Inspected: full learn-taste and break-ui entries; large opening sample of emil-design-eng; tree, metadata, root MIT license. No motion output benchmark performed.

## 3. Segun: strongest distinct new capability donor

[state-machine-design](https://github.com/segunadebayo/design-eng-skills/blob/a1d19df6535f5454a132013ef28d67cc34ad7b5d/skills/state-machine-design/SKILL.md) starts from behavioral modes, elicits events and outcomes, adds hierarchy only when needed, and picks implementation representation after modeling. Its [source map](https://github.com/segunadebayo/design-eng-skills/blob/a1d19df6535f5454a132013ef28d67cc34ad7b5d/skills/state-machine-design/references/SOURCES.md) names foundational papers, standards, and implementations and discusses disagreements. The repository's assertion that the author read sources fully is not a claim that this audit independently reread them.

[component-api-design](https://github.com/segunadebayo/design-eng-skills/blob/a1d19df6535f5454a132013ef28d67cc34ad7b5d/skills/component-api-design/SKILL.md) covers anatomy, controlled/uncontrolled behavior, callback contracts, polymorphism, state attributes, measured properties, and justified escape hatches. Its [sources](https://github.com/segunadebayo/design-eng-skills/blob/a1d19df6535f5454a132013ef28d67cc34ad7b5d/skills/component-api-design/references/SOURCES.md) compare Radix, Base UI, React Aria and Zag rather than pretending all libraries agree. Adopt for component work, preserving the actual target library's contract.

These methods help a beautiful design remain correct across consequences, retries, partial completion and concurrent state. They are not visual taste authorities. Recheck time-sensitive tool claims, including Mermaid rendering limits, before copying them as permanent facts.

Inspected both entry skills and source maps, plus root MIT license. Methodology reference bodies and simulator were not fully audited or run.

## 4. Ibelick: useful evidence discipline, bounded workflow

[improve-ui](https://github.com/ibelick/ui-skills/blob/49289efa4ce27c3c174f9c90731c6ce4013830eb/skills/improve-ui/SKILL.md) requires a governing contract, proof the relevant code reaches the surface, and a supported correction. It rejects invented intent and unconnected source matches. It is a narrow design audit/planning tool: it excludes functionality/accessibility unless requested, restricts visual inspection, and never implements fixes. Useful for its assigned role, unsuitable as the full designer's general behavior.

[create-design-md](https://github.com/ibelick/ui-skills/blob/49289efa4ce27c3c174f9c90731c6ce4013830eb/skills/create-design-md/SKILL.md) distinguishes repository authority from reconstructed website evidence, measured values from inferred roles, and intentional systems from accidental repetition. Borrow that distinction. Do not couple the agent constitution to its specific evolving `@google/design.md` schema/export toolchain or discard citations from our research corpus merely because its implementation-oriented format omits them.

Inspected both entries in full, repo tree, root MIT license. Exporter not installed or tested.

## 5. Gustavo: excellent teaching shape; license record needs precision

[Craft's skill](https://github.com/gustavo-fior/craft/blob/586e23b34b9c27e48b2ad8be660c67db587f26ad/skills/craft-design-engineering/SKILL.md) indexes 11 concepts and directs the agent to reasoning and code before applying a rule. Each reference links an interactive example and its source article. This is an excellent format to emulate for a Hobday-derived library: concept, conditions, why, demonstration, implementation, sources.

The inspected [motion reference](https://github.com/gustavo-fior/craft/blob/586e23b34b9c27e48b2ad8be660c67db587f26ad/skills/craft-design-engineering/references/motion.md) makes button-scale dependence on surface size explicit and draws the motion line by frequency/intent rather than input device. This nuance is better than a universal recipe. The agent entry's preference for exact article values should still yield to project tokens and context.

The [README](https://github.com/gustavo-fior/craft/blob/586e23b34b9c27e48b2ad8be660c67db587f26ad/README.md) explicitly declares MIT, with separate font terms. The inspected tree has no standalone LICENSE and package.json has no license field. Record this as an incomplete license record, not simply as unlicensed; obtain complete terms/notice before vendoring. Linking and studying the public demos can proceed.

Inspected entry, motion reference, README, package.json, full tree. Interactive demos were not executed by this researcher.

## 6. AgentsORG: close architecture match, limited outcome evidence

Its [entry](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/skills/design-engineering/SKILL.md), [SOUL](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/docs/SOUL.md), and [POV](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/skills/design-engineering/references/meta/pov.md) already separate identity, installer taste, task routing, references, learned failures, and specialist agents. This is the closest inspected architecture to the requested whole agent. The map and default surface area are very large; the user already has maker/evaluator infrastructure.

Borrow the separation, explicit upstream provenance and conflict table concept. Do not import every rule. The [states node](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/skills/design-engineering/references/philosophy/states-are-the-work.md) contains unsupported numerical/general claims about how often states cause problems. Its [reconciliation table](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/skills/design-engineering/references/meta/interfaces-reconciliation.md) settles many context-sensitive practitioner disagreements by selecting exact constants; the older source snapshot also predates Jakub's current motion owner.

The [2026-11-07 ablation report](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/bench/results/2026-11-07-opus-ablation/REPORT.md) is meaningful evidence of evaluation effort, but not evidence of S-tier design. It reports 23 fixtures, scoring must-match/must-not-match rules. Full versus none improves 0.868 to 0.914, but the paired confidence interval crosses zero and the report labels the difference noise. Reported full cost is $18.9091 versus $6.0730 for none (about 3.1x); means 63.1 versus 29.3 seconds. Raw runs for this report are git-ignored. These are the author's results, not independently reproduced measurements, and assess rule conformance more than human visual preference.

Its [grader](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/skills/design-engineering/references/meta/grading-rubric.md) usefully separates failure ceilings from quality judgments, requires rendered evidence, uses references and holdouts, and acknowledges score drift. Arbitrary thresholds, confidence values and taste detectors should not become empirical truth. Model judges need human calibration.

License: root MIT confirmed; [NOTICE](https://github.com/AgentsORG/design-engineering/blob/a79af5c5161dfa36a5cf2ab6423528936bc76df3/docs/NOTICE.md) identifies adapted/vendored upstreams and exceptions. Inspect notices of selected parts, rather than relying on root metadata alone.

## 7. Impeccable: inspect narrowly rather than transplant the platform

Current Impeccable 4.11.1 has grown into a substantial CLI/browser/agent platform. Its [skill](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/plugin/skills/impeccable/SKILL.md) separates Persuade, Operate, Read and Experience modes. [Operate guidance](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/skill/reference/operate.md) explicitly allows one family, familiar controls and density—useful distinctions for this project.

However, [craft-floor](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/skill/reference/craft-floor.md) contains aesthetic bans such as forbidding heading eyebrows even when a brief requests them. The [critique rubric](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/skill/reference/critique-rubric.md) turns a working-memory claim into a four-visible-choice limit. These are reasons to avoid adopting it as doctrine.

The [test documentation](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/tests/skill-behavior/README.md) carefully distinguishes activation, protocol checkpoints, and full workflow completion. It records unresolved failures and small samples. This is valuable evaluation practice; not a blind human assessment of design quality. This long file was sampled, not exhaustively audited.

Concrete integration concern: the [README](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/README.md) documents live Apply falling back to a local agent CLI with sandbox/approval bypass when no chat session polls. Do not transplant that automation into the user's agent. Research inspection did not run it.

Root Apache-2.0 confirmed. [NOTICE](https://github.com/pbakaus/impeccable/blob/2fc5e1459efbbf06d92c7306517c286bf12490cf/NOTICE.md) additionally lists MIT-derived platform references, OFL fonts, and an MPL-2.0 browser consent file. Preserve selected-part notices.

## 8. Lower-priority doctrine candidates

[Dammyjay's entry](https://github.com/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design/SKILL.md) has useful actual-person/task framing, native/primitives-first construction, reuse and rendering checks. But it makes novelty an output test, requires product-evocative token names, insists on four text tiers, one depth technique and tightly specified ratios. These may obstruct a familiar, legible task tool. Its hit-area line also conflates a 44px recommendation with general WCAG obligations. Full entry read; root MIT confirmed. Reference selectively, not the agent constitution.

[olzn](https://github.com/olzn/ui-craft/blob/e42434b0f3ad317363ad6e7b4d2b568a27cdcfa6/README.md) credits Hobday among many influences. Its [coordinator](https://github.com/olzn/ui-craft/blob/e42434b0f3ad317363ad6e7b4d2b568a27cdcfa6/ui-craft/SKILL.md) routes narrowly between surface and system ownership, which is useful. Its [philosophy](https://github.com/olzn/ui-craft/blob/e42434b0f3ad317363ad6e7b4d2b568a27cdcfa6/surface/design-philosophy.md) requires morphing text, celebratory motion and animated numbers; it treats unpaired system/Inter typography as evidence of absent thinking. These conflict with restrained task-first work and should not be attributed to Hobday. The inspected validation script tests packaging/reference integrity, not resulting design quality. Entry, philosophy, typography and detail references sampled; MIT confirmed.

## Discovery-channel result

The skills.sh query page failed extraction; indexed search results were usable. Useful correction: several design-engineering results are copies/routers over Emil and Jakub, or hiring/function-design advice, rather than new craft knowledge. Inspect upstream originality before ranking.

- [flowcopilot design-engineering](https://skills.sh/flowcopilot/skills/design-engineering): indexed content describes an import/router for Emil and Jakub. Useful evidence that a simple composition already exists; original repositories remain clearer provenance. Not repository-audited here.
- [Vercel open-agents Emil copy](https://skills.sh/vercel-labs/open-agents/emil-design-eng): explicitly attributed upstream to Emil. Do not count as an independent authority.
- [Refound Lenny design-engineering](https://skills.sh/refoundai/lenny-skills/design-engineering): indexed scope is organizational role/function design, not generation of S-tier interfaces. Different job.
- [mblode product-design](https://skills.sh/mblode/agent-skills/product-design): promising bounded decision layer for action scope/reversibility/states; listing-level only. Lower priority than the direct Hobday-network Layers inspection.
- [podo catalogue](https://skills.sh/podo/design-agent-skills/design-engineering-catalogue): discovery router, not its own primary design corpus. Listing-level only.

Do not treat install counts, stars, catalogue screening, well-written README files, or presence of tests as design-quality rankings.

## Version manifest

Commits fetched from each repository's `commits/main` endpoint during this audit:

| Repository | Commit | License evidence |
| --- | --- | --- |
| jakubkrehel/skills | `672ae44ace6aaed65b86cbb1e2fd6fbea0e79578` | Root MIT read |
| jakubkrehel/make-interfaces-feel-better | `6d9f2f1df10e8ce2ae1708598a73b0506fb98794` | Metadata MIT; root license not separately read |
| jamiemill/layers-skills | `a201dc8c2011940b9d93934abb0f40c3b226c7ca` | Root MIT read; see NETWORK.md |
| emilkowalski/skills | `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c` | Root MIT read |
| ibelick/ui-skills | `49289efa4ce27c3c174f9c90731c6ce4013830eb` | Root MIT read |
| segunadebayo/design-eng-skills | `a1d19df6535f5454a132013ef28d67cc34ad7b5d` | Root MIT read |
| gustavo-fior/craft | `586e23b34b9c27e48b2ad8be660c67db587f26ad` | README declares MIT; no standalone LICENSE observed |
| AgentsORG/design-engineering | `a79af5c5161dfa36a5cf2ab6423528936bc76df3` | Root MIT and docs/NOTICE read |
| pbakaus/impeccable | `2fc5e1459efbbf06d92c7306517c286bf12490cf` | Root Apache-2.0 and NOTICE read |
| Dammyjay93/interface-design | `2f9be3206855bcb2d1d0af262c8bae25cba6658d` | Root MIT read |
| olzn/ui-craft | `e42434b0f3ad317363ad6e7b4d2b568a27cdcfa6` | Root MIT read |

## Analyst requirements from this audit

Standards calibration example: W3C's [2.5.8 minimum target criterion](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) is Level AA and uses 24×24 CSS pixels with exceptions, including spacing; [2.5.5 enhanced](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) is Level AAA and uses 44×44 with exceptions. A house preference for 40–44px targets can be sensible without mislabeling it as the universal standard.

1. Preserve a source-to-import manifest: upstream URL, commit, original path, license, modification and owner.
2. One owner per decision domain. Do not combine all defaults into one conflicting instruction block.
3. Separate mandatory product/accessibility requirements, user-approved local preferences, and practitioner recipes. An author's number is not a standard.
4. Retain the existing maker/evaluator structure; do not add councils or dozens of subagents without measured benefit.
5. Evaluate candidate additions against current Jakub/Emil baseline on matched tasks, equal model/tool/budget conditions, unseen briefs, real content and adverse states. Blind practitioner preference and task completion matter more than a rule scanner or the agent's own scores.
6. Only promote a new source or rule when it changes a decision or a failure outcome. Remove redundant material after ablation.

