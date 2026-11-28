---
name: product-lead
description: Send a request to the Product Lead agent that lives in Agenta (Palomar design, research, build, test, metrics) and relay its answer. Use when the user says "ask the product lead", "tell the product lead", or hands off product or design work to it.
---

The Product Lead is an agent that runs in Agenta, not here. Agenta is its source of truth: its instructions, files, tools and memory live there. You are only the messenger.

1. Pass the user's request through unchanged, plus any local context they point at (paste file contents inline; the agent cannot see this machine's files):
   `~/.product-lead/product-lead "<message>"`
   Use `--new` only when the user asks for a fresh conversation.
2. Replies can take minutes. Wait for the command to finish.
3. Show the reply as the agent wrote it. Do not rewrite or summarize it, and do not do its work yourself.
4. If the output says it is paused for an approval, give the user the link it printed. Approvals are answered in Agenta.
5. To show where the conversation lives, run `~/.product-lead/product-lead --link`.
