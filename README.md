> **This repository is a mirror of the Product Lead agent in Agenta.** Agenta is the source of truth. Edit the agent there; changes made here are overwritten on the next sync (drift is saved for review in Agenta first).

![12 skills and 1 MCP server from the Veto product team](assets/hero.png)

# product-team-skills

The skills, commands and automations the Veto product team's agents use every day.

- **Kit Langton style**: pages and UI in Kit's design look
- **Growth design: Kit Langton** (`growth-design-kit-langton`, was `kit-langton-website-design`): a full product site, start to finish
- **Product design: Rauno Freiberg** (`product-design-rauno-freiberg`): product UI interaction craft in Rauno's style
- **Kit writing style**: plain, short, dry copy
- **Tatem copywriting**: copy in Tatem's voice, from its style guide
- **Tatem check** (`/tatem-check`): checks an inbox screen against real Tatem screens and returns P1/P2/P3 fixes with a verdict
- **Motion Vision**: measures a website's motion
- **Build a landing page**: one sentence to a live page
- **Find the best**: the top five in any category
- **Effect**: production TypeScript with Effect
- **Scrawl**: reads screen recordings and voice notes
- **2password**: passwords and keys, never shown
- **Skulk**: waits for CI and deploys without polling
- **PRs**: your open pull requests and CI status
- **Spaceman**: tiling windows on macOS
- **Tinycast (MCP)**: controls the Tinycast launcher

Practitioner skills are named `/<discipline>-<best-practitioner>`. Filled and open slots: [references/practitioner-index.md](references/practitioner-index.md).

These files are copies of what runs on Sebastian's Mac.

## Workflows

- **ship-a-feature**: think → research → design → micro-interactions → make it work. [workflows/ship-a-feature.md](workflows/ship-a-feature.md)
- **product-design**: the design step as a loop. Maker makes, a rule check and a chills check judge, notes loop back until both pass or 5 rounds run out. [workflows/product-design.md](workflows/product-design.md) · machine-readable: [workflows/product-design.yaml](workflows/product-design.yaml)
- **agent-loops-smoke**: one harmless run per Agent Loops target (Buzz, OpenCode, Wonder). [workflows/agent-loops-smoke.yaml](workflows/agent-loops-smoke.yaml)

The Agent Loops app (`/Applications/Agent Loops.app`) draws and runs these YAML files. The YAML is the source of truth: each node's `run` block says whether the step runs in Buzz, Wonder, OpenCode, Claude or the shell.

## Templates and snippets

Owned by Bernstein. `templates/` holds the review, decision-ask and Linear issue formats. `snippets/` holds short reusable lines such as release approvals.
