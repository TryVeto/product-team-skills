# Smoke fixture report

## Job
Someone in an escrow office renames a saved search. The first save fails and must keep what they typed; the retry is recorded. This is a pipeline test, not a pilot brief.

## References
None. The fixture exists to exercise the checks, so no reference was studied and no taste claim is made.

## Decisions
- The failure message says what is still true (the old name) and where the typed text is. Assumption: a returning user's first question is whether their work was lost.
- After a failed save the main button reads "Try again" and takes focus. Assumption: retry is the most likely next action.
- Status is a mark and a word, never color alone.

## States covered
default, editing, saving, not-saved, saved. Widths 1280, 640 (1280 at 200 percent zoom) and 390.

## States not covered
No permission, empty name, name too long, a second user renaming at the same moment, timeout with unknown outcome.

## Checks run
Copy gate, markup gate, render gate, interaction check (pointer and keyboard path, plus a reduced-motion pass), sidecar, interview check, Impeccable detector.

## Not available
The Inter font file was not loaded, so the renders use the system fallback. No screen reader was run. No person other than the maker looked at it.
