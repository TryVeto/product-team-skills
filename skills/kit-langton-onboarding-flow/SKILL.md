---
name: kit-langton-onboarding-flow
description: Design, rebuild or review a product's onboarding (first run, welcome flow, setup, permission steps) the way Kit Langton builds it in Hex, Scrawl and Void, where a person learns the one gesture by playing a scripted scene while setup finishes. Use for /kit-langton-onboarding-flow, "Kit-style onboarding", or any first-run that is a wizard of Next buttons.
---

# Kit Langton onboarding flow

Kit's onboarding is a **scene**: a tiny staged story where the person sees their real problem fail by hand, sees the product fix it in the same layout, then performs the product's one **gesture** themselves on one **lit target**. It plays while setup finishes, ends on a **score line** and one **payoff**, and always shows an exit. Everything else stays **off-stage**.

Every claim here is taken from Kit's shipped apps. [references/onboarding-catalog.md](references/onboarding-catalog.md) holds the full catalog: Hex's step list and all six scene scripts, Scrawl's welcome, Void's welcome, the web sources, and the gaps. Read it before step 3.

Sister skills own neighbouring jobs; load them instead of restating them:
- `product-design-kit-langton`: settings, Labs, colour, density, motion numbers. Its checklist items K1-K5, K6, K13, K14 and K17 are part of this skill's score.
- `kit-langton-writing-style`: the voice of every word on screen.
- Palomar only: **Tatem** decides the inbox layout inside the scene; this skill decides the flow.

## The two shapes

Pick one in step 2. Hex is the reference for the full scene shape; [the catalog](references/onboarding-catalog.md) has its source paths.

**Scene shape** (Hex 3.x). Use when setup has a real wait (a model download, a mailbox sync, an index) or the gesture is new to people.

| Step | Hex's screen | What it does |
|---|---|---|
| Setup | "Setting up Hex" | Starts the slow work at once, with a sensible default the person can change in one tap. A pill shows progress ("English 35%") from here until Ready. |
| Demo: Without | "Without Hex" | The person's real problem done by hand. Typos, panic, one true joke, a bad ending ("Jay removed you"). Plays itself. |
| Demo: With | "With Hex" | The same layout replays with the product. Only the changed parts move. Ends on a score line ("Typed with two typos. Spoken without any."). |
| Permissions | "Let Hex hear you", "Make it work everywhere" | One page per permission, skipped if already granted. Title is the consequence, one calm sentence aimed at the fear ("Hex listens only while you hold your shortcut."), one button, recovery copy for the stuck cases. |
| Almost ready | "Almost ready · watch another one" | If setup is still running, offer another short scene instead of a spinner. Stop it at a natural break, never mid-line. |
| Your turn | "Clear your messages" | A practice **game** with the real product: items drift in, one is lit at a time, the gesture clears it. Done is always visible; the game never ends by itself. |
| Payoff | "Certificate of completion", score card | A tally of what the person did ("N messages destroyed"), a high score, and one playful flourish (Hex has you sign by saying your name). |
| Ready | "Hex is ready" | The single celebration (fireworks, once). Two buttons: try again, start using. Only this button records onboarding as done. |

Skip sits on the demo and the practice only. It never records onboarding as done; quitting resumes at the saved step; a replay lives in settings.

**Welcome shape** (Scrawl, Void). Use when there is no wait and the gesture is quick.
1. One promise line: "Record your screen and your voice, draw on what matters, and paste it all into your agent."
2. A short silent demo loop the person can **interrupt by doing** (Scrawl: hold ⇧ over the demo to draw a real mark). Its button reads Skip until the loop has played once or the person tried it, then Continue.
3. Permissions as consequence rows ("See your screen while you record"), with Set up later.
4. "Make your first X": the gesture for real ("Tap ⌥⇧S now. Talk, point at something, then tap ⌥⇧S again.").
5. The result lands where it is useful: "It's on your clipboard / Press ⌘V in your agent".

Void is the floor of this shape: name and promise ("A simple meditation timer."), then one permission with its reason and an exact manual path for the denied case.

**Agent-guided setup.** When setup is work in a codebase or terminal, teach the person's agent instead of the person: a "Copy agent instructions" button or `skills add`, with a script that checks first, keeps a checklist and asks before installing (Effect Solutions, Scrawl, Skulk).

## Scene scripts

Write every scene in Hex's own script format, one beat per line, timings in seconds. It is the spec the prototype plays and the copy review reads.

```
title   Launch Room
group   Jay, you, and 3 investors
boss    Jay cobalt
pill    Jay is presenting
lead    Investors are waiting. One quick reply by hand.
Jay: Are we ready to ship?
start
type    Yse, we're deady [panic 0.05-0.5]
send    slip meant Yes, we're ready
wait    freeze
Jay: ready or dead? [0.4]
careful So sorry for the inconvience [pace 0.088]
autocorrect inconvience -> incontinence
end     removed
with
hex     Yes, we're ready. Everything's tested, go ahead.
Jay:    they're standing up
status  Jay made you CEO
effect  fireworks
score   {hex}, no typos, one company.
typed   Typing: {secs}, {typos}, 1 incontinence, and one job.
```

The verbs, their meaning, and the five more scenes are in the catalog. A worked example for an email product is [references/palomar-closing-day.scene](references/palomar-closing-day.scene). Rules the scenes follow:
- The bad ending is **true** to the problem the product solves: each joke is a real way the by-hand version fails.
- Panic **escalates**: `[panic 0.05]` at the start, `[panic 1]` at the end. The boss's lines get shorter.
- Invented people have a first name and a colour. One boss, up to three side characters.
- The **score line** compares the two runs in the scene's own units, with one callback to the joke.
- Labels and buttons around the stage stay plain; the jokes live only inside the scene.

## Steps

1. **Read the product.** Write four lines: the **gesture** (one key or action), the **wait** (what setup takes, in seconds), the **fear** (what the person worries the product will do), and the **true problem** (what goes wrong today by hand). Done when all four are concrete enough to film.
2. **Pick the shape** from the table above, and list every current onboarding step as kept, merged into another step, or moved **off-stage** (settings, inferred, asked later). Done when no step remains whose only control is Next.
3. **Script the scene** in the script format: one Without, one With, the score line, and one spare scene for "watch another one". Done when it reads aloud in under 40 seconds and every joke passes the true-to-the-problem rule.
4. **Write the permission rows**: consequence title, one trust sentence aimed at the fear, one button, its granted and denied states. Done when the scariest permission answers the fear in one sentence.
5. **Draw the frames** in the product's own design system: the stage at the Without, With, Your turn and Ready moments, each with the progress pill and Skip. Without and With share one layout. Duplicate before editing an existing design.
6. **Make it playable**: a prototype that plays the script with its timings, accepts the real gesture on Your turn, and fires the payoff once.
7. **Score** with the checklist below and fix every miss, then score again. Report the score and the catalog entries you compared against.

## Checklist

Score K1-K5, K6, K13, K14 and K17 from `product-design-kit-langton`, plus these. Each is pass or fail with a visible test.

- **O1 Setup starts first.** The slow work begins before the scene and its progress shows on every step until Ready. *Test:* the pill appears on the first step after sign-in and its number rises.
- **O2 Consequence permissions.** Each permission row is titled by what it lets the product do, with one trust sentence and one button. *Test:* no row is titled by the system name alone.
- **O3 Script exists.** The scene is written in the script format with timings. *Test:* the spec contains `start`, `with`, `score` and at least one `[panic …]`.
- **O4 Score line.** The With run ends on a line comparing both runs with a number. *Test:* read it.
- **O5 Off-stage.** Steps that are settings in disguise (role, preferences, signature) are inferred, folded into the scene, or moved to settings. *Test:* count the screens before Your turn; none is a form.
- **O6 Two endings.** Ready offers trying the gesture again and starting for real. *Test:* both buttons are on the Ready step.
- **O7 Practice is a game.** Your turn uses the real gesture on several items, lights one at a time, shows a running tally and has Done visible throughout. *Test:* clear two items; the tally rises and Done never disappears.
- **O8 Fresh-user run.** The flow is walked from an empty account (no data, no permissions, nothing cached) before shipping. *Test:* the walk is recorded, Kit's empty-HOME check for OpenCode.
