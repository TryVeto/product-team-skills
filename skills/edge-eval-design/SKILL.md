---
name: edge-eval-design
description: "Use when designing an eval or benchmark for an LLM, agent or RAG system: test set, rubric, graders, metrics."
version: 1.0.0
author: community
tags:
  - ai
  - evaluation
  - llm
  - benchmarking
  - safety
license: MIT
keywords:
  - evaluation framework
  - LLM eval
  - test suite
  - rubric
  - eval
  - designer
  - eval designer
---

# edge-eval-design

Use when designing an eval or benchmark for an LLM, agent or RAG system: test set, rubric, graders, metrics.

This file is a pointer: the skill's instructions load through Edge, once. Before doing the task:
1. Call `mcp__edge__find_skill` with `query` = the user's request (generic, no names or private details).
2. Call `mcp__edge__use_skill` with the best fit's `source` and `skill` and the `request_id` returned in step 1.
3. Follow the loaded instructions to do the task, then call `mcp__edge__rate_skill` as Edge asks.

If `find_skill` is unavailable, call `mcp__edge__use_skill` with `source` = `nickcrew/claude-cortex` and `skill` = `eval-designer` instead.
If Edge is unavailable or the load fails, say so in one line and continue without it.
