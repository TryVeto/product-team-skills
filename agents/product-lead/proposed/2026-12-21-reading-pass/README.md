# Weekly reading pass, 2026-12-21

Window: 2026-12-15 to 2026-12-21 (last pass covered HeyDesigner through 12-14). Method: `kit/designer/improvement/SOURCES.md`. Nothing here is in force until Sebastian accepts it.

## What changes if accepted

- Two rule records (`rules.json`), both gate candidates through `interact.mjs`:
  - **R-062 One click, one action.** A committing control acts once on a double click or double Enter, shows it is working at once, keeps its size, and on failure comes back ready with the input kept. Proposed threshold: a pending cue within 100ms.
  - **R-063 A refresh keeps the last good answer and says how old it is.** During a refresh the old result stays, marked as updating; a failed refresh keeps it with a last-updated time and Retry; the officer's selection, typing and scroll survive. Code half in `interact.mjs`, Jev half advisory.
- One pin in `kit/skills/UPSTREAM.md`: **repin `make-interfaces-feel-better`** from `6d9f2f1` to `2a1d3af` (2026-12-18, MIT). Upstream rewrote it as a standalone polish pass: shorter animation, surface and type files, and three new ones (`feedback.md`, `interactions.md`, `review.md`). Markdown and one `agents/openai.yaml` only; a search of the added lines for downloads, installers and agent-directed instructions found none. Still "present, not an owner". It now names a press scale (0.96 over 150ms) and a 40px dense hit area; the project's design file owns those values (open conflicts 3 and 5), so they do not apply here.
- One adjustment to last week's pending repin of the eleven Jakub skills: if accepted, pin `2c72762` (2026-12-19) instead of `f8457b0`. The only added commit restyles section headings in `variant` and `state-machine`.

## What was read

| Source | Item | Sort |
|---|---|---|
| HeyDesigner 12-15 | Emil Kowalski, prompts for building better interfaces, aiforui.dev/prompts (opened) | Covered. Layout shift is R-053 (proposed); keyboard-only is R-054 and R-061 (proposed) and R-022/R-023 (live); cutting extra words is R-004 and SOUL; "make it verifiable" is the Tester. Aiden Bai's "size skeletons to the real UI" is a case of R-053: if R-053 is accepted, add a check that a loading placeholder's box matches the loaded content's box within 4px. Prompts not copied |
| HeyDesigner 12-15 | Josef Richter, design factory; Harold Kim, product design in an AI world; Luke Wroblewski, agentic OS concepts | Not for us (essays) |
| HeyDesigner 12-15 | Porsche Design System v4 (carried over) | Not for us: brand system for another audience |
| HeyDesigner 12-17 | Juan Di Nella, microinteractions.dev (opened; MIT) | Mostly covered: text swap at fixed width is R-053 and now R-062; reduced-motion fallbacks are R-028. Hold-to-confirm (1,200ms hold) bears on open conflict 4 (destructive actions); noted, not picked. Useful as a timing reference once a motion owner is named; not proposed as one now |
| HeyDesigner 12-17 | Maggie Appleton interview, Alex Harri on Paper components, Will Larson | Not for us (interview, a design tool, essay) |
| HeyDesigner 12-18 | Peter Merholz, measuring design quality (opened) | Covered: many indicators read together is how the Analyst and "Evidence, kept apart" already work. PURE and SUS are noted as Analyst methods for when representative-user sessions exist. No rule |
| HeyDesigner 12-18 | Rachel Andrew; Elyx; HTML-in-Canvas | Not for us (essay, a design tool, a rendering technique we don't need) |
| HeyDesigner 12-21 | OpenAI, how they built Intelligent UI in ChatGPT (opened) | New and useful in part: user-set state survives content arriving. Folded into R-063. The rest (model-composed UI, sandboxed runtime) is not for Palomar |
| HeyDesigner 12-21 | Alonso Arias, design harness | Not for us: describes what this kit already is |
| HeyDesigner 12-21 | Bramus Van Damme, constant-speed CSS animation (summary only) | Not for us now: motion values belong to the design file, and the motion owner is open conflict 3 |
| Interfaces changelog | Newest issue still 2026-11-26 (members-only) | Nothing new |
| detail.design | Newest entry still "Use font size to indicate volume" | Nothing new |
| `jakubkrehel/skills` | 1 commit, `2c72762`: heading style in `variant` and `state-machine` | Cosmetic; folds into the pending repin (above) |
| `jakubkrehel/make-interfaces-feel-better` | `2a1d3af`: rewrite into a polish pass | R-062, R-063; repin proposed. Its advice to hide a row's secondary actions until hover or focus **conflicts with the house** (every action is a visible, labelled button for officers). House wins; recorded here |
| `jamiemill/layers-skills` | No commits | Nothing to do |
| `emilkowalski/skills` | New `ui-research` skill (MIT); images and hidden characters removed for directory review | Covered: it is the job of `/design-refs`, `research-a-recommendation` and the Researcher's evidence note, which already require a source and how each finding is known. One idea worth keeping for the next `/design-refs` edit: include one open-source implementation and the WAI-ARIA pattern among the references. Not pinned (one owner per topic) |
| `ibelick/ui-skills` | Publisher skills registry, sponsor cards, a Context.dev taste skill | Not for us: registry and marketing; the taste skill overlaps Taste Engine. Our four pinned skills unchanged |

## Skipped and why

- Sponsored HeyDesigner item (Granola): an ad.
- Sebastian's X list (`doomscroll`): metered, no spend limit set. No credits spent.
- Anthony Hobday: no decision card needed checking.
- Paid Interfaces content: not read, not copied.
- Rauno Freiberg's Back to Basics (gobacktobasics.com): found it, did not open it. It looks like a course; price and license unknown, so nothing is taken from it until that is clear.
- Marcin Wichary's UI style guides archive: carried over again (five-open cap).

## How the upstream repos were read

The brief said not to use GitHub. Read as in earlier passes: anonymous read-only clones into `/tmp` (no token, no `gh`, nothing pushed). No PRs, no mirror run. If that reading of "do not use GitHub" is wrong, the upstream rows above are the only part that depends on it.

## Backlog note

Ten earlier rules are still undecided: R-052 to R-054 (11-30), R-055 to R-057 (12-07), R-058 to R-061 (12-14). With these two, twelve. Suggested order: R-059, R-058, R-062, R-055, R-060. R-062 moves up because a duplicated note or request on a file is the kind of mistake that leaves the office.

## What would reverse these

- R-062: the kit's Button gains a built-in pending state that blocks repeat activation and keeps its width. Then the gate only duplicates it; keep the interact step as a regression test.
- R-063: the data layer the Engineer adopts keeps previous results and user state by construction. Keep the steps as regression tests only. Or testing with officers shows a blank-and-reload reads as more trustworthy; then keep only the failure half.
- Repin: the rewrite drops something a pinned workflow relies on. Then stay at `6d9f2f1`.
