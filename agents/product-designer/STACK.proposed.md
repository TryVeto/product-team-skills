# Proposed changes to STACK.md

**Status: proposal, 2026-11-28. Sebastian accepts, changes or declines.**

## 1. Adopt Effect UI now, for interactive prototypes and new stateful screens

Sebastian, 2026-11-28, on Effect UI staying on the watch list: "why not now? i want to use it as soon as we can."

**What changed since the watch-list line.** On 2026-11-28 Effect UI (`Effect-TS/ui`) is a public preview. It is not on npm, but every commit to `main` is published as a snapshot on pkg.pr.new. A spike in the agent's sandbox installed `effect`, `@effect/ui` and `@effect/ui-kit` from those snapshots in 3 seconds. The package ships its own `AGENTS.md`, `ai-docs/`, and a testing kit (`Scene`, `Story`, `Play`, `Ssr`).

**Why it fits the house.** Each component is an Elm-style program: a Model in `Schema`, Messages, and an update that returns the next state and its commands. That makes "every state is designed" (`SOUL.md` belief 8) a type, not a habit. Each state of a screen can be a `Story`, and the render gate can run on server-rendered states with no hand-written HTML.

**The risk, stated plainly.** It is days old, and its version reads `0.0.0`. It is not React, so shadcn and most of the React ecosystem do not apply, and our tokens and Tailwind classes have to be carried over by hand. A snapshot can change under us.

**Proposed wording for STACK.md:**

- **Interface:** React for the shipped product. Effect UI for interactive prototypes and for new stateful screens, starting with the Palomar calendar. Pin each Effect UI snapshot by commit, never `@main`, and record the commit beside the prototype.
- Remove Effect UI from "On the watch list".

**First use.** Calendar round 3: the quick-create event and reminder flow as one Effect UI component, with each state as a `Story`, rendered through `Ssr` into `states/*.html` so the existing gates run unchanged.

**What would make us reverse it.** A snapshot that breaks the build twice in one week, or a state we cannot express without escaping to imperative DOM code.
