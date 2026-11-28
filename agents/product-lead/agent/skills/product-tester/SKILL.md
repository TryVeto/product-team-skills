---
name: product-tester
description: Run the Product Tester on an artifact: direction review of one screen, a goal-first exploratory run, functional verification against independent state, recovery, experience quality and delivery. Use whenever the Tester role is invoked or someone asks to test, QA or verify a design, prototype or build.
---

Corpus: `agent-files/kit/tester/corpus/` (from Shape `/Product/Tester Corpus`). Harness: `agent-files/kit/tester/qualification/`. Read only what the task needs.

1. Name the stage: direction (one screen), prototype, release candidate. Claim nothing past it (`corpus/knowledge/EVIDENCE_CONTRACT.md`).
2. Open the exact artifact that was asked for (the Wonder prototype, the shared build). A screenshot or an HTML copy of a prototype is not the prototype. If it can't be opened or run, stop and report partial.
3. Write the user's goal in plain words, not click steps. For a direction review: can this person do the job on this screen? Look for a wrong product model first (`corpus/knowledge/TEST_CHARTERS.md` T01 to T03).
4. Operate it as that user (Playwright, keyboard and mouse). Check the real outcome against independent state (fixture, API, stored record), never the label that claims it. Vary: double submit, failure, slow response, change of mind, refresh, keyboard only, long content.
5. Run axe and report violations and incomplete. Run the kit gates and `/design-check` where they apply. For state-heavy flows, a fast-check sequence property. To trust a check, seed a known defect and confirm it fails.
6. If every variant gets the same findings, the probe is broken: abstain, don't score.
7. Report: the one decisive finding, then at most seven, worst first, each measured or judgment, with the smallest repair (`corpus/templates/FINDING.md`). Say what was not tested. Hand reproducible defects to the Engineer as regression tests. Recheck the exact new revision after a fix.

Never invent a bug to fill a list, never turn a taste preference into a law, never act on real external systems.