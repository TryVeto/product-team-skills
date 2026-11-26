# Ship a feature

The way we shipped on 2026-11-26. One Fable agent per page, one section at a time, and nothing reaches Sebastian below the bar.

## 1. Think
Pages: Hypotheses · Goals · Spec · Milestones (Wonder, "Big Bear - Product")
- One Fable agent per page. Each adds a review artboard, labels guesses as proposals, and ends with its open decisions.
- Read Start Here first. Its "Decided" card wins. Today that means v1 is inbox only, with no wire hold.
- Sebastian reviews all four together before Research starts.

## 2. Research
Pages: Inspiration · Walkthroughs · References · Examples
- Before asking for or adding a reference, check the gallery (REFERENCES_INDEX.json / veto-refs). When Sebastian sends one already there, reply with its gallery card instead of re-filing.
- Prior art first. Use `/find-the-best <category>`: the person, the article, the product, the repo, and the library to start from.
- Lock the reference ("the Kit of X"). Ours: Kit Langton for landing pages (`/growth-design-kit-langton`), Tatem for the Palomar inbox layout, Rauno Freiberg for product interaction craft (`/product-design-rauno-freiberg`), Tapbots (Ivory) for native product craft.
- Product refs go in Big Bear. Landing-page refs are growth, so they go elsewhere.
- Share one example file (18 Alder Lane) so every page uses the same dates.

## 3. Design
Pages: States · Flows
- Run the [product design loop](product-design.md) ([YAML](product-design.yaml)): maker makes, evaluators judge, repeat until the rule check passes and the chills check scores 9 or higher, or 5 rounds run out and Sebastian gets the best version.
- Duplicate artboards into a new row and never edit the originals.
- Draw the hard states too: empty, loading, error, and nothing at risk.

## 4. Micro-interactions
Pages: Motion · Interaction · Style · Typography · Iconography · Gradients
- Every gesture also has a visible button. Write specs as numbers: duration, spring, and sound cue.
- Use `/product-design-rauno-freiberg` for motion and interaction craft. It does not change Tatem's layout.

## 5. Present: make it work
- Bach builds from Wonder (Wonder is the source of truth), signs and notarizes the build, and installs it to `~/Applications`, keeping the old copy.
- Copland runs the design check and Haydn runs QA on the installed app. Bernstein checks it on disk before telling Sebastian.
- Sebastian sees an HTML page or the installed app, never a markdown file.

## Rules that held
- Show results, not kickoffs. Every update ends with "Dropped threads".
- Plain words, with no AI flourish.
- No spending unless Sebastian sees the confirmation screen and says yes.
- Front-load usage, because the usage pacer is watching.
