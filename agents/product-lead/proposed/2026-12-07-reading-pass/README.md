# Weekly reading pass, 2026-12-07

Window: 2026-11-30 to 2026-12-07 (last pass covered through HeyDesigner 11-27). Method: `kit/designer/improvement/SOURCES.md`. Nothing here is in force until Sebastian accepts it.

## What changes if accepted

- Three rule records (`rules.json`), all countable, so all are gate candidates:
  - **R-055 Works under Windows contrast themes.** Markup check for focus rings drawn only with box-shadow, plus a render pass with forced colors emulated (proposed V8).
  - **R-056 The answer on screen matches the question on screen.** An `interact.mjs` step that delivers replies out of order and checks the list and detail pane follow the latest input.
  - **R-057 A part the kit doesn't have says so.** Markup check: a new component root outside the kit carries `data-new`, `data-job` and `data-why`.
- One pin, in `kit/skills/UPSTREAM.md`: copy `fix-layout-shift` from `emilkowalski/skills` at `f2a50de` (2026-12-02, MIT), byte-identical, as the method for R-053 (proposed last week). Its after-interaction list (Save to Saving…, error text pushing the submit button, counters, scrollbar on dialog open) is the checklist R-053's interact steps should use. Present, not an owner. Its script runs Playwright and ffmpeg locally and makes no network calls; the repo ships a stray empty file `Untitled`, copied as is. This supersedes last week's Emil repin (`cdc447a`), which was not yet decided: one repin to `f2a50de` covers both.

## What was read

| Source | Item | Sort |
|---|---|---|
| HeyDesigner 11-30 | Teisanu Tudor, AI as a solo designer | Not for us (process) |
| HeyDesigner 11-30 | Luke Wroblewski, self-driving software | Not for us (strategy) |
| HeyDesigner 11-30 | Nathan Curtis, spec-first component harness | Not opened (cap). Same idea as Marques below; covered by R-057 if accepted |
| HeyDesigner 12-01 | Caleb Wu, agent etiquette; Paul Jun, brand as infrastructure | Not for us (process) |
| HeyDesigner 12-01 | Karl Koch, checks before shipping AI-generated UI (opened) | New and useful: R-056. His "don't say nothing happened unless you know" is covered by R-107 and R-112; his before-and-after evidence is covered by "Done means shown" |
| HeyDesigner 12-01 | James Stuckey Weber, designing view transitions (opened, summary) | Not for us now: motion values belong to the design file, and the motion owner is open (conflict 3) |
| HeyDesigner 12-02 | Gabriel Valdivia, the discipline of deletion | Covered: SOUL belief 2 |
| HeyDesigner 12-02 | Ollie Williams, style in body is valid HTML | Not for us (Tailwind build) |
| HeyDesigner 12-02 | Rasmus Andersson video, Thiago Costa, Kasper Marx Andersen | Not for us (video not watched; essays) |
| HeyDesigner 12-03 | Nayara Marques, a design system AI can build from (opened) | New and useful: R-057. Her "use for / never" contract per component is a good shape for our kit components; not proposed this week, one change at a time |
| HeyDesigner 12-03 | Edgar Lechaudel, designers in the repo | Covered: the prototype is the deliverable, Engineer builds from it |
| HeyDesigner 12-03 | Erondu video, Process Journal archive | Not for us |
| HeyDesigner 12-04 | Alvaro Montoro, system colors in CSS (opened) | New and useful: R-055. His `color-scheme` finding is covered by `better-colors` |
| HeyDesigner 12-04 | Helena Zhang (Google), Apple Design Awards, Johnson, Cannon | Not for us (brand and essays) |
| HeyDesigner 12-07 | Steve Ruiz, design tool hover areas (opened) | Not for us: canvas selection handles. It is from April 2026, resurfaced. Hit-area overlap is covered by R-041 |
| HeyDesigner 12-07 | Brecht De Ruyte, native swipe menus | Not for us: touch gestures; R-102 requires a button anyway |
| HeyDesigner 12-07 | Ken Fry; Brad Woods, CSS migration with AI | Not for us |
| Interfaces changelog | No issue since 2026-11-26 (logged last week, members-only) | Nothing new |
| detail.design | Newest entry is 2026-11-30 (font size for volume), sorted last week | Nothing new |
| `jakubkrehel/skills` | 4 commits: AGENTS.md conventions replaced by a linter and tests | No skill file changed; no repin. The linter checks the repo's own prose; not for us |
| `jakubkrehel/make-interfaces-feel-better` | 2 commits: README link tracking | Nothing to do |
| `jamiemill/layers-skills` | No commits | Nothing to do |
| `emilkowalski/skills` | 4 commits: `fix-layout-shift` added and patched; the 11-29 drawer and plugin commits from last week | Pin proposed (above) |
| `ibelick/skills` | `extract-taste` and `session-reels` added; our four pinned skills unchanged | Not for us: `extract-taste` overlaps Taste Engine and ships measuring scripts; `session-reels` is not our job |
| `ibelick/ui-skills` | Website, deploy and star-count commits only | Nothing to do |

## Skipped and why

- The sponsored HeyDesigner item (Granola): an ad.
- Sebastian's X list (`doomscroll`): metered and no spend limit is set. No credits spent.
- Anthony Hobday: no decision card needed checking.
- Paid Interfaces content: not read, not copied.
- Carry-overs from last week, still open: Marcin Wichary's UI style guides archive (may hold Windows guidelines); Rauno's Back to Basics lessons. Not opened, the five-open cap was used.

## How the upstream repos were read

Anonymous read-only clones in `/tmp` (no token, no `gh`, nothing pushed), as last week. "Do not use GitHub" was read as no PRs, no mirror push and no authenticated calls; the upstream repos only exist there.

## What would reverse these

- R-055: Electron's shell or the kit's tokens already pass a forced-colors render on every screen, so the check only duplicates; or contrast themes turn out to be unused by officers (no data today).
- R-056: the data layer the Engineer adopts (Effect UI's explicit transitions) makes stale replies impossible by construction; then keep the interact step as a regression test only.
- R-057: the gate fires mostly on layout wrappers rather than real new parts. Then exempt layout-only elements, or drop the markup half and keep it as a review question.
