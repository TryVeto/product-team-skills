# Kit Langton style: reference

Every value was measured from the live DOM at a 1440px viewport on 2026-11-26 unless it is marked *inferred*. Sources are in brackets. [home] = kitlangton.com, [scrawl] = scrawl.kitlangton.com, [hex] = hex.kitlangton.com, [skulk] = skulk.kitlangton.com, [types] = types.kitlangton.com, [vfx] = effect.kitlangton.com, [inst] = effect.institute, [roll] = rolling.kitlangton.dev, [post] = kitlangton.com/posts/*.

The CSS below is a reconstruction from measured values, not his source.

## Contents
1. Product mode tokens
2. Product components (nav, hero, button, keycaps, stage, cards, controls table, install blocks)
3. Stage: how to build the demo
4. Mono mode tokens and components
5. Essay mode tokens
6. Motion table
7. Copy voice
8. Iconography and imagery
9. Fonts and substitutes

---

## 1. Product mode tokens

```css
:root {
  --bg: #0a0a0b;        /* [scrawl]; [hex] #070707; [skulk] #070707; [roll] ~#0e0f11 */
  --fg: #f4f4f5;        /* [scrawl]; [skulk] #ededed; [hex] #f2f2ef (warm) */
  --muted: #8e8e93;     /* [scrawl] Apple systemGray; [skulk] #8f8f8f; [hex] #9b9da3 */
  --faint: #48484a;     /* [scrawl] step numbers, disabled */
  --line: rgba(255,255,255,.08);  /* section dividers [scrawl] [skulk] */
  --card: #161618;      /* feature-card fill [scrawl] */
  --ink: #ff3b30;       /* annotation red [scrawl]; [skulk] ember #d4472d */
  --sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", "Helvetica Neue", Arial, sans-serif;
  --mono: "SF Mono", ui-monospace, "JetBrains Mono", Menlo, monospace;
  color-scheme: dark;
}
```

Type scale ([scrawl] unless noted):

| Role | Size / weight / line-height / tracking | Color |
|---|---|---|
| Hero h1 | 58px / 650 / 1.05 / -0.035em ([hex] 88px/540/-0.055em; [skulk] 76px/600/-0.045em) | --fg |
| Hero lede | 18px / 400 / 1.6, max ~560px | --muted |
| Section h2 | 22px / 600 / -0.02em, left-aligned | --fg |
| Card h3 | 16px / 600 / -0.01em | --fg |
| Card body | 14px / 400 / 1.6 | --muted |
| Nav links | 14px / 400 | --muted, hover --fg |
| Brand wordmark | 16px / 600 / -0.01em plus a 26px app icon | --fg |
| Meta under CTA | 13px / 18px, items joined by " · " | --muted |
| Code in copy blocks | 12-13px mono / 26px line-height, a `$` prompt in --faint | #d1d1d6 |

Use a two-line headline when there is cause and effect: line 1 in --fg, line 2 in about #8a8a8a or a gradient to it [skulk]. Hex enables Inter features `"cv02","cv03","cv04","cv11","ss01"` [hex].

Spacing: the hero has padding 64px 24px 40px, about 16px between h1 and lede, about 32px between lede and CTA, and 12px between CTA and meta [scrawl]. Sections have padding 56px 24px, max-width 1080px, a top border in --line and a 20px grid gap [scrawl]. The stage section is max-width 1240px with padding 8px 20px 40px [scrawl].

## 2. Product components

**Nav.** It is 58px tall, with the brand at left (icon plus wordmark) and links at right with a gap of about 22px. The last item is a quiet pill: background `rgba(255,255,255,.1)`, padding 7px 14px, radius 999px, 14px text [scrawl]. Nothing is sticky and nothing is blurred. [skulk] and [hex] carry only 1-3 links.

**Hero object recipe** (draw it; never use an emoji or an app tile). Build it from 3-6 layered shapes. The base gets a radial-gradient body (highlight at 30% 25%, mid tone, near-black edge). Add one crisp specular arc in white at 70% opacity, then an ambient glow behind it: a 240-320px blurred radial disk in the object's color at 15-25% opacity. Add a 1-2px contact shadow under it. Give it a 3D tilt (rotate -15 to -30deg) so it reads as an object, not an icon. Size: 90-130px for a brush or tool [scrawl], about 190px for a character on a key [hex], two 34x10px almond eyes with an 80px red glow for a mood object [skulk]. Hero vertical rhythm at 1440x900: the object's top sits at y≈110-160, the headline baseline about 70px below the object, and the CTA at y≈365-480.

**Primary button** (one per fold):
```css
.btn-primary { background:#f5f5f7; color:#000; font:600 15px var(--sans); padding:13px 22px 13px 20px;
  border-radius:999px; box-shadow:0 10px 30px rgba(255,255,255,.07); transition:transform .15s, background .15s; }
.btn-primary:hover { transform:translateY(-1px); } .btn-primary:active { transform:scale(.98); }
```
Put a platform glyph (Apple logo) before the label. Under it, add a meta line ("Version x · chip · OS") and a muted "Other platforms ⌄" disclosure that opens a small table of platforms and a brew command [scrawl].

**Keycaps** (inline in text and in tables):
```css
kbd { display:inline-grid; place-items:center; min-width:24px; height:24px; padding:0 6px; border-radius:6px;
  background:linear-gradient(#2c2c2e,#1f1f21); box-shadow:inset 0 1px 0 rgba(255,255,255,.1), 0 1px 0 #000;
  font:13px var(--sans); color:var(--fg); vertical-align:middle; }
```
Use the symbols ⌥ ⇧ ⌘ and write "esc" and "click" as words. Put 4px between caps [scrawl].

**Segmented switch** (above the stage, for choosing a demo variant): a pill track with background `rgba(18,18,24,.42)`, padding 4px and `inset 0 .5px 0 rgba(255,255,255,.28)`. The active segment is a lighter pill, 38px tall, 14px/550 text, with an icon. The thumb slides with `transform .24s cubic-bezier(.22,1.35,.36,1)` [scrawl]. [hex] uses a flatter version for OS tabs.

**Feature card:**
```css
.card { background:#161618; border-radius:16px; overflow:hidden;
  box-shadow:0 0 0 1px rgba(255,255,255,.09), inset 0 1px 0 rgba(255,255,255,.06); }
.card .art { height:~300px; background: radial-gradient(at 70% 0%, rgba(90,80,200,.18), transparent 60%), #0e0e12; }
.card .copy { padding:20px 22px 24px; }
```
The top half of each card is a **mini animated diagram** of one mechanism: a timeline with event dots, a waveform plus caption, a cropped thumbnail, a terminal line typing. It is never an icon. Cards sit in a 2-column grid with a 20px gap [scrawl].

**Controls table:** the title sits in a left column (about 300px). On the right is a 2-column grid of rows, each a keycap group (about 128px) plus a 15px muted description. Rows are about 46px apart [scrawl].

**Install / copy blocks:** a card with a header row (mono label such as "Homebrew" or "Terminal" or "For agents", 12px muted) and a small Copy button (`rgba(255,255,255,.08)`, radius 6px, 12px). A body follows with `$`-prefixed lines. The left column holds the primary button again [scrawl]. [roll] packs a single pill: `bun | npm | pnpm` tabs plus the command plus Copy.

**Object hero** [hex], for single-gesture products. From the top:
1. Nav: a 13px brand at .1em tracking with a small line glyph, and one link at right (GitHub with icon, 13px muted). Padding is 48px top and 72px sides.
2. Hero object of about 190px: a glossy black character (radial highlights, 2px white specular arc, simple eyes) sitting on a large keycap of about 110px square (radius 14px, gradient #2a2a2c to #111, inset top highlight, the ⌥ glyph top-right, "option" label bottom-left at 13px). A soft dark halo sits behind it. Under it, "Click to play" at 12px muted. Pressing the key runs a short scripted moment: the character listens, a waveform appears, words type out.
3. Headline at 80-88px, weight 540, -0.055em, one line, about 64px below the object.
4. Lede at 18px/1.65, muted, max 480px, two lines.
5. OS segmented control: a pill row with a 1px #222 border, the active segment on #1c1c1e, items 14px with icons.
6. A table card 680px wide with radius 12px and a 1px rgba(255,255,255,.08) border. It has two rows of 52px: "Download" (14px/600) | meta (13px muted) | a white 34px square icon button, and "Homebrew" | mono command | a dark copy icon button.
7. Footer: one centered muted copyright line. The whole page fits in one 1440 x 1030 viewport.

**Footer:** a single row with the wordmark and GitHub. No sitemap and no newsletter [scrawl] [skulk].

## 3. Stage: how to build the demo

Reference: the Scrawl desktop demo [scrawl], the Rolling Number live hero [roll] and the Visual Types stage [types].

- **Above the frame:** when the demo has variants (Mac / iPhone, CLI / app), add a segmented switch centered 40-60px above it [scrawl].
- **Frame:** 1200 x 720, radius 16px, `box-shadow:0 0 0 1px rgba(255,255,255,.09), 0 40px 120px -20px rgba(0,0,0,.8)`. The ring is always neutral white at 9%. Never tint the frame border, and never give it a colored glow; the color lives only in the wallpaper inside. The wallpaper is dark indigo #0c0b16 with two radial glows: violet `rgba(96,80,230,.55)` from the top right and magenta `rgba(204,62,128,.34)` from the bottom left [scrawl].
- **World:** a fake OS menubar (26-30px, 13px text, app name bold, clock "9:41"), plus 1-2 fake windows. The **sample app** has realistic, specific data: service names, short hashes, "97.6%", "p95 9m 40s", status dots, a sidebar with counts. A second window (a terminal or agent) waits empty. Sizes are true to the OS: 13px UI text, 12px mono rows, 6-8px radii.
- **Beats:** 4-6 named chapters, each 3-6s, for about 20-30s total. Show the problem, act, show the tool's own UI (record bar with timer, Cancel, Finish), show its marks (hand-drawn red ellipse, numbered red pins 18px with a white 1.5px ring, curved arrow, a speech-caption bubble with a waveform icon), the hand-off (processing toast, then the payload landing in the agent window and a diff streaming in line by line), and the fixed state.
- **Cursor:** a real macOS-style arrow moves between targets with easing. Clicks show a ring.
- **Transport bar** under the frame: round play/pause and restart buttons (34px), a "Sound" pill, and segmented progress tracks, one per beat. Track width is proportional to beat length, 4px gap, labels "1 Broken" style at 12px with the number in --faint. The current beat label is in --fg [scrawl].
- **Start:** autoplay muted when in view. A centered frosted "▶ Play with sound" pill (52px tall, 16px/600) sits over the stage before interaction.
- **End card:** dim the stage and show a "↻ Replay" pill and one next-step pill ("Watch iPhone version →").
- **Live-data variant** [roll]: the hero number or chart is driven by something true right now (time on page, a counter) so it moves on load without a script.

Keyframes worth reusing (names are descriptive): enter (opacity 0 plus translateY 4px), sheet-in (translateY 4px plus scale .985), paste-in or island-in (scale .96), diff-line-in (translateY 2px, staggered about 40ms), breath (opacity 1 to .72 loop for "Live"), halo (a click ring scaling .4 to 1 while fading), tblink (cursor blink) [scrawl].

## 4. Mono mode tokens and components

```css
:root {
  --paper-bg:#000; --paper-fg:#e7e5e4; --paper-fg-bright:#fafaf9;
  --paper-fg-muted:#a8a29e; --paper-fg-dim:#57534e; --paper-accent:#fde047;  /* [home] :root */
  --label:#78716c;  /* stone-500, all labels and secondary lines [home] */
  --chip-bg:#1c1917; /* stone-900 */
  font-family:"Commit Mono", ui-monospace, monospace;
}
```

| Role | Value | Source |
|---|---|---|
| Body | 16px / 24px, #e7e5e4 | [home] |
| Group label | 14px / 20px, letter-spacing .05em, UPPERCASE, stone-500 | [home] |
| Row title | 16px, #e7e5e4. Row description 14px stone-500, 4px below | [home] |
| Chip (APP / TUTORIAL) | 12px/700, stone-500 on stone-900, padding 4px 6px, radius 4px, right-aligned | [home] |
| Dates and counts | 12px / 16px stone-500. Star counts get a 12px star glyph | [home] |
| Bold in prose | 700, same color | [home] |
| Hover | color → yellow-400 #facc15, `transition: color .15s cubic-bezier(.4,0,.2,1)` | [home] |
| Lesson body | 18px / 31.5px, tracking .02em, #f1efe8 | [types] [inst] |
| Panel labels | 13.5px, tracking .05-.3em, uppercase, 40% white | [types] [inst] |

**Index layout** [home]: `display:flex; height:100vh; overflow-x:auto`. Each column is `flex:0 0 512px; height:100vh; overflow-y:auto` with hidden scrollbars and `border-right:1px solid #292524`, and has 48px padding (415px of content). At 1440 the third column is clipped at x=1440. Keep that.

- Column 1: a marquee row (24px tall, content width, `mask-image:linear-gradient(to right,transparent,#000 30px,#000 calc(100% - 30px),transparent)`) at y=48. A 415 x 293 photo follows at y=100 with no radius, then the "INTRO" label 32px below, then 16/24 prose with **bold** for names and links, then a wave, then LINKS (20px icon plus 16px label, rows 40px apart).
- Column 2: ASSORTED PROJECTS (rows 72px apart: title 16px, description 14px stone-500, chip right), a wave, OPEN SOURCE (title, description, ★ count right in 12px).
- Column 3: VIDEOS. Each item is a 415 x 233 thumbnail with no radius, with an eye icon and "9.0K" (12px/300, white 80%) overlaid at its bottom left. Then the title at 16px, then the date at 12px stone-500. Items are 24px apart. POSTS and TALKS follow in further columns.
- **Wavy divider:** an SVG 512 x 2 viewBox stretched to 16px tall, a sine of period 32px, stroke #262626, spanning the full column width with no padding.
- Fixed top-right controls: a 12px pause glyph (pauses all animation) and a 12px circle (cycles theme), both stone-600.

**Tool layout** [types] [inst]: one centered column of stacked panels, 755px wide [inst] or 954px wide [types]. There is no page chrome outside it, just black on either side. Panels share 1px borders: rows inside a panel are divided by full-width rules, and header controls sit in cells split by vertical rules.

Typical stack, top to bottom:
1. Header row, 48-54px: a glyph plus an uppercase tracked title (13.5px, .1em) at left. At right, cells of icon buttons (about 36px squares, each with a 1px border) or a SIGN IN cell, then a progress readout ("0 / 149" plus a thin track) and a sound cell.
2. Marquee row, 54px: one line of mono text in 60% white, with the active item in bright white and bold.
3. Keyboard legend row: arrow glyphs plus a label in muted 13.5px, and credit at the right.
4. Call row: "↓ PRESS DOWN TO BEGIN" or a GET STARTED → cell.
5. Section label panel ("FOUNDATION") in 40% white.
6. Lesson panel. Its header row has the title in uppercase plus a step-dot pager at the right (small 6px squares). Below is a prose cell (18px/31.5, .02em, 80% white, the key phrase in bold white, on #0b0b0b). Then a **dot-grid stage cell** (background #050505 with 1px dots every 16px at about 15% white) with the centered animated subject: bordered boxes of mono text, code-blue #8ab4f8-ish tokens and ↓ arrows. Then a caption cell with inline code chips (background #1a1a1a, 2px radius).

Chapter lists [inst]: rows about 110px tall, with the title at 20px/500 white and the description at 15.75px in 60% white. A hollow 12px circle at the right shows the status. Locked rows are dimmed to 40% with a "LATER ◔" tag. The one filled control is a small white rectangle with black uppercase text ("JOIN US", 0 radius).

Hero object for a tool: a rotating ring of uppercase text (letters set on a circle, about 12s per turn) around concentric 1px circles and a dot, centered in a dot-grid cell about 370px tall [inst].

Visual Effect variant [vfx]: a 383px sidebar of API names (14px, # group labels in 30% white). The content column is 768px of rounded cards (radius 12px, background #161616, 1px #262626 border). Each card has an icon tile and a bold mono title plus a description, then an interactive node row, then a syntax-colored code line (keywords #c678dd, functions #61afef, numbers #e5c07b). A SOUND ON pill toggle sits in green #4ade80.

**Panel style** [types] [inst] [vfx]: stacked rectangular panels with a 1px `#222` border (`#333` when active), 0 radius, and a header strip with an uppercase label left and controls right. Include a keyboard legend row ("← → Switch · ↑ ↓ Step · M Sound") and a **dot-grid** stage background (1px dots about 16px apart at 10-15% white). Accent green #34d399 marks success [inst].

**Marquee:** one line of uppercase mono, italic label plus bold statement, separated by a ⊙ or • glyph. It moves at about 100px/s, and a fixed pause control sits top right [home]. [inst] uses a marquee of numbered real testimonials. [types] uses a marquee of deadpan fake ones.

## 5. Essay mode tokens [post]

- Serif (valkyrie, a commercial face). Body 22px / 35.2px, #d8d5cf, **text-align: justify**. h1 48px/400/48px, -0.025em, #e5e2df. h2 32px/600. h3 26px/500.
- Column 624px. The top row is "JAN 13, 2025" left and "1 MIN READ" right: Commit Mono 12px, .18em tracking, uppercase, #a0988b, with a 1px hairline under it.
- Cover image 624 x 400, radius about 6px, a painted or AI-oil style surreal image (troll with phone, onion in space).
- Inline code: Commit Mono at .875em on `oklab(.28 0 0 / .08)`. Code blocks: Commit Mono 22px on #080808, breaking out to 900px.
- Ends with "← BACK HOME" in mono caps.

## 6. Motion table

| Use | Duration | Easing | Source |
|---|---|---|---|
| Link or nav hover color | 150ms | cubic-bezier(.4,0,.2,1) | [home] |
| Button hover lift / press | 150ms / 120ms | ease-out | [scrawl] |
| Segmented thumb, pill toggles | 240-380ms | cubic-bezier(.22,1.35,.36,1) (overshoot) | [scrawl] |
| Panel or sheet movement | 300ms | cubic-bezier(.2,.8,.2,1) | [scrawl] |
| Entrances (sound wave, island, paste) | 240ms, stagger 45ms | cubic-bezier(.22,1,.36,1) | [scrawl] |
| Body theme switch | 500ms | background-color, color | [home] |
| Marquee | ~100px/s linear | — | [home] |
| Numbers | roll digit wheels and retarget mid-flight (interruptible) | spring | [roll] |

He gave whole video series to spring and interruptible animation (YouTube 2023), so prefer springs or overshoot curves to linear tweens for anything the user triggers.

## 7. Copy voice

**Product pages:** short declaratives with full stops. The outcome comes first, then the exact mechanism.
- Headline shapes: "[Verb] [object] [outcome]." / "[Action]. [Result]." / two lines of cause and effect.
- The lede names the literal input and output: key, gesture, where the result goes.
- Card titles state a behavior ("Frames only when…", "Cropped to where…"). Bodies give one concrete sentence with real nouns, quoted trigger words and numbers.
- Meta is facts joined by middle dots: version · chip · OS.
- Footer and README asides are dry ("Maybe you'll find them useful. Maybe not. Goodbye.").

**Personal and essay pages:** first person, mock-grandiose, academic vocabulary used for comic effect ("transmogrification", "vivisecting", "ovoid conglomerate"). Titles are alliterative or absurd ("Implicits for Hypothetical Babies"), and an all-caps lead-in plus an em-dash twist works ("BECOME THE ENEMY — …"). Intros are disarmingly plain ("I have written a lot of code."). Use emoji only as a deadpan sign-off.

**READMEs:** the H1 is the name, the next line is a one-sentence promise, then Install (brew first) and an Agents or "For coding agents" section. Usage is commented shell. Bullets get bold lead-ins. No badges wall.

## 8. Iconography and imagery

- Product: a single skeuomorphic 3D app icon or mascot as the hero object (paint brush [scrawl], round-faced character on an Option key [hex], glowing red eyes in darkness [skulk]). Use system-style line icons (SF Symbols look, 16px, 1.5px stroke) in fake UI and the Apple glyph on buttons.
- Mono: Phosphor-style 20px glyphs inline (X, YouTube, GitHub) [home], and the ⊙ separator.
- Thumbnails and covers: lurid, painterly, absurd (oil-painting trolls, cosmic onions, comic skulls). They are the loud part, so the layout stays quiet around them.
- Avatars in fake UI use initials on an orange gradient circle.

## 9. Fonts and substitutes

| His font | Where | Free substitute that renders |
|---|---|---|
| Commit Mono | Mono mode, code | Same font: `https://cdn.jsdelivr.net/npm/@fontsource/commit-mono@latest/{300,400,700,400-italic}.css`, family `"Commit Mono"` |
| SF Pro (system) | Product | `-apple-system` (macOS), then Inter |
| Inter Variable | [hex] | Google Fonts Inter (enable cv/ss features above) |
| Geist / Geist Mono | [skulk] | Google Fonts Geist, Geist Mono |
| JetBrains Mono | terminal in stage | Google Fonts or Bunny Fonts |
| valkyrie (commercial) | Essay | Crimson Pro or Source Serif 4 |
