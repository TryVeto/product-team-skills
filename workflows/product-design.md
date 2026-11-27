# Product design loop

Step 3 of [ship-a-feature](ship-a-feature.md), written as a loop. The machine-readable version is [product-design.yaml](product-design.yaml); the Loops canvas app draws that file.

Experts rarely get it right in one shot. They make something, squint at it, and make it again until it clicks. This loop does the same with two modes that take turns: **maker** makes, **evaluator** judges. Evaluators never edit; makers never grade their own work.

## The loop

1. **Brief and locked reference** (human). The spec, the screen's one job, and the locked reference for the surface: Tatem for inbox, Kit Langton for landing pages, Duna for homepages, Rauno Freiberg for product craft. Check the Taste gallery first. No locked reference, no start.
2. **Make the screen** (maker). Run `/product-design-rauno-freiberg` with the reference open beside the artboard. Use Palomar kit tokens and components only, inside the app shell, with 18 Alder Lane sample data. Duplicate the last round to a new artboard; never edit an old one.
3. **Rule check** (evaluator, quantitative). Jev answers each rule as a yes/no probability through `decisions_ask`, in milliseconds. Every rule has its own pass threshold (0.75 to 0.95). One miss fails the gate.
3b. **Tatem check** (evaluator, inbox screens only). `/tatem-check` compares the screen with the real Tatem screen for the same state: deterministic OCR and pixel checks, Jev yes/no per rule, and a side-by-side vision pass. It returns P1/P2/P3 fixes against [TATEM_SPEC.md](../skills/tatem-check/TATEM_SPEC.md). Pass is "on Tatem": no P1 and at most one P2. P1 and P2 fixes go to the notes.
4. **Better Design review** (evaluator, quantitative). `get-review-rules`, `check-comprehension` and `inspect-spacing`. Pass means zero critical and zero serious findings.
5. **Chills check** (evaluator, qualitative). A strong vision model, or Sebastian, sees our screen next to the reference at the same size and scores it 1 to 10. **Pass is 9 or higher**: you would put it next to the reference without apology.
6. **Write revision notes** (evaluator). Any failure goes here. Merge the misses into at most seven notes, worst first. Each names one thing, where it is, and what fixed looks like.
7. **Rounds left?** (control). Under 5 rounds: back to step 2 with the notes. Out of rounds: escalate.
8. **Sebastian looks** (human) when both gates pass. He approves it or sends notes, which start a new round.
9. **Escalate** (human) when rounds run out. Sebastian gets the best version, its scores and the last notes, and picks: keep going, accept, or change the brief.

**Optional: final mile** (maker, Codex Pro). When the chills check has plateaued for 3 rounds, stop doing small fix rounds. Run one deep pass on the strongest long-reasoning model Codex allows (`codex exec -p codex-pro`, today `gpt-6.2-astra` at max effort, since GPT Pro is refused for Codex on a ChatGPT account). It gets the source, the rubric, the judges' notes from the last 5 rounds, the locked reference, Wonder and Better Design, and works on a copy. The result goes back through both gates with a fresh judge; keep it only if the score rises. Prompt template: [final-mile-prompt.md](final-mile-prompt.md).

Cheap checks run first. Rules cost milliseconds, Better Design costs seconds, the taste pass costs a strong model. A screen that fails a rule never reaches the taste pass.

## The two gates

| Gate | Question | Who answers | Pass |
|---|---|---|---|
| Quantitative | Did we follow the rules? | Jev rule checks, then Better Design | Every rule at or above its threshold, and no critical or serious findings |
| Qualitative | Step back: do I get chills? | Vision model or Sebastian, beside the locked reference | 9 out of 10 or higher |

Both must pass. A screen can follow every rule and still be dull, and a striking screen can still break a rule.

## The rules (Jev checks)

| Check | Threshold |
|---|---|
| Uses only Palomar kit tokens | 0.80 |
| Dark mode everywhere, including empty, loading and error | 0.90 |
| Every gesture or shortcut also has a visible button | 0.80 |
| No exclamation points in the copy | 0.95 |
| Exactly one primary action | 0.80 |
| Empty, loading, error and nothing-at-risk states drawn | 0.75 |
| Plain words, no AI flourish | 0.80 |
| Status never shown by color alone | 0.80 |
| Inside the app shell with realistic escrow data | 0.80 |

The threshold pattern follows Foreman (`docs/theory.md`, `docs/routing.md`): the model only estimates a probability; plain code compares it to the check's own `min_threshold` and decides what happens next.

## Best version

When rounds run out, the best version is the highest taste score among versions that passed the rule checks. If none passed, it is the one that passed the most rules.
