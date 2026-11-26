# Examples

Read the originals first to hear the voice, then the before/after pairs to see the moves. Corpus sources are keyed in [reference.md](reference.md).

## Originals worth hearing

**Product hero [scrawl]**
> Show an agent the problem.
> Press ⌥⇧ S, talk, click, and draw. Paste the result into your agent.

**Product hero [skulk]**
> Your agent sleeps. The event wakes it.
> An OpenCode agent schedules a wake‑up and ends its turn. A small daemon watches for the event, then queues one message back into the session.

**Feature cards [scrawl]**
> **Frames only when something happens.** Scrawl takes a frame when you draw, click, say "look" or "now", or the screen changes.
> **Cropped to where you worked.** Record the whole screen, and each frame is cut down to the window you drew or clicked in.

**Summary list entries [motw]**
> **HttpApi.** We describe an HTTP API once with HttpApi, then try to sneak a pineapple pizza past the typed client, the schemas, the handler, the middleware, and the docs.
> **PersistedQueue.** Learn how Effect's PersistedQueue handles background jobs, multiple workers, locking, and retries.
> **Cluster, Part 1.** The first in a series on Effect Cluster. We look at the actor model and how a cluster is laid out.

**Article opening [http]**
> Pizzeria Arnaldi takes its orders through an API. Chef Arnaldi runs the kitchen, and has exactly one rule about what goes on a pizza. You can probably guess what it is.

**Release close [e4]**
> Migrating? Start with the migration guide. Hand it to your coding agent, and it should do most of the work on its own.
> Thank you for your attention to this matter.

**README opener [skills]**
> Here's some skills I use. Maybe you'll find them useful. Maybe not. Goodbye.

## General before/after

**1. Headline**
- Before: "The AI-powered capture platform that streamlines developer feedback"
- After: "Show your agent the bug."
- Why: imperative, 5 words, the reader's outcome, no adjectives (R1, R17).

**2. Lede**
- Before: "Our innovative solution enables teams to seamlessly capture rich context and share it with AI tools for faster resolution."
- After: "Press one key, talk through the problem, and draw on the screen. Your agent gets the frames and your words."
- Why: literal actions in order, then the result (R2, R6).

**3. Feature card**
- Before: "**Smart Capture** – Intelligent frame selection powered by advanced heuristics."
- After: "**Frames only when you act.** A frame is saved when you click, draw, or say "here"."
- Why: the title states a behavior; the body gives the triggers (R3).

**4. Summary entry**
- Before: "In this post, we explore rate limiting concepts and demonstrate best practices for implementing them."
- After: "We set a limit of ten requests a minute, then watch one very eager intern try to refresh the dashboard eleven times."
- Why: two beats with "then", a named character, and the joke is the real test case (R5).

**5. Limit**
- Before: "Windows support is coming soon as part of our ongoing commitment to cross-platform excellence."
- After: "Windows: preview, not signed yet."
- Why: the limit is stated flatly (R9).

## For escrow officers

These five are real lines from tryveto.com on 2026-11-26, rewritten in this skill's escrow voice. Every fact stays.

**E1. Help page, "Something changed after I replied" (help/changed-details)**
- Before: "An earlier contribution should not silently become a confirmation of new details. Do not assume the earlier act carries over. Changed receiving instructions can affect a previous review. The office needs to know which instruction your contribution concerned."
- After: "Your earlier reply covered the earlier instructions. It does not cover the new ones. Tell the escrow office what changed, and which instructions your reply was about."
- Why: "contribution" and "act" become "reply". Three short sentences. No wink, because this is a help page about money (Step 5).

**E2. How it works, step 3 (how-it-works)**
- Before: "Make the request useful. Prepare a specific message. The participant receives a smaller task, not an invitation to navigate the entire office workspace."
- After: "Ask one clear question. The seller gets one small task. They never have to find their way around your office's files."
- Why: "participant" becomes the person (the seller), and "navigate the entire office workspace" becomes what they are spared (R6, Step 5).

**E3. Guide summary, as a list entry (guides)**
- Before: "Check the DMARC policy on your escrow email domain, understand its limits, and plan changes with your email administrator."
- After: "We look up your domain's DMARC setting, the rule that tells other mail servers what to do with fake mail sent in your name, then plan the fix with whoever runs your email."
- Why: the Module of the Week shape (R5), with the one technical term explained in the same sentence (Step 5).

**E4. Guide opener, "Late wire instruction changes" (guides)**
- Before: "A wire instruction that changes late in the file is a reason to pause and independently check the instruction; it can also be legitimate. Sellers really do switch banks mid-transaction. Payoff loans really do get sold to new servicers. Your job isn't to refuse all changes or accept all changes."
- After: "The email lands the afternoon before funding. The seller closed her old account. Here is the new one. Please update it before the wire goes out. Sometimes that email is real. Sellers do switch banks, and payoff loans do get sold to new servicers. Your job is to check every change the same way, before any money moves."
- Why: the scene comes first, in short sentences (R12 and the Effect article opening). The facts all stay. The original's "not refuse all, not accept all" contrast becomes the instruction it was pointing at.

**E5. Home page hero and lede (tryveto.com)**
- Before: "Your morning mail, already answered. Press ⌘ K to ask Pal about your inbox, then decide what to send."
- After: "Your morning mail, already answered. Press ⌘ K and ask Pal what came in. Then you decide what to send."
- Why: the lede becomes literal actions, then the result (R2). It adds no claim the page does not make. The ⌘ K shortcut stays because it is a product fact. Flag for the team: most readers are on Windows, so the page needs the Windows shortcut once someone confirms it.

## Anti-examples

- "Escrow, reimagined." No verb, no outcome, a selling word.
- "Unlock peace of mind with AI-powered wire protection!" Selling verb, jargon, exclamation point.
- "Because nobody likes a 4:55 PM wire change, right? 😅" The wink explains itself and has an emoji.
- "Our seamless, intuitive, secure platform." A triad of adjectives with no facts.
