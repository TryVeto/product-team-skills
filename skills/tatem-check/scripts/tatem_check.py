#!/usr/bin/env python3
"""Tatem check: does an inbox screen look and behave like Tatem?

Three layers, merged into one tiered fix list:
  1. det        deterministic checks on a Wonder artboard's JSX (get_element_code output)
  2. questions  Jev yes/no questions per spec rule, sent with mcp__buzz__decisions_ask
  3. vision     a side-by-side judge (the calling agent), recorded as JSON
Then `report` merges all three and gives a verdict: on Tatem / partly / off.

Usage:
  tatem_check.py det --code artboard.jsx [--tokens palomar-tokens.json] [--state list] [--name NAME] > det.json
  tatem_check.py questions --state list --candidate notes.txt > ask.json
  tatem_check.py report --name NAME --state list --det det.json [--jev jev.json] [--vision vision.json] [--md out.md] > report.json
  tatem_check.py refs --state thread
  tatem_check.py calibrate --reports DIR
Standard library only.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
DEFAULT_TOKENS = os.path.join(SKILL, "references", "palomar-tokens.json")
SCREENS = os.path.join(SKILL, "references", "screens")

STATES = ["list", "thread", "reply", "empty", "command", "menu", "toast", "compose"]

# Reference screens per state, and a plain description of the reference
# (Jev gets text only, so the reference has to be described).
REFS = {
    "list": (["web-hero-list-1.png", "tatem-08-message-list.jpg", "tatem-09-labels-rail.jpg"],
             "Tatem inbox list, dark. Left sidebar about 224px: avatar+chevron, search and compose icons on top; "
             "then Inbox (count right), Starred, Sent, Drafts, Done, Spam, Trash, 'Labels >'; wordmark 'tatem' bottom-left. "
             "Content column: header with split tabs as plain words (selected tab has faint fill, no counts) and a sliders icon, nothing else. "
             "Rows are one line, about 42-48px, no dividers: small blue unread dot, sender (regular weight), subject (medium, white), "
             "muted preview on the same line, optional label chips (dot + name, thin outline), muted date right-aligned. "
             "No avatars, no status words, no summary line, no buttons, no right panel."),
    "thread": (["tatem-12-thread-view.jpg", "tatem-11-open-email.jpg", "tatem-33-thread-actions-more-menu.jpg"],
               "Tatem open thread, dark. Same left sidebar. Toolbar row: left '<', up, down, counter '2 / 6'; right star, snooze, done, trash, '...'. "
               "Centred column about 640px: subject about 20px regular, label chips under it. Earlier messages collapsed to one line in quiet cards "
               "(sender >, muted preview, date). Last message expanded in a card: sender name + '>' (no email address, no avatar), date right, "
               "body 14-16px, then one quiet row of four icons: reply, reply all, forward, command. No right panel, no banners, no AI blocks."),
    "reply": (["tatem-29-inline-reply.jpg", "tatem-38-rich-text-reply.jpg"],
              "Tatem inline reply. The reply continues inside the same thread card below one thin line: recipients, formatting toolbar, body, "
              "'Sent from Tatem' signature, a '...' quoted-text toggle; bottom row: attach, '{}', clock on the left, 'Discard' text and a quiet grey "
              "'Send' button on the right. No box inside the card, no blue button, no AI banner."),
    "empty": (["tatem-07-empty-inbox.jpg", "tatem-10-split-inbox.jpg"],
              "Tatem empty list. Header (view name or tabs + sliders icon) stays; one muted line 'No emails here.' top-left where the first row "
              "would be. No illustration, photo, stats or button."),
    "command": (["tatem-41-command-bar-actions.jpg", "tatem-25-command-menu.jpg", "web-changelog-0.1.4-unsubscribe-block-dark.png"],
                "Tatem command menu. A frosted dark panel about 760px wide anchored near the top of the content column, page behind not dimmed. "
                "Large placeholder 'Enter a command or search...'. Items grouped (Actions, Navigation, Miscellaneous, Account, Search, Help); each "
                "item: small icon left, 'Mark thread done' style label, key right ('E', 'S', 'G then I', '⌘ ⌫'). No AI entries."),
    "menu": (["tatem-33-thread-actions-more-menu.jpg"],
             "Tatem '...' more menu: small dark panel under the toolbar, plain items: Mark done, Mark trash, Mark spam, Unmark read, Star thread, "
             "Unsubscribe, Block sender, Labels, Copy thread URL, Copy subject, Copy sender name, Copy sender address, Open command menu; keys right."),
    "toast": (["tatem-34-trash-done-toasts.jpg", "tatem-40-copy-toasts.jpg"],
              "Tatem toasts: bottom-right, stacked, dark pill-cards with a check icon, past-tense text ('Marked thread done', 'Copied subject'), "
              "and an x close. No colour, no progress bars."),
    "compose": (["tatem-38-rich-text-reply.jpg", "tatem-28-recipient-autocomplete.jpg"],
                "Tatem compose: plain To and Subject lines, body, signature, bottom row attach/{}/clock left and Discard + quiet grey Send right."),
}

# Spec rules used by the questions layer. YES always means "matches Tatem".
QUESTIONS = {
    "common": [
        ("L1_two_columns", "P1", "Is the screen exactly a left sidebar plus one content column, with no right-hand panel, AI/assistant panel or third column? (A narrow icon rail at the far left that only holds 'Mail' is allowed.)"),
        ("L3_sidebar_items", "P1", "Does the sidebar list only Inbox, Starred, Sent, Drafts, Done, Spam, Trash and Labels, in that order, with nothing else such as Files, Web, Calendar or Promises?"),
        ("L4_wordmark", "P2", "Is the product wordmark at the bottom-left of the sidebar, and is there no logo at the top of the sidebar or rail?"),
        ("C4_no_decoration", "P2", "Is the chrome free of gradients, glows, illustrations and photos?"),
        ("N1_no_ai_surface", "P1", "Is the screen free of AI surfaces: no assistant panel, no AI summary line, no 'Ask Pal' or 'Written by Pal' markers?"),
        ("T13_plain_copy", "P2", "Is all visible copy plain and short, with no exclamation marks, no marketing words and no explanatory captions or tips pinned to the page?"),
    ],
    "list": [
        ("T1_header_only_tabs", "P1", "Does the list header hold only the view name or split tabs plus one settings icon, with no summary line, stats, greeting or button?"),
        ("T2_no_tab_counts", "P1", "Are the split tabs free of counts or numbers?"),
        ("R1_one_line_rows", "P1", "Is every row one line in the order: unread dot, sender, subject, muted preview, optional label chips, date?"),
        ("R2_no_status_words", "P1", "Are rows free of status words such as 'Reply ready', 'Needs your answer' or 'Ready to send'?"),
        ("R3_no_avatars", "P1", "Are rows free of avatars, photos and initials circles?"),
        ("R5_label_chips", "P2", "Do label chips look like Tatem's: a small dot plus the label name in a small, thin-outlined muted chip placed just before the date?"),
        ("R6_no_bold", "P2", "Is the subject medium weight and is nothing in the rows bold?"),
        ("R7_muted_dates", "P2", "Is the right-hand column a muted date or time on every row, never white, bold, coloured or a status word like 'No draft'?"),
        ("D6_tabs_aligned", "P2", "Do the split tabs line up with the left edge of the list rows' content?"),
        ("R10_no_dividers", "P2", "Are rows free of dividers and borders, with at most a faint fill on the focused row?"),
    ],
    "thread": [
        ("T4_toolbar", "P1", "Is the thread toolbar exactly: back '<', up, down and an 'n / N' counter on the left; star, snooze, done, trash and '...' on the right; and nothing else?"),
        ("T5_subject_chips", "P2", "Is the subject about 20px regular weight with label chips directly under it?"),
        ("T6_sender_line", "P2", "Is each message header just the sender name followed by '>' and the date, with no email address and no avatar?"),
        ("T7_actions_row", "P2", "Under the message, is there one quiet group of four icons: reply, reply all, forward and command?"),
        ("L6_reading_column", "P1", "Is the thread a single centred reading column with no list pane beside it?"),
        ("N7_no_banners", "P1", "Is the email body free of warning banners, nanny text or inserted AI blocks?"),
        ("A8_no_cta", "P1", "Is the only filled button on the screen the Send button (if a composer is open)?"),
    ],
    "reply": [
        ("T8_no_card_in_card", "P1", "Does the reply continue inside the same message card below one thin line, rather than in a separate box or card inside the card?"),
        ("T9_discard_send", "P2", "Do the composer buttons read exactly 'Discard' and 'Send', with Send a quiet grey button (not blue, not white)?"),
        ("T7_actions_row", "P2", "Is the composer footer attach, snippets and schedule icons on the left and Discard and Send on the right, and nothing else?"),
    ],
    "empty": [
        ("E1_no_emails_here", "P2", "Is the empty state just one muted line 'No emails here.' at the top-left of the list, with no illustration, photo, stats or button?"),
        ("T1_header_only_tabs", "P1", "Does the list header still show only the tabs or view name plus the settings icon?"),
    ],
    "command": [
        ("A5_command_menu", "P2", "Is the command menu a frosted panel anchored near the top of the content column, with the page behind not dimmed?"),
        ("A5_placeholder", "P3", "Does the input read 'Enter a command or search...'?"),
        ("T10_menu_items", "P2", "Are items verb-plus-object in sentence case, each with an icon on the left and its key on the right, grouped under plain headings?"),
        ("N1_no_ai_entries", "P2", "Is the command menu free of AI entries such as 'Ask Pal'?"),
    ],
    "menu": [
        ("A3_more_menu", "P3", "Is the menu a small plain list of thread actions (mark done, trash, spam, star, unsubscribe, block, labels, copy actions) with keys on the right?"),
        ("L7_floats", "P2", "Does the menu float over the page without dimming it or covering words at its edges?"),
    ],
    "toast": [
        ("A7_toasts", "P2", "Are toasts at the bottom-right with a check icon, past-tense text and an x close, stacked, with no colour?"),
        ("T11_toast_copy", "P2", "Does toast text read like 'Marked thread done' (past tense, verb first, no period)?"),
    ],
    "compose": [
        ("T9_discard_send", "P2", "Do the composer buttons read exactly 'Discard' and 'Send', with Send a quiet grey button?"),
    ],
}

# ---------------------------------------------------------------- JSX parsing
TAG_RE = re.compile(r"<(/?)([A-Za-z][\w.]*)((?:[^>\"']|\"[^\"]*\"|'[^']*')*?)(/?)>", re.S)
ATTR_RE = lambda name: re.compile(name + r"=\"([^\"]*)\"")


class El:
    __slots__ = ("tag", "id", "label", "cls", "style", "text", "kids", "parent", "attrs")

    def __init__(self, tag, attrs, parent):
        self.tag, self.parent, self.kids, self.text, self.attrs = tag, parent, [], "", attrs
        m = ATTR_RE("data-node-id").search(attrs); self.id = m.group(1) if m else ""
        m = ATTR_RE("data-node-label").search(attrs); self.label = m.group(1) if m else ""
        m = ATTR_RE("className").search(attrs); self.cls = m.group(1).split() if m else []
        self.style = attrs if "style=" in attrs else ""

    def ancestors(self):
        p = self.parent
        while p is not None:
            yield p; p = p.parent

    def walk(self):
        yield self
        for k in self.kids:
            yield from k.walk()

    def all_text(self):
        return " ".join(t for t in (e.text.strip() for e in self.walk()) if t)

    def path(self):
        return " > ".join([a.label for a in reversed(list(self.ancestors())) if a.label][-3:] + [self.label or self.tag])


def parse_jsx(src):
    src = re.sub(r"\{/\*.*?\*/\}", "", src, flags=re.S)
    root = El("root", "", None)
    cur, svg_depth, pos = root, 0, 0
    for m in TAG_RE.finditer(src):
        between = src[pos:m.start()]
        pos = m.end()
        if svg_depth == 0 and between.strip() and cur is not root:
            cur.text += re.sub(r"\s+", " ", between.replace("{\"", "").replace("\"}", "")).strip() + " "
        closing, tag, attrs, selfclose = m.group(1), m.group(2), m.group(3), m.group(4)
        if tag == "svg" or svg_depth:
            if tag == "svg" and not closing and not selfclose:
                svg_depth += 1
                if svg_depth == 1:
                    el = El("svg", attrs, cur); cur.kids.append(el)
            elif tag == "svg" and closing:
                svg_depth -= 1
            continue
        if closing:
            if cur.parent is not None:
                cur = cur.parent
            continue
        el = El(tag, attrs, cur); cur.kids.append(el)
        if not selfclose:
            cur = el
    return root


# ---------------------------------------------------------------- token helpers
TW_SIZE = {"0": 0, "0.5": 2, "1": 4, "1.5": 6, "2": 8, "2.5": 10, "3": 12, "4": 16, "5": 20, "6": 24, "7": 28, "8": 32,
           "9": 36, "10": 40, "11": 44, "12": 48, "14": 56, "16": 64}
TW_TEXT = {"text-xs": 12, "text-sm": 14, "text-base": 16, "text-lg": 18, "text-xl": 20, "text-2xl": 24}
TW_WEIGHT = {"font-thin": 100, "font-light": 300, "font-normal": 400, "font-medium": 500, "font-semibold": 600, "font-bold": 700,
             "font-extrabold": 800}


class Tok:
    def __init__(self, path):
        self.t = {}
        if path and os.path.exists(path):
            self.t = {k: v for k, v in json.load(open(path)).items() if not k.startswith("_")}

    def val(self, s):
        m = re.match(r"var\(--([\w-]+)\)", s)
        return self.t.get(m.group(1), s) if m else s

    def px(self, s):
        v = self.val(s)
        m = re.match(r"(-?[\d.]+)px", str(v))
        return float(m.group(1)) if m else None


def prop(el, name, tok):
    """Value of an arbitrary-property class like [height:var(--x)] or [font-size:14px]."""
    for c in el.cls:
        m = re.match(r"\[" + re.escape(name) + r":(.+)\]$", c)
        if m:
            return tok.val(m.group(1))
    return None


def height(el, tok):
    v = prop(el, "height", tok)
    if v:
        return tok.px(v)
    for c in el.cls:
        m = re.match(r"h-\[([\d.]+)px\]$", c) or re.match(r"h-([\d.]+)$", c)
        if m:
            return float(m.group(1)) if "[" in c else TW_SIZE.get(m.group(1))
        m = re.match(r"size-([\d.]+)$", c) or re.match(r"size-\[([\d.]+)px\]$", c)
        if m:
            return float(m.group(1)) if "[" in c else TW_SIZE.get(m.group(1))
    return None


def font_size(el, tok):
    v = prop(el, "font-size", tok)
    if v:
        return tok.px(v)
    for c in el.cls:
        if c in TW_TEXT:
            return TW_TEXT[c]
        m = re.match(r"text-\[([\d.]+)px\]$", c)
        if m:
            return float(m.group(1))
    return None


def font_weight(el):
    for c in el.cls:
        if c in TW_WEIGHT:
            return TW_WEIGHT[c]
        m = re.match(r"font-\[(\d{3})\]$", c)
        if m:
            return int(m.group(1))
    return None


def color_var(el, name="color"):
    for c in el.cls:
        m = re.match(r"\[" + name + r":var\(--([\w-]+)\)\]$", c)
        if m:
            return m.group(1)
        m = re.match(r"\[" + name + r":(#[0-9a-fA-F]+)\]$", c)
        if m:
            return m.group(1)
    return None


def has_border(el):
    return any(c in ("border", "border-t", "border-b", "border-l", "border-r") or re.match(r"border-\d", c) for c in el.cls) \
        and any("border" in c and "color" in c for c in el.cls)


def lum(hexcol):
    h = hexcol.lstrip("#")[:6]
    try:
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return None
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


# ---------------------------------------------------------------- deterministic layer
DATE_RE = re.compile(r"^(\d{1,2}:\d{2}\s?(AM|PM)?|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s\d{1,2}|Today|Yesterday|"
                     r"(Mon|Tue|Wed|Thu|Fri|Sat|Sun)|Due (today|tomorrow|Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*)$", re.I)
STATUS_WORDS = ["reply ready", "needs your answer", "reminder ready", "ready to send", "draft ready", "needs you to answer",
                "awaiting reply", "pal drafted"]
EXTRA_NAV = ["files", "web", "calendar", "promises", "contacts", "tasks", "today", "agents", "knowledge", "transactions", "crm"]
SIDEBAR = ["Inbox", "Starred", "Sent", "Drafts", "Done", "Spam", "Trash", "Labels"]
FLOURISH = ["seamless", "effortless", "unlock", "elevate", "supercharge", "magic", "delight", "all caught up!", "you're all set"]
SEARCH_ICON, COMPOSE_ICON, LOGO_ICON = "icn_6a191bd2", "icn_32609b9c", "icn_285c1b2a"


def infer_state(root):
    labels = " ".join(e.label.lower() for e in root.walk())
    texts = root.all_text().lower()
    if "command menu" in labels:
        return "command"
    if re.search(r"remind me panel|more menu|sender menu|label menu", labels):
        return "menu"
    if re.search(r"reply box|composer|reply editor|draft body|draft card", labels) or ("discard" in texts and "send" in texts):
        return "reply"
    if re.search(r"thread|message card|email body|subject line", labels):
        return "thread"
    if "mail row" in labels:
        return "list"
    if "no emails here" in texts or re.search(r"empty|inbox zero|nothing", labels):
        return "empty"
    return "list"


def det(root, tok, state):
    F = []

    def add(rule, tier, el, on_screen, fix):
        F.append({"rule": rule, "tier": tier, "layer": "deterministic", "where": (el.path() if el else ""),
                  "node": (el.id if el else ""), "on_screen": on_screen, "fix": fix})

    els = list(root.walk())[1:]
    art = root.kids[0] if root.kids else root

    def in_menu(e):
        return any(re.search(r"menu|command|palette|sheet|tooltip", a.label, re.I) for a in e.ancestors())

    def in_row(e):
        return any(re.search(r"\b(mail|thread|message) row\b|^row\b", a.label, re.I) for a in [e] + list(e.ancestors()))

    # N1 / L1: AI or right panel
    for e in els:
        if re.search(r"\bpal\b.*\b(rail|panel|side ?bar|bar|column|drawer)\b|right (bar|panel|rail)|inspector|assistant panel", e.label, re.I) \
                or prop(e, "width", tok) == tok.t.get("pal-width", "__"):
            add("N1", "P1", e, f"A side panel is on screen ('{e.label}').",
                "Delete the panel and let the content column take the width. Tatem has one sidebar and one content column."); break

    # Icon rail: only Mail (L8) and no logo on top (L2/PC8)
    for e in els:
        if re.search(r"icon rail|workspace rail", e.label, re.I):
            words = [t.strip() for t in (k.all_text() for k in e.kids) if t.strip()]
            extra = [w for w in words if w.lower() not in ("mail",)]
            if extra:
                add("N2", "P1", e, f"The icon rail shows {', '.join(extra)} besides Mail.",
                    "Remove every workspace except Mail from the rail until that workspace ships.")
            if any(LOGO_ICON in (s.attrs or "") for s in e.walk() if s.tag == "svg"):
                add("L2", "P2", e, "A logo sits at the top of the rail.", "Remove it; the wordmark lives at the bottom-left of the sidebar only.")
            break

    # Sidebar (L3, N2, L4, L2)
    rail = next((e for e in els if re.search(r"^(mail|promises)? ?rail$|^sidebar$|mail rail", e.label, re.I)), None)
    if rail:
        rail_text = [x.text.strip() for x in rail.walk() if x.text.strip()]
        for w in rail_text:
            if w.lower() in EXTRA_NAV:
                add("N2", "P1", rail, f"The sidebar has a '{w}' item.", f"Remove '{w}'. Tatem's sidebar is Inbox, Starred, Sent, Drafts, Done, Spam, Trash, Labels.")
        for e in rail.walk():
            if re.search(r"\bfiles\b", e.label, re.I) and re.search(r"\bfiles?\b|\d+ \w+ (lane|way|st|ave|ct)", e.all_text(), re.I):
                add("N2", "P1", e, "A Files group sits in the sidebar.", "Delete the Files group; file names belong on rows as label chips."); break
        found = [w for w in rail_text if w in SIDEBAR]
        missing = [w for w in SIDEBAR if w not in found]
        if missing and len(found) >= 4:
            add("L3", "P2", rail, f"Sidebar is missing {', '.join(missing)}.", "Use exactly Inbox, Starred, Sent, Drafts, Done, Spam, Trash, Labels ›.")
        order = [w for w in SIDEBAR if w in found]
        if found and [w for w in found if w in order] != order:
            add("L3", "P2", rail, f"Sidebar order is {', '.join(found)}.", "Order: Inbox, Starred, Sent, Drafts, Done, Spam, Trash, Labels.")
        svgs = " ".join(s.attrs for s in rail.walk() if s.tag == "svg")
        if SEARCH_ICON not in svgs or COMPOSE_ICON not in svgs:
            add("L2", "P2", rail, "The sidebar top row lacks the search or compose icon.", "Top row: avatar + chevron left; search and compose icons right.")
        if not any(re.search(r"wordmark|logo", x.label, re.I) for x in rail.walk()):
            add("L4", "P2", rail, "No wordmark at the bottom-left of the sidebar.", "Put the mark + 'palomar' at the bottom-left of the sidebar.")

    # Header slop: summaries, start buttons, move lines (N3, N6, T1)
    for e in els:
        t = e.text.strip()
        if not t:
            continue
        if re.search(r"\b\d+ (are|is) (due|late|waiting)|pal wrote|\d+ need(s)? your answer|good (morning|afternoon|evening)", t, re.I):
            add("N3", "P1", e, f"Summary line: \"{t[:80]}\".", "Delete the summary line. Tatem's header is only the tabs and the settings icon.")
        if re.match(r"start with ", t, re.I):
            add("N6", "P1", e, f"Button \"{t}\" in the header.", "Delete the button. Tatem's list header has no call to action.")
    for e in els:
        if re.search(r"move line|pal summary|morning summary|briefing", e.label, re.I) and e.all_text():
            add("N3", "P1", e, f"'{e.label}': \"{e.all_text()[:70]}\".", "Delete it. Tatem shows no AI or summary lines.")
        if re.search(r"warning text|warning banner|caution", e.label, re.I) and e.all_text():
            add("N7", "P1", e, f"Warning text inside the email: \"{e.all_text()[:70]}\".", "Delete it. Tatem never adds warnings inside an email.")

    # Status words (R2, N4)
    seen = set()
    for e in els:
        t = e.text.strip().lower()
        for w in STATUS_WORDS:
            if w in t and w not in seen:
                seen.add(w)
                add("R2", "P1", e, f"Status words '{e.text.strip()}' on a row.", "Remove status words from rows. The row is dot, sender, subject, preview, labels, date.")

    # Pal markers (N1 adjacent)
    for e in els:
        t = e.text.strip()
        if re.search(r"\b(ask pal|written by pal|pal asks|pal drafted|pal wrote)\b", t, re.I) and not in_menu(e):
            add("N1", "P2", e, f"AI marker \"{t[:60]}\".", "Remove AI markers until Sebastian decides the AI shape. Tatem has none."); break
    for e in els:
        if re.search(r"\bpal\b", e.text, re.I) and in_menu(e):
            add("N1", "P2", e, f"AI entry in a menu: \"{e.text.strip()[:60]}\".", "Remove the Pal entries and group; Tatem's command menu has no AI items."); break

    # Avatars in rows / message headers (R3, T6)
    for e in els:
        if re.search(r"avatar|initials|photo", e.label, re.I) and (in_row(e) or re.search(r"sender|message head", e.path(), re.I)) \
                and not re.search(r"account", e.path(), re.I):
            add("R3" if in_row(e) else "T6", "P1" if in_row(e) else "P2", e, "Avatar or initials on a row or message header.",
                "Remove it. Tatem shows names only."); break

    # Tab counts (T2, N9)
    for e in els:
        if re.search(r"\btab\b", e.label, re.I) and not re.search(r"table", e.label, re.I):
            nums = [x for x in e.walk() if re.fullmatch(r"\d+", x.text.strip())]
            if nums:
                add("T2", "P1", e, f"Tab '{e.all_text()}' shows a count.", "Remove counts from tabs; keep the count next to Inbox in the sidebar."); break

    # Rows: height, weight, date column, sizes (D1, R6, R7, R8, R10)
    rows = [e for e in els if re.search(r"\bmail row\b", e.label, re.I)]
    if rows:
        hs = sorted({h for h in (height(r, tok) for r in rows) if h})
        for h in hs:
            if h < 40 or h > 48:
                add("D1", "P3", rows[0], f"Rows are {h:g}px tall.", "Make rows 40-48px (Tatem mock 48px, app about 42px).")
        bold = [x for r in rows for x in r.walk() if (font_weight(x) or 0) >= 600 and x.text.strip()]
        if bold:
            add("R6", "P2", bold[0], f"Bold text in rows ('{bold[0].text.strip()[:40]}').", "Subject medium (500), everything else regular. Nothing bold.")
        subj = [x for r in rows for x in r.walk() if re.search(r"subject", x.label, re.I)]
        if subj and all((font_weight(x) or 400) < 500 for x in subj):
            add("R6", "P3", subj[0], "Subject is the same weight as the sender (regular).", "Set the subject to medium (500) so it reads first, as in Tatem.")
        bad_time, bright_time = [], []
        for r in rows:
            for x in r.walk():
                if re.search(r"row (time|date)|^date$|^time$", x.label, re.I) and x.text.strip():
                    if not DATE_RE.match(x.text.strip()):
                        bad_time.append(x)
                    if color_var(x) in ("foreground", "primary") or (font_weight(x) or 0) >= 600:
                        bright_time.append(x)
        if bad_time:
            add("R7", "P2", bad_time[0], "Right column shows " + ", ".join(sorted({f"'{x.text.strip()}'" for x in bad_time})) + ".",
                "The right column is a date or time only. Move 'No draft' / 'No date' out of the row or drop them.")
        if bright_time:
            add("R7", "P2", bright_time[0], "Right column is white for " + ", ".join(sorted({f"'{x.text.strip()}'" for x in bright_time})) + ".",
                "Make every date muted (same colour as the preview). Tatem never highlights the date.")
        sizes = sorted({font_size(x, tok) for r in rows for x in r.walk()
                        if x.text.strip() and font_size(x, tok) and not re.search(r"chip|label|file|count", x.path(), re.I)})
        if len(sizes) > 1:
            add("R8", "P3", rows[0], f"Rows mix text sizes {sizes}.", "Use one size for sender, subject, preview and date.")
        if any(has_border(r) for r in rows):
            add("R10", "P2", rows[0], "Rows have borders or dividers.", "Remove row borders; Tatem rows are separated by space only.")

    # Brand-blue buttons and CTAs (C2, A8, N12)
    for e in els:
        bg = color_var(e, "background-color")
        if bg == "brand" and (height(e, tok) or 0) > 10 and e.all_text():
            add("C2", "P2", e, f"Brand-blue filled control '{e.all_text()[:30]}'.", "Make it a quiet grey button (white 8-10% fill). Blue is for unread dots and links."); break
    for e in els:
        bg = color_var(e, "background-color")
        t = e.all_text().strip()
        if bg in ("primary", "foreground", "brand") and t and len(t) < 40 and (height(e, tok) or 0) >= 24 \
                and not re.fullmatch(r"send( \d+s)?", t, re.I) and not in_menu(e):
            add("A8", "P1" if state in ("list", "thread") else "P2", e, f"Filled call-to-action button '{t}'.",
                "Remove it or make it a plain text action. The only filled button in Tatem is Send."); break

    # Thread checks (T4, T6, T8, T9)
    if state in ("thread", "reply", "menu", "toast"):
        alltext = [x for x in els if x.text.strip()]
        if not any(re.fullmatch(r"\d+\s*/\s*\d+", x.text.strip()) for x in alltext) and \
                not (any(re.fullmatch(r"\d+", x.text.strip()) for x in alltext) and any(x.text.strip().startswith("/") for x in alltext)):
            add("T4", "P2", art, "No 'n / N' counter in the thread toolbar.", "Left of the toolbar: ‹, ↑, ↓, then '1 / 9'.")
        for x in alltext:
            if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", x.text) and not re.search(r"\bto\b|recipient|cc|bcc|field|input|signature|quote|body|paragraph", x.path(), re.I):
                add("T6", "P2", x, f"Email address in a header: '{x.text.strip()[:50]}'.", "Show the sender name + '›' only."); break
        for e in els:
            if re.search(r"reply|draft|composer|editor", e.label, re.I) and has_border(e) and \
                    any(re.search(r"card|message|email", a.label, re.I) for a in e.ancestors()):
                add("T8", "P1", e, f"'{e.label}' is a bordered box inside the message card.",
                    "Remove the box. The reply continues in the same card below one thin line."); break
        for e in els:
            t = e.text.strip()
            if re.fullmatch(r"send\b.*", t, re.I) and t.lower() != "send":
                add("T9", "P3", e, f"Send button reads '{t}'.", "Label it 'Send'. Show the undo window in the toast after sending."); break

    # Command menu (A5)
    if state == "command":
        ph = [x for x in els if re.search(r"placeholder|input|query|search field", x.label, re.I) and x.text.strip()]
        if ph and not re.match(r"enter a command or search", ph[0].text.strip(), re.I):
            add("A5", "P3", ph[0], f"Command input reads '{ph[0].text.strip()}'.", "Use 'Enter a command or search...'.")
        for e in els:
            if re.search(r"scrim|overlay|backdrop", e.label, re.I):
                add("A5", "P3", e, "The page behind the command menu is dimmed.", "Drop the dimming scrim; Tatem's panel is frosted and the page stays visible."); break

    # Empty state (E1)
    if state == "empty":
        if not any(re.search(r"no emails here", x.text, re.I) for x in els):
            msg = next((x.text.strip() for x in els if re.search(r"nothing|cleared|all clear|zero", x.text, re.I)), "")
            add("E1", "P2", art, f"Empty state says \"{msg[:60]}\" instead of 'No emails here.'." if msg else "Empty state does not say 'No emails here.'.",
                "One muted line 'No emails here.' top-left where the first row would be.")
        if any("url(" in (x.style or "") for x in els) or any(x.tag == "img" for x in els):
            add("E1", "P2", art, "The empty state uses a photo or illustration.", "Remove the image; Tatem's empty list is one line of text. (Keep only if Sebastian approves it as a Palomar exception.)")

    # Decoration, copy (C4, T13, K1, N10)
    for e in els:
        if any("gradient" in c for c in e.cls) or ("gradient" in (e.style or "")):
            add("C4", "P2", e, f"Gradient on '{e.label}'.", "Remove the gradient; Tatem surfaces are flat grey."); break
    for e in els:
        t = e.text.strip()
        if "!" in t and not in_menu(e) and not re.search(r"body|paragraph|quote|message text", e.path(), re.I):
            add("T13", "P2", e, f"Exclamation mark: \"{t[:50]}\".", "Remove the exclamation mark."); break
    for e in els:
        if any(w in e.text.lower() for w in FLOURISH):
            add("T13", "P2", e, f"Flourish copy: \"{e.text.strip()[:50]}\".", "Say it plainly or delete it."); break
    for e in els:
        if re.search(r"\b(tip|hint bar|coach|caption)\b", e.label, re.I) and e.all_text() and not in_menu(e):
            add("N10", "P2", e, f"Pinned tip on the page: \"{e.all_text()[:60]}\".", "Remove pinned tips; Tatem shows keys only in menus, tooltips and the shortcuts panel."); break

    # Surface colour (C1)
    bg = color_var(art, "background-color")
    if bg:
        hexv = tok.val(f"var(--{bg})") if not bg.startswith("#") else bg
        L = lum(hexv) if isinstance(hexv, str) and hexv.startswith("#") else None
        if L is not None and (L < 14 or L > 34):
            add("C1", "P3", art, f"App background is {hexv}.", "Tatem's dark ground is about #141414; cards #1c1c1c-#212121.")

    # dedupe
    out, keys = [], set()
    for f in F:
        k = (f["rule"], f["on_screen"])
        if k not in keys:
            keys.add(k); out.append(f)
    return out


# ---------------------------------------------------------------- report
TIER_ORDER = {"P1": 0, "P2": 1, "P3": 2}


def verdict(findings):
    p1 = sum(1 for f in findings if f["tier"] == "P1")
    p2 = sum(1 for f in findings if f["tier"] == "P2")
    structural = any(f["tier"] == "P1" and f["rule"] in ("L1", "N1", "L6") for f in findings)
    if p1 == 0 and p2 <= 1:
        return "on Tatem"
    if p1 >= 3 or structural:
        return "off"
    return "partly"


def merge(det_f, jev, vision, state):
    findings = list(det_f)
    qs = {q[0]: q for q in QUESTIONS.get("common", []) + QUESTIONS.get(state, [])}
    if isinstance(jev, list):  # [{"rule","tier","p","question"}] from a batched or custom ask
        for a in jev:
            p, tier = float(a["p"]), a["tier"]
            if p < 0.5:
                if p >= 0.3:
                    tier = {"P1": "P2", "P2": "P3", "P3": "P3"}[tier]
                findings.append({"rule": a["rule"], "tier": tier, "layer": "jev", "where": "", "node": "",
                                 "on_screen": f"Jev answered no (p_yes={p:.2f}): {a['question']}", "fix": a.get("fix", "See TATEM_SPEC.md " + a["rule"])})
        jev = {}
    for name, ans in (jev or {}).items():
        p = ans.get("noul", ans.get("p_yes", ans.get("probability"))) if isinstance(ans, dict) else ans
        try:
            p = float(p)
        except (TypeError, ValueError):
            continue
        if name in qs and p < 0.5:
            rule, tier, text = qs[name][0].split("_")[0], qs[name][1], qs[name][2]
            if p >= 0.3:  # unsure: one tier lighter
                tier = {"P1": "P2", "P2": "P3", "P3": "P3"}[tier]
            findings.append({"rule": rule, "tier": tier, "layer": "jev", "where": "", "node": "",
                             "on_screen": f"Jev answered no (p_yes={p:.2f}): {text}", "fix": "See TATEM_SPEC.md " + rule})
    passes = {v["rule"] for v in vision or [] if v.get("pass")}
    findings = [f for f in findings if not (f["layer"] == "jev" and f["rule"] in passes)]
    for v in vision or []:
        if v.get("pass"):
            continue
        v = dict(v); v.setdefault("layer", "vision"); findings.append(v)
    # one finding per rule+where; deterministic beats jev beats vision; keep worst tier
    best = {}
    rank = {"deterministic": 0, "vision": 1, "jev": 2}
    for f in findings:
        k = (f["rule"], f.get("node") or f.get("where") or f["on_screen"][:40])
        if f["layer"] == "jev":
            k = (f["rule"], "*")
        cur = best.get(k)
        if cur is None or (TIER_ORDER[f["tier"]], rank.get(f["layer"], 3)) < (TIER_ORDER[cur["tier"]], rank.get(cur["layer"], 3)):
            best[k] = f
    # drop jev duplicates when another layer already flagged the same rule
    flagged = {r for (r, w), f in best.items() if f["layer"] != "jev"}
    out = [f for (r, w), f in best.items() if not (f["layer"] == "jev" and r in flagged)]
    return sorted(out, key=lambda f: (TIER_ORDER[f["tier"]], f["rule"]))


def to_md(name, state, findings, v):
    lines = [f"## Tatem check: {name} ({state})", "", f"**Verdict: {v}.** "
             f"{sum(f['tier']=='P1' for f in findings)} P1, {sum(f['tier']=='P2' for f in findings)} P2, "
             f"{sum(f['tier']=='P3' for f in findings)} P3.", ""]
    for t in ("P1", "P2", "P3"):
        fs = [f for f in findings if f["tier"] == t]
        if fs:
            lines.append(f"**{t}**")
            for f in fs:
                lines.append(f"- [{f['rule']}] {f['on_screen']} Fix: {f['fix']}" + (f" ({f['layer']})" if f["layer"] != "deterministic" else ""))
            lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("det"); a.add_argument("--code"); a.add_argument("--image"); a.add_argument("--tokens", default=DEFAULT_TOKENS)
    a.add_argument("--state", choices=STATES); a.add_argument("--name", default="")
    q = sub.add_parser("questions"); q.add_argument("--state", required=True, choices=STATES)
    q.add_argument("--candidate", help="file with a plain description of the candidate screen (visible text, layout)")
    q.add_argument("--code", help="artboard JSX; its visible text is appended to the candidate description")
    q.add_argument("--image", help="screenshot; its OCR text with positions is appended to the candidate description")
    r = sub.add_parser("report"); r.add_argument("--name", default="candidate"); r.add_argument("--state", required=True, choices=STATES)
    r.add_argument("--det"); r.add_argument("--jev"); r.add_argument("--vision"); r.add_argument("--md")
    f = sub.add_parser("refs"); f.add_argument("--state", required=True, choices=STATES)
    c = sub.add_parser("calibrate"); c.add_argument("--reports", required=True)
    c.add_argument("--corrections", default=os.path.join(SKILL, "calibration", "past_corrections.json"))
    args = ap.parse_args()

    if args.cmd == "det":
        if not (args.code or args.image):
            ap.error("det needs --code (artboard JSX) and/or --image (screenshot)")
        fs, name, state = [], args.name, args.state
        if args.code:
            src = open(args.code).read()
            if src.lstrip().startswith("{"):
                try:
                    j = json.loads(src); src = j["results"][0]["code"] if "results" in j else j.get("code", src)
                except (ValueError, KeyError, IndexError):
                    pass
            root = parse_jsx(src)
            state = state or infer_state(root)
            fs += det(root, Tok(args.tokens), state)
            name = name or (root.kids[0].label if root.kids else "")
        if args.image:
            sys.path.insert(0, HERE)
            from image_checks import check_image
            state = state or "list"
            img_f, _ = check_image(args.image, state)
            have = {f["rule"] for f in fs}
            fs += [f for f in img_f if not args.code or f["rule"] not in have]
            name = name or os.path.basename(args.image)
        json.dump({"name": name, "state": state, "findings": fs}, sys.stdout, indent=1, ensure_ascii=False)
        print()
    elif args.cmd == "questions":
        desc = open(args.candidate).read().strip() if args.candidate else ""
        if args.code:
            root = parse_jsx(open(args.code).read())
            vis = [x.text.strip() for x in root.walk() if x.text.strip()]
            desc += "\nVisible text, top to bottom: " + " | ".join(vis)[:3500]
        if args.image:
            sys.path.insert(0, HERE)
            from image_checks import ocr
            o = ocr(args.image)
            sc = o["width"] / 1440.0
            ls = sorted(o["lines"], key=lambda l: (round(l["y"] / (8 * sc)), l["x"]))
            desc += (f"\nOCR of the {o['width']}x{o['height']} screenshot, scaled to a 1440px window, as (x,y) text: "
                     + " | ".join(f"({int(l['x']/sc)},{int(l['y']/sc)}) {l['text']}" for l in ls))[:5000]
        refs, refdesc = REFS[args.state]
        qs = {}
        for name, tier, text in QUESTIONS["common"] + QUESTIONS[args.state]:
            qs[name] = {"type": "noul", "instructions": text,
                        "criteria": {"true": "The candidate matches the Tatem reference on this point.",
                                     "false": "The candidate differs from the Tatem reference on this point."}}
        state = (f"Reference (real Tatem, {args.state} state): {refdesc}\n\n"
                 f"Candidate screen: {desc or '(no description given)'}\n\n"
                 "Judge only the candidate against the reference. Answer yes only if the candidate matches the reference on the point asked.")
        json.dump({"state": state, "questions": qs}, sys.stdout, indent=1, ensure_ascii=False); print()
    elif args.cmd == "report":
        d = json.load(open(args.det)) if args.det else {"findings": []}
        jev = json.load(open(args.jev)) if args.jev else {}
        jev = jev.get("answers", jev) if isinstance(jev, dict) else jev
        vis = json.load(open(args.vision)) if args.vision else []
        fs = merge(d.get("findings", []), jev, vis, args.state)
        v = verdict(fs)
        out = {"name": args.name, "state": args.state, "verdict": v, "findings": fs}
        if args.md:
            open(args.md, "w").write(to_md(args.name, args.state, fs, v) + "\n")
        json.dump(out, sys.stdout, indent=1, ensure_ascii=False); print()
    elif args.cmd == "refs":
        files, desc = REFS[args.state]
        for fn in files:
            print(os.path.join(SCREENS, fn))
        print("\n" + desc)
    elif args.cmd == "calibrate":
        pcs = json.load(open(args.corrections))
        reports = {}
        for fn in os.listdir(args.reports):
            if fn.endswith(".json"):
                j = json.load(open(os.path.join(args.reports, fn)))
                reports[j.get("name") or fn[:-5]] = j
        caught, rows = 0, []
        for pc in pcs:
            hit = None
            for art in pc["before_artboards"]:
                rep = reports.get(art)
                if not rep:
                    continue
                fired = [f for f in rep["findings"] if f["rule"] in pc["rules"]
                         and (not pc.get("match") or re.search(pc["match"], f["on_screen"] + " " + f.get("where", ""), re.I))]
                if fired:
                    hit = (art, fired[0]); break
            tested = any(a in reports for a in pc["before_artboards"])
            caught += bool(hit)
            rows.append({"id": pc["id"], "quote": pc["quote"], "tested": tested, "caught": bool(hit),
                         "by": (f"{hit[1]['rule']} {hit[1]['tier']} ({hit[1]['layer']}) on {hit[0]}" if hit else "")})
        tested = sum(r["tested"] for r in rows)
        json.dump({"caught": caught, "tested": tested, "total": len(pcs), "rows": rows}, sys.stdout, indent=1, ensure_ascii=False); print()


if __name__ == "__main__":
    main()
