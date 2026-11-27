---
name: tatem-check
description: Check an inbox screen against Tatem, Veto's locked inbox reference, and return a tiered fix list (P1 must fix, P2, P3) with a verdict (on Tatem / partly / off). Use on a Wonder artboard or a screenshot of any inbox, thread, reply, command menu, empty or toast state, or when someone types /tatem-check or says "be more Tatem", "is this Tatem", "check it against Tatem".
---

# Tatem check

Sebastian knows the perfect inbox is Tatem. Designs keep coming out "sort of like Tatem", and he has to say "no, be more Tatem". This skill makes that correction for him: it compares a screen with the real Tatem screen for the same state and lists exactly what to change.

The rules live in `TATEM_SPEC.md` (this folder). Read it once per session. Every finding cites one rule ID from it.

**Read-only.** Never edit the artboard or file you are checking. The output is a fix list; the maker applies it.

## Inputs

- **Candidate**: a Wonder artboard (`pageId` + artboard `dataNodeId`), or an image path.
- **State**: `list`, `thread`, `reply`, `compose`, `empty`, `command`, `menu` or `toast`. Pick it from what the screen shows. If a menu or toast sits over a thread, use `menu`, `command` or `toast`.

Scripts are in `scripts/`. They need macOS (Apple Vision OCR via `swift`) and Python 3 with Pillow. Run them with the skill folder as `$T`:

```bash
T=~/.buzz/REPOS/product-team-skills/skills/tatem-check   # or ~/.claude/skills/tatem-check
```

## Steps

### 1. Get the screenshot

- Wonder: `mcp__wonder__take_screenshot` with `mode: "full"`. The result names the saved file (`[Image: source: /…/mcp-wonder-blob-….png]`). Use that path. Take Wonder screenshots one at a time; a second call while one is running fails.
- Image path: use it as is. A browser capture of a coded screen works too.

### 2. Deterministic layer

```bash
python3 $T/scripts/tatem_check.py det --image SHOT.png --state list --name "Inbox Needs You" > det.json
```

This OCRs the screen and samples pixels. It checks words and positions Tatem never has (extra navigation, summary lines, status words, "Start with…" buttons, tab counts, AI markers, pinned tips, wire-hold markers), the date column, row pitch, tab alignment, two-line rows, avatars, white or blue filled buttons, Send style, email addresses in headers, a reply boxed inside the card, half-covered words at menu edges, the empty-state text and image, and the background colour.

If you have the artboard's JSX (from `mcp__wonder__get_element_code`, saved to a file) or a coded screen's markup, add `--code artboard.jsx`. That adds checks on layer names, tokens, font weights and row heights. It is optional; the image alone is enough.

### 3. Look at the reference, then judge side by side (vision layer)

```bash
python3 $T/scripts/tatem_check.py refs --state list
```

Open the listed reference images with Read, and the candidate screenshot. Compare them at the same size. Write `vision.json` only for what the deterministic layer missed or got wrong:

```json
[
  {"rule": "R6", "tier": "P2", "on_screen": "Subject and sender are the same weight.", "fix": "Set the subject to medium (500)."},
  {"rule": "T4", "pass": true, "note": "Toolbar matches Tatem; overrule Jev's no."}
]
```

Go through this rubric for the state: columns, sidebar words and order, header, row anatomy and weights, label chips, date column, toolbar, message header, actions row, composer, menus, toasts, empty state, colour, and anything on the "What Tatem does NOT have" list (spec section 9). Icons are only checkable here (for example a wrong compose icon or a logo at the top of the rail).

### 4. Jev layer (yes/no per rule)

```bash
python3 $T/scripts/tatem_check.py questions --state list --image SHOT.png --candidate notes.txt > ask.json
```

`notes.txt` is 2-4 sentences from step 3 on what OCR cannot see: weights, colours, fills, boxes, alignment. Jev only reads text, so it is only as good as this description; the script adds the reference description and the OCR text with positions.

Send `ask.json`'s `state` and `questions` to `mcp__buzz__decisions_ask`. Save the reply as `jev.json`. Every question is phrased so yes means "matches Tatem". Below 0.5 is a finding at the rule's tier; 0.3-0.5 drops one tier.

To check several screens at once, put several candidates (A, B, C…) in one `state` and prefix the questions (`A_two_columns`). Save those answers as a list: `[{"rule": "L1", "tier": "P1", "p": 0.03, "question": "…"}]`.

### 5. Merge and report

```bash
python3 $T/scripts/tatem_check.py report --name "Inbox Needs You" --state list \
  --det det.json --jev jev.json --vision vision.json --md report.md > report.json
```

The report keeps one finding per rule and place, prefers deterministic over vision over Jev, and drops a Jev "no" when vision marked that rule `pass`.

**Verdict:**

- **on Tatem**: no P1 and at most one P2.
- **off**: three or more P1, or any P1 on columns (L1), AI panel (N1) or reading column (L6).
- **partly**: everything else.

## Output

Lead with the verdict and the count, then the fixes, worst first. Each fix names the rule, what is on screen and the exact change:

> **Inbox Needs You: partly.** 0 P1, 3 P2, 1 P3.
> - P2 [R7] Right column shows 'No date', 'No draft' and a white 'Due today'. Fix: muted date only, same grey as the preview.
> - P2 [R6] Subject and sender are the same weight. Fix: subject medium (500).

When several screens are checked, end with the top deviations across them, grouped by rule.

## Palomar exceptions (do not flag)

Sebastian decided these; the spec marks them "Palomar":

- An icon rail at the far left holding only Mail (L8).
- The "palomar" wordmark at the bottom-left.
- Split tabs "Needs you", "To read", "Waiting", "Promised".
- File names as label chips; "Closes Fri, Dec 4" as a chip under the subject.
- A dimmed page behind menus (it fixed the cut-off words).

Smaller Pal pieces ("Written by Pal", "Pal asks") are P2 until Sebastian decides the AI shape. The Pal side panel is P1.

## Calibration

`calibration/CALIBRATION.md` has the run on Big Bear (2026-11-26): it caught 17 of the 17 past corrections that still have a "before" screen in the file (19 corrections in total), and 16 of 17 with the deterministic layer alone. Re-run after changing the scripts:

```bash
python3 $T/scripts/tatem_check.py calibrate --reports DIR_OF_REPORT_JSONS
```

## Updating the spec

When Sebastian corrects a design for not being Tatem enough, add the rule to `TATEM_SPEC.md` with his words, add the case to `calibration/past_corrections.json`, add a check (deterministic if possible, else a Jev question in `QUESTIONS`), and re-run the calibration.
