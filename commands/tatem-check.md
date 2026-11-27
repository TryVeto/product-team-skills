---
description: Check an inbox screen against Tatem and get a P1/P2/P3 fix list with a verdict
argument-hint: <Wonder artboard name or link, or image path> [state]
---

Use the `tatem-check` skill (`~/.buzz/REPOS/product-team-skills/skills/tatem-check/SKILL.md`, rules in `TATEM_SPEC.md` beside it) on: $ARGUMENTS

Read-only: never edit the screen you check. Run all three layers (deterministic, Jev, vision side by side with the matching Tatem reference) and reply with the verdict (on Tatem / partly / off) and the fix list, worst first. Each fix names the Tatem rule, what is on screen and the exact change.
