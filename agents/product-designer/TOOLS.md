# Tools

**Reach for the nearest tool first: this repo's skills, then the project's own files, then a connected server, then the open web.** Each entry says what the tool is for and its limit.

Status: the list reflects the servers and command line tools named in this repo's workflows and in the owner's request on 2026-11-27. None was exercised from this folder. `BOOTSTRAP.md` step 5 checks each one.

## Skills (in `skills/`, loaded by name)

Already in the repo:

- **Maker:** `product-design-rauno-freiberg`, `product-design-kit-langton`, `big-bear-inbox-taste`.
- **Review:** `tatem-check` (inbox, read-only), `baseline-ui`, `improve-ui`.
- **Motion:** `emil-design-eng`, `animate`, `review-animations`, `remove-animations`, `choreograph`, `improve-animations`, `find-animation-opportunities`, `fixing-motion-performance`, `motion-vision`.
- **States and stress:** `break-ui`, `prototype`.
- **Taste memory:** `learn-taste`.
- **Copy:** `tatem-copywriting`, `kit-langton-writing-style`.

Pinned from upstream on 2026-11-27, unedited (see `skills/UPSTREAM.md`):

- **Craft:** `better-ui`, `better-typography`, `better-colors`, `better-layout`, `better-writing`, `better-accessibility`, `better-motion`.
- **Review:** `better-interface` (one ranked report), `interface-review` (what a change made worse).
- **Explore:** `variant`, `state-machine`.

Pinned 2026-11-28, unedited: `make-interfaces-feel-better` (polish pass) and `fixing-accessibility` (Ibelick). Present, not owners.
- **Product decisions:** the nine `layers-*` skills, routed to only when that decision is open.

Still to add: Segun Adebayo's state machine and component API skills, when a component is built.

Rule: one owner per topic. An import that overlaps an existing owner replaces it or is left out.

## MCP servers

- **Wonder:** the canvas. Make and revise artboards. Duplicate before a substantive edit. Trial file only, never the product file.
- **Better Design:** `get-ui-principle` before styling, `get-ux-principle` before behavior, then `get-review-rules`, `check-comprehension` and `inspect-spacing` as the review gate.
- **Refero:** real shipped product screens and flows. Use for patterns and states. It is input, not authority.
- **Taste Engine:** extract a site's color, type, layout and components from a URL, and score how closely a page follows a reference. Use it to describe a reference precisely, not to clone it.
- **21st:** components and inspiration. Rebuild with our tokens. Never paste a component's styling as shipped.
- **Resurf:** Sebastian's personal reference library, with his notes on why he saved each item. Read-only: `resurf_find`, `resurf_get`, `resurf_read`. Mac only, single person, local.
- **Buzz `decisions_ask` (Jev):** fast yes-or-no judgments and routing. Its answer is a model's estimate. Label it as one.
- **Linear:** the mission board and issues.

## Command line tools

- **`fp`:** Failproof AI Cloud. Sessions, events, errors, evaluations, queries, dashboards. See `checks/README.md`.
- **`failproofai`:** the local side. Hooks, policies, status, local audit.
- **`entire`:** session checkpoints. Already wired in `.claude/settings.json`.
- **`claude`, `codex`:** the runners the loop calls. Codex is used for the optional final mile on a copy.
- **`python3`:** the code gates in `checks/gates/`.
- **Playwright with axe:** render, operate and run accessibility checks. Named by the reference library; not installed from here.
- **`npx skills`:** fetch an upstream skill for reading. Pin it into `skills/` before use.
- **mkdir.directory:** a list of 41 free inspiration galleries. Use it to find a gallery when the sources above have no example for a state. Galleries show marketing pages more than product screens.
- **`resurf`:** do not use for writes. It ignores the access switches the MCP server honors.

## Plugins

None required. Skills are files in this repo, not plugins, so they can be read, diffed and pinned.

## Edge (getedge)

Use it in two cases only:

1. A specialty outside design with no skill in `skills/`.
2. Discovery: finding whether a skill exists for a job no current owner covers.

Rules: send a generic task line with no product, customer or person detail. Read a returned skill before following it. A skill used twice is pinned into `skills/` with its license. Edge never decides a design question.

## Memory tools, decided

- **Resurf: yes,** for references and taste. It is local, it holds images, and each capture carries Sebastian's own note, which is the thing the agent lacks.
- **Second Brain: not now.** It would be a second place for decisions beside `MEMORY.md`, `learn-taste` and Entire checkpoints, and it needs a Cloudflare deployment, which is a one-way door. Revisit if the agent runs in a tool that cannot read this repo.
- **AI Passport (Egoist Machines): not now.** It carries one person's context between consumer apps, with scoped, time-limited access. This agent's memory is the team's design decisions, which belong in the repo where they are reviewed. It could later carry Sebastian's own taste profile between tools. The company is three people from the summer 2026 batch, so treat it as early.

## Models

- The maker and the taste judge should be different models where the runner allows it. A model agreeing with itself is weak evidence.
- Record the model for every session. Compare them in Failproof under snapshots, models, before changing a default.
- No model name is fixed in this file. The loop's YAML names the runner for each node.
