#!/usr/bin/env python3
"""Colour conversions for brand palettes (standard library only).

Usage:
  python colour_convert.py "#1D4ED8" "#F59E0B"
  python colour_convert.py --palette palette.json      # {"Primary Blue": "#1D4ED8", ...}
  python colour_convert.py --palette palette.json --markdown
  python colour_convert.py --palette palette.json --tints-block   # emit ```tints block for guide.md
  python colour_convert.py "#1D4ED8" --tints           # also print tint/shade scale

Outputs HEX, RGB, HSL, OKLCH, and an approximate CMYK.
CMYK here is a naive device-independent conversion. It is a STARTING POINT ONLY:
final CMYK and Pantone values must come from a printer proof or the Pantone
Color Bridge guide. The script never invents Pantone numbers.
"""
import argparse
import colorsys
import json
import math
import sys


def parse_hex(value):
    v = value.strip().lstrip("#")
    if len(v) == 3:
        v = "".join(c * 2 for c in v)
    if len(v) != 6 or any(c not in "0123456789abcdefABCDEF" for c in v):
        raise ValueError(f"Not a hex colour: {value}")
    return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)


def to_hsl(rgb):
    r, g, b = (c / 255 for c in rgb)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return round(h * 360), round(s * 100), round(l * 100)


def to_oklch(rgb):
    """Convert sRGB (0-255) to CSS Color 4 OKLCH (L 0-1, C, H deg)."""
    def lin(c):
        c /= 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = lin(rgb[0]), lin(rgb[1]), lin(rgb[2])
    l_ = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m_ = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s_ = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b

    l_c = math.copysign(abs(l_) ** (1 / 3), l_)
    m_c = math.copysign(abs(m_) ** (1 / 3), m_)
    s_c = math.copysign(abs(s_) ** (1 / 3), s_)

    L = 0.2104542553 * l_c + 0.7936177850 * m_c - 0.0040720468 * s_c
    a = 1.9779984951 * l_c - 2.4285922050 * m_c + 0.4505937099 * s_c
    b_val = 0.0259040371 * l_c + 0.7827717662 * m_c - 0.8086757660 * s_c

    C = math.hypot(a, b_val)
    H = math.degrees(math.atan2(b_val, a)) % 360.0
    if C < 1e-4:
        H = 0.0
    return round(L * 100, 1), round(C, 3), round(H, 1)


def to_cmyk(rgb):
    r, g, b = (c / 255 for c in rgb)
    k = 1 - max(r, g, b)
    if k >= 1:
        return 0, 0, 0, 100
    c = (1 - r - k) / (1 - k)
    m = (1 - g - k) / (1 - k)
    y = (1 - b - k) / (1 - k)
    return tuple(round(x * 100) for x in (c, m, y, k))


def mix(rgb, other, amount):
    return tuple(a + (b - a) * amount for a, b in zip(rgb, other))


def tints(rgb, steps=(0.9, 0.75, 0.5, 0.25)):
    """Tints (mixed with white) and shades (mixed with black)."""
    out = []
    for s in steps:
        out.append((f"tint {round(s * 100)}% white", to_hex(mix(rgb, (255, 255, 255), s))))
    for s in (0.25, 0.5, 0.75):
        out.append((f"shade {round(s * 100)}% black", to_hex(mix(rgb, (0, 0, 0), s))))
    return out


def describe(name, hexv):
    rgb = parse_hex(hexv)
    L, C, H = to_oklch(rgb)
    return {
        "name": name,
        "hex": to_hex(rgb),
        "rgb": "{} {} {}".format(*rgb),
        "hsl": "{}° {}% {}%".format(*to_hsl(rgb)),
        "oklch": f"oklch({L}% {C} {H})",
        "cmyk_approx": "{}-{}-{}-{}".format(*to_cmyk(rgb)),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("colours", nargs="*", help="hex values")
    ap.add_argument("--palette", help="JSON file mapping colour names to hex")
    ap.add_argument("--markdown", action="store_true", help="print a Markdown table")
    ap.add_argument("--tints", action="store_true", help="print tint/shade scale")
    ap.add_argument("--tints-block", action="store_true", help="print a ```tints block for guide.md")
    ap.add_argument("--json", action="store_true", help="print JSON")
    a = ap.parse_args()

    items = []
    if a.palette:
        with open(a.palette, encoding="utf-8-sig") as f:
            data = json.load(f)
        items += list(data.items()) if isinstance(data, dict) else [(c.get("name", c["hex"]), c["hex"]) for c in data]
    items += [(c, c) for c in a.colours]
    if not items:
        ap.error("give hex values or --palette")

    if a.tints_block:
        print("```tints")
        for n, h in items:
            print(f"{n} | {to_hex(parse_hex(h))}")
        print("```")
        return

    rows = [describe(n, h) for n, h in items]
    if a.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
    elif a.markdown:
        print("| Name | HEX | RGB | HSL | OKLCH | CMYK (approx.) | Pantone |")
        print("|---|---|---|---|---|---|---|")
        for r in rows:
            print(f"| {r['name']} | `{r['hex']}` | {r['rgb']} | {r['hsl']} | `{r['oklch']}` | {r['cmyk_approx']} | _verify with Pantone bridge_ |")
    else:
        for r in rows:
            print(f"{r['name']}: HEX {r['hex']} | RGB {r['rgb']} | HSL {r['hsl']} | {r['oklch']} | CMYK~ {r['cmyk_approx']}")
    if a.tints:
        for n, h in items:
            print(f"\n{n} scale:")
            for label, t in tints(parse_hex(h)):
                print(f"  {label:<18} {t}")
    print("\nNote: CMYK is approximate; confirm CMYK/Pantone with a print proof.", file=sys.stderr)


if __name__ == "__main__":
    main()
