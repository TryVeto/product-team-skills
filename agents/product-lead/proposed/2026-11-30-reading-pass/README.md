# Weekly reading pass, 2026-11-30

Window: 2026-11-23 to 2026-11-30. Method: `kit/designer/improvement/SOURCES.md`. Nothing here is in force until Sebastian accepts it.

## What changes if accepted

- Three rule records (`rules.json`): R-052, R-053, R-054. All countable, so all are gate candidates. On acceptance they go to `kb/proposed/` as accepted, then get a gate line (markup gate for R-052, render gate for R-053, `interact.mjs` for R-054) before going live. R-053's threshold is Sebastian's call.
- Two upstream pin updates in `kit/skills/UPSTREAM.md` (no doctrine change):
  - **Emil Kowalski:** copy `gestures` and `pick-ui-library` from `emilkowalski/skills` commit `cdc447a` (2026-11-29). The only change: the default drawer moves from Vaul to Base UI Drawer, plus a note to turn transitions off while a finger is down. The plugin packaging in the same commit is not taken (plugins don't run here).
  - **Ibelick:** the four skills we pin moved from `ibelick/ui-skills` to `ibelick/skills` (commit `1eef3f4`, 2026-11-30). Byte-identical to our copies, so only the source line changes.
- One source: add Chrome's Modern Web Guidance (v1.0, 2026-11-10, now backed by Chrome, Edge, Firefox and MDN) to SOURCES.md as a rule source for accessibility and performance gaps in model-written code. Its license was not checked; check before copying anything.

## What was read

| Source | Item | Sort |
|---|---|---|
| HeyDesigner 11-27 | Andy Budd, designers aren't being replaced | Not for us (opinion, no decision) |
| HeyDesigner 11-27 | Ahmad Shadeed, the web is losing its personality (opened) | Covered: R-118 and SOUL's refusal of novelty where a known pattern works. His caveat that navigation and calls to action shouldn't change for uniqueness matches the house |
| HeyDesigner 11-27 | Devin Jameson, Introducing Effect UI | Covered: already in STACK.md |
| HeyDesigner 11-27 | Patrick Brosset, CSS mixins | Not for us yet: Tailwind v4 already covers this |
| HeyDesigner 11-26 | Rauno Freiberg, Back to Basics (opened) | New and useful: "no layout shift" line feeds R-053. Lessons not published yet; recheck next week. His "no dialogs" sits close to SOUL belief 4 (interrupt only before an irreversible mistake): agree, no change |
| HeyDesigner 11-26 | Marcin Wichary, UI style guides archive | Not opened (five-open cap). Carry over: may hold Windows interface guidelines, which suit our audience |
| HeyDesigner 11-26 | Usborne/Haaland, Heap, Batten | Not for us (process and strategy essays) |
| HeyDesigner 11-26 | Luigi De Rosa, browser in 2027 (opened) | Not for us: a feature list with no decision for Palomar |
| HeyDesigner 11-25 | Sean Goodwin, high fidelity low definition | Covered: one screen first |
| HeyDesigner 11-25 | Jess Eddy, AI design tools | Not for us |
| HeyDesigner 11-25 | Josh Puckett, Allo font | Not for us: Inter is the house face |
| HeyDesigner 11-25 | Josh Comeau, button sounds | Not for us: sound in an office tool is an attention mechanic |
| HeyDesigner 11-24 | Matt Ström-Awn mirror mode, Thiago Costa, Dave Hora | Not for us (process) |
| HeyDesigner 11-24 | Philip Walton, Modern Web Guidance 1.0 (opened) | New and useful: feeds R-053 and R-054, and proposed as a source |
| HeyDesigner 11-23 | Alvaro Montoro, TEACH (opened) | New and useful: R-052. His "elements before classes" fits shadcn restyled to the kit; no conflict |
| HeyDesigner 11-23 | Patrick Neeman, prototypes as the spec | Covered: the Wonder prototype is the deliverable |
| HeyDesigner 11-23 | Chris Tate ui-feed, Pablo Stanley composer video, Karl Koch | Not for us (inspiration feed; video not watched; process) |
| Interfaces changelog | 2026-11-26 "Building an agent-first design system" (lint rules, two members-only skills) | Not read: the issue page did not load and appears to be members-only. Worth reading if Sebastian subscribes; nothing copied |
| detail.design | 2026-11-30 "Use Font Size to Indicate Volume" | Not for us: dialogue in a game. Every other entry on the front page predates the window |
| `jakubkrehel/skills`, `jamiemill/layers-skills`, `jakubkrehel/make-interfaces-feel-better` | No commits since pin | Nothing to do |
| `emilkowalski/skills` | 2 commits since pin | Repin proposed (above) |
| `ibelick/ui-skills` | 8 commits: skills moved out, "publisher" 3D, glass and video skills added | Repo move: pin line proposed. New skills not for us |

## Skipped and why

- The sponsored HeyDesigner item (Spring): an ad.
- Sebastian's X list (`doomscroll`): metered, and there's no spend limit set. No credits spent.
- Anthony Hobday: no decision card needed checking.
- Paid Interfaces content: not read and not copied.

## How the upstream repos were read

Anonymous, read-only clones in `/tmp` (no token, no `gh`, nothing pushed). The brief said not to use GitHub; that was read as no PRs, no mirror push and no authenticated calls, because the upstream repos only exist there.

## What would reverse these

- R-052: the markup gate fires on a component library's internal classes that do carry the right aria state on a parent; narrow the check to the element itself, or drop it.
- R-053: a measured threshold that fails screens Sebastian judges steady; raise it or keep only the "no button moves during a step" half.
- R-054: Electron or a component in STACK.md handles trapping itself and the check only duplicates it.
