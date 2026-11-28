# reanimate: use its measuring, not its cloning

**Source:** github.com/NiazMorshed2007/reanimate (MIT, about 2,700 stars, active today). A Claude Code skill that films an animation, writes a timing spec, rebuilds it, films the copy and compares the two until they match.

**Verdict:** strong engineering, wrong default job for us. Palomar's motion is meant to be minimal (SOUL refuses motion the user has to wait through), and cloning other companies' animations is "novelty where a known pattern does the job" plus a rights question.

**What is worth taking:** `capture.ts`, `compare.ts` and `easing.ts` as a Tester motion gate. Film our prototype and check that each transition matches our own written spec (duration, easing, no layout shift). That turns "motion specs are numbers" in ship-a-feature into something measured.

**Blocked on:** open conflict 3 in MEMORY.md (no motion owner). Without a written motion spec there is nothing to measure against.

**Not taking:** the clone workflow, the WebGL tracing, the example site.
