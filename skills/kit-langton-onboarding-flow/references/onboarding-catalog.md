# Kit Langton onboarding catalog

Every onboarding Kit has shipped, studied firsthand on 2026-11-27. App text comes from `strings` on the installed binaries. Screen recordings of Hex's onboarding are listed in `product-design-kit-langton/references/sources.md` (R1, R2). Web findings are in the last section.

| Product | Version read | Shape | Source |
|---|---|---|---|
| Hex (Mac dictation) | 3.5.1, `/Applications/Hex.app` | Scene | binary strings + recordings R1/R2 |
| Scrawl (record, draw, paste to an agent) | 0.3.14, `/Applications/Scrawl.app` | Welcome | binary strings |
| Void (iOS meditation timer) | 1.2.0, `/Applications/Void.app` (iOS build) | Welcome, minimal | binary strings, source |
| Hex 3.x source | `anomalyco/hex` f38e9fc | Scene + practice game | source, docs, release notes |
| nback, Visual Types, Effect Institute, Visual Effect, OpenCode, Effect Solutions | see below | Tutorials and agent-guided setup | source, site bundles |

## Hex

### Steps

Source of truth: `github.com/anomalyco/hex` (`kitlangton/Hex` is archived and points there), commit f38e9fc, read 2026-11-27. The whole flow is specified as a state tree in `docs/features/README.md` lines 185-356, each branch naming its test. Kit has 38 of the 55 commits in `src/rune_ui/onboarding_kit/`. Release notes: 3.2.0 "you try it by answering a few practice messages with your shortcut"; 3.4.0 "the first run is one story now: a bad group chat, the same conversation with hex, then your own first words"; 3.3.0 "a quiet skip on the demo and practice".

1. **Setting up Hex** (`live.rs:754`). The speech model download starts at once, picked from the system language, with a one-tap language capsule. If models are already on disk: "Choose a speech model" with a "Recommended" badge.
2. **The demo**: "Talk instead of typing / Hold a key and talk. Hex types it wherever your cursor is." The Without Hex scene, then the With Hex replay (same chat, the mode pill turns blue "Voice-first mode", the keyboard dims, "That's it · The same reply, typed and then spoken.", the score). It plays while the model downloads and moves on by itself. Skip or Esc cuts to the end.
3. **Permissions, one page each, skipped if already granted** (`permissions.rs`). "Let Hex hear you / Hex listens only while you hold your shortcut." and "Make it work everywhere / Let Hex notice your shortcut and type your words in any app." Row hints: "Opens only while you dictate", "Ready the moment you press the shortcut". Each card floats off once allowed. Recovery copy: "Still grey? Fix it", "An older Hex entry can keep this off", "Needs a restart". The helper panel parks itself under System Settings, and Hex returns to the front once granted.
4. **Almost ready**: "Finishing the speech model so Hex can hear you." "Watch another one" plays up to three short Without Hex sketches; when the model lands, the sketch stops "after a reply has gone out, never mid-line". Failure: "The download stopped.", "Use a model file…", "Continue without a model".
5. **Your turn: a practice game, "Clear your messages"** (`game.rs`). "Hold {keys} and answer the one that's lit." Messages drift in, one is lit at a time; you answer it with Hex's real dictation, the words fly into it and lightning burns it away. Nine themes of three messages each, "mundane to absurd", in random order (the neighbour: "are you near the store? could you grab some milk" → "also eggs. and a ladder. don't ask" → "fine. the goose is on the roof again"). Hints: "Keep holding the shortcut while you talk, then let go.", "Hex didn't hear any words. Try again a little louder." Fallback: "Rather not hold it? Tap to start, tap again to stop." Done is always available; the game never ends by itself.
6. **Certificate**: "Certificate of completion / I hereby certify that I have completed Hex onboarding." Hint: "Sign by saying your name". The signature is your dictated name.
7. **Score card**: "Onboarding complete", "N messages destroyed", your transcript, "Signed". High-score lines: "New high score · best was {n}", "Ties your best". Buttons: "Keep playing", "Continue".
8. **That's Hex**: "It types wherever your cursor is, in any app."
9. **Hex is ready**: "Tap/Hold {keys} anywhere, then talk." Launch at login: "Open Hex when your Mac starts? / It's tiny. It naps in your menu bar until you hold the key." / "It'll be there before your coffee is." Fireworks (GPU bursts that light the page). Buttons "Start using Hex" and "Try again".

Exit and resume rules (`docs/features/README.md`): Skip appears only on the demo and the practice, not on permissions or the model step. Skip never closes onboarding or records it done. Quitting resumes at the saved step. Only "Start using Hex" (or "Continue without a model") records completion. Replay with "Run setup again" in Labs, or `hex onboarding reset`.

Sound (`sfx.rs`): typing key sounds with selectable styles ("Mechanical clack" default, "Taptic tick", "Muted felt", "Soft warm", "Silent typing"), the keycap press and release, Hex's real start, stop and done tones, three rising notes on the ready logo, quiet cues as permission rows tick to "Allowed". Sound follows the system volume; reduced motion never mutes sound.

The marketing site (`site/src/Shout.tsx`) teaches the same gesture: the hero is a keycap labelled "option" ("Click to play"), matched to the visitor's OS, and audio loads only once they press it. Copy: "Speak. It appears."

### Script format

Hex ships its scenes as `.scene` text files inside the binary. Verbs seen (meaning inferred from the scripts and the recordings):

| Verb | Meaning |
|---|---|
| `title`, `group` | Chat name and member line |
| `boss NAME colour`, `side NAME colour` | The main character and up to three side characters |
| `pill` | Status pill text ("Jay is presenting") |
| `lead` | The instruction above the stage |
| `NAME: line [s]` | A message, with the delay before it |
| `start` | Typing begins (the Without run) |
| `type text [panic a-b]` | Typing with a panic level 0-1 that drives speed and typos |
| `careful text [pace s]` | Slow, deliberate typing |
| `delete n`, `wait s`, `wait freeze` | Backspace, pause, a held freeze-frame |
| `send`, `send slip meant X` | Send; a slip that sends early, with what was meant |
| `read`, `dots s`, `tap reactions` | Read receipt, typing dots, tapbacks |
| `autocorrect a -> b` | The autocorrect joke |
| `flare`, `elbow` | Visual beats: a flare, an elbow bump that hits caps lock |
| `end removed` / `end blocked` / `end left: text` | The bad ending |
| `with` | The With run starts |
| `hex text` | The product's clean output |
| `status`, `rename`, `pill` | Group status, chat rename, pill change in the payoff |
| `effect fireworks` / `effect confetti` | The single celebration |
| `score`, `typed` | The score line, and the typed run's tally |

### Scenes

All are "One quick reply by hand", with the reply going wrong.

- **default.scene / Launch Room** (the shipping scene). Jay, you and 3 investors. "Yse, we're deady" → "ready or dead?" → "sorry fart fingers" → "STOP TYPING." → "So sorry for the inconvience" autocorrects to "incontinence" → "Clear your desk." → "I DIDNT PEE MY PA", removed. With Hex: "Yes, we're ready. Everything's tested, go ahead." Investors: "wiring $40M now", "that was the clearest sentence I've ever read". Status "Jay made you CEO", chat renamed "Bow Before You", fireworks. Score: "{hex}, no typos, one company." Typed: "Typing: {secs}, {typos}, 1 incontinence, and one job."
- **C-v3.scene** (the calmer control). Same opening, ends "wait no i mea", removed. With Hex: "perfect. they're actually clapping". Score "{hex}, no typos".
- **C-plus.scene**. C-v3's Without with the big payoff: "ready, not dead. wiring $40M now", chat renamed "Ready, Not Dead", confetti then fireworks.
- **sketch-first-date.scene**. Sam: "got us a table by the window". "5 mins, love you" → "love you??" → "sorry that was for my mom" → "she worries", blocked.
- **sketch-dream-job.scene**. Morgan: "does 90k work for you?" → "Yes, 9" (slip) → "Love the humility. 9 it is." → "NO WAIT". Ending: "Morgan sent your offer: $9 a year".
- **sketch-family-group.scene**. Pie and folding chairs; an elbow hits caps lock: "ILL BRING EVERYTHING" → Grandma: "WHY ARE WE YELLING" → removed from Family.

The sketches carry the comment "A sketch: 'Without Hex' alone, played while the model downloads." They are the "watch another one" material.

### What the comments in the scripts reveal

- Kit tests variants by letter (A, C-v3, C-plus) and keeps the "approved" timing fixed while changing only the payoff.
- The shipping scene drops the swearing; the crude lines stay in a team-only file.
- Every beat is timed to a tenth of a second, and the reasons are written as comments ("the finger lands on Return").

## Scrawl

Sequence (`docs/onboarding-and-settings.md`): Welcome → HowItWorks → Permissions → TryIt → Done.

1. **Welcome**: "Welcome to Scrawl / Record your screen and your voice, draw on what matters, and paste it all into your agent."
2. **HowItWorks, an 11-second silent loop** (`helper/OnboardingDemo.swift`): a fake checkout page whose "Pay now" button runs off the edge. Subtitles show what you'd say ("This button is cut off and too far right. Line it up with this.") and the agent's reply ("Moved the button back in line."). Captions timed to the loop: "Tap ⌥⇧S to start recording", "Talk as you go", "Hold ⇧ and move the mouse to mark", "Click to point at something", "Press ⌥⇧V to paste into your agent", "Your agent sees your mark and reads what you said". **Teach by doing**: holding ⇧ over the demo pauses it and lets you draw a real mark ("Try it: hold ⇧ and move" → "Let go of ⇧ to finish" → "That's a mark"). The button reads "Skip" until the loop has played once or you drew a mark, then "Continue". Reduced motion shows four still frames.
3. **Permissions**, titled by consequence: "See your screen while you record", "Hear what you say while you record", "Notice your clicks and shortcuts in every app", "Show and record a cabled iPhone", "Write down what you say, on this computer". Allow / Open Settings → Allowed / "On after reopen"; "Set up later", "Not now". Rows can be dragged into System Settings. On a needed relaunch it says "Reopening Scrawl" and comes back to the same screen. It triggers macOS's window-picker prompt here on purpose, with a note telling you to choose Allow.
4. **TryIt, "Make your first Scrawl"**: "Tap {key} now. Talk, point at something, then tap {key} again." If the speech model is still downloading, Scrawl "adds the transcript to your capture afterwards".
5. **Done**: "It's on your clipboard / Press ⌘V in your agent…", secondary "Open Settings".

Replay from Settings › About › "Welcome tour". The marketing site's demo is five interactive steps (Broken, Capture, Annotate, Handoff, Fix) with "Play with sound", "Replay" and a Draw button ("Draw (or hold ⇧ and drag)").

## Void

1. "Void · A simple meditation timer." with a short quote ("Sitting quietly, doing nothing, …").
2. "Track Your Progress": "Void uses HealthKit to save and track your meditation sessions." Button "Connect Apple Health". Denied fallback: "You'll need to manually enable permissions in the Sharing tab of the Health app. Make sure to enable both Read & Write access."
3. Then the timer itself. The streak copy later carries the voice: "Meditate to keep your streak going", "Good very late night".

## Other teaching experiences

- **nback** (`github.com/kitlangton/nback`, `src/App.tsx`). An interactive tutorial runs before the first block: "This is dual n-back — dual because you track two streams at once.", live demos of each stream at the real 3-second cadence, scripted warm-up trials ("Same square as the previous trial. That is a position match — press {A}." / "When in doubt, press nothing."), then "Your turn — respond if something matches the previous trial." Replay with `t`.
- **Visual Types** (types.kitlangton.com). "Press Down To Begin". 24 keyboard-driven lessons (arrows, hjkl, g/G, Enter, Esc; M to unmute, hover sounds). Badges, including secret ones shown as `?` until earned: "Complete all lessons in under 1 minute", "Complete all lessons using only keyboard", "Discover and use all vim navigation keys".
- **Effect Institute** (effect.institute). "Strange, semi-interactive lessons for learning Effect." A narrated lesson player (play/pause, sections, a progress ring), an announced scroll hijack ("Scroll-jacked! / Use ↑ ↓ or click to navigate"), per-section "How was this section?" feedback. Mobile is refused as a toy: a sad emoji drifts around ("I blame the viewport"); tap it and it says "You just ruptured my spleen", five taps gives "You monster...".
- **Visual Effect** (effect.kitlangton.com). No onboarding screen: you land on a live example and press play. One button cycles run → interrupt → reset; Tone.js cues for each outcome; hold Option to copy a link.
- **OpenCode first run, Kit's October 2026 repair** (`kitlangton/knobs` `examples/story.ts`, "How OpenCode's onboarding broke, and how we're fixing it"). "Someone with no API keys on a fresh Mac runs into four failures in their first ten minutes." Fixes: `/models` opens on the current model with free models first; a retired-model card with "Pick another model" that keeps the prompt; free-limit notices that keep the prompt with no red toast; the GO upsell once per 24 h; PATH setup. Prevention: a fresh-user test with an empty HOME on every PR.
- **Agent-guided setup.** Effect Solutions recommends "the agent-guided setup": a "Copy Agent Instructions" button gives your agent a script that checks the repo, keeps a checklist, asks before installing and uses multiple-choice questions. Scrawl, 2password and Skulk ship `bunx skills add kitlangton/<tool>` so the agent learns the tool; Behold's `setup` detects your agents and installs itself.
- **Void, extra detail** (`OnboardingFeature.swift`). The logo bursts on welcome and spins on the HealthKit step; text changes blur-replace with an upward offset.
- **Tours that teach code**: navi.nvim (JSON source tours an agent presents one stop at a time) and an OpenCode review tour (each stop flashes a ring on what to look at for 1.5 s; the reviewer answers Ship, Changes or Skip).

Repos were cloned on 2026-11-27 into the session scratchpad; the paths above are inside each repo.

## Gaps

- Hex 3.x, Scrawl and Void were read from source, strings and docs, not run end to end. Layout and motion are unverified on screen.
- X posts and videos were not readable here. Effect Institute's lesson content loads at runtime and was not seen.
- Hex is co-built with thdxr; credit to Kit is by commit counts.
- Hex's feedback sounds were not heard (see `product-design-kit-langton` sources).
- Skulk is a CLI with no onboarding screen.
