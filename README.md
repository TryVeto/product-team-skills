# product-team-skills

The Claude Code skills, commands and Buzz automations the Veto product team built on 2026-11-26.

These are copies. The working originals live in `~/.claude/skills/`, `~/.claude/commands/` and `~/.buzz/automations/`.

## Skills

| Skill (folder) | Name in Claude | What it does |
|---|---|---|
| `kit-langton-style` | `kit-langton-style` | Build pages, demos, docs and UI in Kit Langton's design style (Scrawl, Hex, Skulk). Includes `reference.md` and `motion.md` (measured motion values). |
| `kit-langton-website-design` | `kit-langton-website-design` | Run a whole product-site build end to end in Kit Langton's style: brief, demo storyboard, copy, build, motion, review and deploy. |
| `kit-langton-writing-style` | `kit-langton-writing-style` | Write or rewrite copy in the plain, short, dry voice of Kit Langton's product pages and the Effect website. |
| `motion-vision` | `motion-vision` | Measure a live website's motion (durations, easings, springs, staggers) and write a motion spec with evidence. |
| `build-a-landing-page` | `build-a-landing-page` | Turn one sentence into a live, demo-first product page, deployed and scored by an independent judge until it passes. |
| `find-the-best` | `find-the-best` | Find the five best-in-the-world answers for a category: person, thesis, product, repo and library. |
| `effect-kitlangton` | `effect` | Opinionated guide for production TypeScript with Effect v4: services, layers, schemas, config, streams, HTTP, tests. |
| `scrawl` | `scrawl` | Read and dig into Scrawl screen captures (screen recording plus voice and red marks) with the `scrawl` CLI. |
| `2password` | `2password` | Passwords, API keys and 1Password tasks through the `2password` CLI, without printing secret values. |
| `skulk` | `skulk` | Wait for CI, deploys, approvals or other sessions with a scheduled wake-up instead of sleep-polling. |
| `prs` | `prs` | List the open pull requests this session created or edited, with live GitHub state and CI status. |
| `spaceman` | `spaceman-setup` | Install, configure, troubleshoot or remove the Spaceman tiling window manager on macOS. |

## Commands

| File | What it does |
|---|---|
| `commands/find-the-best.md` | `/find-the-best <category>` runs the `find-the-best` skill. |

## Buzz automations

| Path | What it does |
|---|---|
| `automations/kit-landing-page-workflow.yaml` | Buzz workflow: `/kit-langton-landing-page <request>` asks Bernstein to run `build-a-landing-page` and post the live URL once it scores 9.5 or higher. |
| `automations/window-snap/` | `snap.js` snaps the front window to the left 2/3 or right 1/3 of the screen; `ensure-float.sh` floats it in Spaceman first. |
| `automations/screenshot-art/` | `art.sh` puts each new screenshot from `~/Screenshots` on a dark backdrop with rounded corners and a shadow, saves it to `~/Screenshots/Shareable` and copies it to the clipboard. |

## MCP servers

| Path | What it does |
|---|---|
| `mcp/tinycast/` | `server.py` is a stdio MCP server that controls the Tinycast launcher: run commands, open the launcher or Settings, and read and write snippets, quicklinks and notes. Install with `claude mcp add --scope user tinycast -- uv run --quiet --script <path>/server.py`. See its README. |

## Install

Symlink a skill so updates in this repo show up right away:

```sh
git clone <this repo> ~/src/product-team-skills
ln -s ~/src/product-team-skills/skills/kit-langton-style ~/.claude/skills/kit-langton-style
```

Or install every skill and command at once:

```sh
for s in ~/src/product-team-skills/skills/*; do ln -sfn "$s" ~/.claude/skills/"$(basename "$s")"; done
for c in ~/src/product-team-skills/commands/*.md; do ln -sfn "$c" ~/.claude/commands/"$(basename "$c")"; done
```

To copy instead of link, use `cp -R` in place of `ln -s`. Do not overwrite an existing folder in `~/.claude/skills` without checking it first.

Buzz automations: copy the YAML file or folder into `~/.buzz/automations/`.

## Notes

- Some skills reference paths on Sebastian's machine (for example `~/.buzz/OUTBOX/...` worked examples and `~/.buzz/RESEARCH/...` evidence). They still run elsewhere, but those references will be missing.
- `find-the-best/scripts/exa.sh` reads `EXA_API_KEY` from the environment or `~/.codex/secrets.env`. No key is stored in this repo.
- `kit-landing-page-workflow.yaml` filters on Sebastian's Buzz pubkey. Change it before using the workflow for another person.
