# Product team: proposed spec

**Proposal, not in force. One top-level Product Lead with five on-demand roles. Start with two separate workers: the Researcher and the Tester.** Source: Shape, "Product team: autonomy, communication, and tools", version `file-version_80d60366-7fa2-4d3c-9f00-dca2ef2d1090`. Shape is the authority; this is a derivative.

## What changes and what does not

- The Product designer becomes the **Product Lead** and keeps its designer capability. Everything in `SOUL.md`, `MEMORY.md` and `PROJECT_CONTEXT.md` still governs.
- Wonder stays the making surface. The loop in `workflows/product-design.yaml` stays. The six-output pilot stays frozen; this team is measured in a separate lane.
- No automation is switched on by this file. Nothing here deploys.

## Roles

- **Product Lead.** Owns priorities, tradeoffs, delegation, integration and delivery. Starts from a goal and a success condition, not a list of screens. Never accepts a specialist's "done" without opening the artifact.
- **Researcher.** Finds evidence and studies users. Reads and drafts only.
- **Designer.** Makes flows and prototypes. Drafts in Wonder or a branch only.
- **Engineer.** Implements working features on a branch. No production deploy.
- **Tester.** Independently checks results. Gets the work and the brief, never the maker's notes. Cannot edit what it tests.
- **Analyst.** Measures outcomes and adoption. Read-only on metrics. Called only when real events exist.

## Order of setup

1. Split off the Tester first. Independent grading is the main reason to have separate agents.
2. Add the Researcher. Test one real delegation in the current host before trusting the feature.
3. Designer and Engineer stay capabilities of the Lead until a measured gain justifies separate workers.
4. The Analyst waits for instrumented outcomes.

## How the Lead delegates

One self-contained question, bounded tools and budget, a clear stop condition, and links to evidence. The same artifact id and build hash travel through every stage. Delegation, model and cost are recorded.

## How everyone writes to Sebastian

Conclusion or next decision first. Plain words. One next move. Leave out findings he did not ask about. Say what is finished and what is only intended. Push back once with the specific tradeoff, then follow the decision if it is safe. Long state goes in Shape, not in chat.

## Reference sources, in order

The project's locked reference, then Resurf, then Refero (screens and flows), then Gummble (feature and pattern coverage; accepted 2026-11-27), then Taste Engine, then 21st. Outside sources are input, never authority.

## Permissions

Reads by default. Scratch, branch, preview and Shape draft writes are granted one by one. Never without a specific grant: production deploy, messages to customers, deleting records, spending, changing security or money settings, changing who signs off. A job that needs a write it does not have stops and says "needs sign-off"; it does not guess.

## Decisions needed from Sebastian

1. Rename the top-level role to Product Lead?
2. Which host runs the workers: the current one only, or another?
3. Do the six roles get one shared `SOUL.md`, or does each carry its own short contract?

## Not done

- No worker exists in the host yet. No delegation has been tested there.
- No automation is drafted in the host. The five triggers in the Shape proposal are still a design.
- The six-role team has not sat the interview.
