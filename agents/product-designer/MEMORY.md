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

- 2026-11-27, Sebastian, tools: accepted as optional adapters, none of them a gate: the Impeccable detector, the TASTE scorer as a model judge beside his picks, the Taste Labs adherence check against our own system, taste-skill for canon folders, and board-to-rules with a traceable image behind each rule. Source: this session; detail in `checks/ADAPTERS.md`.
- 2026-11-27, standing, pilot: six outputs, unchanged. New checks run on frozen outputs afterward and never feed the maker. Source: the private Designer Corpus.
- 2026-11-28, Sebastian, everything: Agenta is the source of truth, not GitHub ("agenta is where i will be github is just like something i never ever loko at"). This kit lives in the agent's Agenta files; skills and doctrine are edited here, proposals are reviewed in Agenta chat.
- 2026-11-28, Sebastian, stack: Effect UI adopted for prototypes and new stateful screens (from PR #6).
- 2026-11-28, Sebastian, constitution: SOUL.md changes from PR #4 accepted ("i trust u on the soul i blanket approve all of it").

- 2026-11-28, Sebastian, Palomar type: Inter everywhere officers read, with tabular figures for times and numbers; `kit/font-mono` retired from product screens (was DECISIONS item 9, PR #7, "approved"). The Wonder design file still sets Geist Mono until Sebastian edits it. Enforced by R-121 (render gate V7).
- 2026-11-28, Sebastian, forms: rules R-119 to R-122 live (PR #7). R-119 is blocking through render gate V6.
- 2026-11-28, Sebastian, designer build from the research corpus (PR #5) accepted: decision cards, knowledge router, interaction check, review controller, state model check, pilot freeze.

- 2026-11-28, Sebastian, references: Fey is the gold standard for look and feel across Palomar ("I want to go more fey, the gold standard is fey"). Tatem stays a strong reference he likes ("i just think tatem is really good"), not a lock. Closes the old conflict 1 (inbox reference).
- 2026-11-28, Sebastian, working style: use judgment over rules ("I was not the one hwo made it so legalistic, i think that if you just make common sense reasonable decisions you will amke something incredible"). Interactions come from the best product for the task (Notion Calendar, Superhuman); no native dropdowns in forms.

- 2026-11-28, Sebastian, shape: "CAlendars aren't inboxes, dont make a calendar in the shape of an ibnox." A calendar is a time grid. Round 4 (list-and-detail) rejected.
- 2026-11-28, Sebastian, process: "next time show me one screen and get my feedback." One screen first, then build.

- 2026-12-02, Sebastian, rules: accepted all 28 proposals in `kb/proposed/2026-12-02.json` (R-052 to R-061, R-123 to R-140) with "LGTM". They replaced nothing; they are new. Jev rules entered `kb/rules.json` as calibrating. The 10 code rules are accepted but their gate lines are not built, so the sidecar reports them as "not built". R-140 sets motion durations: 300ms for anything the user starts, 500ms only for full-width edge sheets; easing and the motion owner in conflict 3 stay open.

- 2026-12-02, rules: the 10 code gates for R-052 to R-061 went live in the sidecar.

## Open conflicts (Sebastian decides; do not pick)

2. **Maker skill.** The practitioner index calls Rauno Freiberg secondary. The loop runs his skill as the maker. The stale YAML comment was removed on 2026-11-27; the maker skill is unchanged until the pilot ends.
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
