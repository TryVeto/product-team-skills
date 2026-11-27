---
name: find-the-best
description: Find the five best-in-the-world answers for a category: the person, thesis, product, repo and library. Use when asked who or what is "the best" at something, for "the Kit Langton of X", or for a category's canonical reference set.
---

# Find the best

Given a category, name one winner per **slot**, each defended with primary sources, a scored rubric, a steelman and a confidence.

| Slot | Question | The bar |
|---|---|---|
| **Person** | Who is the best in the world at it? | The "Kit Langton of X". Kit Langton is the locked exemplar for landing pages (scrawl.kitlangton.com): one individual whose shipped work is unmistakably best-in-class and who owns the craft end to end. A person who only talks about the craft does not qualify. |
| **Thesis** | Which single article is the best thesis on it? | One article, essay or talk transcript, not a book or a list. It changes how a practitioner acts. |
| **Product** | Which product is the best reference? | A shipped product you can open and study today. |
| **Repo** | Which open-source repo is the best public implementation? | Code you can read and run. Check its license. |
| **Library** | What is the best way to bootstrap the outcome? | A library, language, component kit or tool that gets a builder to a strong result fastest. |

Read the category through the **reader's lens** the caller gives (for Veto: an early-stage B2B founder building a beautifully crafted AI product for a non-technical, regulated industry). With no lens, use the general case and say so.

## Tools

- **Exa**: `scripts/exa.sh <search|findSimilar|contents|agent> <category-slug> <label> '<json>'`. It loads the key without printing it, saves the raw response under `raw/<category>/`, and appends one line per call to `exa_calls.jsonl`. That log is the call count; report it.
  - The documented key source is Infisical (project "Veto", env dev, secret `exa_api_key`). The script reads `$EXA_API_KEY`, then `~/.codex/secrets.env`. Keep the value out of output, files and messages.
  - `search` with `"type":"deep"` is the wide net. `findSimilar` with a strong candidate's URL finds its peers. `agent` (`POST /agent/runs`; it replaced the retired `/research` API) runs a multi-step synthesis. Set `"effort":"medium"` or `"high"` and a `budget.maxCostDollars`.
- **GitHub**: `gh search repos`, `gh api repos/<owner>/<repo>` for stars, last push, license, contributors.
- **Primary sources**: read the candidate's own site, article, repo or product page with Exa `contents` or a web fetch.

Search a lot. Breadth is the norm; the rubric, not the budget, decides when to stop. If Exa returns `NO_MORE_CREDITS`, stop calling it, finish with free search, page reads and `gh`, and name every slot that missed the Exa protocol in the Method section, with its confidence lowered.

## Steps

1. **Frame.** Restate the category through the reader's lens in one sentence per slot: what "best" means here. Done when each slot has a sentence a stranger could score against.
2. **Go wide.** Per slot, run at least four deep searches from different angles (practitioner, critic, award or ranking, "who do the best people cite"), one `findSimilar` from the strongest early hit, and one `agent` run. Supplement repos with `gh`. Done when each slot has a **long list** of at least eight named candidates, each with a source URL.
3. **Cut.** Score the long list on the slot's rubric in [references/RUBRICS.md](references/RUBRICS.md) from what you have; keep the top three to five. Done when every cut candidate has a one-line reason.
4. **Deep-verify.** For each finalist, check every rubric claim against a **primary source**: the person's own shipped work, the article itself, the live product, the repo's code and metadata, the library's docs and adoption numbers. A secondary roundup is a lead, never proof. Done when every score in the final table cites a primary URL.
5. **Score and steelman.** Rescore finalists. Write the strongest honest case for the runners-up as well as the leader, then pick. Done when the winner survives its rivals' steelman with a stated reason.
6. **Calibrate.** Give each winner a confidence in percent, using the scale in `references/RUBRICS.md`, and name what would change the answer: the evidence or event that would flip it, and to whom.

## Conviction gate (Sebastian, 2026-11-26)

Do not share a pick until every box is true. If any box is open, keep working and say nothing, or say "not ready" with the open box when he asks.

1. **Prolific.** The person has shipped 5 or more good things you can name, not one hit.
2. **Known.** Peers in their field know them: an active X, Mastodon or Bluesky following, talks, or people citing them.
3. **Current.** They shipped or published something notable in the last 12 months (like Kit's Blood language).
4. **The work itself.** Every pick links to 2 or more things he can open and judge directly: the live product, a playable demo, a video of it in use, or the App Store page. Articles, histories and interviews are support, never the main link. Nothing to download; give a link, or a localhost page if there is no link.
5. **Tested against our job.** You compared the pick with the strongest rival on one specific Veto workflow (for example, triaging an escrow inbox) and can say in two sentences why it wins.
6. **Survives a blind second pass.** A fresh agent, given only the rubric and the long list, ranks the same top pick in its top two.
7. **Closest to what we're building.** Same platform and same kind of job. For Palomar that means a desktop or web productivity app, ideally email or an inbox. A great mobile or game designer is the wrong reference for a desktop inbox, however good they are.
8. **Teaches.** Bonus signal, not required: they teach their craft through courses, essays, talks or open source (like Kit). Count it in their favor.
9. **Confidence of 80% or more** that the top pick is right, and you can name what would change it.

When it passes, share at most one pick and two runners-up as S/A/B tiers in the Taste app, plus one line per pick on what to steal. Expect this to take a long time; that is fine.

Every pick in the deliverable includes the person's own homepage (their personal site), shown as a screenshot plus link. Sebastian judges taste partly from it: seeing Kit's homepage is what convinced him.

## S-tier run kit (Sebastian, 2026-11-27)

Every S-tier or Locked pick ships with a run kit: enough context that any agent can use it immediately, without researching it again. Keep it in `~/.buzz/RESEARCH/taste-refs/<slug>/KIT.md`, listed in `~/.buzz/RESEARCH/FIND_THE_BEST/RUN_KITS.md`. An S-tier pick without a kit is not done.

- **Product:** every screen we would copy, captured as full-resolution PNGs (or a walkthrough video plus extracted frames), named by state, plus a path to HTML (screenshot-to-HTML rebuilds, or the pipeline command that makes them).
- **Repo or library:** the local clone path, how to run it, the license, and the files that hold the parts we would steal.
- **Person:** their homepage screenshot, links to their 3 best works, and which run kits cover those works.
- **Article:** a local PDF or Markdown copy, plus the 3–5 rules we take from it.

## Output

Write one file per category: `<out>/<category-slug>.md` (default `~/.buzz/RESEARCH/FIND_THE_BEST/`), with YAML frontmatter (quoted title, tags, status, created). Structure:

1. A summary table: slot · winner · link · confidence · one-line why.
2. One section per slot: lens sentence, long list (name + URL), finalist scoring table, steelman of the top three, the pick, confidence, what would change it.
3. Method: Exa calls made for this category (count lines in `exa_calls.jsonl` with this category) and any gaps.

When the caller asks for several categories, also write `SUMMARY.md`: a category × slot table, each cell the winner, a link and the confidence.

Rankings are presented as S/A/B/C/D tiers in the Taste app (add a lists/*.json): write `~/.buzz/automations/taste/lists/<id>.json` as its README describes, then run `npm run deploy` there.
