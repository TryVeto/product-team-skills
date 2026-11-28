#!/usr/bin/env python3
"""Contrast gate. WCAG 2 contrast ratio for a text and background pair.

Usage:
  contrast_gate.py FG BG [--min 4.5]
  contrast_gate.py --selftest

Colors are 6-digit hex. Default minimum is 4.5 (WCAG AA body text).
Use --min 3 for large text and for field outlines.
Exit 0 on pass, 1 on fail.

This measures the two colors given. It does not read a render, so text
over an image, a blur or a translucent layer needs the composited color.
"""
import sys


def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color):
    h = hex_color.lstrip("#")
    if len(h) != 6:
        raise ValueError("need a 6-digit hex color: " + hex_color)
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def main(argv):
    if argv == ["--selftest"]:
        assert abs(ratio("#000000", "#ffffff") - 21) < 0.01
        assert abs(ratio("#777777", "#ffffff") - 4.48) < 0.01
        assert ratio("#71717a", "#080808") < 4.5
        print("selftest ok")
        return 0
    minimum = 4.5
    if "--min" in argv:
        i = argv.index("--min")
        minimum = float(argv[i + 1])
        argv = argv[:i] + argv[i + 2 :]
    if len(argv) != 2:
        print(__doc__)
        return 2
    r = ratio(argv[0], argv[1])
    ok = r >= minimum
    print(f"{argv[0]} on {argv[1]}: {r:.2f}:1, minimum {minimum}: {'pass' if ok else 'fail'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
