# Forms, type and reference rules from the calendar round 2 correction

Sebastian on calendar round 2: "The interactions are extremely difficult looking to do for a human, especially the forms and fields, and also the font choices is a bit too developer-ey skewed for our audience." He left the details to the agent ("Up to you").

- `kb/proposed/2026-11-28-forms-and-type.json`: R-119 form controls at least 44px and labels at least 15px (blocking, code), R-120 dates and times always editable (Jev), R-121 no monospace in officer-facing text (code), R-122 references start from the tool officers already use (judge). Each has two pass and two fail examples.
- `kb/proposed/formcheck.mjs`: the render check behind R-119 and the font report. It isn't in `checks/gates/`, because the agent doesn't edit gates.
- `DECISIONS.proposed.md` item 9: retire `kit/font-mono` from product screens. That needs a design-file change in Wonder, which is Sebastian's.

Calendar round 3 already follows all four rules and passes `formcheck.mjs`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
