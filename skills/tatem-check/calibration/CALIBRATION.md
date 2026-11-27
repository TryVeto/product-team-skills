# Calibration, 2026-11-26

Run on the Big Bear Wonder file (`01a21876-cc45-71ff-bd6b-025ed0cb8a02`), read-only. Screenshots, per-layer JSON and per-screen reports are in `~/.buzz/RESEARCH/tatem-reference/calibration-2026-11-26/`. The machine-readable results are in `results/`.

## Past corrections

Sebastian's "be more Tatem" corrections come from the Big Bear Wonder chat (Wonder local transcript, session `af92d986`, 2026-11-26) and from Buzz. They are listed in `past_corrections.json` with the rules that encode them.

The "before" screens are the old versions moved to the Archive page (`df1b88f1-…`): "Inbox Needs You" (old, with the Pal panel), "Tapbot Inbox Needs You", "Tapbot Reply Ready", "Tapbot Command Menu", "Email Reply Ready Before Pal Move".

| Result | Count |
|---|---|
| Past corrections | 19 |
| With a before screen still in the file | 17 |
| Caught, all three layers | **17 of 17** |
| Caught, deterministic layer alone | 16 of 17 (misses PC12, label-chip styling; Jev catches it) |
| Not testable | 2: PC3 "fix the icon for compose" and PC18 "Held Warning Text" were edited or deleted in place, so no before screen exists. PC18 is covered by the JSX check on layer names. |

Caveat: the deterministic checks were written while looking at these five screens, so 17/17 is an in-sample number. As a hold-out, three Archive screens not used while writing the checks ("Kit V2 Inbox Needs You", "Kit V2 Email Reply Ready", "Inbox Needs You Before Owed Dates") were run through the deterministic layer only. It found all 19 instances of past-correction issues on them (Files, Calendar/Web, summary line, Start button, status words, tab counts, tab spacing, missing wordmark, Pal panel, email address in header). Two false findings came up and were fixed: a keycap "(Ctrl)" read as a button, and a repeated status column read as a side panel. One OCR fragment ("AM" from a monospace date) still shows as a P2 date finding on the Kit V2 list.

Jev's weak spot: it answers from a text description. With a terse description it said no to a thread toolbar that does match Tatem (p=0.26). The vision layer overrules that with `"pass": true`.

## Current Big Bear inbox (States + one Flows screen)

| Screen | Verdict | P1 | P2 | P3 |
|---|---|---|---|---|
| Inbox Needs You | partly | 0 | 3 | 1 |
| Inbox Waiting | on Tatem | 0 | 1 | 1 |
| Inbox Promised | partly | 0 | 3 | 2 |
| Inbox Nothing Needs You | partly | 0 | 2 | 0 |
| Email Reply Ready | partly | 0 | 4 | 1 |
| Email To Read | partly | 2 | 0 | 1 |
| Email Pal Asks | partly | 2 | 1 | 1 |
| Email Sending Undo | partly | 1 | 1 | 3 |
| Command Menu Open | partly | 0 | 2 | 2 |
| Remind Me Menu | on Tatem | 0 | 0 | 0 |
| Email Toolbar Overflow | partly | 1 | 3 | 0 |
| New Email Written | partly | 0 | 3 | 2 |
| First Morning Inbox Tip (Flows) | partly | 1 | 3 | 1 |

All the old P1 problems Sebastian corrected are gone. What is left is mostly AI and "helpful" additions Tatem never had.

### Top deviations

1. **In-page next buttons and verdict lines in the thread** (A8, N3, P1). "No reply needed." with a white "Mark done, next: Summit Insurance" button (Email To Read, Email Toolbar Overflow), and "Next: Mark Chen" (Email Sending Undo). Tatem has no buttons in the thread except Send; E marks done and moves on, and a toast confirms.
2. **AI surfaces still in the inbox** (N1, N3). "Pal asks" block with "Pal has a reply ready for each." (Email Pal Asks), "Written by Pal" on drafts (Email Reply Ready, New Email Written), "Pal ticked it." (Inbox Promised), the "ask Pal" placeholder and "Pal" group in the command menu, and the First Morning tip banner "Pal put what needs you here."
3. **Date column** (R7, P2). "Due today" in white, "No draft", "No date" and "5 days" where Tatem shows a muted date (Inbox Needs You, Promised, Waiting, First Morning).
4. **Composer** (T9, T6, N10, P2). White "Send ⌘↩" button (Tatem: quiet grey "Send"), the email address in the reply header, and the line "You can undo for 20 seconds." in the footer.
5. **Inbox zero** (E1, P2). Full-bleed photo, a large "Nothing needs you." title, a stats line and a button, where Tatem shows one muted line "No emails here." This is P2 until Sebastian approves the photo as a Palomar exception.

Also: subject is the same weight as the sender (R6), a "Kept this week" heading splits the Promised list (R12), and the more menu and command menu use non-Tatem wording ("Move to trash", "Mark as unread", "Command menu") (T10).
