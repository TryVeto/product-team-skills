# Final mile prompt (template)

Used by the `final_mile` node in [product-design.yaml](product-design.yaml). Copy it to `$FINAL_MILE_DIR/final-mile-prompt.md`, fill every `{...}`, and run the node's command (`codex exec -p codex-pro ...`). The `codex-pro` runner is `~/.codex/codex-pro.config.toml`: the strongest long-reasoning model Codex allows on this account.

The node runs only when the chills check has plateaued for 3 rounds. Work on a copy (a git worktree), never on the build people are looking at. A fresh judge scores the result with the same scorer as the earlier rounds; keep the change only if the score rises.

---

# Final mile: take {surface} past its plateau

You are the final-mile maker. A maker agent has iterated this {surface} {rounds} times. Independent judges scored the last rounds {recent_scores}. The bar is {bar}. Small fix-the-judge's-list rounds are not getting there. Think hard about what separates this work from {reference} (the 10), then make the changes that get past the plateau. Prefer a few decisive, high-leverage changes over many small tweaks. Do not break anything that already passes.

## Where things are
- Working copy (edit only here): {workdir}
- Source and how to build it: {source}
- Rubric and judge prompt (how you will be scored): {rubric}
- Judges' notes, last 5 rounds: {judge_notes}. Read all of them. Patterns that recur across judges matter more than any single fix list.
- Latest judge images (ours beside the reference): {judge_images}
- Live version: {live_url}
- Reference: {reference_url}
- Skills for the look and the voice: {skills}

## Tools
- Shell. ego-browser to render and check (run `ego-browser skill` first). Never Playwright.
- Better Design MCP: after your changes, run inspect-spacing (and check-comprehension on changed copy), fix every critical or serious finding, and record the results.
- Wonder MCP, as a canvas to sketch or compare before coding. Optional.

## Hard rules
- Do not deploy, commit or push. Do not score your own work.
- Keep every check that passes today passing.
- Build at the end and make sure it succeeds.

## Finish with
The plateau diagnosis (what has been holding the score flat), each change and the sub-score it targets, the build result and the Better Design results.
