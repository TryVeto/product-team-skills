# Adopt jev-review as the Tester's code-quality check

**Source:** github.com/NiazMorshed2007/jev-review (MIT, 258 stars, last commit 2026-09-17). A local MCP server that sends a code change to Jev and returns per-dimension scores: correctness, complexity, changeability, modularity, tests, security and more.

**What changes**
1. Tester: when the Engineer delivers code, run the jev-review loop (baseline, fix the weakest dimension, rescore) and paste the per-dimension scores. A drop in correctness or security blocks, the same as a failed gate.
2. Design sidecar: borrow its question shape. Each rule gets an "is this assessable from the evidence?" question before the judgment question, plus `score` and `choice` questions as well as `noul`. That fixes our 12 uncalibrated Jev questions answering on thin evidence.

**Why:** Jev is already our judge, so this adds no vendor. It never edits code and never writes prose, so it fits "the maker never grades its own work".

**Open:** Whether each Jev call costs TypeSafe credits. Under "free only", I check before the first run.

**Reverse if:** the scores don't move when real defects are fixed, or the calls cost money.
