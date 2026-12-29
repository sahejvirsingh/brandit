#!/usr/bin/env python3
"""Automated QA & handoff gate for a brand style guide.
Checks guide.md, palette.json, and referenced assets for leftover placeholders,
TODOs, HEX typos, broken asset paths, SVG issues, and front-matter contrast.
Standard library only (Python 3.9+).

Usage:
  python audit_guide.py brand-guide/guide.md --palette brand-guide/palette.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

PLACEHOLDER_RE = re.compile(r"\{\{([^}]+)\}\}")
HEX_RE = re.compile(r"#([0-9a-fA-F]{6})\b")

# Known Google Fonts with restricted native weight ranges (prevent faux bold)
KNOWN_FONT_WEIGHTS: dict[str, set[int]] = {
    "instrument serif": {400},
    "bebas neue": {400},
    "archivo black": {400},
    "ramaraja": {400},
    "tenor sans": {400},
    "gfs didot": {400},
    "anton": {400},
    "dm mono": {300, 400, 500},
    "space mono": {400, 700},
    "ibm plex mono": {100, 200, 300, 400, 500, 600, 700},
    "jetbrains mono": {100, 200, 300, 400, 500, 600, 700, 800},
}


def parse_google_font_weights(font_css: str) -> dict[str, set[int]]:
    if not font_css:
        return {}
    out: dict[str, set[int]] = {}
    for m in re.finditer(r"family=([^&]+)", font_css):
        spec = m.group(1)
        fam_raw, _, axis = spec.partition(":")
        fam = re.sub(r"\+", " ", fam_raw).strip().lower()
        weights: set[int] = set()
        if not axis:
            weights.add(400)
        else:
            axis_key, _, vals = axis.partition("@")
            if "wght" not in axis_key:
                weights.add(400)
            else:
                for tok in vals.split(";"):
                    w_part = tok.split(",")[-1]
                    if ".." in w_part:
                        lo, hi = w_part.split("..", 1)
                        if lo.isdigit() and hi.isdigit():
                            for w in range(int(lo), int(hi) + 1, 100):
                                weights.add(w)
                    elif w_part.isdigit():
                        weights.add(int(w_part))
        out.setdefault(fam, set()).update(weights or {400})
    return out


def check_font_weights(meta: dict, body: str, errors: list[str], warnings: list[str]) -> None:
    loaded = parse_google_font_weights(meta.get("font_css", ""))
    # Verify font_css doesn't request non-existent weights for known restricted fonts
    for fam, ws in loaded.items():
        if fam in KNOWN_FONT_WEIGHTS:
            bad = sorted(ws - KNOWN_FONT_WEIGHTS[fam])
            if bad:
                errors.append(
                    f"font_css requests unsupported weight(s) {bad} for `{fam}` "
                    f"(native weights: {sorted(KNOWN_FONT_WEIGHTS[fam])}) — causes faux bold / broken load"
                )

    # Check ```type rows for unloaded or unsupported weights
    for block in re.finditer(r"^```type\n(.*?)^```", body, re.S | re.M):
        for line in block.group(1).strip().splitlines():
            parts = [p.strip() for p in line.split("|")]
            if len(parts) < 3:
                continue
            role, fam_spec, w_raw = parts[0], parts[1], parts[2]
            fam = fam_spec.split(",")[0].strip().strip("'\"").lower()
            w_digits = re.sub(r"[^0-9]", "", w_raw)
            if not w_digits:
                continue
            w = int(w_digits)
            if fam in KNOWN_FONT_WEIGHTS and w not in KNOWN_FONT_WEIGHTS[fam]:
                errors.append(
                    f"Type scale `{role}` uses weight {w} for `{fam}`, which only ships "
                    f"{sorted(KNOWN_FONT_WEIGHTS[fam])} — triggers blurred faux bold"
                )
            elif fam in loaded and w not in loaded[fam]:
                errors.append(
                    f"Type scale `{role}` uses weight {w} for `{fam}`, but font_css only loads {sorted(loaded[fam])}"
                )

    # Check inline HTML styles for font-family + font-weight mismatches
    for m in re.finditer(r'style=["\']([^"\']+)["\']', body):
        st = m.group(1)
        fm = re.search(r"font-family\s*:\s*([^;]+)", st, re.I)
        wm = re.search(r"font-weight\s*:\s*(\d{3})", st, re.I)
        if fm and wm:
            fam = fm.group(1).split(",")[0].strip().strip("'\"").lower()
            w = int(wm.group(1))
            if fam in KNOWN_FONT_WEIGHTS and w not in KNOWN_FONT_WEIGHTS[fam]:
                errors.append(
                    f"Inline style uses font-weight:{w} on `{fam}` (native weights: {sorted(KNOWN_FONT_WEIGHTS[fam])})"
                )
            elif fam in loaded and w not in loaded[fam]:
                warnings.append(
                    f"Inline style uses font-weight:{w} on `{fam}`, but font_css only loads {sorted(loaded[fam])}"
                )


def split_front_matter(text: str) -> tuple[dict, str]:
    meta: dict[str, str] = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().splitlines():
                if ":" in line and not line.strip().startswith("#"):
                    k, v = line.split(":", 1)
                    v = v.strip()
                    if v[:1] in ("'", '"') and v[0] in v[1:]:
                        v = v[1:v.index(v[0], 1)]
                    else:
                        v = v.split(" #")[0].strip()
                    meta[k.strip()] = v
            text = text[end + 4:]
    return meta, text


def parse_hex(value: str):
    m = re.fullmatch(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value.strip())
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def wcag_ratio(a: str, b: str):
    ra, rb = parse_hex(a), parse_hex(b)
    if not ra or not rb:
        return None
    def lum(rgb):
        def ch(c):
            x = c / 255.0
            return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
        return 0.2126 * ch(rgb[0]) + 0.7152 * ch(rgb[1]) + 0.0722 * ch(rgb[2])
    la, lb = lum(ra), lum(rb)
    return round((max(la, lb) + 0.05) / (min(la, lb) + 0.05), 2)


def collect_local_refs(meta: dict, body: str) -> list[str]:
    refs: list[str] = []
    for key in ("logo", "cover_image"):
        if meta.get(key):
            refs.append(meta[key])
    # Markdown images/links
    for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)\)", body):
        refs.append(m.group(1))
    # HTML src=
    for m in re.finditer(r'src=["\']([^"\']+)["\']', body):
        refs.append(m.group(1))
    # Special blocks: logo: ..., img:..., and ```assets lines
    for m in re.finditer(r"(?m)^\s*logo:\s*(.+)$", body):
        refs.append(m.group(1).strip())
    for m in re.finditer(r"\bimg:([^\s|]+)", body):
        refs.append(m.group(1).strip())
    for m in re.finditer(r"^```assets\n(.*?)^```", body, re.S | re.M):
        for line in m.group(1).strip().splitlines():
            parts = [p.strip() for p in line.split("|")]
            if len(parts) >= 2 and parts[1]:
                refs.append(parts[1])
            if len(parts) >= 5 and parts[4]:
                refs.append(parts[4])

    local = []
    for r in refs:
        if not r or r.startswith(("http://", "https://", "mailto:", "#", "data:", "{{")):
            continue
        local.append(r.split("#")[0].split("?")[0])
    return sorted(set(local))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("guide", help="Path to brand-guide/guide.md")
    ap.add_argument("--palette", help="Optional path to brand-guide/palette.json")
    a = ap.parse_args()

    guide_path = Path(a.guide)
    if not guide_path.exists():
        ap.error(f"Guide not found: {guide_path}")

    raw = guide_path.read_text(encoding="utf-8-sig")
    meta, body = split_front_matter(raw)
    base_dir = guide_path.parent

    errors: list[str] = []
    warnings: list[str] = []
    todos: list[str] = []

    # 1. Front matter completeness & contrast
    for req in ("brand", "title", "version", "updated", "primary", "ink", "paper"):
        if not meta.get(req) or "{{" in meta.get(req, ""):
            errors.append(f"Missing or unfilled front matter field: `{req}`")

    if meta.get("ink") and meta.get("paper"):
        r = wcag_ratio(meta["ink"], meta["paper"])
        if r is not None and r < 4.5:
            errors.append(f"Guide text contrast fails WCAG AA: ink {meta['ink']} on paper {meta['paper']} is {r}:1 (need >= 4.5:1)")

    # 2. Placeholders vs deliberate TODOs
    for m in PLACEHOLDER_RE.finditer(raw):
        inner = m.group(1).strip()
        if inner.upper().startswith("TODO"):
            todos.append(inner)
        else:
            errors.append(f"Unfilled template placeholder: `{{{{{inner}}}}}`")

    # 3. Quick reference section check
    if not re.search(r"(?m)^##\s+Quick reference\b", body, re.I):
        errors.append("Missing required `## Quick reference` section")
    if "```swatches" not in body:
        warnings.append("No ```swatches block found in guide.md")

    # 4. HEX consistency against palette.json
    if a.palette:
        p_path = Path(a.palette)
        if not p_path.exists():
            errors.append(f"Palette file not found: {p_path}")
        else:
            pdata = json.loads(p_path.read_text(encoding="utf-8-sig"))
            allowed = set()
            if isinstance(pdata, dict):
                allowed = {v.strip().upper() for v in pdata.values() if isinstance(v, str)}
            elif isinstance(pdata, list):
                allowed = {c["hex"].strip().upper() for c in pdata if isinstance(c, dict) and "hex" in c}
            # Allow standard pure neutrals and contrast-card test backgrounds
            allowed |= {"#FFFFFF", "#000000", "#111111"}
            # Exclude ```tints blocks from strict HEX check since tints are derived
            body_no_tints = re.sub(r"^```tints\n.*?^```", "", body, flags=re.S | re.M)
            found_hexes = {f"#{m.group(1).upper()}" for m in HEX_RE.finditer(body_no_tints)}
            unknown = sorted(found_hexes - allowed)
            if unknown:
                warnings.append(f"HEX codes in guide.md not in palette.json (verify intentional vs typo): {', '.join(unknown)}")

    # 5. Local asset/image links & SVG hygiene
    for ref in collect_local_refs(meta, body):
        target = (base_dir / ref).resolve()
        if not target.exists():
            errors.append(f"Broken local asset link: `{ref}` (not found at {target})")
        elif target.suffix.lower() == ".svg":
            svg_txt = target.read_text(encoding="utf-8", errors="ignore")
            if "viewbox" not in svg_txt.lower():
                warnings.append(f"SVG missing viewBox: `{ref}`")
            if re.search(r"<text[\s>]", svg_txt, re.I):
                warnings.append(f"SVG contains live <text> (convert to outlined paths): `{ref}`")

    # 6. Font-weight & faux-synthesis hygiene
    check_font_weights(meta, body, errors, warnings)

    # Report
    print(f"Brand Guide Audit — {guide_path.name}")
    print("=" * 44)
    print(f"Errors:   {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    print(f"TODOs:    {len(todos)}")

    if errors:
        print("\n[ERRORS — fix before publishing]")
        for e in errors:
            print(f"  x {e}")
    if warnings:
        print("\n[WARNINGS — review]")
        for w in warnings:
            print(f"  ! {w}")
    if todos:
        print("\n[OPEN TODOs — include in hand-off]")
        for idx, t in enumerate(todos, 1):
            print(f"  {idx}. {t}")

    if not errors:
        print("\nPASS — guide is ready to build and hand off.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
