---
name: ai-walkthrough
description: Walk through a product yourself in ego-browser, screenshot every screen, and post a frame-by-frame breakdown, so Sebastian doesn't have to record his own clicks. Use when Sebastian names a product or URL and asks for a walkthrough, "click through it", "record it", "do the onboarding", or "break down how X works".
---

# AI walkthrough

Sebastian used to record himself clicking through products he admires (Tatem, Superhuman, Inbox Zero) and hand the recording to `walkthrough-breakdown`. This skill replaces his recording: you do the clicking and capture the frames, then hand off to `walkthrough-breakdown` from its step 3.

## Before you start

1. Run `ego-browser skill` and follow its guide. ego-browser has Sebastian's signed-in sessions; use them. Never use Playwright.
2. Write down the goal in one line, for example "Inbox Zero: sign-up to first useful screen, then every item in the sidebar".
3. Make the output folder: `~/.buzz/RESEARCH/taste-refs/<product>-walkthrough/ai-<YYYY-MM-DD>/`.

## Hard stops

Stop and ask Sebastian, with a screenshot, before any of these. Never click through them yourself:
- A checkout, payment, plan upgrade or trial that needs a card (Stripe, Paddle and the like).
- Sending an email, message or invite to anyone.
- Deleting, archiving, unsubscribing or moving his real mail, files or data. Bulk actions on his inbox count.
- Granting a new OAuth scope that writes to his accounts (Gmail send, Drive write). Read-only scopes are fine.

When a step needs one of these, screenshot it, note "stopped: <reason>", and continue with the rest of the product.

## Walk

1. Open the product in a new ego-browser tab. Take a screenshot at each distinct state: a new page, a modal or menu opening, an empty state, a toast, a success screen, an error. Name each `NN-<screen>.png` in order.
2. Cover, in this order: the landing page, sign-up/onboarding, the first screen after setup, every item in the main navigation, one core action done end to end (a draft, a rule, a search), and settings.
3. Use realistic actions on his account only where they're reversible and harmless (creating a draft, opening a rule editor, typing in chat and not sending).
4. Aim for 15–30 screenshots. Skip spinners and duplicates.
5. Close only the tabs you opened.

## Hand off

Continue with `walkthrough-breakdown` from step 3: pick 10–15 frames, caption each (`NN · <screen>` plus a one-line takeaway ending in `Take:` for escrow officers), upload to the file's Walkthroughs page in Wonder, check every artboard, and report.

In the report, say it was an AI walkthrough, list any hard stops you hit, and name what you could not reach.

## Done when

Every reachable screen of the goal has a frame on Walkthroughs, every hard stop is listed, and Sebastian didn't have to click anything except the hard stops.
