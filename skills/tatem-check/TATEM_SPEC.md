# Tatem spec

What "be more Tatem" means, as rules you can check on a screenshot. Built on 2026-11-26 from real Tatem screens (`~/.buzz/RESEARCH/tatem-reference/`) and from Sebastian's own corrections in the Big Bear Wonder chat.

How to read a rule:

- **ID** is what the verifier cites. **Tier** is the default: P1 must fix, P2 should fix, P3 polish.
- **Ref** names the reference screen in `references/screens/` (or `RESEARCH/tatem-reference/`).
- **Seb** marks rules that come from one of Sebastian's past corrections, with his words.
- **Palomar** marks the few places Sebastian has decided to differ from Tatem. Do not flag those.

Measurements come from Tatem's own vector mock (`web-hero-list-1.png`, 1352 px wide) unless a rule says otherwise. The app captures agree within a few pixels once you allow for zoom.

When the marketing mock and the real app disagree, the real app and Sebastian's corrections win. Example: the mock shows counts on the tabs; Sebastian said "counts in the sidebar not topbar".

---

## 1. Layout and columns

One sidebar on the left, one content column on the right. Nothing else.

| ID | Rule | Tier | Ref |
|---|---|---|---|
| L1 | Exactly two columns: a left sidebar (about 224 px) and the content column. No third column, no right panel, no inspector, no AI panel. | P1 | 08, hero |
| L2 | Sidebar top row: avatar with a small chevron on the left, then search and compose icons on the right. No logo at the top. | P2 | 08, hero |
| L3 | Sidebar list, in this order and these words: Inbox, Starred, Sent, Drafts, Done, Spam, Trash, then "Labels ›". Inbox shows its count on the right. Nothing else in the list. | P1 | 08, 12 |
| L4 | The wordmark sits at the bottom-left of the sidebar: small mark + lowercase name ("tatem"; for us "palomar"). | P2 | 08 |
| L5 | Labels expand inside the sidebar, indented under "Labels ⌄", plain text, no icons, no counts. | P2 | 09 |
| L6 | The open thread is a centred reading column (about 590 px of text inside a card about 640 px wide at 1440). No list pane beside it. | P1 | 11, 12 |
| L7 | Overlays (command menu, more menu, label picker, dialogs) float over the page. They never push or resize the columns. | P2 | 25, 33 |
| L8 | Palomar: a narrow icon rail left of the sidebar is allowed (Sebastian, "we're going to move to an icon rail on the left hand side for different workspaces"). It may hold only workspaces that exist today, so only Mail. | Seb | — |

Seb: "remove the pal side bar until we figure out what the ai shape is", "remove the pal right bar everywhere", "remove web from the sidebar", "remove calendar only inbox for now", "get rid of the files thing".

## 2. List row anatomy

Left to right, one line, in this order:

1. **Unread dot**: 6 px, blue (#386CF4), only on unread rows. Read rows keep the space empty.
2. **Sender**: fixed column (about 240-260 px), regular weight, white 95%. Thread count follows in muted grey ("Mike 4").
3. **Subject**: white 95%, medium weight (500), never bold.
4. **Preview**: same size, muted (white 55-65%), runs on the same line and truncates with an ellipsis.
5. **Label chips** (optional): dot + label name, 23 px tall, thin outline, right-aligned before the date.
6. **Date**: right-aligned, muted. Time for today ("7:51 AM"), else "Nov 25". It is a date, not a status.

| ID | Rule | Tier | Ref |
|---|---|---|---|
| R1 | A row is one line: dot, sender, subject, preview, optional labels, date. No second line, no snippet block. | P1 | 08, hero |
| R2 | No status words on rows: no "Reply ready", "Needs your answer", "Reminder ready", "Ready to send", "Draft ready", "Held". | P1 | 08 |
| R3 | No avatars, sender photos or initials in rows. | P1 | 08 |
| R4 | No coloured badges, pills or counters in rows other than label chips and the muted thread count. | P1 | 08 |
| R5 | Label chips look like Tatem's: small dot + text, 23-24 px tall, thin outline or faint fill, muted text, placed just before the date. | P2 | 09, hero |
| R6 | Subject is medium (500) and white; sender regular (400-450) and white; preview regular and muted. Nothing in the row is bold (600+). | P2 | hero |
| R7 | The date column is muted and the same size as the row text. It is never white, never bold, never coloured. Words that are not dates ("No draft", "No date") do not go there. | P2 | 08, hero |
| R8 | Row text is one size (13-14 px app, 14 px mock). No mixed sizes within a row. | P2 | hero |
| R9 | Hover or focus shows three quiet icons where the date was: done (✓), trash, ⌘ (more). Not more, not coloured. | P3 | 08 |
| R10 | Row background: none at rest. The focused row may get a faint white fill (about 6%). No borders or dividers between rows. | P2 | 08, hero |
| R12 | The list is flat: no section headings ("Kept this week", "Earlier") and no group dividers inside it. Grouping is done with split tabs. | P2 | 08, hero |
| R11 | Palomar: the file label ("412 Coral Way") is a label chip and is allowed. A due day may replace the date only if it is styled exactly like the date (muted). | Seb | — |

Seb: "get rid of reply ready needs your answer", "please follow the reference more closely on labels".

## 3. Toolbar and labels (exact words)

**List header** (top of the content column, about 60 px tall): the view's name or the split tabs, then the split-settings icon (sliders). Nothing on the right.

- Tatem split names: "Important & Other", "Team", "Calendar". Palomar's approved splits: "Needs you", "To read", "Waiting", "Promised".
- Selected tab: 32 px tall, faint fill (#FCFCFC at 16%), 6-8 px radius. Others are plain text.

**Thread toolbar** (one row above the subject):

- Left: back "‹", up, down, then the counter "5 / 7" (current white, total muted).
- Right, in this order: star, remind/snooze, done (✓), trash, more ("…").
- Under it: the subject (about 20 px, regular weight), then label chips.

**Message**: sender name + "›" (no email address), date right-aligned. Collapsed messages are one line: sender ›, preview, date.

**Message actions**: one row under the body: reply, reply all, forward, ⌘. Icons only.

**Composer**: inside the same thread card, below the message. Bottom row: attach, snippets "{}", schedule (clock) on the left; "Discard" (text) and "Send" (quiet grey button) on the right. Signature line "Sent from Tatem" style.

| ID | Rule | Tier | Ref |
|---|---|---|---|
| T1 | List header holds only the view name or split tabs plus the split-settings icon. No summary line, no stats, no greeting, no "Start with …" button, no search field. | P1 | 08, hero |
| T2 | Tabs show no counts. Counts live in the sidebar only. | P1 | Seb |
| T3 | Tab labels are plain words, 1-2 words each, sentence case. | P2 | hero |
| T4 | Thread toolbar is exactly: ‹ ↑ ↓ n / N on the left; star, snooze, done, trash, … on the right. No text buttons, no extra actions. | P1 | 11, 12 |
| T5 | Subject line about 20 px, regular weight, white; label chips directly under it. | P2 | 11, 12 |
| T6 | Sender line is the name + "›". No email address, no avatar, no "to me". | P2 | 12 |
| T7 | Message actions are four icons in one quiet group: reply, reply all, forward, ⌘. | P2 | 12 |
| T8 | Reply composer sits inside the same card, below one thin line. No card inside a card, no box around the draft. | P1 | 29, 38 |
| T9 | Composer buttons read exactly "Discard" and "Send". Send is a quiet grey button, not brand blue, not white. | P2 | 29 |
| T10 | Menu items are verb + object in sentence case: "Mark thread done", "Star thread", "Block sender", "Copy subject". | P2 | 41, 42 |
| T11 | Toasts are past tense, verb first, no period: "Marked thread done", "Copied subject", "Changed theme to dark". | P2 | 34, 40 |
| T12 | Empty list text is exactly "No emails here." | P2 | 07 |
| T13 | No exclamation marks, no AI flourish, no marketing copy anywhere in the product UI. | P2 | — |

Seb: "remove the '3 are due today' slop", "remove the start with dana ruiz button", "also counts in the sidebar not topbar", "Pal Move Line — slop", "the email page should resemble the reference much more closely".

## 4. Density

| ID | Rule | Tier | Ref |
|---|---|---|---|
| D1 | Row height 40-48 px (mock 48, app about 42). | P3 | hero, 08 |
| D2 | Sidebar items 32 px tall, 4 px apart. | P3 | hero |
| D3 | Row text 13-14 px; sidebar 13-14 px; subject title 18-22 px; body 14-16 px. | P2 | hero, 12 |
| D4 | One type family (Inter or the product sans). No serif in the chrome. | P2 | hero |
| D5 | Generous empty space below the last row. The list never fills gaps with cards, tips or illustrations. | P2 | 08, 07 |
| D6 | The split tabs line up with the left edge of the sender column (or the list's left padding). | P2 | Seb |

Seb: "fix the spacing for needs you to read waiting promised".

## 5. Colour and surfaces

| ID | Rule | Tier | Ref |
|---|---|---|---|
| C1 | Dark, near-black, neutral grey. App ground about #141414, cards about #1c1c1c-#212121, menus #212121-#222224. No tinted or coloured surfaces. | P3 | 29, 41 |
| C2 | The only accent is blue #386CF4, used for unread dots, the selected-checkbox state and links. Never for buttons, tabs or the Send button. | P2 | hero |
| C3 | Text has three steps: white 95% (primary), white 55-65% (secondary), white 40% (counts, totals). | P3 | hero |
| C4 | No gradients, glows, shadows-as-decoration or photos in the product chrome. | P2 | — |
| C5 | Status is never colour-only; Tatem shows almost no status at all. Red is reserved for destructive actions ("Delete workspace"). | P2 | 21 |
| C6 | Label dots may be coloured (orange #FFAD47, green #43D692, …). Nothing else in a row is coloured. | P3 | hero |

## 6. Where actions live

| ID | Rule | Tier | Ref |
|---|---|---|---|
| A1 | Row actions appear only on hover/focus, in the date slot (✓, trash, ⌘). | P2 | 08 |
| A2 | Thread actions live in the top-right toolbar and the "…" more menu. Nothing floats in the body. | P1 | 33 |
| A3 | The "…" more menu: Mark done, Mark trash, Mark spam, Unmark read, Star thread, Unsubscribe, Block sender, Labels, Copy thread URL, Copy subject, Copy sender name, Copy sender address, Open command menu. Each with its key on the right. | P3 | 33 |
| A4 | Everything is also in the command menu (⌘K). | P2 | 41-45 |
| A5 | Command menu: top-anchored panel about 760 px wide, placeholder "Enter a command or search...", grouped items (Actions, Navigation, Miscellaneous, Account, Search, Help), icon left, key right, frosted panel. Palomar: Sebastian accepted a dimmed, blurred page behind menus (it fixed the cut-off words in PC10), so dimming is not flagged. | P2 | 25, 41, 43 |
| A6 | Confirmations are small dialogs with two text actions and their keys ("Block  Enter", "Cancel  Esc"). | P3 | 47 |
| A7 | Feedback is a toast at the bottom-right: check icon, past-tense text, × close. Toasts stack. | P2 | 34 |
| A8 | No primary call-to-action buttons in the inbox or thread. The only filled button is Send. | P1 | 08, 12 |

## 7. Keyboard hints

| ID | Rule | Tier | Ref |
|---|---|---|---|
| K1 | Keys are shown only in menus (right-aligned, muted), in tooltips on hover ("Open command menu ⌘ K", "Navigate down J") and in the shortcuts panel. Never as permanent hint bars on the page. | P2 | 25, 31 |
| K2 | Mac symbols: ⌘ ⇧ ⌫ ↑ ↓, single letters (E, S, P), sequences written "G then I". | P2 | 17, 31 |
| K3 | Core keys: ⌘K command menu, ? help, / search, ⌘↩ send, ⌘Z undo, J/K or ↑/↓ move, Enter open, Esc close, E done, S star, R reply, F forward, C compose, L label, P spam, ⌘⌫ trash, ⌘U unsubscribe, [ hide sidebar, G then I/S/D/N/E/P/T/L/G go to views. | P3 | 17, 31 |

## 8. Empty, loading and error states

| ID | Rule | Tier | Ref |
|---|---|---|---|
| E1 | Empty list: the header stays, and one muted line "No emails here." sits top-left where the first row would be. No illustration, no photo, no stats, no button. | P2 | 07 |
| E2 | Loading: a small spinner with "Loading label..." centred in the content column. No skeleton rows. | P3 | 32 |
| E3 | Settings empty states are one sentence in a card plus one text button ("To block a sender, … Go to Inbox"). | P3 | 30 |

Note: the current Big Bear inbox-zero screen uses a full-bleed photo, borrowed from Superhuman. That is a deliberate departure from E1; the verifier reports it as P2 until Sebastian approves it as a Palomar exception.

## 9. What Tatem does NOT have

Each of these is a P1 if it appears on an inbox screen:

| ID | Not in Tatem |
|---|---|
| N1 | A right sidebar or AI panel of any kind ("Pal" panel, assistant rail, inspector). |
| N2 | Extra navigation in the sidebar: Files, Web, Calendar, Promises, Contacts, Tasks, Today. |
| N3 | Summary or briefing lines above the list ("3 are due today", "Pal wrote 7 replies", "Good morning"). |
| N4 | Status chips, AI labels, priority flags or "ready" markers on rows. |
| N5 | Avatars in rows or message headers. |
| N6 | Call-to-action buttons in the list header ("Start with Dana Ruiz", "Review all"). |
| N7 | Warning banners or nanny text inside an email ("we're not here to be their mom"). |
| N8 | Cards inside cards (a boxed draft inside the message card). |
| N9 | Counts on tabs. |
| N10 | Persistent keyboard-hint bars, onboarding tips pinned to the page, or explanatory captions. |
| N11 | Decorative gradients, glows, illustrations or photos in the product chrome. |
| N12 | Brand-blue filled buttons. |

Seb: "I do not understand why we are trying to reinvent the wheel here", "before we can make an ai inbox we need to make an inbox", "Held Warning Text — remove the warning text element, we're not here to be their mom".

---

## Past corrections this spec encodes

| # | Sebastian said (Big Bear Wonder chat, 2026-11-26) | Rules |
|---|---|---|
| PC1 | "Remove the web/calendar thing" / "remove web from the sidebar" / "remove calendar only inbox for now" | N2, L3, L8 |
| PC2 | "get rid of the files thing" | N2, L3 |
| PC3 | "fix the icon for compose" | L2 |
| PC4 | "fix the spacing for needs you to read waiting promised" | D6 |
| PC5 | "remove the '3 are due today' slop" | N3, T1 |
| PC6 | "remove the start with dana ruiz button" | N6, T1, A8 |
| PC7 | "remove the pal side bar until we figure out what the ai shape is" | N1, L1 |
| PC8 | "redo the logo" (logo at the top of the rail) | L2, L4 |
| PC9 | Reply drawn as a box inside the email card ("Is this weird? What does Tatem do?") | T8, N8 |
| PC10 | Command menu showed cut-off words around it | L7, A5 |
| PC11 | "get rid of reply ready needs your answer" | R2, N4 |
| PC12 | "please follow the reference more closely on labels" | R5 |
| PC13 | "our logo in the bottom left, say palomar" | L4 |
| PC14 | "counts in the sidebar not topbar" | T2, N9 |
| PC15 | "remove the pal right bar everywhere" | N1, L1 |
| PC16 | "the email page should resemble the reference much more closely" (back ‹, ↑↓ n / N, chips under subject, name › without address, 16 px body, reply/reply all/forward/⌘ group) | T4, T5, T6, T7, D3 |
| PC17 | "Pal Move Line — slop" | N3, T13 |
| PC18 | "Held Warning Text — remove the warning text element" | N7 |
