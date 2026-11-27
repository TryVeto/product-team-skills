---
name: edge-thumbnail-graphic
description: "Use when designing a thumbnail, cover image, OG image, social graphic or banner."
version: 1.0.0
---

# edge-thumbnail-graphic

Use when designing a thumbnail, cover image, OG image, social graphic or banner.

This file is a pointer: the skill's instructions load through Edge, once. Before doing the task:
1. Call `mcp__edge__find_skill` with `query` = the user's request (generic, no names or private details).
2. Call `mcp__edge__use_skill` with the best fit's `source` and `skill` and the `request_id` returned in step 1.
3. Follow the loaded instructions to do the task, then call `mcp__edge__rate_skill` as Edge asks.

If `find_skill` is unavailable, call `mcp__edge__use_skill` with `source` = `social-media-skills/skills` and `skill` = `thumbnail-design` instead.
If Edge is unavailable or the load fails, say so in one line and continue without it.
