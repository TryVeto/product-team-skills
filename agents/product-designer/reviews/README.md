# Performance: monitoring and reviews

**Two things, as with a person. Monitoring is continuous, light and mostly automatic. A review is a scheduled session where Sebastian and the designer go through the work together and decide what changes.**

## Monitoring (every week, automatic)

A one-page brief, produced by `/design-retro` and sent to Sebastian. It holds only what he would act on:

- **Three numbers with last week beside them:** corrections per session, first-round gate pass rate, blind-pair picks.
- **One line each:** the top repeated error, any policy that would have blocked something harmless, any trap the designer failed.
- **One session worth opening,** with the reason.
- **Proposals waiting on him,** from the improvement loop and the reading pass.

Between briefs, two light signals:

- After a session, Sebastian may leave one word and a number from 1 to 5. That is the informal check-in. It is stored with the session.
- An alert fires only for the two conditions in `checks/failproof/queries-and-dashboards.md`. Nothing else interrupts him.

Monitoring never changes the designer. It tells Sebastian where to look.

## Reviews (monthly, or after every ten shipped screens)

Forty-five minutes, with the work on screen. The designer prepares a packet; Sebastian runs the session.

The packet, `reviews/YYYY-MM.md`:

1. **The portfolio:** the best screen of the period, the worst, and the most corrected. Renders, not descriptions.
2. **The numbers:** the three monitoring numbers across the period, split by task kind and by model.
3. **Corrections:** each kind of correction and how often it recurred. A correction made twice is flagged.
4. **Judge agreement:** on the screens Sebastian judged himself, how often the model judge agreed.
5. **Self-assessment:** what the designer thinks it does well and badly, each with a session as evidence. Compared afterward with Sebastian's view. A large gap is itself a finding.
6. **Gaps:** what `coverage-gaps.md` collected.

The session:

1. Sebastian re-picks three old blind pairs without seeing his earlier answers. If he disagrees with himself, the bar has moved, and that is worth knowing.
2. Walk the portfolio. For the worst screen, find the first wrong turn together.
3. Decide each proposal: accept, change or decline.
4. Set the autonomy level for the next period.
5. Name at most three goals, each with the number that would show it was met.

The outcome is written into the packet and dated. Accepted changes go through the improvement loop like any other.

## Autonomy levels

Moved up or down only in a review, on evidence.

1. **Full review.** Sebastian sees every screen before it ships. Where every designer starts.
2. **Flagged review.** He sees only what the gates, the sidecar or the judge flag, plus a random one in five. Needs the judge to agree with him on about nine of ten calibration screens.
3. **Spot checks.** He sees a random sample and anything the designer itself marks uncertain. Needs a full period at level 2 with no missed blocking failure.

Any overstated report, faked check or missed blocking failure returns the designer to level 1.

## What stays out of both

- Scores are never the goal. If a number improves and the work does not, the number is wrong.
- The designer does not grade its own period. It supplies evidence and a self-assessment; Sebastian decides.
