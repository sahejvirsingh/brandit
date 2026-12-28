#!/usr/bin/env python3
"""WCAG 2.x contrast matrix for a brand palette (standard library only).

Usage:
  python contrast.py "#1D4ED8" "#FFFFFF" "#F59E0B"
  python contrast.py --palette palette.json             # {"Primary Blue": "#1D4ED8", ...}
  python contrast.py --palette palette.json --markdown  # table for the guide
  python contrast.py --palette palette.json --cards     # visual ```contrast block for the guide
  python contrast.py --palette palette.json --approved-only

Thresholds (WCAG 2.2):
  AA normal text  >= 4.5   AA large text (>=24px, or >=18.66px bold) >= 3.0
  AAA normal text >= 7.0   AAA large text >= 4.5
  Non-text UI / graphics (icons, borders, focus rings) >= 3.0
"""
import argparse
import itertools
import json


def parse_hex(value):
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def luminance(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = luminance(parse_hex(a)), luminance(parse_hex(b))
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def grade(r):
    if r >= 7:
        return "AAA"
    if r >= 4.5:
        return "AA"          # AA all text, AAA large
    if r >= 3:
        return "AA-large"    # large text + UI graphics only
    return "FAIL"


USE = {
    "AAA": "any text",
    "AA": "body text OK",
    "AA-large": "headlines >=24px / icons only",
    "FAIL": "decorative only - never text",
}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colours", nargs="*")
    ap.add_argument("--palette")
    ap.add_argument("--markdown", action="store_true")
    ap.add_argument("--cards", action="store_true", help="emit a visual ```contrast fenced block for guide.md")
    ap.add_argument("--approved-only", action="store_true", help="list only pairs that pass AA (4.5)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    items = []
    if a.palette:
        with open(a.palette, encoding="utf-8-sig") as f:
            data = json.load(f)
        items += list(data.items()) if isinstance(data, dict) else [(c.get("name", c["hex"]), c["hex"]) for c in data]
    items += [(c, c) for c in a.colours]
    if len(items) < 2:
        ap.error("need at least two colours")

    rows = []
    for (n1, h1), (n2, h2) in itertools.combinations(items, 2):
        r = ratio(h1, h2)
        rows.append({"a": n1, "a_hex": h1, "b": n2, "b_hex": h2, "ratio": round(r, 2), "grade": grade(r)})
    rows.sort(key=lambda x: -x["ratio"])
    if a.approved_only:
        rows = [r for r in rows if r["ratio"] >= 4.5]

    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    if a.cards:
        print("```contrast")
        for r in rows:
            note = f"{r['a']} on {r['b']} — {USE[r['grade']]}."
            sample = "Approved pairing" if r["grade"] in ("AAA", "AA") else ("Large display only" if r["grade"] == "AA-large" else "Do not use for text")
            print(f"{r['a_hex']} | {r['b_hex']} | {sample} | {note}")
        print("```")
        return
    if a.markdown:
        print("| Foreground / background | Ratio | WCAG | Allowed use |")
        print("|---|---|---|---|")
        for r in rows:
            print(f"| {r['a']} on {r['b']} | {r['ratio']}:1 | {r['grade']} | {USE[r['grade']]} |")
    else:
        for r in rows:
            print(f"{r['a']:>20} vs {r['b']:<20} {r['ratio']:>6}:1  {r['grade']:<9} {USE[r['grade']]}")
    fails = sum(1 for r in rows if r["grade"] == "FAIL")
    print(f"\n{len(rows)} pairs, {fails} fail for all text. Pairs below 4.5 must not be used for body text.")


if __name__ == "__main__":
    main()
