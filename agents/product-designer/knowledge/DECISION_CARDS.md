<!-- Exported 2026-11-27 from the private Designer Corpus (knowledge/DECISION_CARDS.md), unchanged below this line. Original synthesis by the research agent; links are to public sources. Do not edit here: change the corpus and re-export. -->

# Product designer decision cards

Original operational synthesis for the analyst, not quotations or claims of consensus. Source links identify the teaching/evidence behind each card; the proposed checks are our tests. Load only cards relevant to the current decision. Applicable requirements and accepted project decisions govern; an author recipe is conditional. These cards do not claim the sources or resulting agent have passed an output-quality benchmark.

## D01 · Establish the objects before arranging screens

**Context:** A flow uses vague nouns, inconsistent labels, or uncertain ownership.

**Action:** Name the user-facing objects, their relationships, allowed actions, and meaningful states. Keep the user's domain separate from storage tables. Use that model to decide what belongs together and where actions live.

**Exception:** A local polish task with an accepted, coherent model needs no new modeling artifact.

**Check:** Trace one object through creation, use, change and removal. The same noun and action should retain their meaning across screens; unresolved relationships remain explicit questions.

**Source:** [Layers conceptual model][L-model].

## D02 · Make an action's consequence readable

**Context:** A configuration or action has an effect the user must predict.

**Action:** Put the affected object, scope and expected result near the control. When useful, derive a plain-language preview from the actual settings—for example, the next scheduled occurrence. Keep the preview synchronized with edits.

**Exception:** Do not add repetitive explanation to an obvious, harmless action. If the result is uncertain, show the uncertainty instead of a confident preview.

**Check:** Before acting, can a person explain what changes and when? Change a setting and verify the stated consequence changes with it.

**Source:** [Hobday's Certa example][H-certa]; [Layers conceptual model][L-model].

## D03 · Keep system states honest

**Context:** An interface presents checks, pending work, recommendations or completion.

**Action:** Distinguish unknown, recorded, pending, failed and completed states using actual system evidence. Name what happened, what remains unresolved, and the next available action. Model transitions so a request being accepted cannot silently become a confirmed outcome.

**Exception:** Omit states the feature cannot enter; do not add ceremonial status vocabulary to simple synchronous actions.

**Check:** Test an interrupted request, partial result and late failure. Each screen must tell the same truth as the underlying state. Success styling must not conceal unresolved work.

**Source:** User's House Style; [Segun's state-machine method][S-state].

## D04 · Match protection to consequence

**Context:** An action can remove work, change permissions, affect many objects or create an external commitment.

**Action:** Establish scope and reversibility before choosing confirmation, undo, staged commitment or another safeguard. Make the consequential part explicit. Preserve work and offer recovery where the system supports it.

**Exception:** Repeated, harmless changes should not collect unnecessary confirmations. An undo control is insufficient when the external consequence cannot actually be reversed.

**Check:** Exercise cancel, repeated input, failure and recovery. Confirm the displayed scope matches the affected objects and the promised reversal really works.

**Source:** [Layers model][L-model]; [Segun's state-machine method][S-state].

## D05 · Remove effort before removing controls

**Context:** A screen feels crowded or a flow feels complicated.

**Action:** Identify the user's actual decision, then remove duplicated information, repeated choices and avoidable movement. Group related material before hiding it. Keep necessary comparisons and discoverable actions available at the moment of use.

**Exception:** Progressive disclosure helps when secondary detail interrupts the task and can be found predictably. A dense expert view may need more visible information than an introductory one.

**Check:** Compare the same task before and after. Fewer visible elements is insufficient if the person must search, remember or navigate more.

**Source:** [Hobday's interface classifications][H-classes]; [Mullet/Sano through MIT][MIT-visual].

## D06 · Repair hierarchy before adding decoration

**Context:** A screen feels flat, busy or hard to scan.

**Action:** Order information by its job. Adjust grouping, alignment, spacing, type weight and contrast so related items read together and important distinctions survive. Use decorative treatment only when it contributes to the intended expression or meaning.

**Exception:** Comparison tools may have several equally important values. Do not manufacture one dominant metric when the task depends on their relationship.

**Check:** Inspect the rendered page with realistic content. Can a reviewer locate the relevant group and distinguish label, value, explanation and action without reading every line?

**Source:** [Hobday's visual concepts][H-concepts]; [MIT graphic design][MIT-visual].

## D07 · Choose type for its reading job

**Context:** Selecting or correcting typography, especially in dense interfaces.

**Action:** Preserve the accepted type system, then tune roles for reading, scanning and comparison. Test the actual font, weight, size, line length and content. Give changing or column-aligned numbers stable figures where the font supports them.

**Exception:** A brand headline, long article and compact table need different treatment. Neither a modular ratio nor a second font family is mandatory merely to look designed.

**Check:** Render long labels, large values and relevant scripts at supported sizes and zoom. Check clipping, confusing hierarchy and numeric movement.

**Source:** [Hobday's visual concepts][H-concepts]; [Hobday's stress values][H-stress]; [Jakub's review method][J-review].

## D08 · Carry meaning beyond color

**Context:** Color distinguishes status, selection, urgency or permitted action.

**Action:** Pair meaningful color with readable text, an understandable symbol or another persistent cue. Verify relevant foreground/background contrast in the actual state and theme. Treat muted informational text as information, not decoration.

**Exception:** Decorative color needs no redundant label. Not every disabled or incidental element has the same contrast requirement; apply the criterion that fits the element.

**Check:** Remove the color cue and inspect the task again. Can the states still be distinguished? Measure the rendered contrast pairs rather than approving token names or visual impressions.

**Source:** [WCAG 2.2][W-standard]; [contrast guidance][W-contrast]; user's House Style.

## D09 · Judge the hundredth use as well as the first

**Context:** A control, screen or animation will recur during normal work.

**Action:** Estimate repetition from the user's task, then remove avoidable waits, interruptions and repeated explanation. Keep frequent paths predictable. Spend expressive attention where it supports the brief without taxing routine work.

**Exception:** Infrequent orientation or an experiential website can justify a different pace. Familiarity should not prevent improvements that materially reduce effort.

**Check:** Perform the common sequence repeatedly. Notice accumulating delay, lost position, repeated prompts and attention demands. A memorable first impression does not excuse a tiring daily workflow.

**Source:** [Hobday on frequency][H-frequency]; [Hobday on novelty][H-novelty].

## D10 · Keep input in charge of motion

**Context:** An element moves between states or follows a gesture.

**Action:** Decide what the motion communicates, then make it respond immediately and retarget from its current state when input changes. Keep input enabled through transitions. Derive the amount and timing from the element, task and project conventions.

**Exception:** A deliberate one-shot sequence may use fixed staging; it must not trap the user or obscure an urgent state change. Reduced-motion behavior may need a still replacement.

**Check:** Reverse, repeat and interrupt the interaction. Look for jumps, dropped input and lingering states. Replay slowly to diagnose discontinuities, then judge at real speed.

**Source:** [Gustavo's motion explanations][G-motion]; [Emil's design engineering][E-craft].

## D11 · Treat accessible operation as part of completion

**Context:** Building or evaluating an interactive flow.

**Action:** Use appropriate semantics and established primitives, then verify keyboard operation, understandable names, visible focus, readable information and relevant status announcements. Keep a visible route when the product requires alternatives to gestures or shortcuts.

**Exception:** The exact behavior depends on the control and platform. A house target-size preference is not automatically the minimum required by every accessibility criterion.

**Check:** Complete the intended task using the relevant alternative inputs and assistive checks. Report which states and methods were tested. A clean automated scan alone does not establish complete accessibility.

**Source:** [WCAG 2.2][W-standard]; [Jakub's review method][J-review].

## D12 · Test content that real users can produce

**Context:** A layout works with the demonstration data but has not met production variation.

**Action:** Supply plausible extremes and actual schema limits through the real data boundary. Include missing, one, many, long, short and changing values where applicable. Use the product's real container width, font, locale and supported environment.

**Exception:** A boundary that the system reliably prevents need not dominate the design. Record that constraint instead of inventing impossible data.

**Check:** Switch among ordinary, empty and adverse fixtures. Confirm that identifying information remains available, actions remain reachable, and repairs do not degrade the ordinary case.

**Source:** [Hobday's stress values][H-stress]; [Emil's break-ui][E-break].

## D13 · Repair the shared owner

**Context:** The same visual or behavioral defect appears in several places.

**Action:** Trace the actual shared component, token or contract before changing leaves. Reuse the project's existing primitives. Correct the owning rule once when it truly governs the affected surfaces; retain deliberate local exceptions.

**Exception:** Similar-looking elements may serve different jobs or belong to separate systems. Repetition alone does not justify a new abstraction or global rewrite.

**Check:** Verify that the shared change reaches every intended consumer, and inspect an unaffected consumer for regression. A local tweak should not silently create a competing convention.

**Source:** [Jakub's review method][J-review]; [Segun's component API method][S-api].

## D14 · Keep taste attached to its scope

**Context:** Applying a reference, house preference or a correction from a previous task.

**Action:** Record who accepted the decision, its product/surface scope, and its reason when known. Use the latest applicable decision. For this project, ego.ist is the website quality bar; Tatem remains the Palomar inbox layout reference. Those roles do not overwrite each other.

**Exception:** A user can deliberately change the reference. A source's opinion or the agent's proposal is not evidence that the user already did so.

**Check:** Could the rule accidentally constrain an unrelated surface? Narrow it; keep unknown or inferred reasons labeled.

**Source:** Current user reference decisions; [Emil's learn-taste][E-taste].

## D15 · Transfer the mechanism from an example

**Context:** A strong reference is selected to improve a design.

**Action:** Identify the exact task and state shown, then explain which relationship makes it work: hierarchy, grouped evidence, action placement, continuity or another concrete mechanism. Recreate small studies to understand it, then adapt that mechanism to the actual product and constraints.

**Exception:** A locked design supplied for faithful implementation has a different contract. An uninspected site or montage cannot establish its full interaction behavior.

**Check:** Explain why the adapted decision helps this user. The result should remain coherent with different content, rather than depend on resembling the reference screenshot.

**Source:** [Hobday's apprenticeship chapter][H-study]; [Hobday's example collection chapter][H-examples].

## D16 · Match each verdict to evidence actually inspected

**Context:** Reviewing a design or declaring it complete.

**Action:** Inspect rendered work for visual claims, operate the relevant flow for behavior claims, and trace source when diagnosing implementation. Record the exact state, width or condition supporting a finding. Distinguish a confirmed defect, a hypothesis and an unverified area.

**Exception:** Some consequences follow directly from source values. Explain that basis; do not imply a runtime test happened.

**Check:** Every claim of completion should have corresponding evidence. If access is unavailable, describe the missing check and its consequence instead of converting uncertainty into approval.

**Source:** [Jakub's review method][J-review].

## D17 · Compare alternatives that test a decision

**Context:** A consequential design choice remains open.

**Action:** Make alternatives that change the disputed structure or behavior while keeping the task and content comparable. Show enough of each to expose its trade-off. Select using the user goal and inspect the winner through relevant states before refining details.

**Exception:** A settled constraint or obvious local repair does not need a variant exercise. More alternatives are not evidence of better exploration.

**Check:** State what each alternative tests and what observation would change the recommendation. Record the decisive reason, including ties or uncertainty, rather than inventing a precise quality score.

**Source:** [MIT design alternatives exercise][MIT-options]; [Hobday's iteration chapter][H-iterate].

## D18 · Preserve the reason and limits of a borrowed rule

**Context:** A source supplies a number, prohibition, psychological explanation or favorite technique.

**Action:** Identify whether it is a standard, accepted requirement, author convention or empirical claim. Keep the problem and conditions beside the proposed action. Check the original context when the claim affects a consequential decision.

**Exception:** An explicit current project constraint may settle the choice. Do not reopen it merely because another designer prefers a different value.

**Check:** Ask whether following the rule would improve this task and what would make it fail. A rule without a useful decision or discriminating check stays reference material.

**Source:** [Hobday's folk-wisdom critique][H-folk]; [Hobday's safe rules][H-safe].

## Source key

Canonical links preserve provenance; detailed inspection status is in the research source manifest and audit files. No claim here expands those inspection boundaries. User doctrine and reference roles are accepted user decisions. Limited live ego.ist observations are recorded separately in evidence/observations.json; they do not establish complete interaction fidelity.

[L-model]: https://layers.jamiemill.com/skills/conceptual-model
[H-certa]: https://anthonyhobday.com/portfolio/certa-interface-improvements
[H-classes]: https://anthonyhobday.com/blog/20260407
[H-concepts]: https://anthonyhobday.com/sideprojects/visualconcepts/
[H-stress]: https://anthonyhobday.com/blog/20260112
[H-frequency]: https://anthonyhobday.com/blog/20221222
[H-novelty]: https://anthonyhobday.com/blog/20230819
[H-study]: https://anthonyhobday.com/books/visualdesign/01
[H-examples]: https://anthonyhobday.com/books/visualdesign/02
[H-iterate]: https://anthonyhobday.com/books/visualdesign/09
[H-folk]: https://anthonyhobday.com/blog/20250105
[H-safe]: https://anthonyhobday.com/sideprojects/saferules/
[J-review]: https://github.com/jakubkrehel/skills/blob/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578/skills/better-interface/SKILL.md
[E-craft]: https://github.com/emilkowalski/skills/blob/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/emil-design-eng/SKILL.md
[E-break]: https://github.com/emilkowalski/skills/blob/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/break-ui/SKILL.md
[E-taste]: https://github.com/emilkowalski/skills/blob/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills/learn-taste/SKILL.md
[S-state]: https://github.com/segunadebayo/design-eng-skills/blob/a1d19df6535f5454a132013ef28d67cc34ad7b5d/skills/state-machine-design/SKILL.md
[S-api]: https://github.com/segunadebayo/design-eng-skills/blob/a1d19df6535f5454a132013ef28d67cc34ad7b5d/skills/component-api-design/SKILL.md
[G-motion]: https://github.com/gustavo-fior/craft/blob/586e23b34b9c27e48b2ad8be660c67db587f26ad/skills/craft-design-engineering/references/motion.md
[MIT-visual]: https://web.mit.edu/6.813/www/sp17/classes/13-graphic-design/
[MIT-options]: https://web.mit.edu/6.813/www/sp17/assignments/gr2-designs/
[W-standard]: https://www.w3.org/TR/WCAG22/
[W-contrast]: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
