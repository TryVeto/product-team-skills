---
name: product-design-rauno-freiberg
description: Product design in Rauno Freiberg's style (rauno.me, Vercel, Devouring Details). Use to design, remake or review product UI interaction craft - motion, controls that morph in place, keyboard flow, density, typography and states - or when asked for "Rauno style", "like Rauno Freiberg" or "Vercel-grade interaction design".
---

# Product design: Rauno Freiberg

> **Palomar:** the locked inbox reference is **Tatem**. Tatem decides the information layout: what is on the screen, in what order, in which columns. This skill decides the craft: how it moves, responds, morphs and feels. Where they disagree on layout, Tatem wins. Where they disagree on interaction, this skill wins.

Rauno Freiberg is an Estonian interaction designer, a Staff Design Engineer at Vercel (platform, design system, Next.js Dev Tools, the Vercel Toolbar), formerly at The Browser Company on Arc, co-maker of cmdk with Paco Coursey, and the author of the Web Interface Guidelines and Devouring Details. His work reads as calm, familiar software with one surprising, well-made moment. Every principle below comes from his own essays, prototypes and posts; sources with what each showed are in [references/sources.md](references/sources.md).

Reproduce the thinking, not the work. Use the product's own design system, copy and assets.

## The stance in one line

**Make most things familiar, do something unexpected.** About 90% of the experience is plain and fast; about 10% is novel, spent where it is rare and meaningful. [Novelty]

## Principles

### 1. Frequency decides motion
- The more often an action happens, the less motion it gets. Command menus, right-click menus, list add/remove, hovering trivial buttons, and keyboard-driven moves get **no entrance animation**. He removed motion from his bookmarking app's core actions because animated versions felt slow after a few days. [Invisible Details; WIG]
- A menu can appear instantly and fade out softly; the chosen item can blink once to confirm. [Invisible Details]
- Spend novelty on rare moments, and only the first time: the transition after logging in plays once, then the page just appears. [Novelty]

### 2. Fast, proportional, interruptible
- Interaction animations stay at or under **200ms**. [WIG]
- Values are proportional to the trigger: dialogs fade and scale from about **0.8**, never 0; buttons press to about **0.96-0.97** (0.94 on a hard force press). [WIG; DD Button]
- Feedback starts the instant input starts; the animation finishes past a threshold. Any animation can be reversed halfway; nobody waits for one to end. [Invisible Details]
- Animate only `transform` and `opacity`. Theme switches trigger no transitions. [Next.js essay; WIG]

### 3. Morph in place
Controls grow into what they open, from where they sit, and shrink back to the same spot.
- **Toolbar Morph:** a small pill toolbar expands into a full command menu inside the same container; the old content blurs out as the new content blurs in while the box resizes. Closing reverses it to the pill. [Craft: Toolbar Morph]
- **Ask Agent (Vercel Agent):** an "Ask Agent ⌘ I" pill widens into a text input with an "Esc" hint, then collapses back. [Craft: Vercel Agent]
- **Next.js Dev Tools badge:** a round logo grows sideways into "1 Issue ×", the count ticks up in place, and it shrinks to a dot when dismissed. [Craft: Next.js Dev Tools]
- **Spatial Tooltip:** one tooltip slides between toolbar buttons instead of many tooltips popping; its label slides in the direction of travel. The first appears after a delay, then the next ones appear instantly. Each shows its shortcut. [Craft: Spatial Tooltip]
- **Inline Conversion:** a value like "20°C" becomes an inline chip with a small ↑ hint; pressing it swaps the unit in the sentence, no popover. [Craft: Inline Conversion]

### 4. Space and cause
- Things come from and return to where they live. Feedback sits next to its trigger: a copy shows a brief inline checkmark, not a toast; a form error highlights the field. [Invisible Details: Spatial Consistency; WIG]
- Choreograph: react first near the trigger, then reveal the rest with a slight delay. Stagger similar siblings a little, like a flock, never all at once. [Designing Depth]
- Overlays dim or blur what is behind them so only the overlay looks actionable. [Designing Depth]

### 5. Intent decides when an action fires
- Light, reversible actions (peeking, showing an overlay) fire during the gesture. Destructive ones fire only on release or on a deliberate hold: in his command menu, "Clear Canvas" turns red, shows "Hold to confirm", and fills left to right while Enter is held. [Invisible Details; Craft: Hold Enter to confirm]
- Toggles take effect immediately, with no confirm step. Update optimistically and roll back with feedback on error. [WIG]

### 6. Keyboard first
- Every control has a shortcut and shows it as a keycap (⌘K, C, Esc). Lists move with ↑ ↓ and delete with ⌘ Backspace. Menus open on mousedown. [WIG; Craft: Spatial Tooltip, Toolbar Morph]
- Lists have no dead gaps between rows; padding grows instead. [WIG]

### 7. Type and density
- One grotesque sans (Geist at Vercel), weights 400 and up, headings at 500-600, `tabular-nums` for counts and times, and no weight change on hover or selection. [WIG; What will you ship?]
- Small, dense text (13-14px UI), muted labels, a single accent used sparingly. Readable line length of about 360px for 14-16px text. [What will you ship?]
- Focus rings are consistent and follow the element's radius (two box-shadows: a gap, then a 2px ring). [Next.js essay; WIG]

### 8. Controls with opinions
- Button `variant` sets appearance; `color` is separate. A loading button keeps its color and gets a spinner, not a grey disabled look. Disabled buttons carry no tooltips. [DD Button; WIG]
- Each button variant can have a quiet sound; sound is off on mobile. [DD Button]
- Empty states offer to create the first item. [WIG]

## What he avoids
Stated by him, not inferred: progressive blur, liquid glass, layout shift, overwhelming attention, animating icons, gradients as decoration, dialogs where inline works, slowness, junk, "swanky mesh gradients" and "artificial shines", and animations on high-frequency actions. He also avoids asking LLMs for copy or visual mocks while ideating, because the clichés pull work toward average. [X, 2026-11-25 and 2026-11-11; Back to Basics; Next.js essay]

## Steps

1. **Read the product.** Read its goals, current flow and design system. For Palomar, read the Tatem reference and keep its layout and information architecture. Pick the one task people do most often (for an inbox: open a message, act on it, return to the same queue position).
2. **Sort by frequency.** List every interaction in that task and mark it frequent or rare. Frequent ones get instant response and no flourish; pick at most one rare moment for novelty.
3. **Find the morphs.** For each control that opens something, decide what it grows into, from where, and how it returns. Prefer inline over a modal.
4. **Write the motion spec as numbers.** For each state change: trigger, what moves, duration (200ms or less), easing or spring, delay or stagger, and whether it can be interrupted. Add the keyboard shortcut for every action.
5. **Build or draw it.** Use the product's own shell and tokens, dark mode, and invented sample data. Duplicate before you edit an existing design.
6. **Check it.** Run the checks below. Then compare the same task against the baseline and report what changed and how it felt.

Done when every check passes and the spec has a number for every motion.

## Checks
- Frequent actions have no entrance animation; nothing waits on an animation to finish.
- Every animation is 200ms or less, uses only transform and opacity, and reverses cleanly when interrupted.
- Every opened surface returns to the control it came from.
- Every action has a visible keyboard shortcut; the whole task works without a mouse.
- Repeated fast input (holding ↓, double-pressing a shortcut) does not stack animations or drop input.
- Destructive actions need release, a hold, or undo.
- Reduced motion: state changes still read clearly with motion off.
- No layout shift on hover, selection, loading or counts.
- Nothing from the avoid list appears.
