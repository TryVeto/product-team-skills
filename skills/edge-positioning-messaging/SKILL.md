---
name: edge-positioning-messaging
description: "Use when working on positioning: one-liner, value proposition, category, target customer, messaging."
---

# edge-positioning-messaging

Use when working on positioning: one-liner, value proposition, category, target customer, messaging.

This file is a pointer: the skill's instructions load through Edge, once. Before doing the task:
1. Call `mcp__edge__find_skill` with `query` = the user's request (generic, no names or private details).
2. Call `mcp__edge__use_skill` with the best fit's `source` and `skill` and the `request_id` returned in step 1.
3. Follow the loaded instructions to do the task, then call `mcp__edge__rate_skill` as Edge asks.

If `find_skill` is unavailable, call `mcp__edge__use_skill` with `source` = `getedgehq/skills` and `skill` = `dunford-obviously-awesome` instead.
If Edge is unavailable or the load fails, say so in one line and continue without it.
