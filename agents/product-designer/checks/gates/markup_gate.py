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

This reads source, not a render. It cannot see computed styles, sizes on
screen or anything a script adds later. Those need the render gate.
"""
import re
import sys
from html.parser import HTMLParser

TITLES = {
    "M1": "transition: all", "M2": "font file is not .woff2", "M3": "positive tabindex",
    "M4": "outline removed with no :focus-visible style", "M5": "button has no accessible name",
    "M6": "image has no alt attribute", "M7": "form field has no label",
    "M8": "text below minimum size", "M9": "animation with no reduced-motion query",
    "M12": "click handler on a non-interactive element", "M13": "zoom disabled",
}
VOID = {"img", "input", "br", "hr", "meta", "link", "source", "area", "base", "col", "embed", "track", "wbr"}
FIELDLESS = {"hidden", "submit", "button", "reset", "image"}


class _Scan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.findings, self.css, self.stack = [], [], []
        self.fields, self.label_for = [], set()
        self.in_style = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "style":
            self.in_style = True
        if a.get("style"):
            self.css.append(a["style"])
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
        named = any(a.get(k) for k in ("aria-label", "aria-labelledby", "title"))
        if tag == "img" and a.get("alt"):
            for s in self.stack:
                s["text"] += a["alt"]
        if tag not in VOID:
            self.stack.append({"tag": tag, "text": "", "named": named})

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        while self.stack:
            s = self.stack.pop()
            if s["tag"] == "button" and not s["named"] and not s["text"].strip():
                self.findings.append(("M5", "<button> with no text or name"))
            if self.stack:
                self.stack[-1]["text"] += s["text"]
            if s["tag"] == tag:
                break

    def handle_data(self, data):
        if self.in_style:
            self.css.append(data)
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


def check(text, min_font=13.0, is_css=False):
    """Return a list of (code, detail)."""
    if is_css:
        return check_css(text, min_font)
    s = _Scan()
    s.feed(text)
    s.close()
    while s.stack:
        s.handle_endtag(s.stack[-1]["tag"])
    for fid, named, where in s.fields:
        if not named and not (fid and fid in s.label_for):
            s.findings.append(("M7", where))
    return s.findings + check_css("\n".join(s.css), min_font)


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
    a{transition: opacity .2s; font-size:15px}
    @media (prefers-reduced-motion: no-preference){.x{animation: in .2s}}
    @font-face{src:url('/f/inter.woff2')}</style>
    <button aria-label='Close'><svg></svg></button><button>Save draft</button>
    <img src='a.png' alt=''><label for='e'>Email</label><input id='e' type='email'>
    <label>Name <input type='text'></label><input type='hidden' name='t'>
    <div tabindex='0' role='button' onclick='go()'>Open</div>"""
    assert not check(good), check(good)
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
