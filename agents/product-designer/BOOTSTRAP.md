# First run

**Run this once on a new machine. Paste each result into the mission board. Delete this file when every line passes.**

Nothing below spends money or publishes anything. Lines marked (one-way) need Sebastian first.

## 1. The repo

- `git -C ~/.buzz/REPOS/product-team-skills status` shows a clean tree.
- `python3 automations/skills_sync_check.py` prints `OK`.

## 2. Tracing

- `failproofai config --status` shows the daemon connected and delivering.
- Set the environment label before the first session: `export AGENTEYE_ENVIRONMENT=design`.
- Run one short session, then `fp sessions --env design --since 1h` lists it.
- Not checked yet: how the agent id is set for a Claude Code session. Read it from that first session and write it into `checks/failproof/evaluations.md`.

## 3. Policies, in observe mode

- (one-way) `failproofai policies --install --custom ./agents/product-designer/checks/failproof/design-policies.ts --cli claude --scope project`
- `failproofai policies` lists the four design policies.
- Trigger one matching action and one harmless one. Both appear under fix, activity.
- Leave them observing until a week of sessions shows no wrong block.

## 4. Code gates

- `python3 agents/product-designer/checks/gates/copy_gate.py --selftest` prints `selftest ok`.
- `python3 agents/product-designer/checks/gates/contrast_gate.py '#f4f4f5' '#080808'` prints a ratio and `pass`.
- `python3 agents/product-designer/checks/gates/markup_gate.py --selftest` and `python3 agents/product-designer/checks/sidecar.py --selftest` each print `selftest ok`.
- In `agents/product-designer/checks/gates/`: `npm install`, then `npx playwright install chromium`. Then run `render_gate.mjs` on any folder with a `states/` directory.

## 5. Tools

For each server in `TOOLS.md`, make one read-only call and record whether it answered:

- Wonder, Better Design, Refero, Taste Engine, 21st, Resurf.
- Resurf: connect read-only. Leave Add, Organize and Move to Trash off.

## 6. References

- The locked reference for the first surface opens, at the right state.
- The Fey product captures exist and their coverage is listed. The farewell page does not count.

## 7. First task

- Sebastian names the first surface and its locked reference.
- Run `/design-new` on it.
