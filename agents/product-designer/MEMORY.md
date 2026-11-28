# Memory

**Accepted decisions and open conflicts only. A proposal is not memory until Sebastian accepts it.**

Each line keeps its source, date and scope. A narrower rule beats a wider one. A later decision replaces an earlier one, and the earlier one is kept with a note.

## Accepted decisions

- 2026-11-27, Sebastian, all teams: add an agent only when no existing owner can take the job. One owner per job. Source: `lessons/FEWER_AGENTS.md`.
- ~~2026-11-27, Sebastian, this repo: every skill added or edited is saved in this repo.~~ Replaced 2026-11-28, see below.
- 2026-11-27, Sebastian, taste anchors: Thiago Costa and Fey's product, Jakub Krehel's skills, Interfaces, Metalab. Source: `references/rational-functionalism.md`.
- 2026-11-27, Sebastian, teaching corpus: Anthony Hobday's published work is the principal contemporary teacher. Source: `references/product-design-agent/HANDOFF.md`.
- Design loop, standing: evaluators never edit; makers never grade their own work; five rounds, then escalate. Source: `workflows/product-design.md`.
- Palomar, standing: dark only; kit tokens only; one primary action; status never by color alone. Scope: Palomar screens, not printed documents. Source: `workflows/product-design.yaml`.

- 2026-11-28, Sebastian, constitution: every item of the Apple "Principles of great design" proposal accepted ("i blanket approve all of it"). Now `SOUL.md` beliefs 4 and 5, additions to beliefs 2 and 9, and the delight paragraph.
- 2026-11-28, Sebastian, Palomar: the calendar is the second surface after the inbox. It keeps Outlook calendar's basic shape so officers have as little to learn as possible, and v1 stays small enough to adopt. Source of truth for designs: Wonder.
- 2026-11-27, Sebastian, websites: ego.ist is the quality bar for marketing websites. It does not replace Tatem for the Palomar inbox. Source: the private Designer Corpus, project context.

- 2026-11-28, Sebastian, everything: Agenta is the source of truth, not GitHub ("agenta is where i will be github is just like something i never ever loko at"). This kit lives in the agent's Agenta files; skills and doctrine are edited here, proposals are reviewed in Agenta chat.
- 2026-11-28, Sebastian, stack: Effect UI adopted for prototypes and new stateful screens (from PR #6).
- 2026-11-28, Sebastian, constitution: SOUL.md changes from PR #4 accepted ("i trust u on the soul i blanket approve all of it").

## Open conflicts (Sebastian decides; do not pick)

1. **Inbox reference.** The loop locks Tatem for inbox. The practitioner index locks Kit Langton for product design and keeps Tatem for the inbox layout. The reference library locks Thiago Costa and Fey. The House Style calls the Fey-style split inbox the floor.
2. **Maker skill.** The practitioner index calls Rauno Freiberg secondary. The loop runs his skill as the maker. The YAML comment saying that skill is not on main is stale.
3. **Motion defaults.** `baseline-ui` forbids custom easing unless asked. Emil's skills recommend custom curves. The Rauno synthesis caps motion at 200ms. No motion owner is named.
4. **Destructive actions.** `baseline-ui` requires an alert dialog. The Rauno synthesis supports hold and undo. The right answer depends on consequence and recoverability. `SOUL.md` belief 4 (2026-11-28) now gives the principle; `DECISIONS.proposed.md` item 4 is the concrete rule awaiting acceptance.
5. **Token values.** Two house sources give different canvas colors, hit-area sizes and motion durations for Palomar.
6. **Muted text contrast.** The House Style records a third ink step that computes under 4.5:1 on the dark canvas.
7. **Rule check.** The loop calls model probabilities quantitative. Countable rules belong in `checks/gates/`.

Recommended resolutions, not in force: `DECISIONS.proposed.md`.

## Pinned upstream (see `skills/UPSTREAM.md`)

- 2026-11-27: eleven of Jakub Krehel's skills and all nine Layers skills, unedited, with licenses. The Ibelick license was added to its three skills.
- Not yet pinned: Segun Adebayo's state machine and component API skills.

## Preferences

None recorded through `/design-learn` yet.
