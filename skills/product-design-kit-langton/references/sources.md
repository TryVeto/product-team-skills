# Sources

Studied firsthand on 2026-11-26. Recordings were read frame by frame. App text comes from `strings` on the installed binaries: Hex 3.5.1 at `/Applications/Hex.app` and Scrawl 0.3.14 at `/Applications/Scrawl.app`. Colours were sampled with PIL from the full frames. kitlangton.com was read in ego-browser.

## Recordings

Sebastian recorded both with Scrawl while trying Hex 3.5.1. Each folder has `contact-sheet.png`, `summary.md`, `recording.mp4` and `frames-full/`.

- `R1/` = `/Users/seb/Library/Application Support/scrawl/captures/scrawl-1795748259272-f6ed-9.scrawl/frames-full/` (0:45)
- `R2/` = `/Users/seb/Library/Application Support/scrawl/captures/scrawl-1795748474216-f6ed-12.scrawl/frames-full/` (2:24)

| Frame | Shows | Used for |
|---|---|---|
| R1/frame-01.png | Onboarding "Without Hex", "Keyboard mode" pill, Launch Room chat with panic typos and the "incontinence" autocorrect, full bright keyboard, "English 35%" download pill, Skip | 1, 2, 6, 9 |
| R1/frame-02.png | "With Hex", blue "Voice-first mode" pill, "Hold [⌥] and say it.", the same chat replaying, keyboard dimmed, "English 38%" | 1, 2, 6, 9 |
| R1/frame-03.png, R1/frame-04.png | "Let Hex hear you": the Microphone row with one "Open" button, the macOS prompt, and the footer "Hex hears you on this computer. Your voice never leaves it." | 1, 10 |
| R1/frame-05.png | "Make it work everywhere": the Accessibility row with "Open", "English 45%" | 1 |
| R2/frame-02.png | "With Hex · Hold [⌥] and answer the one that's lit.", one glowing Messages notification, the "○ Not recording · Hold [⌥] to answer" pill, the warm-mic footnote, Skip and Done | 1, 2, 10 |
| R2/frame-04.png | Labs: "Search 79 labs", Discover / "Turned on · 4", category chips with counts, a two-column card grid with toggles, a "New" badge, the short sidebar, version and What's new | 3, 4, 7, 8, 9, 10 |
| R2/frame-05.png | Annotate list: thumbnail, title, "Annotation · 0:46", "4m ago" | 8 |
| R2/frame-06.png | Meetings settings with the "Calls" sheet: consequence lines, a blue toggle, right-aligned values, Done | 4, 7, 8 |
| R2/frame-07.png | Output: "Tell your agent how Hex should write", an example chip, Open file / Edit with agent, the Try row, Without processing | 5, 6, 8 |

Sebastian's reactions (from `summary.md`): R1 0:17 "This is so funny.", R1 0:23 "Whoa.", R2 2:10 "It's so funny." All three came during the onboarding scene.

## Hex app strings (Hex 3.5.1 binary)

- Onboarding scene scripts, with comments. One reads "A sketch: 'Without Hex' alone, played while the model downloads". The format is `who: line [timing]`, plus `type … [panic 0.8-0.95]`, `wait 0.3`, `dots 0.9`, `autocorrect inconvience -> incontinence`, `effect fireworks`, `score {hex}, no typos, one company.` There are alternate scenes for a first date ("sorry that was for my mom") and a dream job.
- Onboarding labels: "Talk instead of typing", "Hold a key and talk. Hex types it wherever your cursor is.", "Hex starts listening once the speech model has downloaded.", "Two panic typos later.", "Typed with two typos. Spoken without any.", "Almost ready · watch another one", "Your turn", "Hex is ready", "Lives quietly in your menu bar", "Try dictating again", "Start using Hex".
- Labs: "Search {} labs", "Turned on · {}", "New in Labs", "Unfinished features. They may change or break.", "No labs match", "Nothing turned on yet".
- Output examples: "Talk like a pirate on Fridays", "Write my commit messages like Shakespeare", "Use SpongeBob case when I'm being sarcastic", "Use all caps when I sound excited", "Make 'per my last email' sound friendly", "Spell it Kubernetes, not Cooper Netties".
- Sound: a "Sounds" sheet with sound sets and a "Playing" state drawn on a shader stage; `/System/Library/Sounds/`; "no macOS sound; playing Hex's own"; voice filter descriptions ("Sounds submerged / robotic / pitched up / like a handheld radio / like you are across the room while you dictate").
- Trust: "macOS shows the mic as on because Hex keeps it warm, so dictation starts instantly. It only records while you hold {}."

## Scrawl (0.3.14)

`scrawl tune list` prints the capture island's motion tunables and their defaults, unchanged on this Mac:

| Key | Default | Meaning |
|---|---|---|
| island.duration / bounce | 0.32s / 0 | Phase morph width spring |
| scale.duration / bounce | 0.22s / 0 | Open/close scale spring |
| reveal.open | 0.36s / 0.16 | Chips open width spring |
| reveal.close | 0.32s / 0.08 | Chips fold width spring |
| switch.width / switch.slide | 0.30s / 0.36s, bounce 0 | Chip → picker |
| reveal.enter / exit / blur | 0.16s / 0.13s / 2.5px | Chips ↔ controls crossfade with peak blur |
| timeScale | 1 | Global slow motion for tuning |
| pill.glass | -1 | Capsule style: config, black or glass |

Presets: Today, Before, Calm, Brisk, Shape, Glass. App strings include "Make your first Scrawl", "It's on your clipboard", "Press the new shortcut. Esc cancels.", "Pastes the last capture into the app in front." and "Welcome tour".

## Sampled colours (PIL, full frames, display coordinates × 1.28)

| Element | Frame | Hex |
|---|---|---|
| Sidebar / onboarding background | R2/frame-04, R2/frame-02 | #080908 |
| Content pane | R2/frame-04 | #151515 |
| Card / sheet inner | R2/frame-04, R2/frame-06 | #171717 |
| Card hairline | R2/frame-04 | #1d1d1d |
| Selected sidebar row / icon tile | R2/frame-04 | #2e2e2d / #2c2d2c |
| Toggle on (accent) | R2/frame-06 | #4c63ee |
| "New" badge | R2/frame-04 | #4b60a7 |
| Secondary button (Edit with agent, Start recording) | R2/frame-07, R2/frame-06 | about #5b5c5b-#646564 |
| Lit-notification glow border | R2/frame-02 | warm, about #643e34 |
| Notification / pill surface | R2/frame-02 | #191a19 |

## Kit's own words

- [Spare Thoughts on App Design](https://kitlangton.com/posts/spare-thoughts-on-app-design/) (Jan 2025): design is "determining and then communicating hierarchies of information: separating fore from background from what's kept off-stage entirely"; "A spreadsheet-like UI is not design, but an admission of defeat"; small apps by one or two people are often best; Things is his example of a design that anticipates you.
- [kitlangton.com](https://www.kitlangton.com/) project list: Scrawl, Hex, Skulk, 2password, Ghui, Effect Institute, Visual Types, Visual Effect, Void. He currently works on opencode.

## Gaps

- Hex's feedback sounds were not heard. The recordings' audio is Sebastian's microphone. Sound claims come from strings and Labs copy.
- Skulk has no GUI (a CLI plus a daemon), so it contributes no frames. Its product lesson, writing wake messages that say what changed, is in the `skulk` skill.
- The Scrawl island was not recorded in these captures. Its numbers come from `scrawl tune list`.
