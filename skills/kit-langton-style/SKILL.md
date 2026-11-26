---
name: kit-langton-style
description: Build web pages, product landing pages, product demos, docs sites, essays and UI in Kit Langton's design style (kitlangton.com, Scrawl, Hex, Skulk, Visual Effect). Use when asked for "Kit Langton style", "like Scrawl", "like kitlangton.com", or a dark, demo-first developer-tool page with that level of craft.
---

# Kit Langton style

Kit Langton designs dark, quiet pages where **the product shows itself**. Each page leads with one plain promise, then a demo you can watch or poke, and nothing loud gets in the way. His creed is that design means deciding the **hierarchy** of information (fore, back and off-stage) and then communicating it. A screen where everything carries equal weight is a design that gave up.

Reproduce the style, not the work. Write your own copy, draw your own demo and use your own assets. Never copy his text, code or images.

Measured values, component recipes and sources are in [reference.md](reference.md). Read the section for your mode before you write CSS.

## 1. Pick the mode

| Mode | Use for | Signature |
|---|---|---|
| **Product** | app or tool landing pages, library demos | Near-black #0a0a0b, system sans (SF / Inter / Geist), one huge tight headline, then the product demonstrating itself (see hero shapes below). |
| **Mono** | personal sites, indexes, learning tools, dashboards, docs | Pure #000, Commit Mono for every word, stone greys, tiny tracked uppercase labels, hairline-bordered panels, yellow hover. |
| **Essay** | long-form posts | Serif body at 22/35, justified, in a 624px column. Mono date and read-time row. Painted cover image. Code breaks out wider than the text. |

Pick one mode per page and never mix the families. A product page may borrow one Mono element: monospace in commands and code.

A Product page then needs one of three **hero shapes**. Size the demo to the product:

- **Object hero:** the core interaction is a single gesture, such as holding a key or tapping once. The hero *is* the gesture: a large skeuomorphic object (a keycap, a mascot sitting on a keycap) with "Click to play" under it. Then come the headline and lede, an OS segmented control, and a two-row download table. The whole page fits in one viewport and has no stage, no feature grid and no white pill.
- **Command hero:** the product is a CLI, daemon or library with no GUI of its own. Show a mood object (glowing eyes, a symbol) and the headline. Under the lede, the call to action is **one example command in a copyable mono pill**, syntax-colored with flags dimmed and the string in the accent color. There is no white button and no fake desktop. "How it works" is one wide card holding a single animated line diagram of the mechanism (for example a timeline that drops, waits, rises) with 3 labelled phases under it. The diagram is one 2px accent stroke with a soft glow and a few faint tick dots. It has no axes, counters, logs or legends, and the card stays mostly empty dark space. Then come a reference table (subcommands or triggers) and Install. The content column is narrow, about 660px.
- **Stage hero:** the product is a GUI workflow across apps (capture, annotate, hand off). Use headline, pill CTA, then the stage, then the sections below. This is the only shape that gets a fake desktop.

**Done when:** you can name the mode and the one thing the page must make someone believe or do.

## 2. Write the copy first

- **Product headline:** 2-5 words, a declarative sentence ending in a full stop. Lead with a verb or a cause and its effect. Say the user's outcome, not the feature. By default it is **one line in one color**: "Do X." or "X. Y happens." A dimmed second line is the exception. Use it only when a cause-and-effect pair cannot fit on one line at the hero size.
- **Lede:** one sentence of 12-20 words, at most about 75 characters per line so it sets on 1-2 lines. It says exactly how it works (key press, action, result). Put shortcuts inside it as keycaps.
- **Section titles:** "How it works", "Controls", "Install". Plain nouns, no taglines.
- **Feature cards:** a 3-6 word title stating a mechanism ("Frames only when something happens" style), then one sentence of concrete behavior.
- **Mono/Essay voice:** first person, deadpan, self-mocking, ornate vocabulary used for comic effect. One sly joke per section at most. Keep this voice off product pages.
- Kill every adjective that sells (powerful, seamless, blazing, revolutionary). Use numbers and nouns instead.

**Done when:** every heading reads as a plain claim, and a stranger could repeat what the product does after the lede alone.

## 3. Build the layout

- **Product:** 58px nav bar. The hero is centered, with a free-floating 3D object of 80-190px above the headline: a rendered brush, a glossy face, glowing eyes. Draw it with layered CSS/SVG gradients and a soft glow. It is not an app icon in a rounded-square tile. The stage starts 40-80px below the button and runs wide (1200px max, about 83% of a 1440 viewport). Later sections live in a 1080px column and are separated by 1px `rgba(255,255,255,.08)` top borders with 56px padding. Each section title is left-aligned at 22px/600.
- **Mono index (personal sites, portfolios):** **fixed 512px columns** that each scroll vertically on their own. The row of columns is wider than the viewport and scrolls sideways, so at 1440 the third column is cut off at the right edge. That cut is intentional; never squeeze the columns to fit. Columns are separated by a 1px #292524 rule, with 48px padding.
  - Column 1 opens with a marquee strip clipped to the column (edges fade out with a mask), then a full-column photo with no radius. Then the INTRO label, then prose.
  - Groups are divided by the wavy rule.
  - Video and media lists show one item per row: a full-column-width 16:9 thumbnail with the view count overlaid at the bottom left, the title under it, and the date under that. Never use a thumbnail grid.
  - There is no page header, no name banner and no full-width bar.
- **Mono tool (lessons, courses, visualizers, docs):** one centered stack of hairline panels, 750-960px wide, with shared 1px borders and 0 radius. In order: a header row of bordered control cells, a marquee row, a keyboard-legend row, then lesson panels. Each lesson panel holds a prose cell, a dot-grid stage with the animated subject, and a caption with code chips. The recipe is in reference.md under "Tool layout".
- In both Mono layouts, small uppercase labels head the groups and lists do the rest. Rows have a title line plus a muted description line, with a right-aligned chip or count.
- **Essay:** 624px column. Code blocks and figures break out to about 900px.
- Lists beat tables, and hierarchy beats grids: no spreadsheet dumps.

**Done when:** at 1440 the first viewport shows what its shape calls for. A stage hero shows the headline, the button and the top of the stage. An object hero shows the whole page. A command hero shows the headline, the command pill and the top of the diagram card. A Mono index shows two full columns and a third cut off at the right edge.

## 4. Build the demo (stage hero only; object and command heroes use their own smaller demo)

Build the stage in HTML and CSS, never as a video or a static screenshot. It is a convincing miniature of the user's real world, such as a fake macOS desktop holding a fake app with realistic data. Tell the demo as a story in 4-6 named **beats**: broken, then act, then mark, then hand off, then fixed. Give it a chaptered progress bar, play/replay controls and an end card. It should autoplay quietly. Sound, if any, is opt-in through a frosted "Play with sound" pill. The recipe and timings are in reference.md under "Stage".

**Done when:** a viewer who never reads a word understands the product from the stage alone, and the story completes and offers replay.

## 5. Apply motion and interaction

Motion is small and springy and explains state. Nothing decorates. Entrances use opacity plus a 2-4px rise, or scale from .96 to 1, over 180-320ms with `cubic-bezier(.22,1,.36,1)`. Toggles and pills use a slight overshoot, `cubic-bezier(.22,1.35,.36,1)`. Hovers change color or background in 150ms. Interruptible, retargetable animations beat fixed timelines. Respect `prefers-reduced-motion`. In Mono mode, a slow marquee (about 100px/s) and a pause-animations control are on-brand.

**Done when:** every animation answers "what changed?", and nothing loops forever except an intentional marquee or a "live" pulse.

## 6. Check before you hand it over

Render at 1440 x 900 and compare against these:

- Background is #000-#0a0a0b. Text is a warm or neutral off-white (#e7e5e4 / #f4f4f5 / #ededed), never pure #fff for body text.
- There is exactly one bright, filled control on the page fold. For a stage hero it is a white pill with black text. For an object hero it is the white square download button in the table. A command hero has none: the command pill is the action.
- Muted text is about #8e8e93 (Product) or stone-500 #78716c (Mono). There are at most 3 text tones.
- Accent color is used for meaning only: red ink for annotation, green for live or healthy, yellow for hover in Mono.
- Borders are hairlines, not heavy outlines. Cards use a 1px inset ring plus a top highlight, not a border plus a drop shadow.
- No gradients on text, no glassmorphism except the play pill, no emoji icons on product pages, no stock illustration.
- Keycaps, code and commands are real monospace and copyable.
- A stage-hero page has an Install section with a copy button, and it includes an agent-facing line (skill install or llms.txt) when the product touches coding agents.

**Done when:** every item above passes on the rendered page, not in the source.
Motion: read motion.md for measured timings, easings and demo playback.
