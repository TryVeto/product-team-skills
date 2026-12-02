#!/usr/bin/env python3
"""Copy gate. Fails when product copy breaks a countable rule.

Usage:
  copy_gate.py FILE [FILE ...]     check files of product copy
  echo "text" | copy_gate.py -     check text on stdin
  copy_gate.py --selftest

Exit 0 on pass, 1 on any finding. Run it on copy a user will read
(screens, strings, exported HTML), not on engineering docs.

Rules:
  1. Claim words from the owner's canon appear only in negative copy.
  2. The record is never named with one of the retired artifact names.
  3. No exclamation points.
  4. No filler adjectives (list from workflows/product-design.yaml).
  5. Loading and follow-up labels use a single ellipsis character.

Rule 1 is a heuristic: a claim word passes when a negator comes earlier
in the same sentence. A person still reads what it flags and what it
lets through.
"""
import re
import sys
from html.parser import HTMLParser

# Rule 1. Stems and phrases that may appear only when negated.
CLAIMS = [
    r"approv\w*", r"authoriz\w*", r"authoris\w*", r"guarante\w*",
    r"insur\w*", r"verif\w*", r"releas\w* funds", r"confirm\w* account control",
    r"safe to send", r"certified safe", r"fraud[- ]cleared", r"fraud cleared",
    r"legally approved", r"proves?", r"proven",
]
# Rule 2. Retired names for the Review Record.
ARTIFACT_NAMES = [r"receipts?", r"certificates?", r"attestations?"]
# Rule 4.
FILLER = [r"seamless\w*", r"effortless\w*", r"unlock\w*", r"elevat\w*"]

NEGATORS = re.compile(
    r"\b(not|never|no|cannot|can't|won't|doesn't|does not|don't|do not|isn't|is not|without|nor)\b",
    re.I,
)
SENTENCE = re.compile(r"[^.?\n]+[.?]?")
TAGS = re.compile(r"<[^>]+>")
ELLIPSIS_LABEL = re.compile(
    r"(?:loading|saving|sending|searching|uploading|downloading|processing|"
    r"rename|browse|choose file|open file|save as|export|import)\s*\.\.\.", re.I,
)


class _Labels(HTMLParser):
    """Collect text runs, keeping label text split across inline tags together."""

    BOUNDARIES = {"button", "p", "div", "li", "a", "label", "br", "option", "td"}
    IGNORED = {"script", "style", "template", "pre", "code"}

    def __init__(self):
        super().__init__()
        self.runs = [[]]
        self.ignored = []

    def handle_starttag(self, tag, attrs):
        if tag in self.IGNORED:
            self.ignored.append(tag)
        if tag in self.BOUNDARIES and not self.ignored:
            self.runs.append([])

    def handle_endtag(self, tag):
        if self.ignored and self.ignored[-1] == tag:
            self.ignored.pop()
        if tag in self.BOUNDARIES and not self.ignored:
            self.runs.append([])

    def handle_data(self, data):
        if not self.ignored:
            self.runs[-1].append(data)


def _find(patterns, text):
    return re.finditer(r"\b(" + "|".join(patterns) + r")\b", text, re.I)


def check(text):
    """Return a list of (rule, word, sentence) findings."""
    findings = []
    labels = _Labels()
    labels.feed(text)
    labels.close()
    for run in labels.runs:
        label = " ".join("".join(run).split())
        if ELLIPSIS_LABEL.fullmatch(label):
            findings.append(("three-dot ellipsis", "...", label))
    text = TAGS.sub(" ", text)
    for m in SENTENCE.finditer(text):
        s = m.group(0).strip()
        if not s:
            continue
        for hit in _find(CLAIMS, s):
            if not NEGATORS.search(s[: hit.start()]):
                findings.append(("claim word in positive copy", hit.group(0), s))
        for hit in _find(ARTIFACT_NAMES, s):
            findings.append(("retired artifact name", hit.group(0), s))
        for hit in _find(FILLER, s):
            findings.append(("filler word", hit.group(0), s))
        if "!" in s:
            findings.append(("exclamation point", "!", s))
    return findings


def selftest():
    bad = [
        "Veto verified the account.",
        "Funds are safe to send.",
        "Your receipt is ready.",
        "Sent!",
        "A seamless review.",
        "This approves the wire.",
    ]
    good = [
        "Veto does not verify account ownership.",
        "The office decides. Veto records the review.",
        "Matched to source row 4. Open gap retained.",
        "Veto never approves, authorizes or guarantees a payment.",
        "Review Record saved at 9:12 AM.",
    ]
    for t in bad:
        assert check(t), "should fail: " + t
    for t in good:
        assert not check(t), "should pass: " + t + " -> " + str(check(t))
    for t in ("<button>Rename...</button>", "<p><span>Saving</span>...</p>"):
        assert any(rule == "three-dot ellipsis" for rule, _, _ in check(t)), t
    for t in ("<button>Rename…</button>", "<p>Loading…</p>", "<p>Then try saving...</p>",
              "<script>Saving...</script><code>Rename...</code>"):
        assert not any(rule == "three-dot ellipsis" for rule, _, _ in check(t)), t
    print("selftest ok")


def main(argv):
    if argv == ["--selftest"]:
        selftest()
        return 0
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for path in argv:
        text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        for rule, word, sentence in check(text):
            total += 1
            print(f"{path}: {rule}: '{word}' in: {sentence[:120]}")
    print("pass" if not total else f"fail: {total} finding(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
