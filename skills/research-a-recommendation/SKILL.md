---
name: research-a-recommendation
description: Research the strongest practical recommendation for a tool, product, architecture, integration, or build-versus-buy decision. Use when asked for Smart Choices, conviction-ranked options, existing implementations, or "surely someone has built this."
---

# Research a Recommendation

## Goal
Find the best next move, not the longest list. Prefer an existing solution or a proven component over rebuilding it when it satisfies the user's actual constraints.

## Workflow
1. Restate the job internally: desired outcome, must-have constraints, reference products, and what would make a solution unacceptable. Resolve reversible ambiguity from context. Do not ask questions unless the missing information is material.
2. Use Exa first (search and fetch). Search in parallel across the exact problem, existing products, open-source repos, alternative names, adjacent solutions, official APIs/limitations, and implementation patterns. If Exa is unavailable, say so and use the available web search. Never claim to have used a tool you did not use.
3. Open the strongest primary sources: official docs, repos, releases, code, installation instructions and limitations. Look for proof of the key behavior, not just marketing. Search for counterevidence and security, cost, compatibility, maintenance or platform restrictions. Verify consequential current facts.
4. Keep an evidence ledger while researching: one row per unique URL reviewed, title, what it establishes, remaining limitation, conviction. Keep low-fit and negative findings; do not silently omit them. Distinguish pages inspected in full from search-result excerpts. Do not count links you merely encountered but did not review. Include all reviewed links in the final table, deduplicated. Never invent URLs or sources.
5. Compare buy, adapt, build and do-nothing when relevant. Favor the smallest reversible test that resolves the main uncertainty. Explain what to reuse, what to build, what to avoid and why. Do not recommend an insecure workaround simply to meet an aesthetic preference.
6. Assign subjective conviction percentages based on the strength of evidence and fit to the user's needs, not popularity. Label them as judgments, not measured probabilities. Use high confidence only for demonstrated fit; lower it for untested compatibility, missing behavior, or security tradeoffs. Separate conviction in a recommendation from technical feasibility when those differ.
7. Deliver the answer in the format below. Do not install, send, publish, deploy, purchase, or change user systems unless explicitly authorized. Do not imply live testing or execution that did not occur.

## Required output
Write the recommendation in Smart Brevity: at most **200 words**, excluding the source table. Lead with the decision and conviction percentage. Include why, what to do next, and a specific acceptance test or decision gate. State material uncertainty or blockers. Use plain language and short paragraphs. Rank actionable alternatives when useful.

Then include a Markdown table of **every unique link actually reviewed**, sorted by descending conviction:

| Conviction | Source | What it proves / limitation |
|---:|---|---|
| 95% | [Source name](https://example.com) | Direct evidence of the required behavior. |
| 60% | [Alternative](https://example.org) | Partial fit; key limitation unverified. |

Use actual source URLs, never the example links. Include citations where supported. Conviction is a qualitative relevance-and-evidence judgment for this decision. Consolidate duplicate URLs, not distinct evidence pages. If a link was reviewed only as an excerpt, label it as such when that affects confidence. The table is not subject to the 200-word cap.

## Quality gate
- Is the recommendation clearly actionable and better than the strongest alternative?
- Did we search for something already built, not just the user's initial idea?
- Did we distinguish documented facts from inferred fit and untested behavior?
- Are all reviewed URLs present, sorted, and linked?
- Is the recommendation at most 200 words before the table?
- Is the next action specific, reversible, and capable of changing the decision?
- Are safety, privacy, permissions, costs and ongoing maintenance accounted for when material?
