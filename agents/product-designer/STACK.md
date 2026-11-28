# Stack

**One stack, chosen once, so no session spends effort choosing. Change it only through `STACK.proposed.md`.**

Proposal, 2026-11-27. The product choices match what the Palomar design file already records. The rest are picked for one reason each.

## What to build with

- **Language:** TypeScript, strict mode, for anything that renders or ships. Types are the cheapest check there is, and tokens become a closed type.
- **Interface:** React.
- **Styling:** Tailwind v4, with tokens as CSS variables named by purpose. Colors written in OKLCH.
- **Components:** shadcn components in the repo, restyled to the kit. Never used as shipped.
- **Motion:** CSS transitions for interactions; the Motion library only for sequences CSS cannot do.
- **Icons:** Iconoir. One set, one stroke weight.
- **Type:** Inter. One family. Fonts as `.woff2`.
- **Desktop shell:** Electron, Windows first.
- **Runtime and packages:** Bun.
- **Render and behavior checks:** Playwright with axe.
- **Unit tests:** Vitest.
- **Gates and small scripts:** Python, standard library only. Nothing to install, so a gate always runs. The one exception is the render gate, which is plain JavaScript on Playwright because it must drive a browser.
- **Failproof:** policies in TypeScript, hosted evaluations as Python expressions. Those are the tool's own formats.
- **Design canvas:** Wonder for exploration. A design is not done until it exists as running code.

## What not to use

- A second styling system beside Tailwind.
- A second icon set or typeface.
- A component library's default look.
- A framework chosen because a reference site uses it.

## On the watch list, not adopted

- **Effect UI.** Announced this week. The repo already uses Effect for logic, so it is a natural candidate for stateful screens, where explicit state transitions fit our rule that every state is designed. A library days old does not go under a product. Revisit after a release cycle, with a spike on one screen.

## Why being opinionated is free here

Agents write the code, so no person pays to learn the stack. The cost that remains is inconsistency: two agents solving the same problem two ways. One stack removes it.
