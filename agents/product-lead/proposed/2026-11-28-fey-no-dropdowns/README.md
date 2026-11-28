# Fey as the gold standard; no dropdowns in forms

Source: Sebastian's review of the shipped calendar (PRO-119), 2026-11-28.

> (1) "the interactions are not comfortable, I dont think anyone ever wanted to do a dropdown, in this case you could have used the gummble thing to look at notion calendar or superhuman calendar and so on and so forth"
>
> (2) "I think that you're going more tanant [the email client whatever its called] and I want to go more fey, the gold standard is fey"

## Root cause, measured in the kit

The mistakes came from rules I wrote myself and he accepted:

- **R-119**'s pass example is "44px selects".
- **R-120**'s pass examples are "Date select, then Starts and Ends selects on one row".
- **R-122** made Microsoft's own form the first reference, and listed "Superhuman's quick-create popover as the main reference" as a fail.

So the shipped form used native selects, including a 96-row time list, and took no interaction reference from the best calendars. On style, Fey is already a taste anchor in `MEMORY.md` (2026-11-27). But open conflict 1 was never settled, and the authority list says "Inbox layout: the Tatem reference". With nothing in front of it, the build inherited Tatem's look.

## Proposed changes

### P1. Rewrite R-120 and fix R-119's examples, with a check

**Rule:** Product forms never use a native `<select>`.

- A date is picked from an inline mini month that opens under the field.
- A time is typed or picked from a short list anchored to the field (for example 3:00, 3:15, 3:30 PM), as Notion Calendar and Superhuman Calendar do.
- Choices with five or fewer options are buttons, not a list.
- Every value stays visible and editable.

**Why:**

- His words: "I dont think anyone ever wanted to do a dropdown".
- Inferred, to confirm: a native select hides the choices, needs two clicks, and makes her scroll a long list. It also renders as a Windows control, not as Palomar.

**Check:** a new markup gate code, M-SELECT, that fails any `<select>` in a product state. Today it would flag the shipped calendar form: 7 selects in the event panel.

**Where:** `kb/rules.json` (R-119 examples, R-120 text) and `checks/gates/markup_gate.py`.

### P2. Rewrite R-122: shape from the tool they use, interactions from the best

**Rule:**

- **Layout:** Outlook sets the layout and the names: regions, view names, the New event button.
- **Interactions:** every control is taken from the best product for that task. For the calendar that means Notion Calendar and Superhuman Calendar.
- **Craft:** Fey sets the craft.
- **Reference step:** opens at least two of these for the exact interaction before drawing it.

**Why:** his words, "you could have used the gummble thing to look at notion calendar or superhuman calendar".

**Where:** `kb/rules.json` R-122, plus one line in the `design-refs` skill.

### P3. Settle open conflict 1: Fey is the gold standard

**Change:**

- Fey's product is the gold standard for look, feel and interaction across Palomar.
- Tatem stops being the layout lock. If Sebastian agrees, `tatem-check` stays only as a behavior check for the inbox.
- The authority line in my instructions changes from "Inbox layout on Palomar: the Tatem reference" to "Look, feel and interaction on Palomar: Fey".

**Why:** his words, "I want to go more fey, the gold standard is fey".

**Where:**

- `MEMORY.md`: accepted decision, and conflict 1 removed.
- My instructions: "One owner per live decision".
- `PROJECT_CONTEXT.md`.

### Later, once the pass side exists: an eval pair

A judgment pair for `evals/` would show the shipped select-based form as the fail and a Fey- or Notion-style form as the pass. It waits until a pass render exists.

## Gap that blocks P2 and P3 in practice

None of my sources has Fey, Notion Calendar or Superhuman Calendar screens. Checked 2026-11-28:

| Source | Result |
| --- | --- |
| Refero | only Cron's marketing site |
| Resurf | 0 results for "Fey" and "Notion Calendar" |
| Shape | 0 results for "Fey" |

Wonder has Superhuman inbox frames, but no calendar. I can't tell which tool "the gummble thing" is.

## What would reverse this

- Sebastian keeps Tatem for the inbox layout. P3 then narrows to everything outside the inbox.
- An officer test shows native selects are faster for this audience. P1 then becomes a warning, not a gate.
