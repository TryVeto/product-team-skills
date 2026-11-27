---
name: product-design-kit-langton
description: Product design in Kit Langton's style, taken from his apps themselves (Hex, Scrawl, Skulk), not their marketing sites. Use to design, remake or review product UI - onboarding, settings, Labs and feature flags, keyboard-shortcut flows, agent-editable configuration, empty states, motion and sound - or when asked for "Kit Langton product design", "like Hex" or "like Scrawl's app".
---

# Product design: Kit Langton

> **Palomar:** the locked inbox layout reference is **Tatem**. Tatem decides the information layout: what is on the screen, in what order, in which columns. This skill decides the product craft: onboarding, settings, shortcuts, tone, motion and sound. Where they disagree on layout, Tatem wins. Where they disagree on craft, this skill wins. Kit Langton is Veto's locked product-design reference; `product-design-rauno-freiberg` stays as a secondary reference for interaction detail.

Kit Langton builds small Mac apps for agent-heavy work: Hex (voice to text, meetings, Annotate), Scrawl (show an agent a problem by recording, drawing and talking) and Skulk (wake an agent on a timer or event). His apps read as calm, dark and plain, with one playful scene where a person learns the product by doing it. His creed, from his own post: design is deciding the **hierarchy** of information (fore, back and off-stage), and "a spreadsheet-like UI is an admission of defeat".

Every principle below cites a frame from Sebastian's two Hex recordings. `R1/` and `R2/` expand to the full paths in [references/sources.md](references/sources.md), which also lists the app strings, sampled colours and motion values behind each claim. Open the frame before you apply its principle.

Other Kit skills own other jobs. Reuse them; do not restate them:
- `growth-design-kit-langton` and `kit-langton-style` own landing pages and the demo stage.
- `kit-langton-writing-style` owns the voice of every word on screen.
- `kit-langton-onboarding-flow` owns onboarding end to end: the flow shapes, Hex's scene scripts and the catalog of every Kit onboarding. Principle 1 below is its summary.

Reproduce the thinking, not the work. Use the product's own design system, copy and data.

## The stance in one line

**Teach by doing, keep the rest off-stage.** The product shows one gesture, lets the person perform it in a little staged scene, then gets out of the way. Everything optional lives behind search, in Labs.

## Principles

### 1. Onboarding is play
Teach the product's one gesture by having the person perform it in a scripted scene, during time they would otherwise spend waiting.
- **Before and after, same layout.** "Without Hex" plays a group chat where you type in a panic while the investors watch: "they can see my screen", "sorry fart fingers", "STOP TYPING.", then autocorrect turns "inconvenience" into "So sorry for the incontinence". "With Hex" replays the same room with the keycap prompt "Hold ⌥ and say it." [R1/frame-01.png, R1/frame-02.png]
- **The scene hides the wait.** The pill at the top ("English 35%", then 38%, 40%, 41%, 45%) is the speech model downloading. The game fills the download. [R1/frame-01.png to R1/frame-05.png]
- **One live target.** The second pass lights one notification ("Sam next door: are you near the store? could you grab some milk") with a warm glow. The prompt says "Hold ⌥ and answer the one that's lit." [R2/frame-02.png]
- **A score, then the payoff.** Hex's scene files end on a score line ("Typed with two typos. Spoken without any.") and, in the big version, fireworks and "Jay made you CEO". [sources: Hex strings]
- **Always an exit.** "Skip" is top right and "Skip →" sits under the stage on every onboarding frame. "Done" appears once you have tried it. [R1/frame-01.png, R2/frame-02.png]
- **Permissions get one sentence each, at the moment of need.** "Let Hex hear you" explains the microphone, with one "Open" button. "Make it work everywhere" explains Accessibility. [R1/frame-03.png, R1/frame-04.png, R1/frame-05.png]

### 2. The keycap leads
The shortcut is the interface, so it is drawn as a keycap everywhere the person needs it.
- Keycaps sit inside sentences: "Hold [⌥] and say it." [R1/frame-02.png]
- A full keyboard is part of the onboarding stage. Without Hex it is bright and busy. With Hex it dims, because the keys no longer matter. [R1/frame-01.png → R1/frame-02.png]
- The status pill repeats the key and the state: "○ Not recording · Hold [⌥] to answer". [R2/frame-02.png]
- Shortcut fields speak plainly: "Press the new shortcut. Esc cancels." [sources: Scrawl strings]

### 3. Settings are a short list, and the rest is Labs
The sidebar stays short (General, Output, History, Meetings, Annotate, Labs). Everything experimental goes into a searchable Labs grid. [R2/frame-04.png]
- Labs has a search field with the count ("Search 79 labs"), a Discover / "Turned on · 4" switch, and category chips with counts (All 79, Dictation 18, Output 19, History 5, Meetings 10, Annotate 5, Shortcuts 12, Models 10).
- Each lab is a card: an icon tile, a title, one or two lines saying what changes, and a toggle. New ones get a small "New" badge.
- The framing is honest: "Unfinished features. They may change or break." Empty states are plain: "No labs match", "Nothing turned on yet". [sources: Hex strings]
- Version, "Check for updates" and "What's new" sit quietly at the bottom of the sidebar. [R2/frame-04.png]

### 4. Describe the consequence, not the control
Every setting says what will happen, with numbers.
- "Stop when the call ends: 30 seconds after the call app leaves the microphone." [R2/frame-06.png]
- "Keep meetings · 7 days: Moves new meetings in Hex to the Trash; exported Markdown stays." [R2/frame-06.png]
- Empty lists explain how they fill: "Apps and websites show up here after Hex sees a call in them." [R2/frame-06.png]
- Sub-settings open in a small sheet with one "Done", over the page they belong to. [R2/frame-06.png]
- Labs descriptions follow the same rule: "Names in the window you're dictating into help Hex spell them. Never saved". [R2/frame-04.png]

### 5. Configure by asking your agent, then try it
When a setting is really a behaviour, give the person their agent, an example and a live test instead of a form.
- Output opens with one card: "Tell your agent how Hex should write", an example prompt chip `› Turn "let's circle back" into "no"`, and two buttons: "Open file" and "Edit with agent". [R2/frame-07.png]
- The steps run in a visible order ("Every dictation · Runs top to bottom"). The empty state says what happens now: "No steps yet. Hex pastes your words as it heard them". [R2/frame-07.png]
- A "Try" row shows input and result side by side: "Type what you might say → What Hex pastes". [R2/frame-07.png]
- The escape hatch is a row of its own: "Without processing · Skips every step · Dictate without processing · Off". [R2/frame-07.png]

### 6. Funny examples, plain labels
The jokes live in sample data, example prompts and the onboarding scene. Labels, buttons and errors stay plain.
- Scene jokes: "sorry fart fingers", the "incontinence" autocorrect, "ready or dead?". Sebastian said "This is so funny" and "Whoa" at 0:17 and 0:23 of R1. [R1/frame-01.png, R1/frame-02.png]
- Example prompts: "Talk like a pirate on Fridays", "Write my commit messages like Shakespeare", "Use SpongeBob case when I'm being sarcastic", "Make 'per my last email' sound friendly". [sources: Hex strings; R2/frame-07.png shows the chip]
- The labels next to them say exactly what they do: "Edit with agent", "Open file", "Start recording", "Check for updates". [R2/frame-06.png, R2/frame-07.png]
- Each joke is true to the product: the panic typing is the real problem Hex solves.

### 7. Dark, near-black, one accent
Measured from the frames (see sources for the exact sample points). [R2/frame-04.png, R2/frame-06.png]
- Sidebar and onboarding background `#080908`; content pane `#151515`; cards `#171717` with a `#1d1d1d` hairline; selected sidebar row and icon tiles `#2c2d2c`-`#2e2e2d`.
- One accent, a blue around `#4c63ee`. It appears only on the "on" state of a toggle and the "Voice-first mode" pill. Off toggles are white-grey.
- Other colour carries meaning only: red for "Jay is presenting" (live), a warm glow on the one lit target, the app's own icon colours. No gradients or decorative colour.
- System font. Titles are white and semibold. Descriptions are 60-70% white.

### 8. Dense, scannable rows
- Labs uses a two-column grid. Card titles are about 14px and descriptions about 13px, cut to two lines with an ellipsis. [R2/frame-04.png]
- History-style lists show a thumbnail, a title, a meta line ("Annotation · 0:46") and a right-aligned relative time ("4m ago"). [R2/frame-05.png]
- Setting rows show the current value right-aligned with a chevron ("Always record ›", "7 days ⌄", "On this Mac ⌄"). [R2/frame-06.png]
- Section labels carry their rule at the right ("Every dictation … Runs top to bottom", "Without processing … Skips every step"). [R2/frame-07.png]
- A screen can hold a lot as long as one thing is in front. Hierarchy, not emptiness, is the goal.

### 9. Motion morphs in place, on tuned springs
- State changes keep the layout and change only what changed. Without Hex → With Hex keeps the chat, keyboard and title in place. The keyboard dims, the mode pill swaps and the conversation replays. [R1/frame-01.png → R1/frame-02.png]
- Scrawl's capture island morphs between phases on springs Kit exposes as tunables (`scrawl tune list`): island width 0.32s with no bounce, open/close scale 0.22s, chips open 0.36s with bounce 0.16, chips fold 0.32s with bounce 0.08, chip → picker 0.30s width and 0.36s slide, crossfade in 0.16s and out 0.13s through a 2.5px peak blur. [sources: Scrawl tune]
- Status grows from where it lives. A Hex lab makes "the recording indicator grow out of the notch", and another makes the indicator follow the mouse. [R2/frame-04.png]
- Celebration (fireworks) is spent once, at the onboarding payoff. Everyday actions do not get it.
- Scripted scenes have timing: "[panic 0.8-0.95]", "wait 0.3", "dots 0.9". Write the timing down like a script.

### 10. Sound and the microphone are treated with manners
- Feedback sounds come as a chosen set, from a Sounds sheet with a live preview. When macOS has no sound to play, Hex plays its own. [sources: Hex strings]
- Hex changes other people's audio only as far as it needs to, and puts it back: "Also pause the browser … resumed only if Hex paused them"; "Only on speakers … Headphones are left alone". [R2/frame-04.png]
- Hex explains the scary indicator before the OS does: "macOS shows the mic as on because Hex keeps it warm, so dictation starts instantly. It only records while you hold ⌥." [R2/frame-02.png]
- Privacy is one calm line where the worry starts: "Hex hears you on this computer. Your voice never leaves it." [R1/frame-03.png]
- Playful sound is a lab, not a default: voice filters say "Sounds submerged while you dictate", "Sounds like a handheld radio while you dictate". [sources: Hex strings]

Not verified firsthand: what Hex's feedback sounds sound like. The recordings' audio is Sebastian's microphone. Sound claims come from app strings and the visible Labs copy.

## Steps

1. **Read the product.** Read its goals, current flow and design system. For Palomar, read the Tatem reference and keep its layout. Write the one gesture a person must learn (for Hex: hold ⌥ and talk) and the one fear they will have (for Hex: the mic is on).
2. **Sort what is in front.** List every setting and feature. Mark each fore (needed now), back (sidebar page) or off-stage (Labs, behind search). Done when the sidebar has at most seven entries and every experimental item is in Labs.
3. **Script the onboarding scene.** Write a short Without/With scene with invented, specific sample people and one true joke. Use the format `who: line [timing]`. It teaches the gesture, has one lit target, ends on a score line and runs during real waiting time if there is any. Skip is always visible.
4. **Write the controls.** Every setting gets a title and a consequence line with a number where one exists. Behavioural settings get "Edit with agent", an example prompt and a Try row. Load `kit-langton-writing-style` for the words.
5. **Spec motion and sound as numbers.** For each state change: what morphs, from where, spring duration and bounce. For each sound: trigger, what it restores, and the off switch.
6. **Build it** in the product's own shell, dark, with invented data. Duplicate before you edit an existing design.
7. **Score it** against the checklist below. Fix every failed item, then score again. Report the score and the frames you compared against.

Done when the checklist scores 18/18 or every miss is written down with the reason it does not apply.

## Checklist

<!-- checklist:start -->
A maker scores their own work and a judge scores it again, independently. Each item is pass (1) or fail (0), and each has a test you can see on the screen or in the spec. Score = passes out of 18. For an item that does not apply, write N/A with one line on why. N/A counts as a pass only when the judge agrees.

**Onboarding**
- **K1 Gesture by doing.** The person performs the core gesture inside onboarding before any settings screen. *Test:* the first interactive step needs the real shortcut or action, not a Next button.
- **K2 Before/after in one layout.** A "without" state and a "with" state share the same layout, and only the changed parts move. *Test:* overlay the two frames; the container, title position and stage do not shift.
- **K3 One lit target.** When the person must act, exactly one element is highlighted and the prompt names it. *Test:* count highlighted targets = 1, and the prompt text refers to it.
- **K4 Wait time used.** Any download or setup longer than about 3s shows progress (a percentage or pill) while the person does something useful. *Test:* no blank spinner screen during setup.
- **K5 Exit always visible.** Skip or Done is visible on every onboarding step. *Test:* screenshot each step and find it.

**Keyboard**
- **K6 Keycaps in sentences.** Every instruction that needs a key shows the key as a keycap inline. *Test:* there is no "press Option" written in prose.
- **K7 State pill.** A persistent pill shows recording or listening state and the key that changes it. *Test:* the pill text changes with state ("Not recording" to "Listening").

**Settings**
- **K8 Short sidebar.** The settings sidebar has at most 7 entries. Version and updates sit at the bottom. *Test:* count.
- **K9 Labs exist and are findable.** Experimental options live in a Labs view with search showing the total count, category chips with counts, and a "Turned on · N" view. *Test:* all three are present.
- **K10 Consequence lines.** Every setting and lab has a one-line description of what happens, with a number or a named object where one exists. *Test:* no description restates the title; at least half include a number, time or named thing.
- **K11 Agent-editable behaviour.** A behaviour a person might phrase in words offers "Edit with agent", an example prompt and a Try row showing input → result. *Test:* all three are present on that screen.
- **K12 Plain empty states.** Every empty list says what happens now or how it fills. *Test:* there is no bare "No items".

**Tone**
- **K13 Funny examples, plain labels.** At least one sample-data or example-prompt joke exists, and it is true to the product's problem. Zero jokes in buttons, labels or errors. *Test:* read every button and error; read the sample data.
- **K14 Calm trust copy.** The scariest system indicator or permission gets one sentence explaining it, where the person first sees it. *Test:* find the sentence next to the permission or indicator.

**Look**
- **K15 Near-black and one accent.** Backgrounds are `#080808`-`#171717`. The single accent appears only on "on" or active state. Other colour carries meaning. *Test:* sample colours; list every non-grey use and its meaning.
- **K16 Dense rows.** Rows show title, meta and a right-aligned value or time. Grid cards cut descriptions to two lines. *Test:* screenshot at 1440 wide; no row is only a title.

**Motion and sound**
- **K17 Springs in place.** Every state change is specified as a spring (duration and bounce) that morphs from where the element lives. Celebration happens at most once, at the payoff. *Test:* the spec table has a number for every change, and only one celebration.
- **K18 Sound with manners.** Sounds are opt-in or a chosen set, have an off switch, and anything the app pauses or ducks is restored only if the app changed it. *Test:* the spec names the trigger, the off switch and the restore rule for each sound.
<!-- checklist:end -->
