#!/usr/bin/env python3
"""Automated existing-brand discovery: scan a local project directory or live URL
for colours, CSS variables, font families, logos, and near-duplicate colour
inconsistencies. Standard library only (Python 3.9+).

Usage:
  python extract_brand.py --dir ./my-site --write-palette brand-guide/palette.json
  python extract_brand.py --url https://example.com --json
"""
import argparse
import collections
import json
import math
import re
import sys
import urllib.request
from pathlib import Path

SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt", ".svelte-kit", "coverage", "__pycache__", ".venv", "venv"}
TEXT_EXTS = {".css", ".scss", ".sass", ".less", ".html", ".htm", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".json"}
HEX_RE = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")
CSS_VAR_HEX_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*(#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}))\b")
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}{]+)", re.I)
GOOGLE_FONTS_RE = re.compile(r"https?://fonts\.googleapis\.com/css2?\?[^\"'\s)>]+", re.I)


def norm_hex(raw: str) -> str:
    h = raw.lstrip("#").upper()
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return f"#{h}"


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    h = hx.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_dist(a: str, b: str) -> float:
    ra, rb = hex_to_rgb(a), hex_to_rgb(b)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(ra, rb)))


def find_near_duplicates(hex_counts: collections.Counter, threshold: float = 24.0) -> list[tuple[str, str, float]]:
    top = [hx for hx, _ in hex_counts.most_common(30)]
    dups = []
    for i in range(len(top)):
        for j in range(i + 1, len(top)):
            d = rgb_dist(top[i], top[j])
            if 0 < d <= threshold:
                dups.append((top[i], top[j], round(d, 1)))
    return dups[:15]


def scan_text(content: str, hex_counts: collections.Counter, var_map: dict, fonts: collections.Counter, gfonts: set):
    for m in HEX_RE.finditer(content):
        hex_counts[norm_hex(m.group(1))] += 1
    for m in CSS_VAR_HEX_RE.finditer(content):
        var_map.setdefault(m.group(1), norm_hex(m.group(2)))
    for m in FONT_FAMILY_RE.finditer(content):
        raw = m.group(1).strip().strip("'\"")
        first = raw.split(",")[0].strip().strip("'\"")
        if first and first.lower() not in ("inherit", "initial", "unset", "sans-serif", "serif", "monospace", "system-ui", "var"):
            if not first.startswith("var("):
                fonts[first] += 1
    for m in GOOGLE_FONTS_RE.finditer(content):
        gfonts.add(m.group(0))


def scan_directory(root: Path) -> dict:
    hex_counts: collections.Counter = collections.Counter()
    var_map: dict[str, str] = {}
    fonts: collections.Counter = collections.Counter()
    gfonts: set[str] = set()
    logos: list[str] = []
    font_files: list[str] = []
    fontsource_pkgs: list[str] = []

    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        ext = p.suffix.lower()
        low_name = p.name.lower()

        if ext in (".woff2", ".woff", ".ttf", ".otf"):
            font_files.append(rel)
            continue
        if ext in (".svg", ".png", ".webp", ".ico") and any(k in low_name for k in ("logo", "mark", "favicon", "brand", "wordmark", "icon")):
            logos.append(rel)
        if p.name == "package.json":
            try:
                pkg = json.loads(p.read_text(encoding="utf-8-sig"))
                for sec in ("dependencies", "devDependencies"):
                    for dep in (pkg.get(sec) or {}):
                        if dep.startswith("@fontsource"):
                            fontsource_pkgs.append(dep)
            except Exception:
                pass
        if ext in TEXT_EXTS and p.stat().st_size <= 512_000:
            try:
                scan_text(p.read_text(encoding="utf-8-sig", errors="ignore"), hex_counts, var_map, fonts, gfonts)
            except Exception:
                pass

    return {
        "source": str(root.resolve()),
        "top_colours": [{"hex": hx, "count": cnt} for hx, cnt in hex_counts.most_common(16)],
        "css_variables": dict(list(var_map.items())[:40]),
        "near_duplicate_colours": [
            {"a": a, "b": b, "distance": d} for a, b, d in find_near_duplicates(hex_counts)
        ],
        "fonts": [{"family": f, "count": c} for f, c in fonts.most_common(12)],
        "google_fonts": sorted(gfonts),
        "fontsource_packages": sorted(set(fontsource_pkgs)),
        "local_font_files": sorted(font_files)[:20],
        "candidate_logos": sorted(logos)[:25],
    }


def scan_url(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "brandit-extract/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        html_txt = resp.read().decode("utf-8", errors="ignore")
    hex_counts: collections.Counter = collections.Counter()
    var_map: dict[str, str] = {}
    fonts: collections.Counter = collections.Counter()
    gfonts: set[str] = set()
    scan_text(html_txt, hex_counts, var_map, fonts, gfonts)
    logos = re.findall(r'(?:src|href)=["\']([^"\']*(?:logo|favicon|apple-touch-icon|og-image)[^"\']*)["\']', html_txt, re.I)
    return {
        "source": url,
        "top_colours": [{"hex": hx, "count": cnt} for hx, cnt in hex_counts.most_common(16)],
        "css_variables": dict(list(var_map.items())[:40]),
        "near_duplicate_colours": [
            {"a": a, "b": b, "distance": d} for a, b, d in find_near_duplicates(hex_counts)
        ],
        "fonts": [{"family": f, "count": c} for f, c in fonts.most_common(12)],
        "google_fonts": sorted(gfonts),
        "fontsource_packages": [],
        "local_font_files": [],
        "candidate_logos": sorted(set(logos))[:25],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--dir", help="Local project directory to scan")
    grp.add_argument("--url", help="Live website URL to fetch and scan")
    ap.add_argument("--write-palette", help="Write top discovered colours to a starter palette.json")
    ap.add_argument("--json", action="store_true", help="Output raw JSON report")
    a = ap.parse_args()

    report = scan_directory(Path(a.dir)) if a.dir else scan_url(a.url)

    if a.write_palette:
        palette = {}
        # Prefer named CSS colour variables first, then top raw hexes
        for var, hx in list(report["css_variables"].items())[:8]:
            label = var.lstrip("-").replace("-", " ").title()
            if hx not in palette.values():
                palette[label] = hx
        for idx, item in enumerate(report["top_colours"][:8], 1):
            if item["hex"] not in palette.values():
                palette[f"Colour {idx}"] = item["hex"]
        p_out = Path(a.write_palette)
        p_out.parent.mkdir(parents=True, exist_ok=True)
        p_out.write_text(json.dumps(palette, indent=2) + "\n", encoding="utf-8")
        print(f"wrote starter palette ({len(palette)} colours) -> {p_out}", file=sys.stderr)

    if a.json:
        print(json.dumps(report, indent=2))
        return

    print(f"# Brand Discovery Report\n\n**Source:** `{report['source']}`\n")
    print("## Top Colours")
    print("| HEX | Occurrences |")
    print("|---|---|")
    for c in report["top_colours"][:12]:
        print(f"| `{c['hex']}` | {c['count']} |")

    if report["near_duplicate_colours"]:
        print("\n## Near-Duplicate Colour Inconsistencies (consolidate these)")
        for d in report["near_duplicate_colours"]:
            print(f"- `{d['a']}` vs `{d['b']}` (RGB distance {d['distance']})")

    print("\n## Fonts")
    for f in report["fonts"]:
        print(f"- `{f['family']}` ({f['count']} refs)")
    for gf in report["google_fonts"]:
        print(f"- Google Fonts: {gf}")
    for pkg in report["fontsource_packages"]:
        print(f"- Fontsource package: `{pkg}`")
    for lf in report["local_font_files"]:
        print(f"- Local font file: `{lf}`")

    if report["candidate_logos"]:
        print("\n## Candidate Logos & Icons")
        for lg in report["candidate_logos"]:
            print(f"- `{lg}`")


if __name__ == "__main__":
    main()
