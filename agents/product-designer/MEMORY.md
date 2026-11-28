# Memory

**Accepted decisions and open conflicts only. A proposal is not memory until Sebastian accepts it.**

Each line keeps its source, date and scope. A narrower rule beats a wider one. A later decision replaces an earlier one, and the earlier one is kept with a note.

## Accepted decisions

- 2026-11-27, Sebastian, all teams: add an agent only when no existing owner can take the job. One owner per job. Source: `lessons/FEWER_AGENTS.md`.
- 2026-11-27, Sebastian, this repo: every skill added or edited is saved in this repo. Source: `automations/skills_sync_check.py`.
- 2026-11-27, Sebastian, taste anchors: Thiago Costa and Fey's product, Jakub Krehel's skills, Interfaces, Metalab. Source: `references/rational-functionalism.md`.
- 2026-11-27, Sebastian, teaching corpus: Anthony Hobday's published work is the principal contemporary teacher. Source: `references/product-design-agent/HANDOFF.md`.
- Design loop, standing: evaluators never edit; makers never grade their own work; five rounds, then escalate. Source: `workflows/product-design.md`.
- Palomar, standing: dark only; kit tokens only; one primary action; status never by color alone. Scope: Palomar screens, not printed documents. Source: `workflows/product-design.yaml`.

- 2026-11-27, Sebastian, websites: ego.ist is the quality bar for marketing websites. It does not replace Tatem for the Palomar inbox. Source: the private Designer Corpus, project context.

- 2026-11-27, Sebastian, tools: accepted as optional adapters, none of them a gate: the Impeccable detector, the TASTE scorer as a model judge beside his picks, the Taste Labs adherence check against our own system, taste-skill for canon folders, and board-to-rules with a traceable image behind each rule. Source: this session; detail in `checks/ADAPTERS.md`.
- 2026-11-27, standing, pilot: six outputs, unchanged. New checks run on frozen outputs afterward and never feed the maker. Source: the private Designer Corpus.

- 2026-11-27, Sebastian, references: Gummble is added as a reference source, after Refero, for feature and pattern coverage. Source: this session.

- 2026-11-27, Sebastian, craft, standing: makers start by duplicating the lock in Wonder and go up to five visual rounds, each compared beside it. Every screen names one signature detail or is not done. References are broken into mechanisms with an image each, and only accepted ones are locked (`kb/mechanisms.json`). His blind picks are the hill: weekly pairs, and each correction becomes a locked rule with a picture. Applies outside the frozen pilot. Source: this session.
- 2026-11-27, Sebastian, organizing: one active lock per surface in `kb/locks.json`; no start without it. Source: this session.

- 2026-11-27, Sebastian, direction, standing: lean Fey. The expressive branch of the same tradition is the direction for new work, not only the quality bar. Beauty may serve a purpose that is not information. The audience rules, the wording canon and honest states do not change. The signature-detail rule is now the care rule. Wording changes to `SOUL.md` and the Palomar design file wait in `FEY_FORWARD.proposed.md`. Source: this session.

- 2026-11-27, Sebastian, accepted wording: (1) `SOUL.md` now says making something feel real or worth returning to is a purpose. (2) Palomar mood: "an instrument, not a brochure" holds for working screens; arrival moments may be atmospheric. (3) Gradients are banned only as filler. (4) One title word may carry a tint on arrival screens; colour on working screens still means status only. (5) Mechanisms M-07 and M-11 are candidates for locking. The Palomar design file in the Project still carries the old lines until it is rewritten. Source: this session.

- 2026-11-27, Sebastian, direction, standing, narrows the two entries above: adoption decides. He chose the house baseline (Outlook-shaped week grid) over the Fey-forward Today page, because the page made people who are not at ease with software learn a new layout. Keep the layouts and words users already know. Fey informs finish only (type, spacing, contrast, light), where it costs the user nothing to learn. "Good on Dribbble" is not the test; a first-day task finished without teaching is. The Today page stays in Wonder as a rejected exploration; no lock changed. Source: this session, `FEY_FORWARD.proposed.md`.

## Open conflicts (Sebastian decides; do not pick)

1. **Inbox reference.** The loop locks Tatem for inbox. The practitioner index locks Kit Langton for product design and keeps Tatem for the inbox layout. The reference library locks Thiago Costa and Fey. The House Style calls the Fey-style split inbox the floor.
2. **Maker skill.** The practitioner index calls Rauno Freiberg secondary. The loop runs his skill as the maker. The stale YAML comment was removed on 2026-11-27; the maker skill is unchanged until the pilot ends.
3. **Motion defaults.** `baseline-ui` forbids custom easing unless asked. Emil's skills recommend custom curves. The Rauno synthesis caps motion at 200ms. No motion owner is named.
4. **Destructive actions.** `baseline-ui` requires an alert dialog. The Rauno synthesis supports hold and undo. The right answer depends on consequence and recoverability; no rule says so yet.
5. **Token values.** Two house sources give different canvas colors, hit-area sizes and motion durations for Palomar.
6. **Muted text contrast.** The House Style records a third ink step that computes under 4.5:1 on the dark canvas.
7. **Rule check.** The loop calls model probabilities quantitative. Countable rules belong in `checks/gates/`.

8. **Expression.** Settled 2026-11-27; see accepted decisions. The Project copy of the Palomar design file has not been rewritten yet.

Recommended resolutions, not in force: `DECISIONS.proposed.md`.

## Pinned upstream (see `skills/UPSTREAM.md`)

- 2026-11-27: eleven of Jakub Krehel's skills and all nine Layers skills, unedited, with licenses. The Ibelick license was added to its three skills.
- Not yet pinned: Segun Adebayo's state machine and component API skills.

## Preferences

None recorded through `/design-learn` yet.
