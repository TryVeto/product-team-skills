#!/usr/bin/env python3
"""Markup gate. Static checks on HTML and CSS that need no browser.

Usage:
  markup_gate.py FILE [FILE ...] [--min-font 13]
  markup_gate.py --selftest

Exit 0 on pass, 1 on any finding.

Codes:
  M1  transition: all
  M2  font file that is not .woff2
  M3  positive tabindex
  M4  outline removed with no :focus-visible style
  M5  button with no text and no accessible name
  M6  image with no alt attribute
  M7  form field with no label
  M8  text smaller than the minimum size
  M9  animation with no reduced-motion query
  M12 click handler on a non-interactive element
  M13 zoom disabled
  M14 navigation without an anchor
  M15 animated layout property
  M16 media without dimensions
  M17 autofill field without type, name or autocomplete
  M18 dark theme without color-scheme
  M19 select without explicit colors
  M20 custom modal outside a dialog element
  M21 destructive button with autofocus or default submit
  M22 font size or line height in pixels

This reads source, not a render. It cannot see computed styles, sizes on
screen or anything a script adds later. Those need the render gate.
"""
import re
import sys
from collections import defaultdict
from html.parser import HTMLParser

TITLES = {
    "M1": "transition: all", "M2": "font file is not .woff2", "M3": "positive tabindex",
    "M4": "outline removed with no :focus-visible style", "M5": "button has no accessible name",
    "M6": "image has no alt attribute", "M7": "form field has no label",
    "M8": "text below minimum size", "M9": "animation with no reduced-motion query",
    "M12": "click handler on a non-interactive element", "M13": "zoom disabled",
    "M14": "navigation without an anchor", "M15": "animated layout property",
    "M16": "media without dimensions", "M17": "incomplete autofill field",
    "M18": "dark theme without color-scheme", "M19": "select without explicit colors",
    "M20": "custom modal outside a dialog element", "M21": "destructive default button",
    "M22": "font size or line height in pixels",
}
VOID = {"img", "input", "br", "hr", "meta", "link", "source", "area", "base", "col", "embed", "track", "wbr"}
FIELDLESS = {"hidden", "submit", "button", "reset", "image"}
NAVIGATION = re.compile(
    r"""\s*(?:return\s+)?(?:(?P<call>(?:router\.(?:push|replace)|(?:window\.)?location\.(?:assign|replace))\s*\()"""
    r"""|(?:window\.)?location\.href\s*=)\s*(?P<quote>['"])(?:/(?!/)|https?://)[^'"\s]*?(?P=quote)"""
    r"""\s*(?(call)\))\s*;?\s*"""
)
AUTOFILL_NAMES = {
    "email", "email-address", "username", "password", "current-password", "new-password",
    "phone", "phone-number", "telephone", "tel",
}
AUTOFILL_TYPES = {"email", "password", "tel"}
DESTRUCTIVE_LABEL = re.compile(
    r"(?:(?:permanently )?delete|discard)(?: (?:this |the )?"
    r"(?:account|case|draft|changes|file|item|message|record|row|workspace))?", re.I,
)
DESTRUCTIVE_SUBMIT = re.compile(
    r"\s*(?:return\s+)?(?:delete|discard)(?:[A-Z]\w*)?\(\s*(?:event)?\s*\)\s*;?\s*"
)
CSS_BLOCK = re.compile(r"([^{}]+)\{([^{}]*)\}")
CSS_STRING = re.compile(r''' '(?:\\.|[^'\\])*' | "(?:\\.|[^"\\])*" ''', re.X)
DARK_ROOT = re.compile(r"""(?:html|:root)(?:\.dark|\[data-theme\s*=\s*(?:dark|'dark'|"dark")\s*\])""", re.I)
LAYOUT_PROPERTY = re.compile(r"(?:min-|max-)?(?:width|height)|top|right|bottom|left|margin(?:-[\w-]+)?")


def declarations(body):
    # Mask strings before splitting so CSS generated copy cannot look like a declaration.
    body = CSS_STRING.sub('""', body)
    return {name.lower(): value.strip().lower()
            for name, value in re.findall(r"(?:^|;)\s*([\w-]+)\s*:\s*([^;]+)", body)}


def css_source(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def possible_styles(tag, attrs, rules):
    """Yield declarations from rules that could match, without resolving the cascade."""
    for selectors, props in rules:
        for selector in selectors.split(","):
            selector = selector.strip()
            # Only exclude an incompatible simple selector. Complex selectors could match.
            simple = re.fullmatch(r"([\w-]+)?([.#][\w-]+)?", selector)
            if simple:
                element, qualifier = simple.groups()
                if element and element.lower() != tag:
                    continue
                if qualifier and qualifier.startswith(".") and qualifier[1:] not in (attrs.get("class") or "").split():
                    continue
                if qualifier and qualifier.startswith("#") and qualifier[1:] != attrs.get("id"):
                    continue
            yield props
            break
    yield declarations(css_source(attrs.get("style") or ""))


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.findings, self.css, self.stack = [], [], []
        self.fields, self.label_for = [], set()
        self.stylesheets, self.inline_styles, self.media, self.selects = [], [], [], []
        self.dark_root = None
        self.external_css = self.meta_dark_scheme = self.external_submit = False
        self.default_submit_findings = []
        self.in_style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "style":
            self.in_style = True
        if a.get("style"):
            self.css.append(a["style"])
            self.inline_styles.append(a["style"])
        if tag == "link" and "stylesheet" in (a.get("rel") or "").lower().split():
            self.external_css = True
        if tag == "meta" and (a.get("name") or "").lower() == "color-scheme":
            self.meta_dark_scheme |= "dark" in (a.get("content") or "").lower().split()
        if tag == "html":
            self.dark_root = a
        t = a.get("tabindex", "")
        if t.lstrip("+").isdigit() and int(t) > 0:
            self.findings.append(("M3", f"<{tag} tabindex={t}>"))
        if tag == "img" and "alt" not in a:
            self.findings.append(("M6", f"<img src={a.get('src', '')[:40]}>"))
        if "onclick" in a and tag in ("div", "span", "p", "li", "td", "img", "section"):
            if a.get("role") not in ("button", "link"):
                self.findings.append(("M12", f"<{tag} onclick>"))
        if tag == "meta" and a.get("name") == "viewport":
            c = a.get("content", "").replace(" ", "").lower()
            if "user-scalable=no" in c or "user-scalable=0" in c or "maximum-scale=1" in c:
                self.findings.append(("M13", c[:60]))
        if tag == "label" and a.get("for"):
            self.label_for.add(a["for"])
        if tag in ("input", "select", "textarea") and a.get("type", "text") not in FIELDLESS:
            named = any(a.get(k) for k in ("aria-label", "aria-labelledby", "title"))
            wrapped = any(s["tag"] == "label" for s in self.stack)
            self.fields.append((a.get("id"), named or wrapped, f"<{tag} name={a.get('name', '')}>"))
        self.check_element(tag, a)
        kind = (a.get("type") or "").lower()
        default_submit = False
        if (tag == "button" and kind not in ("button", "reset")) or (tag == "input" and kind in ("submit", "image")):
            if "form" in a:
                self.external_submit = True
            else:
                form = next((s for s in reversed(self.stack) if s["tag"] == "form"), None)
                if form and not form.get("has_submit"):
                    form["has_submit"] = True
                    default_submit = tag == "button" and bool(
                        DESTRUCTIVE_SUBMIT.fullmatch(form["attrs"].get("onsubmit") or "")
                    )
        named = any(a.get(k) for k in ("aria-label", "aria-labelledby", "title"))
        if tag == "img" and a.get("alt"):
            for s in self.stack:
                s["text"] += a["alt"]
        if tag not in VOID:
            self.stack.append({"tag": tag, "text": "", "named": named, "attrs": a, "default_submit": default_submit})

    def check_element(self, tag, a):
        if tag in ("button", "div", "span", "li", "p", "td", "section", "img") and NAVIGATION.fullmatch(a.get("onclick") or ""):
            self.findings.append(("M14", f"<{tag}> click handler navigates"))
        if tag in ("img", "video"):
            self.media.append((tag, a))
        if tag == "select":
            self.selects.append(a)
        if tag == "input":
            kind = (a.get("type") or "").lower()
            name = (a.get("name") or "").strip().lower().replace("_", "-")
            if kind in AUTOFILL_TYPES or (kind in ("", "text", "search") and name in AUTOFILL_NAMES):
                if not (name and (kind or a.get("inputmode")) and (a.get("autocomplete") or "").strip()):
                    self.findings.append(("M17", f"<input name={name!r} type={kind!r}>"))
        if tag == "div" and "popover" not in a and not any(s["tag"] == "dialog" for s in self.stack):
            # Require custom modal evidence. ARIA roles alone are common in kit overlays.
            modal_portal = "modal-portal" in (a.get("class") or "").split()
            z_index = declarations(css_source(a.get("style") or "")).get("z-index", "")
            stacked_dialog = (a.get("role") == "dialog" and a.get("aria-modal") == "true"
                              and re.fullmatch(r"[1-9][0-9]{3,}", z_index))
            if (modal_portal or stacked_dialog) and not any(k.startswith("data-") for k in a):
                self.findings.append(("M20", "<div> used as a custom modal"))

    def check_button(self, attrs, text, default_submit):
        if any(k in attrs for k in ("disabled", "hidden", "inert", "aria-labelledby")):
            return
        if any(s["tag"] == "template" or {"hidden", "inert"} & s["attrs"].keys()
               or (s["tag"] == "fieldset" and "disabled" in s["attrs"]) for s in self.stack):
            return
        text = " ".join(text.split())
        label = " ".join((attrs.get("aria-label") or text).split())
        if not DESTRUCTIVE_LABEL.fullmatch(label) or (text and not DESTRUCTIVE_LABEL.fullmatch(text)):
            return
        if {"popovertarget", "commandfor"} & attrs.keys() or attrs.get("aria-haspopup") in ("dialog", "menu", "true"):
            return
        handler = attrs.get("onclick") or ""
        danger = ("danger" in (attrs.get("class") or "").split()
                  or attrs.get("data-variant") in ("danger", "destructive"))
        if "autofocus" in attrs and (DESTRUCTIVE_SUBMIT.fullmatch(handler) or (danger and not handler)):
            self.findings.append(("M21", f"destructive button {label!r} has autofocus"))
        if default_submit and not handler:
            # Resolve form-associated buttons after the whole document has been read.
            self.default_submit_findings.append(("M21", f"destructive button {label!r} is the default submit"))

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if not any(s["tag"] == tag for s in self.stack):
            return
        while self.stack:
            s = self.stack.pop()
            if s["tag"] == "button":
                if not s["named"] and not s["text"].strip():
                    self.findings.append(("M5", "<button> with no text or name"))
                self.check_button(s["attrs"], s["text"], s["default_submit"])
            if self.stack:
                self.stack[-1]["text"] += s["text"]
            if s["tag"] == tag:
                break

    def handle_data(self, data):
        if self.in_style:
            self.css.append(data)
            self.stylesheets.append(data)
        elif self.stack:
            self.stack[-1]["text"] += data


def check_css(css, min_font=13.0):
    out = []
    for m in re.finditer(r"transition(?:-property)?\s*:\s*all\b", css, re.I):
        out.append(("M1", m.group(0)))
    for m in re.finditer(r"url\(\s*['\"]?([^'\")]+\.(?:ttf|otf|woff|eot))\b", css, re.I):
        out.append(("M2", m.group(1)[-50:]))
    if re.search(r"outline\s*:\s*(none|0)\b", css, re.I) and ":focus-visible" not in css:
        out.append(("M4", "outline: none"))
    for m in re.finditer(r"font-size\s*:\s*([0-9.]+)px", css, re.I):
        if float(m.group(1)) < min_font:
            out.append(("M8", f"font-size: {m.group(1)}px, minimum {min_font:g}px"))
    if re.search(r"@keyframes|animation(?:-name)?\s*:", css, re.I) and "prefers-reduced-motion" not in css:
        out.append(("M9", "animation without a reduced-motion query"))
    return out


def style_findings(s):
    sheets = [css_source(sheet) for sheet in s.stylesheets]
    rules, base_selectors = [], set()
    for sheet in sheets:
        for block in CSS_BLOCK.finditer(sheet):
            selector, body = block.groups()
            selector, props = selector.strip(), declarations(body)
            rules.append((selector, props))
            if props and ("select" in selector.lower() or DARK_ROOT.fullmatch(selector)):
                prefix = CSS_STRING.sub('""', sheet[:block.start()])
                if prefix.count("{") == prefix.count("}"):
                    base_selectors.add(selector)
    inline = [declarations(css_source(style)) for style in s.inline_styles]
    out = []
    for props in [*(props for _, props in rules), *inline]:
        for name in ("transition", "transition-property"):
            # Ignore entire timing functions, whose commas do not split transitions.
            value = re.sub(r"\([^()]*\)", "()", props.get(name, ""))
            for part in value.split(","):
                prop = part.strip().split(maxsplit=1)
                if prop and LAYOUT_PROPERTY.fullmatch(prop[0]):
                    out.append(("M15", f"{name}: {prop[0]}"))
        for name in ("font-size", "line-height"):
            value = props.get(name, "")
            if re.fullmatch(r"(?:\d+\.?\d*|\.\d+)px(?:\s*!\s*important)?", value):
                out.append(("M22", f"{name}: {value}"))

    for sheet in sheets:
        for body in re.findall(r"@(?:-webkit-)?keyframes\s+[\w-]+\s*\{((?:[^{}]*\{[^{}]*\})+)\s*\}", sheet, re.I):
            stops = defaultdict(set)
            for _, block in CSS_BLOCK.findall(body):
                for prop, value in declarations(block).items():
                    if LAYOUT_PROPERTY.fullmatch(prop):
                        stops[prop].add(value)
            for prop, values in stops.items():
                if len(values) > 1:
                    out.append(("M15", f"keyframes change {prop}"))

    # An external stylesheet could supply sizing, control colors or color-scheme.
    if s.external_css or any(re.search(r"@import\b", sheet, re.I) for sheet in sheets):
        return out
    for tag, attrs in s.media:
        has_dimensions = all(re.fullmatch(r"[0-9]+", (attrs.get(name) or "").strip())
                             and int(attrs[name]) > 0 for name in ("width", "height"))
        props = set().union(*possible_styles(tag, attrs, rules))
        if not has_dimensions and not ({"aspect-ratio", "inline-size", "block-size"} & props
                                       or {"width", "height"} <= props):
            out.append(("M16", f"<{tag}> has no dimensions or aspect-ratio"))

    root = s.dark_root or {}
    dark_theme = (root.get("data-theme") == "dark" or "dark" in (root.get("class") or "").split()
                  or any(DARK_ROOT.fullmatch(selector) for selector in base_selectors))
    root_styles = [*possible_styles("html", root, rules),
                   *(props for selector, props in rules if DARK_ROOT.fullmatch(selector))]
    dark_scheme = s.meta_dark_scheme or any(
        re.search(r"(?<![\w-])dark(?![\w-])|var\(", props.get("color-scheme", ""))
        for props in root_styles
    )
    if dark_theme and not dark_scheme:
        out.append(("M18", "explicit dark root has no dark color-scheme declaration"))

    styles_native_select = any("select" in [part.strip().lower() for part in selector.split(",")]
                               for selector in base_selectors)
    for attrs in s.selects:
        own_style = declarations(css_source(attrs.get("style") or ""))
        if not styles_native_select and not {"border", "color", "background", "background-color"} & own_style.keys():
            continue
        props = set().union(*possible_styles("select", attrs, rules))
        missing = []
        if "color" not in props:
            missing.append("color")
        if not {"background", "background-color"} & props:
            missing.append("background-color")
        if missing:
            out.append(("M19", "<select> missing " + " and ".join(missing)))
    return out


def check(text, min_font=13.0, is_css=False):
    """Return a list of (code, detail)."""
    if is_css:
        s = _Scan()
        s.stylesheets.append(text)
        return check_css(text, min_font) + style_findings(s)
    s = _Scan()
    s.feed(text)
    s.close()
    while s.stack:
        s.handle_endtag(s.stack[-1]["tag"])
    for fid, named, where in s.fields:
        if not named and not (fid and fid in s.label_for):
            s.findings.append(("M7", where))
    if not s.external_submit:
        s.findings.extend(s.default_submit_findings)
    return s.findings + check_css("\n".join(s.css), min_font) + style_findings(s)


def selftest():
    bad = {
        "M1": "<style>a{transition: all .2s}</style>",
        "M2": "<style>@font-face{src:url('/f/inter.ttf')}</style>",
        "M3": "<div tabindex='2'>x</div>",
        "M4": "<style>button{outline:none}</style>",
        "M5": "<button><svg></svg></button>",
        "M6": "<img src='a.png'>",
        "M7": "<input type='text' name='email'>",
        "M8": "<p style='font-size: 11px'>x</p>",
        "M9": "<style>@keyframes in{from{opacity:0}}</style>",
        "M12": "<div onclick='go()'>Open</div>",
        "M13": "<meta name='viewport' content='width=device-width, user-scalable=no'>",
    }
    for code, html in bad.items():
        got = [c for c, _ in check(html)]
        assert code in got, (code, got)
    good = """<meta name='viewport' content='width=device-width, initial-scale=1'>
    <style>button{outline:none} button:focus-visible{outline:2px solid}
    a{transition: opacity .2s; font-size:1rem}
    @media (prefers-reduced-motion: no-preference){.x{animation: in .2s}}
    @font-face{src:url('/f/inter.woff2')}</style>
    <button aria-label='Close'><svg></svg></button><button>Save draft</button>
    <img src='a.png' alt='' width='640' height='360'>
    <label for='e'>Email</label><input id='e' type='email' name='email' autocomplete='email'>
    <label>Name <input type='text'></label><input type='hidden' name='t'>
    <div tabindex='0' role='button' onclick='go()'>Open</div>"""
    assert not check(good), check(good)

    # The accepted rule examples, represented as state HTML (including inline handlers).
    cases = {
        "M14": (
            ('<a href="/cases/42">Case 42</a>', '<a href="/settings">Settings</a>'),
            ('''<div onclick="router.push('/cases/42')">Case 42</div>''',
             '''<button onclick="location.assign('/settings')">Settings</button>'''),
        ),
        "M15": (
            ("<style>.sheet{transition:transform 200ms ease-out}</style>",
             "<style>.toast{transition:opacity 150ms,transform 150ms}</style>"),
            ("<style>.sheet{transition:height 200ms}</style>",
             "<style>.panel{transition:left 300ms ease}</style>",
             "<style>@keyframes move{from{margin-left:0}to{margin-left:1rem}}</style>"),
        ),
        "M16": (
            ('<img src="map.png" width="640" height="360" alt="Route map">',
             '<style>.thumb{aspect-ratio:16/9}</style><img class="thumb" src="map.png" alt="Route map">'),
            ('<img src="map.png" alt="Route map">', '<video src="clip.mp4"></video>'),
        ),
        "M17": (
            ('<input type="email" name="email" autocomplete="email">',
             '<input name="badge" inputmode="numeric" autocomplete="off">'),
            ('<input name="email">', '<input type="text" name="phone">'),
        ),
        "M18": (
            ('<style>:root[data-theme="dark"]{color-scheme:dark}</style>',
             '<style>html.dark{color-scheme:dark}</style>',
             '<html class="dark"><meta name="color-scheme" content="light dark"></html>',
             '<style>.dark-card{background:#000}</style>'),
            ('<style>:root[data-theme="dark"]{--bg:#111}</style>',
             '<style>html.dark{background:#000}</style>'),
        ),
        "M19": (
            ("<style>select{background-color:var(--color-surface);color:var(--color-text)}</style><select></select>",
             "<style>select,option{background-color:var(--color-surface);color:var(--color-text)}</style><select></select>",
             "<style>select{color:black}.field{background:white}</style><select class='field'></select>",
             "<select></select>", "<style>@media print{select{border:0}}</style><select></select>"),
            ("<style>select{color:var(--color-text)}</style><select></select>",
             "<style>select{border:1px solid var(--color-border)}</style><select></select>"),
        ),
        "M20": (
            ('<dialog id="confirm" aria-labelledby="confirm-title">…</dialog>', '<div popover id="filters">…</div>',
             '<div role="dialog" aria-modal="true" data-state="open">…</div>'),
            ('<div role="dialog" aria-modal="true" style="z-index:9999">…</div>', '<div class="modal-portal">…</div>'),
        ),
        "M21": (
            ('<button autofocus>Cancel</button><button class="danger">Delete case</button>',
             '<button>Keep draft</button><button class="danger">Discard</button>',
             '<button class="danger" autofocus>Cancel deletion</button>',
             '<button class="danger" autofocus aria-haspopup="dialog">Delete</button>',
             '<form onsubmit="deleteCase()"><button>Keep draft</button><button type="submit">Delete</button></form>',
             '<form onsubmit="deleteCase()"><input type="submit" disabled/><button>Delete</button></form>'),
            ('<button class="danger" autofocus>Delete case</button>',
             '<form onsubmit="deleteCase()"><button type="submit">Delete</button></form>'),
        ),
        "M22": (
            ("<style>body{font-size:1rem;line-height:1.5}</style>", "<style>.label{font-size:0.8125rem}</style>"),
            ("<style>body{font-size:16px;line-height:24px}</style>", "<style>.label{font-size:13px}</style>",
             '<span style="line-height:20px">Label</span>'),
        ),
    }
    for code, (passing, failing) in cases.items():
        for html in passing:
            assert code not in {key for key, _ in check(html)}, (code, html)
        for html in failing:
            assert code in {key for key, _ in check(html)}, (code, html)
    print("selftest ok")


def main(argv):
    if argv == ["--selftest"]:
        selftest()
        return 0
    min_font = 13.0
    if "--min-font" in argv:
        i = argv.index("--min-font")
        min_font = float(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for path in argv:
        text = open(path, encoding="utf-8").read()
        for code, detail in check(text, min_font, is_css=path.endswith(".css")):
            total += 1
            print(f"{path}: {code} {TITLES[code]}: {detail}")
    print("pass" if not total else f"fail: {total} finding(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
