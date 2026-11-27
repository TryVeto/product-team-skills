"""Deterministic Tatem checks on a screenshot: OCR (Apple Vision via ocr.swift) plus pixel sampling (Pillow).

Works on any screenshot of an inbox screen: a Wonder artboard capture, a browser capture, or a plain image path.
Geometry is normalised to a 1440 px wide window.
"""
import json, os, re, subprocess, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
OCR_SRC = os.path.join(HERE, "ocr.swift")
OCR_BIN = os.path.join(os.path.expanduser("~/.cache/tatem-check"), "ocr")

DATE_RE = re.compile(r"^(\d{1,2}:\d{2}\s?(AM|PM)?|(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s\d{1,2}|Today|Yesterday|"
                     r"(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*|Due (today|tomorrow|Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*)$", re.I)
HELD = ["held for veto", "hold for veto"]
STATUS = ["reply ready", "needs your answer", "reminder ready", "ready to send", "draft ready", "awaiting reply", "pal drafted"]
EXTRA_NAV = ["files", "web", "calendar", "promises", "contacts", "tasks", "today", "agents", "knowledge", "transactions", "crm"]
SIDEBAR = ["inbox", "starred", "sent", "drafts", "done", "spam", "trash", "labels"]
PAST = r"^(marked|copied|changed|moved|sent|archived|starred|added|removed|blocked|unsubscribed|deleted|saved|scheduled|undid|reminder set|snoozed|invited|created|updated)\b"


def ocr(path):
    """OCR at 2x with autocontrast (Vision misses small dim text at 1x), coordinates in the original image."""
    try:
        from PIL import Image, ImageOps
        import tempfile
        im = Image.open(path).convert("RGB")
        if im.width < 2200:
            big = ImageOps.autocontrast(im.resize((im.width * 2, im.height * 2), Image.LANCZOS), cutoff=1)
            tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False).name
            big.save(tmp)
            o = _ocr_raw(tmp)
            os.unlink(tmp)
            for l in o["lines"]:
                for k in ("x", "y", "w", "h"):
                    l[k] = int(l[k] / 2)
            o["width"], o["height"] = im.width, im.height
            return o
    except ImportError:
        pass
    return _ocr_raw(path)


def _ocr_raw(path):
    if not os.path.exists(OCR_BIN) or os.path.getmtime(OCR_BIN) < os.path.getmtime(OCR_SRC):
        os.makedirs(os.path.dirname(OCR_BIN), exist_ok=True)
        r = subprocess.run(["swiftc", "-O", OCR_SRC, "-o", OCR_BIN], capture_output=True, text=True)
        if r.returncode != 0:  # fall back to the interpreter
            out = subprocess.run(["swift", OCR_SRC, path], capture_output=True, text=True, check=True).stdout
            return json.loads(out)
    out = subprocess.run([OCR_BIN, path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def _img(path):
    from PIL import Image
    return Image.open(path).convert("RGB")


def text_brightness(im, l):
    """95th-percentile luminance inside a text box: how bright the glyphs are."""
    box = (max(0, l["x"]), max(0, l["y"]), min(im.width, l["x"] + max(l["w"], 2)), min(im.height, l["y"] + max(l["h"], 2)))
    px = list(im.crop(box).getdata())
    if not px:
        return 0
    lum = sorted(0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in px)
    return lum[int(len(lum) * 0.95) - 1 if len(lum) > 1 else 0]


def blue_blobs(im, s):
    """Bounding boxes of filled areas close to Tatem blue #386CF4 (unread dots excluded by size)."""
    small = im.resize((im.width // 2, im.height // 2))
    W, H = small.size
    px = small.load()
    seen = set()
    blobs = []
    for y in range(H):
        for x in range(W):
            if (x, y) in seen:
                continue
            r, g, b = px[x, y]
            if not (b > 170 and r < 110 and 70 < g < 150 and b - r > 90):
                continue
            stack, xs, ys = [(x, y)], [], []
            seen.add((x, y))
            while stack:
                cx, cy = stack.pop(); xs.append(cx); ys.append(cy)
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < W and 0 <= ny < H and (nx, ny) not in seen:
                        rr, gg, bb = px[nx, ny]
                        if bb > 150 and bb - rr > 70:
                            seen.add((nx, ny)); stack.append((nx, ny))
            w, h = (max(xs) - min(xs) + 1) * 2, (max(ys) - min(ys) + 1) * 2
            if w * h > 600 * s * s and h >= 14 * s and len(xs) * 4 > 0.5 * w * h:
                blobs.append((min(xs) * 2, min(ys) * 2, w, h))
    return blobs


def check_image(path, state):
    o = ocr(path)
    W, H = o["width"], o["height"]
    s = W / 1440.0
    lines = [dict(l, t=l["text"].strip(), lt=l["text"].strip().lower()) for l in o["lines"] if l["text"].strip()]
    im = _img(path)
    F = []
    L_ = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    def add(rule, tier, on_screen, fix, l=None):
        F.append({"rule": rule, "tier": tier, "layer": "deterministic", "where": (f"screenshot x={l['x']} y={l['y']}" if l else "screenshot"),
                  "node": "", "on_screen": on_screen, "fix": fix})

    # --- find the sidebar from its "Inbox" item
    inbox = [l for l in lines if re.match(r"^inbox(\s+\d+)?$", l["lt"]) and l["x"] < 0.3 * W]
    side_x = min((l["x"] for l in inbox), default=None)
    if side_x is None:  # no "Inbox": take the most common left edge among left-hand lines
        lefts = [l["x"] for l in lines if l["x"] < 0.25 * W and 0.08 * H < l["y"] < 0.85 * H]
        if lefts:
            cnt, x0 = max((sum(1 for x in lefts if abs(x - x0) <= 6 * s), x0) for x0 in lefts)
            side_x = x0 if cnt >= 4 else None
    content_x = (side_x + 190 * s) if side_x is not None else 0.2 * W

    # icon rail (left of the sidebar)
    if side_x is not None and side_x > 60 * s:
        rail = [l for l in lines if l["x"] + l["w"] < min(side_x - 10 * s, 72 * s) and l["y"] > 0.02 * H and l["y"] < 0.9 * H]
        extra = [l for l in rail if l["lt"] not in ("mail", "mall", "maii", "mai") and re.search(r"[a-z]{3,}", l["lt"]) and l["lt"] not in EXTRA_NAV]
        for l in extra:
            add("N2", "P1", f"The icon rail shows '{l['t']}' besides Mail.", "Remove every workspace except Mail from the rail.", l)

    # extra navigation anywhere in the left region (rail, sidebar, workspace switcher)
    left_edge = (side_x + 200 * s) if side_x is not None else 0.22 * W
    for l in lines:
        w = re.sub(r"[\s>›⌄v]+$|\s+\d+$", "", l["lt"]).strip()
        if l["x"] < left_edge and w in EXTRA_NAV and l["y"] < 0.9 * H:
            add("N2", "P1", f"Extra navigation '{l['t']}' on the left.", f"Remove '{l['t']}'. Tatem's left side is the mailbox list only (plus Mail in the rail).", l)
    # product name or logo at the top-left
    top = [l for l in lines if l["y"] < 36 * s and l["x"] < 0.15 * W and re.fullmatch(r"[A-Z][a-z]{3,}", l["t"]) and l["lt"] not in ("mail", "mall")]
    if top:
        add("L2", "P2", f"Product name '{top[0]['t']}' at the top-left.", "Remove it; the wordmark lives at the bottom-left of the sidebar only.", top[0])

    # sidebar items, order, extras, wordmark
    if side_x is not None:
        side = [l for l in lines if side_x - 25 * s <= l["x"] <= side_x + 60 * s and 0.05 * H < l["y"] < 0.88 * H]
        words = [(l, re.sub(r"[\s>›⌄v]+$|\s+\d+$", "", l["lt"]).strip()) for l in sorted(side, key=lambda l: l["y"])]
        core = [w for _, w in words if w in SIDEBAR]
        missing = [w for w in SIDEBAR if w not in core]
        if 4 <= len(core) and missing:
            add("L3", "P2", "Sidebar is missing " + ", ".join(m.title() for m in missing) + ".", "Use exactly Inbox, Starred, Sent, Drafts, Done, Spam, Trash, Labels ›.")
        if core and core != [w for w in SIDEBAR if w in core]:
            add("L3", "P2", "Sidebar order is " + ", ".join(c.title() for c in core) + ".", "Order: Inbox, Starred, Sent, Drafts, Done, Spam, Trash, Labels.")
        foot = [l for l in lines if l["x"] < side_x + 160 * s and l["y"] > 0.88 * H and re.fullmatch(r"[a-z]{3,12}", re.sub(r"^[^a-z]+", "", l["t"]))]
        if not foot:
            add("L4", "P2", "No wordmark at the bottom-left of the sidebar.", "Put the mark + 'palomar' at the bottom-left of the sidebar.")

    # banned phrases anywhere
    done = set()
    for l in lines:
        lt = l["lt"]
        for w in STATUS:
            if w in lt and w not in done:
                done.add(w); add("R2", "P1", f"Status words '{l['t'][:60]}'.", "Remove status words from rows and threads.", l)
        if re.search(r"\b\d+ (are|is) (due|late|waiting)\b|pal wrote|\d+ need(s)? your answer|good (morning|afternoon|evening)", lt) and "N3" not in done:
            done.add("N3"); add("N3", "P1", f"Summary line \"{l['t'][:70]}\".", "Delete the summary line; the header is only the tabs and the settings icon.", l)
        for w in HELD:
            if w in lt and "N4h" not in done:
                done.add("N4h"); add("N4", "P1", f"Wire-hold marker '{l['t'][:50]}'.", "Remove it; Sebastian took the wire hold out of v1 and Tatem has no such marker.", l)
        if re.search(r"nothing is left open|after you send|why this reply|pal (thinks|suggests|noticed|put|has a reply)|^no reply needed", lt) and "N3m" not in done:
            done.add("N3m"); add("N3", "P1", f"AI explanation line \"{l['t'][:70]}\".", "Delete it; Tatem shows the draft only.", l)
        if re.match(r"start with ", lt) and "N6" not in done:
            done.add("N6"); add("N6", "P1", f"Button \"{l['t']}\".", "Delete the call-to-action button.", l)
        if re.search(r"\b(ask pal|written by pal|pal asks|pal drafted|pal suggests)\b", lt) and "N1m" not in done:
            done.add("N1m"); add("N1", "P2", f"AI marker \"{l['t'][:60]}\".", "Remove AI markers until the AI shape is decided; Tatem has none.", l)
        if (re.match(r"^(press \S|tip:|tip —|try pressing)", lt) or re.search(r"\bhide tip\b|\bpress (enter|\?|[a-z]) to\b|you can undo for \d+", lt)) and "N10" not in done:
            done.add("N10"); add("N10", "P2", f"Explanatory line on the page: \"{l['t'][:60]}\".", "Remove it. Tatem explains nothing on the page: keys live in menus and tooltips, undo lives in the toast.", l)

    # right-hand panel: several left-aligned text lines in the right 32% that are not dates, chips or toasts
    reps = {}
    for l in lines:
        reps[l["lt"]] = reps.get(l["lt"], 0) + 1
    right = [l for l in lines if reps[l["lt"]] < 3 and l["x"] > 0.68 * W and 0.05 * H < l["y"] < 0.9 * H
             and not DATE_RE.match(l["t"]) and len(l["t"]) > 3 and not (l["t"].startswith(("•", "·", "●")) and len(l["t"]) < 9)]
    panel = False
    if right:
        xs = sorted(l["x"] for l in right)
        best = max((sum(1 for x in xs if abs(x - x0) <= 8 * s), x0) for x0 in xs)
        grp = [l for l in right if abs(l["x"] - best[1]) <= 8 * s]
        ragged = statistics.pstdev([l["x"] + l["w"] for l in grp]) > 12 * s if len(grp) > 1 else False
        if best[0] >= 4 and ragged and state not in ("menu", "command"):
            panel = True
            add("N1", "P1", f"A right-hand panel: {best[0]} text lines start at x={best[1]} (e.g. '{next(l['t'] for l in right if abs(l['x']-best[1])<=8*s)[:40]}').",
                "Remove the right panel; Tatem has one sidebar and one content column.")

    # header band: tab counts and the thread counter
    band = [l for l in lines if l["y"] < 62 * s and l["x"] > content_x - 20 * s]
    if state in ("list", "empty"):
        for l in band:
            if re.search(r"[A-Za-z]{2,}\s+\d+$", l["t"]) or (re.fullmatch(r"\d+", l["t"]) and l["x"] > content_x):
                add("T2", "P1", f"Tab shows a count ('{l['t']}').", "Remove counts from tabs; keep the Inbox count in the sidebar.", l); break
    if state in ("thread", "reply"):
        if not any(re.search(r"\d+\s*/\s*\d+", l["t"]) for l in lines if l["y"] < 70 * s):
            add("T4", "P2", "No 'n / N' counter in the thread toolbar.", "Left of the toolbar: ‹, ↑, ↓, then '1 / 9'.")

    # list rows: date column words and brightness, row pitch
    rows_y = []
    if state in ("list", "menu", "command", "toast"):
        dates = [l for l in lines if l["x"] + l["w"] > 0.955 * W and l["x"] > 0.8 * W and 62 * s < l["y"] < 0.9 * H
                 and len(l["t"]) <= 14 and not l["t"].startswith(("•", "·", "●"))]
        bad = [l for l in dates if not DATE_RE.match(l["t"]) and not re.search(r"[⌘✓]", l["t"])]
        if state == "list" and bad:
            add("R7", "P2", "Right column shows " + ", ".join(sorted({f"'{l['t']}'" for l in bad})) + ".",
                "The right column is a date or time only.", bad[0])
        prev = [l for l in lines if content_x + 200 * s < l["x"] < 0.8 * W and 62 * s < l["y"] < 0.9 * H and len(l["t"]) > 25]
        if state == "list" and dates and prev:
            pb = statistics.median(text_brightness(im, l) for l in prev)
            bright = [l for l in dates if DATE_RE.match(l["t"]) and text_brightness(im, l) > pb + 25]
            if bright:
                add("R7", "P2", "Dates are brighter than the rest of the row: " + ", ".join(sorted({f"'{l['t']}'" for l in bright})) + ".",
                    "Make every date muted, the same grey as the preview.", bright[0])
        rows_y = sorted({l["y"] for l in dates})
        if len(rows_y) >= 4:
            pitch = statistics.median(b - a for a, b in zip(rows_y, rows_y[1:])) / s
            if state == "list" and not (38 <= pitch <= 50):
                add("D1", "P3", f"Rows are about {pitch:.0f}px apart.", "Rows 40-48px (Tatem mock 48, app about 42).")
        # tabs line up with the sender column (Seb: "fix the spacing for needs you to read waiting promised")
        tabs = sorted([l for l in band if re.match(r"^[A-Z][a-z]+( [a-z]+)?( \d+)?$", l["t"]) and l["x"] > content_x - 40 * s], key=lambda l: l["x"])
        senders = [l["x"] for l in lines if content_x - 10 * s < l["x"] < content_x + 160 * s and 62 * s < l["y"] < 0.9 * H
                   and not re.fullmatch(r"[A-Z]{1,2}", l["t"]) and not l["t"].startswith(("•", "·"))]
        if state == "list" and tabs and len(senders) >= 3:
            sx = statistics.median(senders)
            if abs(tabs[0]["x"] - sx) > 14 * s:
                add("D6", "P2", f"Tabs start at x={tabs[0]['x']}, the sender column at x={int(sx)}.",
                    "Line the first tab's text up with the sender names, and keep tabs tight (about 4px apart).", tabs[0])

        # two-line rows: name line and subject line stacked about 22px apart in the sender column
        col = sorted([l for l in lines if content_x - 10 * s < l["x"] < content_x + 160 * s and 62 * s < l["y"] < 0.9 * H
                      and not re.fullmatch(r"[A-Z]{1,2}", l["t"])], key=lambda l: l["y"])
        pairs = sum(1 for a, b in zip(col, col[1:]) if 16 * s <= b["y"] - a["y"] <= 30 * s)
        if state == "list" and pairs >= 3:
            add("R1", "P1", "Rows are two lines (sender above subject).", "One line per row: dot, sender, subject, muted preview, labels, date.")
        # text buttons inside a row
        for y0 in sorted({l["y"] for l in lines if 62 * s < l["y"] < 0.9 * H}):
            same = [l for l in lines if abs(l["y"] - y0) <= 4 * s and l["x"] > content_x + 300 * s and re.fullmatch(r"[A-Z][a-z]+( [a-z]+){0,2}( for [A-Z]\w+)?", l["t"])]
            if state == "list" and len(same) >= 3:
                add("A1", "P2", "Text buttons inside a row: " + ", ".join(l["t"] for l in same) + ".", "Hover shows three quiet icons in the date slot (done, trash, ⌘). No text buttons.", same[0]); break
        # avatars: 1-2 capital letters at the start of rows
        av = [l for l in lines if re.fullmatch(r"[A-Z]{1,2}", l["t"]) and l["y"] > 62 * s and content_x - 10 * s < l["x"] < content_x + 120 * s]
        if state == "list" and len(av) >= 2:
            add("R3", "P1", "Initials circles on rows.", "Remove avatars and initials from rows.", av[0])

    # white filled call-to-action buttons (the only filled button Tatem has is Send)
    if state in ("list", "thread", "reply", "empty", "menu"):
        for l in lines:
            if l["x"] < content_x or re.match(r"^send\b", l["lt"]) or len(l["t"]) < 6 or re.fullmatch(r"\(?[\w⌘⇧]{1,6}\)?", l["t"]):
                continue
            box = im.crop((l["x"], l["y"], l["x"] + l["w"], l["y"] + l["h"])).getdata()
            if box and L_(statistics.mode(box)) > 200:
                add("A8", "P1" if state in ("list", "thread") else "P2", f"Filled call-to-action button '{l['t'][:50]}'.",
                    "Remove it; Tatem moves on with keys (E marks done and opens the next). The only filled button is Send.", l); break
        else:
            pass
        for l in lines:
            if l["x"] < content_x or len(l["t"]) < 4:
                continue
            box = im.crop((l["x"], l["y"], l["x"] + l["w"], l["y"] + l["h"])).getdata()
            mc = statistics.mode(box) if box else (0, 0, 0)
            if 60 < L_(mc) <= 200 and state == "empty" and l["y"] > 62 * s:
                add("A8", "P2", f"Button '{l['t'][:50]}' in the empty state.", "Remove it; Tatem's empty state is one line of text.", l); break

    # brand-blue filled controls
    try:
        for bx in blue_blobs(im, s)[:1]:
            add("C2", "P2", f"Brand-blue filled area {bx[2]}x{bx[3]} at x={bx[0]} y={bx[1]}.", "Make buttons quiet grey; blue is only for unread dots and links.")
    except Exception:
        pass

    # thread: email addresses in headers, composer box, Send style
    if state in ("thread", "reply", "menu", "command"):
        em = [l for l in lines if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", l["t"]) and l["x"] > content_x and not re.match(r"^(to|cc|bcc)\b", l["lt"])
              and "wrote" not in l["lt"]]
        if em:
            add("T6", "P2", f"Email address shown in a header: '{em[0]['t'][:60]}'.", "Show the sender name + '›' only; no address.", em[0])
    def bg_left(l):
        x0 = max(0, l["x"] - int(24 * s)); x1 = max(1, l["x"] - int(6 * s))
        c = im.crop((x0, l["y"], x1, l["y"] + max(2, l["h"]))).getdata()
        return statistics.mode(c) if c else (0, 0, 0)
    if state in ("reply", "compose", "command"):
        sends = [l for l in lines if re.match(r"^send\b", l["lt"]) and l["y"] > 0.3 * H]
        if sends:
            c = bg_left(sends[0]); x = sends[0]
            inner = im.crop((x["x"], x["y"], x["x"] + x["w"], x["y"] + x["h"])).getdata()
            fill = statistics.mode(inner) if inner else c
            if L_(fill) > 150:
                add("T9", "P2", "Send is a white filled button.", "Make Send a quiet grey button (white 8-10% fill), like Tatem's.", x)
        disc = [l for l in lines if l["lt"] == "discard"]
        body = [l for l in lines if re.match(r"^(hi|hello|dear)\b", l["lt"]) and l["x"] > content_x]
        if state != "command" and disc and len(body) >= 2:
            cb, mb = bg_left(disc[0]), bg_left(body[0])
            if abs(L_(cb) - L_(mb)) > 5:
                add("T8", "P1", "The reply sits in its own box: its background differs from the message card (#%02x%02x%02x vs #%02x%02x%02x)." % (cb + mb),
                    "Put the reply inside the same card as the message, below one thin line, with the same background.", disc[0])

    # composer
    if state in ("reply", "compose"):
        sends = [l for l in lines if re.match(r"^send\b", l["lt"])]
        if sends and all(l["lt"] != "send" and re.match(r"^send\s+([a-z]{3,}|\d+s)", l["lt"]) for l in sends):
            add("T9", "P3", f"Send button reads '{sends[0]['t']}'.", "Label it 'Send'; show the undo window in the toast after sending.", sends[0])
        if not any(l["lt"] == "discard" for l in lines):
            add("T9", "P2", "No 'Discard' action in the composer.", "Footer right: 'Discard' text, then the quiet grey 'Send' button.")

    # command menu
    if state == "command":
        ph = [l for l in lines if re.search(r"\bcommand\b", l["lt"]) and l["h"] >= 12 * s and l["y"] < 0.4 * H]
        if ph and not ph[0]["lt"].startswith("enter a command or search"):
            add("A5", "P3", f"Command input reads '{ph[0]['t']}'.", "Use 'Enter a command or search...'.", ph[0])
        pal = [l for l in lines if re.search(r"\bpal\b", l["lt"])]
        if pal:
            add("N1", "P2", f"AI entry in the command menu ('{pal[0]['t']}').", "Remove the Pal group; Tatem's command menu has no AI items.", pal[0])
        if ph:
            top = ph[0]["y"] - 28 * s
            straddle = [l for l in lines if l["y"] < top < l["y"] + l["h"] - 2 * s and l["x"] > content_x]
            if straddle:
                add("L7", "P2", f"Words are half-covered at the command menu's top edge ('{straddle[0]['t'][:40]}').",
                    "Place the menu so no text is cut by its edge (anchor it above the subject, or frost/dim the page behind it).", straddle[0])

    # empty state
    if state == "empty":
        content = [l for l in lines if l["x"] > content_x and l["y"] > 62 * s]
        if not any("no emails here" in l["lt"] for l in lines):
            msg = content[0]["t"] if content else ""
            add("E1", "P2", f"Empty state says \"{msg[:60]}\" instead of 'No emails here.'." if msg else "Empty state does not say 'No emails here.'.",
                "One muted line 'No emails here.' top-left where the first row would be.")
        crop = im.crop((int(content_x + 20 * s), int(90 * s), W - 20, H - 20)).resize((120, 80))
        lums = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in crop.getdata()]
        if statistics.pstdev(lums) > 18:
            add("E1", "P2", "The empty state fills the content column with an image.", "Remove the image; Tatem's empty list is one line of text (keep only if Sebastian approves the photo).")

    # toasts
    toasts = [l for l in lines if l["x"] > 0.7 * W and l["y"] > 0.82 * H and len(l["t"]) > 3 and l["lt"] not in ("undo", "esc")]
    for l in ([] if panel else toasts):
        if not re.match(PAST, l["lt"]) and not re.search(r"undo|\d+s$", l["lt"]):
            add("T11", "P3", f"Toast reads '{l['t']}'.", "Toasts are past tense, verb first: 'Marked thread done', 'Copied subject'.", l); break
    for l in lines:
        if "!" in l["t"] and (l["y"] < 62 * s or l in toasts):
            add("T13", "P2", f"Exclamation mark in '{l['t'][:50]}'.", "Remove it.", l); break

    # surface colour
    crop = im.crop((int(content_x), int(H * 0.75), int(W * 0.95), int(H * 0.95))).resize((60, 20))
    common = statistics.mode(crop.getdata())
    L = 0.2126 * common[0] + 0.7152 * common[1] + 0.0722 * common[2]
    if state not in ("empty", "command", "menu") and (L < 13 or L > 36):
        add("C1", "P3", "Content background is #%02x%02x%02x." % common, "Tatem's dark ground is about #141414; cards #1c1c1c-#212121.")

    out, keys = [], set()
    for f in F:
        k = (f["rule"], f["on_screen"])
        if k not in keys:
            keys.add(k); out.append(f)
    return out, o
