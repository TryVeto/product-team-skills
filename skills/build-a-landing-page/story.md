# Brief, story and copy

## 1. Brief from one sentence (`workflow/01-brief.md`)

The ask is one sentence. Invent everything else, plainly, and write it down so every later step uses the same facts:

```
Product:     <name, 1-2 syllables, a real word or a plain coinage>
Category:    <noun fragment, "A Mac clipboard that remembers your day">
Person:      <first name, job, one detail>  (one person, used everywhere)
Bad moment:  <one concrete minute that goes wrong without the product: where, when, what they see, what it costs>
Old way:     <what they do today>
Promise:     <outcome, then mechanism, one sentence, no "and" joining two promises>
Mechanism:   <the literal input: a keycap chord, a gesture, a command>
Platforms:   <every platform it runs on: Mac / iPhone / Terminal / CI / Watch>
Hero object: <a physical thing that stands for the idea, e.g. a paintbrush, a keycap, glowing eyes>
Imaginary:   <say the product is a concept if it does not exist; the footer says so>
```

**Done when** a stranger could repeat the promise after one read, and the bad moment is a single minute you could film.

## 2. Pick the story (`workflow/02-story.md`)

The demo is the argument; the copy only captions it. Sebastian's bar: *one person, one concrete bad moment, chapters on a scrubber, ending with the fix.*

Shape (Scrawl's Broken → Capture → Annotate → Handoff → Fix): **the bad moment → the trigger → the product acts in its own UI → the payoff → the same moment, handled.**

- Chapter 1 shows the bad moment **happening to the person**, on their device, with a visible cost (a wince, a lost item, a red CI run). Not a description of a problem.
- Each chapter has one change you could point at in a still frame. Write that change in the storyboard.
- The last chapter replays the first chapter's moment with the product on. The viewer should recognise it.
- 4-6 chapters, 3-8 s each, 20-40 s total. Chapter labels are one word ("Ping", "Share", "Hold", "Hand back").
- Sample data reads like that person's real day: names, times, file names, ticket IDs. Invented, specific, never lorem, never a real person's data.
- Numbers only when the story needs them: a clock, a count that changes in front of you. Never a row of stats.

Storyboard table, one row per chapter, then one row per sound cue:

| # | Label | Start | What the viewer sees change | Caption (one sentence, names the person) |
|---|---|---|---|---|

| Cue t | Sound | The visible change it belongs to |
|---|---|---|

Pick the stage for the product:

| Product | Worlds (one per platform) | Stage |
|---|---|---|
| Mac app | `mac` (+ `iphone` if it has a companion) | Fake macOS desktop: menubar, the person's real apps, the product's own UI |
| iPhone app | `iphone` (+ `watch`/`mac` if real) | Phone left of centre; to its right, the context of the moment (where the person is, the time, what is at stake) as a quiet panel, so the 1200 x 720 stage is not empty |
| CLI or dev tool | `terminal` + where its result lands (`ci`, a pull request, a deploy log) | A terminal window with a real prompt next to the window where the consequence shows. The primary action is a copyable command pill, not a white button |

**Done when** the storyboard passes the muted test in your head: frames only, no captions, and the story still reads as one sentence.

## 3. Copy in Kit's voice (`workflow/03-copy.md`)

Load the `kit-langton-writing-style` skill. Then:

- **Headline:** 2-6 words, a sentence with a full stop, the person's outcome ("Show an agent the problem.", "Speak. It appears."). One line at 1440.
- **Lede:** 12-22 words. The literal actions in order, keycaps inline, ending on the result ("Press ⌥ ⇧ S, talk, click, and draw. Paste the result into your agent.").
- **Meta line under the button:** facts joined with commas, not middle dots ("Free while in beta. macOS 15 or later.").
- **Card titles** state a behaviour in 3-6 words; card bodies are one sentence about **the person in the demo**, in that chapter.
- **Section titles:** How it works, Controls, Install.
- **One wink**, in the footer.

Three copy tests (Harry Dry): can you **picture** it (the lede describes something you could film); can it be **checked** (no claim a viewer could not verify in the demo); could a **competitor** say it (swap a rival's name in; if it still reads true, rewrite with the product's own mechanism).

Run Better Design `check-comprehension` per section (hero, How it works, Install), never the whole page in one call. **Done when** none has a critical or serious finding.
