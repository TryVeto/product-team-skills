# Keeping up with the best sources

**Once a week the designer reads the best current writing on interface craft and proposes what should change in how it works. Reading never changes behavior directly. It produces proposals that go through the same test as any other change.**

## The sources

Read in this order. Stop when the hour is used.

1. **Interfaces, by Jakub Krehel.** The free cheat sheet (interfaces.dev/cheat-sheet) is about seventy short rules across interface, animation, typography, color, accessibility, layout and writing. It is the best single seed for the sidecar's rule base.
2. **HeyDesigner** (heydesigner.com). Five or six hand-picked design links a day. Skim the week, open at most five.
3. **Sebastian's X list,** read with the `doomscroll` skill from treg.to. It is metered per run, so each run needs a spend limit Sebastian has set. Its license is Apache 2.0 with added terms; read them before the skill is copied into this repo.
4. **Anthony Hobday's site,** when a decision card needs its source checked.
5. **The pinned skills' upstream repos,** for changes since the pinned commit.

6. **The Interfaces changelog** (interfaces.dev/changelog), for new issues. Paid issues are read only if Sebastian subscribes, and are never copied here.
7. **detail.design.** Small shipped details, sorted by kind. No license and no feed: use entries as pass and fail examples, described in our words with a link. Never copy an image or text.

### Rule sources, mined for `kb/rules.json`

Read when a rule record needs a source, or once a month for new rules. Each candidate becomes a record with status `proposed`, two pass and two fail examples, and a link.

- **Vercel Web Interface Guidelines** (`vercel-labs/web-interface-guidelines`, MIT). Mostly countable rules, so most belong in `checks/gates/`.
- **userinterface-wiki** (`raphaelsalaja/userinterface-wiki`, MIT). One rule per file. The `appropriate-*` set (no punishing, no decorative, confirmations only when they matter) matches `SOUL.md`.
- **Apple Human Interface Guidelines**, with the WWDC26 talk "Principles of great design". Apple's copyright: rules in our own words, each linking its HIG page. Only rules that carry to Windows desktop and the web: feedback, hierarchy, consistency, accessibility, writing, privacy prompts. Skip platform chrome.

- **Anthropic, "Improving frontend design through skills"** (claude.com/resources, 2025-11-12). A method source, not a style source. What transfers: name the defaults a model converges on, give concrete alternatives, and keep each skill small and loaded only when needed. Proposed as R-118 in `kb/proposed/2026-11-28.json`.

- **raphaelsalaja/skills** (`raphaelsalaja/skills`, MIT, commit `80c0b85`, 2026-11-29). 35 skills by the userinterface-wiki author. A rule source, not pinned: several skills run scripts or record the screen, and the rest overlap `better-*`. The principle skills (`overlays`, `motion`, `color`, `forms`, `states`, `stress`, `restraint`, `animate`) are the ones worth mining.
- **Google Chrome, Modern Web Guidance** (`GoogleChrome/modern-web-guidance`, Apache 2.0, 1.0 released 2026-11-10, with Edge and Mozilla on its governance). Platform features and how to use them, not taste. Mine it for code rules where the platform now does the job (top layer, text scale, dark mode, transitions). Rules in our own words with a link; keep the NOTICE if any text is ever copied.

First mined 2026-12-02: 27 records (R-052 to R-061 for code, R-123 to R-139 for judgment) in `kb/proposed/2026-12-02.json`, from Vercel, userinterface-wiki, raphaelsalaja/skills and Modern Web Guidance, checked against `rules.json` and the 2026-11-28 batch for overlap.

A source is added only if it teaches a new decision, exposes a failure, shows better execution or improves a check.

## The weekly pass

1. **Collect.** List what is new, with links. Propose nothing yet.
2. **Sort each item:** already covered, conflicts with the house, new and useful, or not for us.
3. **For each new and useful item, propose one thing:** a rule record for the sidecar (with two pass and two fail examples), a reference, a card, or an entry in `STACK.md`'s watch list.
4. **Write it in our own words with a link.** Do not copy a source's text into the repo, and never paid content.
5. **Hand the proposals to Sebastian** with the weekly brief. He accepts or declines each one.

## When a source and the house disagree

The house wins, and the disagreement is recorded. Examples from the cheat sheet:

- It suggests layered shadows where we use hairlines. The project's design file decides.
- It gives a press scale range and durations. The project's motion values decide.
- It recommends an em dash for asides. Our copy rules use few of them.

From Anthropic's frontend skills article, whose scope is one-off landing pages that must look distinctive:

- It says to avoid Inter. `STACK.md` uses Inter on purpose: a tool opened all day by people who will not read a manual gains from familiarity, not novelty. `SOUL.md` refuses "novelty where a known pattern does the job".
- It favours atmospheric backgrounds and an orchestrated page-load animation. `SOUL.md` refuses decoration without a job and motion the user must wait through.
- It favours extreme weight contrast (100 against 900). The project's type scale decides.

## First batch from the cheat sheet

Rules that code can check, so they belong in `checks/gates/` before any model sees them:

- No `transition: all`.
- Fonts are `.woff2`.
- Numbers that change use tabular figures.
- No positive `tabindex`.
- `:focus-visible` is styled, and no outline is removed without a replacement.
- Icon-only buttons have an accessible name.
- Hit areas are at least 24 by 24, and do not overlap.
- Hover styles sit inside a hover media query.
- Animations sit inside a reduced-motion query.
- Components use semantic tokens, never primitives.
- Button labels start with a verb.
- Space between groups is at least twice the space within a group.

Status 2026-11-28: most are live as R-020 to R-029, R-041, R-110 and R-111. The rest of the cheat sheet's gaps are proposed in `kb/proposed/2026-11-28.json` (R-045 to R-051 for code, R-113 to R-118 for Jev). Not proposed, because the design file owns the value: nested radius, layered shadows, press scale, icon crossfade values, dark palette construction.

## What this is not

It is not a feed the designer follows for style. A new trend is not a reason to change anything. The question for every item is whether it would have prevented a mistake we have made, or caught one we will make.
