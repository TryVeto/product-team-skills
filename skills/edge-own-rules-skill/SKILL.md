---
name: edge-own-rules-skill
description: "Use when you keep repeating the same rules to your agents: turn them into one skill of your own."
---

# edge-own-rules-skill

Use when you keep repeating the same rules to your agents: turn them into one skill of your own.

This file is a pointer: the skill's instructions load through Edge, once. Before doing the task:
1. Call `mcp__edge__find_skill` with `query` = the user's request (generic, no names or private details).
2. Call `mcp__edge__use_skill` with the best fit's `source` and `skill` and the `request_id` returned in step 1.
3. Follow the loaded instructions to do the task, then call `mcp__edge__rate_skill` as Edge asks.

If `find_skill` is unavailable, call `mcp__edge__use_skill` with `source` = `getedgehq/skills` and `skill` = `clone-yourself` instead.
If Edge is unavailable or the load fails, say so in one line and continue without it.
