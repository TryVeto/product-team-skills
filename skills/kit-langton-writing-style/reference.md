# Reference: rules, evidence and measurements

Every rule below cites the page it came from. The corpus was read on 2026-11-26. Three pieces are held out of this file for the skill's eval and must stay out: the Hex landing hero, the Module of the Week Cluster Part 2-5 summaries, and the 2password README intro (eval log: `/Users/seb/.buzz/RESEARCH/KIT_LANGTON_WRITING_EVAL.md`).

## Sources

| Key | Source |
|---|---|
| scrawl | scrawl.kitlangton.com, and github.com/kitlangton/scrawl README |
| skulk | skulk.kitlangton.com, and github.com/kitlangton/skulk README |
| kit | kitlangton.com home page |
| spare | kitlangton.com, "Spare Thoughts on App Design" (2025-01-13) |
| ovoid | kitlangton.com, "The Ovoid Conglomerate" (2025-01-13) |
| layers | kitlangton.com, "Effect and the Near Inexpressible Majesty of Layers" (2026-01-29) |
| inst | effect.institute (meta description and the feedback wall) |
| skills | github.com/kitlangton/skills README |
| ghui | github.com/kitlangton/ghui README |
| motw | effect.website/module-of-the-week (hub and list) |
| http | effect.website/blog/module-of-the-week/http-api |
| pq | effect.website/blog/module-of-the-week/persisted-queue |
| delivery | effect.website/blog/module-of-the-week/cluster-delivery (body only; its summary is held out) |
| e4 | effect.website/blog/releases/effect/40 |
| ui | ui.effect.website article (local copy: `/Users/seb/.buzz/RESEARCH/taste-refs/effect-ui-article/article.md`) |

## Measurements

| Corpus | Sentences | Mean words | Median | Share at 8 words or fewer | Share at 25 or more |
|---|---|---|---|---|---|
| Kit landing pages and README openers (scrawl, skulk, skills, kit) | 22 | 8.7 | 7.5 | 59% | 0% |
| Module of the Week one-line summaries (motw, not held out) | 7 | 18 | 20 | 14% | 14% |
| Effect UI article prose, code removed (ui) | 159 | 15.6 | 14 | n/a | n/a |
| For contrast: tryveto.com home (2026-11-26) | 14 | 17.1 | 12 | 36% | 21% |
| For contrast: Veto guide "Late wire instruction changes" | 126 | 17.7 | 12 | 32% | 13% |

Takeaway: Kit's landing copy runs about half the sentence length of Veto's current site, and never crosses 25 words. The Effect summaries run longer because each one tells a two-beat story in a single sentence.

## Rules with evidence

### R1. Headline: 2-6 words, a whole sentence, a period

- "Show an agent the problem." [scrawl]
- "Your agent sleeps. The event wakes it." [skulk]
- "The lesser-known parts of Effect. By Maxwell Brown." [motw]
- "Effect 4.0" as the title, with the subtitle "Rebuilt from the ground up, with a dependency-free core and long-term support" [e4]

Check: count the words, find the verb, find the period. Two shapes only: imperative, or cause then effect.

### R2. The lede lists literal actions, then the result

- "Press ⌥⇧ S, talk, click, and draw. Paste the result into your agent." [scrawl] 12 words, 4 actions, 1 result.
- "An OpenCode agent schedules a wake‑up and ends its turn. A small daemon watches for the event, then queues one message back into the session." [skulk] 25 words.

Check: could a reader do it from the lede alone?

### R2b. The category line is a noun fragment

- "A GitHub TUI", "A friendly newtype library for Scala 3", "Effect library visualizer", "Prescriptive guide for idiomatic Effect" [kit project list]
- "Terminal UI for keeping up with your open GitHub pull requests across repositories." [ghui]
- "Strange, semi-interactive lessons for learning Effect." [inst]
- "Needs Bun and OpenCode. Or build it from source." [skulk] Requirements as a fragment.
- README code blocks carry one-line trailing or leading comments ("# Wait for a GitHub Actions workflow run (or PR checks, or an npm publish)") instead of prose between blocks [skulk README].

### R2c. Summaries end on the payoff

In [motw] entries, the second beat ends the sentence: "...past the typed client, the schemas, the handler, the middleware, and the docs." Nothing is appended after it. The first beat uses a modest verb ("describe", "look at"); the second does the work.

### R3. Feature titles state a behavior; bodies give the triggers

- "Frames only when something happens" / "Scrawl takes a frame when you draw, click, say "look" or "now", or the screen changes." [scrawl]
- "Each frame keeps its words" / "Your speech is transcribed on your computer, and each sentence goes with the frame it was about." [scrawl]
- "Cropped to where you worked" [scrawl]

Check: the title has a verb or a condition, not a benefit word.

### R4. Steps get one-word labels with rhythm

- "Watch. The agent runs skulk and ends its turn. Wait. The daemon checks for the event. The session uses no tokens. Wake. One message lands in the session with the result." [skulk]
- Scrawl's demo chapters: "Broken, Capture, Annotate, Handoff, Fix." [scrawl]

### R5. The one-line summary tells a tiny story with a wink

Shape: "We [verb] X, then [verb] Y", present tense, first person plural.

- "We describe an HTTP API once with HttpApi, then try to sneak a pineapple pizza past the typed client, the schemas, the handler, the middleware, and the docs." [motw] The joke is the running example of the post (a chef who refuses pineapple), and the list after "past" is the real feature list.
- "The first in a series on Effect Cluster. We look at the actor model and how a cluster is laid out." [motw] A plain entry with no wink is allowed.
- "Learn how RcMap uses reference counting to share scoped resources by key across consumers, with automatic cleanup, idle time to live, and capacity limits." [motw] The "Learn how" variant names the mechanism, then the features.
- Hub line: "Each module starts as a blog post, gets walked through live at Effect Office Hours, and ends up as a standalone video." [motw] A life story in one sentence with three verbs.

Check: one sentence, 15-28 words, two beats joined by "then", and any joke is a concrete thing from the piece.

### R6. Plain, physical verbs

press, talk, click, draw, paste [scrawl]; watch, wait, wake, lands [skulk]; describe, sneak, look, use, follow, stop [motw]; cook, remember [http].

Not found anywhere in the corpus: leverage, empower, unlock, streamline, revolutionize, seamless.

### R7. You and we; I only for a person

- "Your speech is transcribed on your computer." [scrawl]
- "We rebuilt Effect from the ground up." [e4]
- "Here's some skills I use." [skills]; "I am Kit Langton and this is my website." [kit]

### R8. Numbers and nouns over adjectives

- "Version 0.3.14 · Apple silicon · macOS 15 or later" [scrawl]
- "Smaller bundle: 5×", "Less memory per fiber: 86%", "157.5 MB" to "21.8 MB" [e4]
- "Bug fixes until September 2029, or one year after 5.0 ships, whichever is later" [e4]
- "Page drops from 62 lines to 34" [ui]

The one superlative in e4 ("the most ambitious release we've ever shipped") is followed at once by three measured numbers.

### R9. Limits stated flatly

- "The Windows build is a preview and isn't signed yet, so Windows may say "Windows protected your PC": click More info, then Run anyway." [scrawl README]
- "Effect UI isn't on npm yet." "Effect UI doesn't have everything Foldkit 0.x has yet." [ui]
- "Linux: Soon" [scrawl]
- "The session uses no tokens." [skulk]

### R10. The wink: deadpan, specific, true, rationed

- "Thank you for your attention to this matter." as the last line of a major release post [e4]
- "Here's some skills I use. Maybe you'll find them useful. Maybe not. Goodbye." [skills]
- "Then, last Tuesday, somebody (definitely not me) added "pineapple" to the list." [http]
- "To be fair, the rest of us have been ignoring Sebastian for years, so he probably won't notice." [delivery]
- "Nobody on LinkedIn has ever used zero words when six paragraphs would do." [pq]
- "Strange, semi-interactive lessons for learning Effect." [inst]; the site shows reader feedback verbatim, including "This website doesn't suck." [inst]

Budget measured: product landing pages carry zero or one wink (scrawl has none; skulk has none). Module of the Week articles carry about one per section. A wink never sits in a step that tells you what to do.

### R11. Short punchline paragraphs add an event

- "So he made it. / He hasn't been the same since." [http]
- "That worked for months." [http]
- "This week we're going to fix that." [delivery]

Each adds a fact or turn in the story. A short line that only restates the point is a humanizer closer; cut it.

### R12. Ask the reader's question, then answer it

- "Couldn't the app and the server share a TypeScript type? They could, and it'd catch some of this. But types only exist while you're writing code." [http]
- "Migrating? Start with the migration guide. Hand it to your coding agent, and it should do most of the work on its own." [e4]
- "You ask: So have the sender ack the ack?" [delivery]

### R13. Tell the reader what they will know

- "By the end of this post, you'll know: 1. How to define your API's protocol with HttpApi 2. How to derive a server and a client from the protocol 3. How handlers, services, and middleware fit together" [http]

### R14. Plain headings

How it works, Controls, Install, Triggers [scrawl, skulk]; The Tuesday incident, The post-mortem, Protocol first [http]; One ecosystem, zero dependencies; Long-term support; What's next; Over to you [e4]; Terms; What stays the same; What happens next [ui].

### R15. Define words before using them; bold the thesis of each section

- A "Terms" section of three one-line definitions before any explanation [ui]
- "**A Component is an Elm Architecture program of its own, and you build an app by composing Components.**" [ui]
- Before/after as numbered steps: 8 steps in the old way, 3 in the new [ui]

### R16. Close by handing over the next action, then thanks

- "Over to you. Migrating? Start with the migration guide." [e4]
- "Thank you to everyone building with Foldkit 0.x. What you've made with it, and what you've told us along the way, is what Effect UI is built on." [ui]

### R17. What never appears on a product page

Across scrawl, skulk, motw, e4 and ui there are no exclamation points in the copy, no "learn more" or "click here" links, no selling adjectives (powerful, seamless, blazing, revolutionary), no stacked benefit triads, and no emoji on product pages. Emoji appear only in Kit's personal essays as a sign-off ("To obsess is human 🤠👍" [spare]) and in the This Week in Effect digest, which is a different register.

## Kit's essay register (personal pages only)

Kit's essays use ornate words for comedy ("frenetic ovoid conglomerate" [ovoid], "Near Inexpressible Majesty" [layers]), long winding sentences, and plain short openers that undercut them ("Programming is a bad time." [ovoid]; "I have written a lot of code." [kit]). Keep this register off product pages, off Veto's site and away from escrow officers. Borrow only the short plain opener.

## Mechanics: how this skill and Veto's writing-style note combine

| Topic | This skill alone | Veto writing-style note | Rule for Veto copy |
|---|---|---|---|
| Headline period | Yes, always | Fine in marketing only | Period on marketing headlines. No period on UI headings, buttons, links |
| Capitalization | Kit uses Title Case in some post titles | Sentence case everywhere | Sentence case |
| Oxford comma | Used ("talk, click, and draw") | Required | Use it |
| Exclamation points | None | None in running text | None |
| Em dash | Rare | Rare, no spaces | Rare, no spaces |
| Emoji | Essays only | Sparingly in emails and announcements | None on the website, help or guides |
| Job titles | Not addressed | Capitalize: Escrow Officer, Title Officer | Capitalize |
| Times | Not addressed | 9 AM, 9:30 AM to 2 PM PT | Follow the note |
| Product names | Name as subject ("Scrawl takes a frame") | Veto, Palomar, Pal are names, never verbs | Name as subject, never as a verb |
| "&" and "+" | Not used | Write "and" | Write "and" |
| Contrast ("not X but Y") | Used rarely ("an upgrade, not a rewrite" [ui]) | Not addressed; humanizer flags it | Only when the reader really holds the wrong belief |
| Wit | One wink per page or section | On occasion, marketing only, not core flows | One wink per marketing page or article section; none in product flows, help, legal or safety steps |
