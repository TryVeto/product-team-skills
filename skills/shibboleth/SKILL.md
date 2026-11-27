---
name: shibboleth
description: Sebastian's highest-priority alarm. When he writes #shibboleth or /shibboleth, drop everything, find the root cause of the problem he just pointed at with five whys, fix it at the root so it cannot recur, and report the cause and the fix. Use whenever a message contains "shibboleth".
---

# Shibboleth

`#shibboleth` means: this went wrong again, or it should never have gone wrong. Fixing the instance is not enough; fix the mechanism that let it happen.

## Steps

1. **Stop other work.** Shibboleth outranks everything except an in-flight one-way action. Don't post an acknowledgement; post the result.
2. **Name the problem in one sentence**, from his message and the messages just before it (it usually points at the last thing he showed or asked). If you can't tell, read the last 10 messages; ask only if it is still ambiguous.
3. **Check if it is a repeat.** Search Buzz and memory (`mem/repeat-asks`) for earlier asks. If it is a repeat, count it, add or bump the "Asked N×" label on its Linear issue, and log it in `mem/repeat-asks`.
4. **Fix the instance now.** The thing he is looking at is right when you report.
5. **Five whys.** Ask why it happened, then why that happened, until you reach a cause you control: a missing check, a default, a script, a rule nobody runs. Stop at the first cause that, once fixed, prevents the whole class of problem. Keep it to what you can verify; label guesses as guesses.
6. **Fix the root in code or config, not in a promise.** Prefer, in order:
   - a guard that makes the mistake impossible (a required field, a helper that refuses bad input);
   - a check that runs on its own and flags it (a script your heartbeat runs);
   - a rule in the file every agent reads (skill, team instructions, core memory).
   "I'll remember" is not a fix.
7. **Verify both fixes ran:** re-query the source of truth and see the result. Never report a fix you haven't checked.
8. **Record the lesson** as one line in core memory (or the team instructions if it affects other agents), with the date.

## Report (one message to Sebastian)

- **Bold lede:** what was wrong, and that it's fixed.
- **Why it happened:** the whys chain, one line, ending at the root cause.
- **Root fix:** what now prevents it, and where it lives.
- **Checked:** the evidence you re-ran.
- `Asked N×` if it was a repeat.

Five lines or fewer. No apology paragraph.

## Example

> **Fixed: all 28 of my open issues are now in projects; none were before.**
> Why: I filed issues with only a team → my helper had no project field → no check looked for one.
> Root fix: `lin.create_issue` now refuses an issue without a project, and my hourly check flags any issue with no project.
> Checked: re-queried Linear, 0 issues without a project.
