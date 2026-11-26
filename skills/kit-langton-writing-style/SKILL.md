---
name: kit-langton-writing-style
description: Write or rewrite copy in the plain, short, dry-witted voice of Kit Langton's product pages and the Effect website (Module of the Week, Effect 4.0). Use for headlines, ledes, feature cards, one-line summaries, READMEs, help articles and guides, and for Veto copy aimed at escrow officers. Triggers include "Kit Langton writing", "Effect site voice", "Module of the Week style", or "rewrite this in that voice".
---

# Kit Langton writing style

The voice: say what happens, in the order it happens, in short sentences, with one dry joke that is also true. Kit Langton's product pages (Scrawl, Skulk) and the Effect site (Module of the Week, the Effect 4.0 post) share it. The reader is busy and smart, so the copy hands them the mechanism and gets out of the way.

Every rule here has a cited example in [reference.md](reference.md). Before/after pairs, including five for escrow officers, are in [examples.md](examples.md). Read examples.md before your first draft.

## How this combines with Veto's writing style

For anything Veto publishes, three documents apply, in this order:

1. **Veto's "writing-style" note** (`/Users/seb/.buzz/GUIDES/WRITING_STYLE.md`, Buzz note `writing-style`) owns mechanics: sentence case, Oxford comma, no exclamation points, rare em dashes, AM/PM format, capitalized job titles (Escrow Officer), Veto, Palomar and Pal never used as verbs, "and" instead of "&". When this skill and the note disagree on a mechanic, the note wins.
2. **This skill** owns voice and shape: headline form, lede form, sentence length, verbs, the wink, what to cut.
3. **The `humanizer` skill** is the last pass for AI tells.

They agree on the big things: direct, informative, human, wit on occasion, professional always. The note's "a period on a short marketing phrase is fine in marketing only" is exactly where Kit's period-ended headlines live. Product UI headings, buttons and links take no period.

## Step 1. Find the one thing

Write one sentence: what does the reader do, and what happens? "Press a key, talk, and the result lands in your agent." If you cannot write it, you do not know the product well enough to write the copy. Collect the real nouns, numbers, names and limits from the source before you write. You never invent a fact.

**Done when:** you have the one sentence and a list of every fact, number and commitment in the source.

## Step 2. Draft by piece type

- **Headline.** 2-6 words, a full sentence, ending in a period (marketing only). Either an imperative ("Show an agent the problem.") or a cause and its effect in two short sentences ("Your agent sleeps. The event wakes it."). The subject is the reader or the reader's thing. No adjectives.
- **Category line.** Before or instead of a sentence, say what the thing is in a noun fragment of 3-8 words, often "[known thing] for [who]": "A GitHub TUI", "Strange, semi-interactive lessons for learning Effect.", "Terminal UI for keeping up with your open GitHub pull requests across repositories." Use it as the README promise or the first beat of a lede.
- **Lede.** One or two sentences, 12-25 words in total. List the literal actions in order, joined by commas, and end on the result: "Press ⌥⇧ S, talk, click, and draw. Paste the result into your agent." End on the shortest concrete phrase for the result, in the reader's own words ("say what you mean" beats "dictate your text").
- **Feature card.** A 3-6 word title that states a behavior ("Frames only when something happens"), then one sentence with the concrete triggers.
- **Steps.** One-word labels that rhyme in sound or rhythm (Watch, Wait, Wake), each with one or two short sentences.
- **One-line summary (list entry).** One sentence, 15-28 words. Shape: "We [plain verb] X, then [plain verb] Y", where Y carries a small story with a named character or object. The wink is a real example from the piece: "then try to sneak a pineapple pizza past the typed client, the schemas, the handler, the middleware, and the docs." The items after the joke are the actual features. Exactly two beats: the first names the concept with a modest verb (look at, write, build, describe), the second uses the tool and ends on its payoff, often a "to" clause. Nothing follows the payoff. A running character from the series goes in bare ("Dad"), with no explanation, and the concept names stay the reader's terms of art.
- **Article or guide.** Open with a scene or the problem in 1-3 short sentences. Say what the reader will know by the end. Then sections with plain noun headings, a running example with a character, the reader's obvious question asked and answered, and a closing that hands the reader their next action.
- **README or help page.** Name, then the category line, then one sentence that says what it does for you, then how to get it, then how to use it. Requirements are one fragment: "Needs Bun and OpenCode." Put related commands in one code block and explain each with a short trailing comment, not with prose between blocks. Limits stated flatly.

**Done when:** every piece has its shape from the list above.

## Step 3. Apply the line rules

1. **Short.** Landing and help copy: mean 8-12 words per sentence, at least half at 8 words or fewer, none over 25. Articles: mean about 15, with a 2-6 word sentence every few paragraphs.
2. **Plain verbs.** Press, open, call, check, send, hold, wait, wake, lands, keeps. Choose the physical verb over the abstract one.
3. **You and we.** "You" for the reader, "we" for the team. "I" only for one named person.
4. **Numbers and nouns over adjectives.** "Version 0.3.14 · Apple silicon · macOS 15 or later." "5× smaller." "Bug fixes until September 2029."
5. **Limits said plainly.** "The Windows build is a preview and isn't signed yet." "Effect UI isn't on npm yet."
6. **One wink.** A product page gets one dry line at most. An article gets one per section at most. The wink is deadpan, specific and true, and it never explains itself. Help, legal, security steps, error messages and anything about lost money get none.
7. **Plain headings.** How it works, Controls, Install, Safety, Over to you.

**Done when:** you can point to a line rule for every sentence you kept.

## Step 4. Cut what never appears

Cut these on sight: selling adjectives (powerful, seamless, effortless, revolutionary, cutting-edge), exclamation points, "click here", "learn more", "unlock", "empower", "leverage", headlines about features instead of outcomes, a wink that explains itself, and a closing line that repeats the paragraph. Then run the `humanizer` skill as a final pass.

**Done when:** a search for each word above finds nothing, and humanizer flags nothing.

## Step 5. For escrow officers

Veto's readers are Escrow Officers and owners, many over 50, on Windows and Outlook, who are expert at escrow and indifferent to software. Keep the voice and change the nouns:

- **Their words, not ours.** File, wire, payoff, demand, funding, closing, callback, trust account, instructions, buyer, seller, lender, title. Drop developer and AI words: agent (say Pal or "your assistant"), workflow, pipeline, sync, integration, API, model, token, dashboard, onboarding, leverage, AI-powered.
- **Windows first.** Say Outlook, Windows and Edge. Never give a Mac-only shortcut (⌘) on its own. If the product's Windows shortcut is unknown, keep the source's shortcut and flag it for the team rather than guessing.
- **Explain the one technical term you must keep**, in the same sentence: "DMARC, a setting that tells other mail servers what to do with fake mail from your domain."
- **Spell out acronyms** on first use, except the ones every California Escrow Officer uses daily (DFPI, E&O, ALTA, CFPB).
- **The wink is about the work**, such as the 4:55 PM email, Friday closings or the fax machine. It is never about victims, losses, the reader's age or their comfort with technology.
- **Safety steps stay complete.** Short never means vague. Every step that protects money keeps its full check and its record line.
- **Facts stay exact.** Keep every number, date, name, price, phone number, legal term and promise word for word, even when the sentence around it changes.

**Done when:** a non-technical Escrow Officer could read it aloud to a colleague without stopping on a word, and every fact in the source is still there.
