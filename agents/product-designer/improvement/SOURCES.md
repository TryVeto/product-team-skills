# Keeping up with the best sources

**Once a week the designer reads the best current writing on interface craft and proposes what should change in how it works. Reading never changes behavior directly. It produces proposals that go through the same test as any other change.**

## The sources

Read in this order. Stop when the hour is used.

1. **Interfaces, by Jakub Krehel.** The free cheat sheet (interfaces.dev/cheat-sheet) is about seventy short rules across interface, animation, typography, color, accessibility, layout and writing. It is the best single seed for the sidecar's rule base.
2. **HeyDesigner** (heydesigner.com). Five or six hand-picked design links a day. Skim the week, open at most five.
3. **Sebastian's X list,** read with the `doomscroll` skill from treg.to. It is metered per run, so each run needs a spend limit Sebastian has set. Its license is Apache 2.0 with added terms; read them before the skill is copied into this repo.
4. **Anthony Hobday's site,** when a decision card needs its source checked.
5. **The pinned skills' upstream repos,** for changes since the pinned commit.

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

Each still needs a written rule record and examples before it is live.

## What this is not

It is not a feed the designer follows for style. A new trend is not a reason to change anything. The question for every item is whether it would have prevented a mistake we have made, or caught one we will make.
