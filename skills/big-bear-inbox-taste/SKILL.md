---
name: big-bear-inbox-taste
description: Strict, reasoned rules for one Big Bear (Palomar) inbox row - what goes in it, in what order, at what weight, what the date column may say, and how it moves under the mouse and the keyboard. Each rule carries its why, from Tatem, Jensen Harris (Outlook) or Paco Coursey, so an agent can apply it to cases it never saw. Use whenever you build, change or review the email list in Big Bear or Palomar, a message row, the date or due column, row hover actions, J/K focus, or when someone says "inbox row", "list row", "make the row Tatem", or runs /big-bear-inbox-taste. Returns an issue list plus a before/after table. For the whole screen (sidebar, toolbar, thread, composer) use tatem-check.
---

# Big Bear inbox row

One rule set for one thing: a row in the Big Bear email list. Escrow officers scan this list hundreds of times a day. Every rule below exists to make that scan faster or to keep the officer's existing email habits intact. Each rule says **why**, so you can extend it to a case not listed. A rule without a why gets applied blindly; a why lets you judge.

**Sources** (the why cites one): **Tatem** = Veto's locked inbox reference (`~/.claude/skills/tatem-check/TATEM_SPEC.md`, section 2). **Harris** = Jensen Harris, who led Outlook 2003's UX and invented the conversation view (`~/.buzz/RESEARCH/taste-refs/jensen-harris/README.md`). **Paco** = Paco Coursey, cmdk (`~/.claude/skills/product-design-paco-coursey/SKILL.md`). **Emil** = Emil Kowalski, "You Don't Need Animations" (`~/.buzz/RESEARCH/taste-refs/emil-kowalski/articles/you-dont-need-animations.md`). **Seb** = Sebastian's own correction, quoted. A why marked *inferred* is this skill's reasoning, not a source's; Sebastian has not confirmed it.

**Precedence when sources conflict:** Seb > Tatem > Harris > Paco > Emil. Tatem decides layout; Paco and Emil decide behaviour. Where two timings conflict, the shorter wins.

## 1. Anatomy (left to right, one line)

| # | Slot | Rule | Why |
|---|---|---|---|
| A1 | Unread dot | 6 px, blue `#386CF4`, unread rows only. Read rows keep the 6 px slot empty. | The dot is the only "new" signal, so it can be tiny; keeping the empty slot stops sender names jumping sideways when a row is read (Tatem R-anatomy). |
| A2 | Sender | Fixed column, 240-260 px, weight 400-450, white 95%. Truncate with `…`. Thread count follows in white 40% ("Mike 4"). | A fixed column lets the eye run straight down one edge, which is how people scan a list (Tatem). The count, not a second row, says "this is a conversation" (Harris: the conversation is the unit, not the message). |
| A3 | Subject | Weight 500, white 95%. Never 600+. Strip leading `Re:`, `Fwd:`, `RE:`, `FW:` chains. | Medium weight separates subject from preview without shouting (Tatem R6). `Re: Fwd:` tells the officer nothing the thread count doesn't, and eats the most valuable pixels (*inferred* from Harris: "talk about things the way a human would, not a computer"). |
| A4 | Preview | Same size as subject, regular, white 55-65%, same line, truncates with `…`. In Big Bear the preview may be Pal's one-line summary ("Wants the HOA docs today."). | Same size keeps one reading rhythm; colour alone does the hierarchy (Tatem R6, R8). A summary is still a preview, so it obeys preview styling. |
| A5 | File chip | Dot + file name ("412 Coral Way"), 23-24 px tall, thin outline, muted text, right-aligned just before the date. Max one chip. Truncate long addresses with `…`. | The file is how an officer thinks about work, so it earns a chip (Seb R11). One chip because two chips turn the row into a tag cloud (*inferred*). |
| A6 | Date column | Right-aligned, white 55-65%, same size and weight as row text, `font-variant-numeric: tabular-nums`. See flowchart 2 for what it may say. | It is a date, not a status; muted keeps it from competing with sender and subject (Tatem R7). Tabular digits stop times like "7:51" and "11:04" jiggling the column edge (Emil, typography rule 2). |

**Never in a row** (each was removed by Sebastian or is absent from Tatem):

- Status words: "Reply ready", "Needs your answer", "Draft ready", "Held", "No draft". Why: Seb, "get rid of reply ready needs your answer". The tab already says what state the row is in; repeating it on every row is noise.
- Avatars, initials, photos. Why: Tatem R3; they widen the row and an officer recognises senders by name, not face.
- Coloured badges, pills, counters other than A5 and the thread count. Why: Tatem R4; colour is reserved so the unread dot stays the only thing that pops.
- A second line or snippet block. Why: Tatem R1; one line doubles the rows on screen. Exception: see flowchart 1.
- Section headings or group dividers inside the list ("Today", "Earlier"). Why: Tatem R12; grouping is done by the split tabs. Harris's time dividers lose to Tatem here; his human date language lives in the date column instead (flowchart 2).
- Borders or lines between rows. Why: Tatem R10; whitespace separates rows, lines add visual weight 50 times over.

## 2. Decision flowcharts

### Flowchart 1: one line or two?

```
Is the list column at least 760 px wide?
├── Yes → one line (A1-A6). Always.
└── No (reading pane open beside the list, or a narrow window)
    └── Two lines, Outlook 2003 style:
        line 1 = dot, sender, date ; line 2 = subject, preview, chip.
        Same row text size, row height 64-72 px.
```

Why: one line is Tatem's and wins whenever it fits. Harris invented two-line rows for the vertical reading pane because a narrow list cannot fit subject and preview on one line; a truncated subject is worse than a taller row. (760 px is *inferred*: sender 250 + subject/preview 360 + chip and date 150.)

### Flowchart 2: what may the date column say?

```
Is there a due day Sebastian has approved for this view (Seb R11)?
├── Yes → "Due today" / "Due Wed" / "Due Fri", styled EXACTLY like a date (muted, 400).
│         Never white, never bold, never coloured.
└── No → the message time, in human words:
         ├── today            → "7:51 AM"
         ├── yesterday        → "Yesterday"
         ├── within 6 days    → "Wed"
         ├── this year        → "Nov 25"
         └── older            → "Nov 25, 2025"
Is the value missing ("No date", "No draft", "—")?
└── Leave the column empty. A non-date never goes there.
```

Why: Harris, "talk about things the way a human would, not a computer". Tatem R7: words that are not dates do not go in the date column. Seb R11: a due day may replace the date only if it is styled exactly like the date. A white "Due today" turns the column into an alarm, and the officer cannot tell urgent from merely dated.

### Flowchart 3: does this row change animate?

```
Was it started from the keyboard (J/K, arrows, E to done, # to trash)?
├── Yes → no animation. Focus fill moves instantly. Row removal is instant;
│         rows below close the gap with no transition.
└── No (mouse)
    ├── Hover → background fill appears instantly; date swaps for actions instantly.
    ├── Row removed by click → fade the row out 120 ms ease-out, then close the gap instantly.
    └── New mail arriving → no slide-in; the row is just there, dot on.
```

Why: Emil, "keyboard-initiated actions... You should *never* animate them", and an officer uses this list hundreds of times a day ("Raycast... there's no animation at all. That's the optimal experience"). Paco: the command menu has no entrance animation for the same reason. The 120 ms mouse fade is the one exception because a click-removed row that vanishes instantly reads as a glitch (*inferred*).

## 3. States and numbers

| # | Rule | Why |
|---|---|---|
| S1 | Row height 40-48 px (one-line). Text 13-14 px, one size per row. | Tatem D1, R8. Denser than 40 hides targets; looser than 48 loses a screen of rows. |
| S2 | Rest: no background. Focus (keyboard) and hover (mouse): `--tatem-surface` (#2E2E30) fill, full row width, no radius change, no border. | The fill is Tatem's own surface token, and Tatem is the locked reference, so the row matches the sidebar and panels instead of a made-up tint (Bernstein 2026-11-27, replacing "white 6%"). One quiet fill means keyboard and mouse show the same thing, so the officer never wonders which row is "current" (Tatem R10). |
| S3 | Hover or focus replaces the date with exactly three muted icons: done ✓, remind/clock, ⌘ (more). Icons 16 px, 28 px hit area. | Tatem R9. Three is the ceiling; the ⌘ icon routes everything else to the command menu (Paco: one menu, every action has a key). |
| S4 | Every row action has a single-key shortcut and appears in the ⌘K menu with its `<kbd>`. | Paco: "the menu teaches the keyboard". An officer who learns E for done never needs the hover icons. |
| S5 | Hover styles are gated: `@media (hover: hover) and (pointer: fine)`. | Emil: hover effects on touch stick after a tap. |
| S6 | Selected (checkbox) state: blue `#386CF4` checkbox only; row fill stays `--tatem-surface`. | Tatem C2: blue is reserved for unread and selection; a blue row fill would compete with unread dots. |

## 4. Output format (always this)

Read the candidate (screenshot, Wonder artboard or code). Check every rule above. Then reply with exactly:

```
## Inbox row check: <screen name>
Verdict: on spec | partly | off   (off = any P1; partly = P2s only)

### Issues
1. [<rule id>] <what is on screen, quoting the visible text> → <the fix, with the exact value>. Why: <the rule's why in one clause>.
2. ...

### Before / after
| Element | Before | After | Rule |
|---|---|---|---|
| <slot or row> | <current value or text> | <new value or text> | <id> |
```

Tiers: P1 = anything in "Never in a row", flowchart 2 violations, A1-A3. P2 = A4-A6, S1-S3, flowchart 1. P3 = S4-S6, flowchart 3. Put the tier after the rule id (`[A6 P1]`). List every violation, ordered P1 first. If a rule passes, do not mention it. If the screen is a static image, mark flowchart 3 and S4-S5 "not checkable from a still" once at the end instead of guessing.

**Read-only.** Never edit the thing you check. The maker applies the table.

**Style, not content.** Never rewrite the words of a subject or preview beyond stripping prefixes (A3), and never guess a thread count the screen does not show. Wording belongs to `tatem-copywriting`; this skill judges slots, weights, colours, columns and motion. (Added after the first eval run invented a "Dana Ruiz 2" count from the subject "HOA docs, 2nd ask".)

## 5. Extending this skill

When Sebastian corrects an inbox row, add the rule here with his words as the why, dated (`Seb 2026-11-27: "..."`). If his correction contradicts a rule, replace the rule; never keep both. If a violation can be found by matching code or OCR (a banned word, a weight over 500), add it to `tatem-check/scripts/tatem_check.py` too: a check runs every time, a sentence gets skipped.
