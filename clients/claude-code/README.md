# Talk to the Product Lead from Claude Code

The agent runs in Agenta. This adds a `/product-lead` skill to Claude Code on your Mac that sends your message to it and shows the reply. The conversation also appears in Agenta, with a link.

## Install (once, in Terminal)

```sh
mkdir -p ~/.product-lead ~/.claude/skills/product-lead
B=https://raw.githubusercontent.com/TryVeto/product-team-skills/main/clients/claude-code
curl -fsSL $B/product-lead.py -o ~/.product-lead/product-lead && chmod +x ~/.product-lead/product-lead
curl -fsSL $B/skill/SKILL.md -o ~/.claude/skills/product-lead/SKILL.md
```

Then create an API key in Agenta (Settings, API keys) and add it to your shell profile:

```sh
echo 'export AGENTA_API_KEY="<your key>"' >> ~/.zshrc && source ~/.zshrc
```

## Use

In Claude Code: "ask the product lead to review the calendar round 3", or type `/product-lead`.
From Terminal: `~/.product-lead/product-lead "what's next on the calendar?"`.

It always talks to the agent's latest version, so a change made in Agenta applies here on the next message.
