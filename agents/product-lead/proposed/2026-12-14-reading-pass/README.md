# Weekly reading pass, 2026-12-14

Window: 2026-12-08 to 2026-12-14 (last pass covered HeyDesigner through 12-07). Method: `kit/designer/improvement/SOURCES.md`. Nothing here is in force until Sebastian accepts it.

## What changes if accepted

- Four rule records (`rules.json`), all countable, so all are gate candidates:
  - **R-058 Fixed parts keep their shape; long text gives way.** Markup check for round or icon flex children without `flex-shrink: 0` and truncating flex children without `min-width: 0`; render check for squashed circles and panes that overflow.
  - **R-059 Works snapped beside Outlook.** Threshold change: add a 640px width (half a 1920 screen at 150% Windows scaling) to `render_gate.mjs`, plus a proposed V9 for sideways scroll and an unreachable primary action.
  - **R-060 A click during an animation counts.** `interact.mjs` steps that reverse every opening halfway, toggle fast, press Escape mid-opening and click behind a closing overlay.
  - **R-061 A long list is one Tab stop.** `interact.mjs` counts Tab presses across lists, toolbars, tab rows and the calendar grid.
- Two pins in `kit/skills/UPSTREAM.md`, both byte-identical copies, both "present, not an owner":
  - **Repin the eleven Jakub skills** from `672ae44` to `f8457b0` (2026-12-12, MIT). Markdown only, no scripts; 34 files, mostly tightened prose. The one substantive change is the new shrink section in `better-layout`, which R-058 cites. A search of the added lines for downloads, installers and agent-directed instructions found none.
  - **Emil: pin `fix-layout-shift` and `interrupt-ui` at `8660ace`** (2026-12-13, MIT) instead of last week's proposed `f2a50de`. Upstream dropped the bundled `shifts.cjs` script and the stray `Untitled` file on 12-09, so the copy is now Markdown only. `interrupt-ui` is the method for R-060. The other Emil skills stay at `64eb3de`: upstream reworded all of them on 12-10 ("unhobble" prompt pass), and repinning them waits on open conflict 3 (motion owner).
- Not pinned: Jakub's new `viewport-audit`. It is the method behind R-059, but it ships two scripts (`measure.js`, `sweep.mjs`) and writes screenshots to the desktop; our render gate can carry the sweep. Linked as a source only.

## What was read

| Source | Item | Sort |
|---|---|---|
| HeyDesigner 12-08 | Porsche Design System v4 | Not opened (cap). Brand system for another audience |
| HeyDesigner 12-08 | Vercel, UI SDK (opened) | Not for us now: a library of interaction behaviors for agents. The stack is settled on Effect UI and React; revisit only if Effect UI stalls. License not checked |
| HeyDesigner 12-08 | Arin Bhowmick, designers in AI evals; Addy Osmani, good writing | Not for us (process essays) |
| HeyDesigner 12-09 | Matt Ström-Awn, chat is here to stay (opened) | Not for us: an essay on chat as the AI interface; no decision for Palomar |
| HeyDesigner 12-09 | Chrome DevRel, CSS Wrapped 2026 (opened, first part read) | New and useful: R-061 (focusgroup). Customizable select listbox: not for us, we don't use native selects. `overscroll-behavior` on dialogs: minor, covered by better-layout's scroll rules |
| HeyDesigner 12-09 | Manuel Moreale, design process; Book of shapes | Not for us (interview; decorative patterns, which SOUL refuses) |
| HeyDesigner 12-10 | Airtable brand, Christensens podcast, Elliot Jay Stocks, Maggie Appleton | Not for us (brand, podcast not heard, essays) |
| HeyDesigner 12-11 | Vanjek, Flaminzeanu, Nervegna | Not for us (AI process essays) |
| HeyDesigner 12-11 | Si Daniels, OpenType to Unicode | Not for us: font engineering. Inter and tabular figures are settled |
| HeyDesigner 12-14 | Mariusz Cieśla, evals in design systems (opened) | Covered: his "honest about gaps" and "refuse" cases are R-057 (proposed 12-07); golden and bad examples per input are what our rule records and the Tester's seeded mutants already do |
| HeyDesigner 12-14 | TJ Pitre, preventing design-system drift (opened) | Covered: raw values instead of tokens is a live rule (semantic tokens, never primitives); one primary action per dialog is live; flagging a missing variant is R-057 |
| HeyDesigner 12-14 | Ron Bronson, forward-deployed design | Not for us (essay) |
| Interfaces changelog | Newest issue still 2026-11-26 (members-only, logged two weeks ago) | Nothing new |
| detail.design | Newest entry still "Use font size to indicate volume" (2026-11-30) | Nothing new |
| `jakubkrehel/skills` | 18 commits: `viewport-audit` added and refined; `better-layout` shrink rules merged; prose tightened across skills; CI | R-058, R-059; repin proposed |
| `jakubkrehel/make-interfaces-feel-better` | 1 commit, CI only | Nothing to do |
| `jamiemill/layers-skills` | No commits | Nothing to do |
| `emilkowalski/skills` | `interrupt-ui` added; `fix-layout-shift` script removed; all skills reworded; evals added then removed; links to aiforui.dev | R-060; pin proposed (above) |
| `ibelick/skills` | `refine-taste` added, `extract-taste` updated | Not for us: overlaps Taste Engine and runs a local server |
| `ibelick/ui-skills` | "Publisher skills" added; website commits | Not for us; our four pinned skills unchanged |

## Skipped and why

- Sponsored HeyDesigner item (Readymag): an ad.
- Sebastian's X list (`doomscroll`): metered, no spend limit set. No credits spent.
- Anthony Hobday: no decision card needed checking.
- Paid Interfaces content: not read, not copied.
- Five-open cap used, so still carried over: Marcin Wichary's UI style guides archive, Rauno's Back to Basics lessons, Porsche Design System v4.

## How the upstream repos were read

Anonymous read-only clones in `/tmp` (no token, no `gh`, nothing pushed), as in earlier passes. No PRs, no mirror push.

## Backlog note

Six earlier proposals are still undecided: R-052 to R-054 (2026-11-30) and R-055 to R-057 (2026-12-07). With these four that is ten. If that's too many at once, the order I'd decide them in is R-059, R-058, R-055, R-060: they catch failures officers would hit on their own machines.

## What would reverse these

- R-058: the kit's row components already set shrink and min-width correctly, so the gate only duplicates; keep the render half as a regression test.
- R-059: the Engineer sets an Electron minimum window wider than 640, or usage data shows Palomar is never snapped. Then the floor is that minimum.
- R-060: Effect UI's transitions turn out to be interruptible by construction. Keep the interact steps as regression tests only.
- R-061: the calendar grid needs Tab inside it for a reason found in testing with a screen reader. Then exempt the grid and keep the rule for lists and toolbars.
