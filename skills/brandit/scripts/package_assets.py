#!/usr/bin/env python3
"""Validate and package brand logo/visual assets into a downloadable ZIP bundle
with a README.txt, and print a ready-to-paste ```assets Markdown block for guide.md.
Standard library only (Python 3.9+).

Usage:
  python package_assets.py brand-guide/assets/logos --brand "Acme" --out brand-guide/downloads
  python package_assets.py brand-guide/assets/svgs --brand "Acme" --out brand-guide/downloads --markdown
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

SUPPORTED_EXTS = {".svg", ".png", ".pdf", ".eps", ".webp", ".jpg", ".jpeg"}
DARK_STAGE_HINTS = ("light", "white", "reversed", "reverse", "inverse", "inverted", "dark-bg", "watermark")


def slugify(name: str) -> str:
    s = re.sub(r"[^\w\s-]", "", name.lower()).strip()
    return re.sub(r"[\s_]+", "-", s) or "brand"


def humanize_filename(stem: str, brand_slug: str) -> str:
    s = stem
    if brand_slug and s.lower().startswith(brand_slug + "-"):
        s = s[len(brand_slug) + 1:]
    elif brand_slug and s.lower().startswith(brand_slug + "_"):
        s = s[len(brand_slug) + 1:]
    words = re.split(r"[-_]+", s)
    return " ".join(w.upper() if w.lower() in ("svg", "png", "pdf", "eps", "rgb", "cmyk") else w.capitalize() for w in words if w)


def suggest_stage_bg(filename: str) -> str:
    low = filename.lower()
    if any(h in low for h in DARK_STAGE_HINTS):
        return "#111111"
    return "#FFFFFF"


def suggest_usage(filename: str) -> str:
    low = filename.lower()
    if "avatar" in low or "favicon" in low:
        return "Social profile avatar, favicon, or square app icon"
    if "monogram" in low or "icon" in low or "symbol" in low:
        return "Small-space mark, favicons, and badges"
    if "watermark" in low:
        return "Subtle corner overlay on video or photography"
    if "mono" in low and "white" in low:
        return "Single-colour white for dark or busy backgrounds"
    if "mono" in low and "black" in low:
        return "Single-colour black for print, stamps, or embossing"
    if "light" in low or "reversed" in low or "white" in low:
        return "Reversed mark for dark surfaces and brand colour fills"
    if "stacked" in low:
        return "Vertical or square layouts with generous clear space"
    if "wordmark" in low:
        return "Tight horizontal spaces where the full lockup is too small"
    return "Primary brand mark for light and neutral surfaces"


def validate_svg(path: Path) -> list[str]:
    warnings = []
    txt = path.read_text(encoding="utf-8", errors="ignore")
    if "<svg" not in txt.lower():
        warnings.append(f"{path.name}: missing <svg> root element")
    if "viewbox" not in txt.lower():
        warnings.append(f"{path.name}: missing viewBox attribute (may scale unpredictably)")
    if re.search(r"<text[\s>]", txt, re.I):
        warnings.append(f"{path.name}: contains live <text> elements — convert text to outlined paths so no font install is required")
    return warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("assets_dir", help="Directory containing logo/asset files (SVG, PNG, etc.)")
    ap.add_argument("--brand", required=True, help="Brand name (used for ZIP filename and README)")
    ap.add_argument("--out", default="brand-guide/downloads", help="Output directory for the ZIP bundle")
    ap.add_argument("--rel-prefix", default="", help="Relative path prefix for guide.md links (e.g. 'assets/logos')")
    ap.add_argument("--markdown", action="store_true", help="Print a ready-to-paste ```assets block for guide.md")
    a = ap.parse_args()

    src_dir = Path(a.assets_dir)
    if not src_dir.is_dir():
        ap.error(f"Directory not found: {src_dir}")

    files = sorted(
        f for f in src_dir.iterdir()
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTS
    )
    if not files:
        ap.error(f"No supported asset files ({', '.join(sorted(SUPPORTED_EXTS))}) found in {src_dir}")

    warnings = []
    for f in files:
        if f.stat().st_size == 0:
            warnings.append(f"{f.name}: file is 0 bytes")
        elif f.suffix.lower() == ".svg":
            warnings.extend(validate_svg(f))

    brand_slug = slugify(a.brand)
    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_name = f"{brand_slug}-brand-assets.zip"
    zip_path = out_dir / zip_name

    readme_lines = [
        f"{a.brand} — Official Brand Asset Kit",
        "=" * (len(a.brand) + 27),
        "",
        "FILES INCLUDED:",
    ]
    for f in files:
        readme_lines.append(f"- {f.name:<34} {suggest_usage(f.name)}")
    readme_lines += [
        "",
        "USAGE RULES:",
        "- Use supplied artwork files only; never stretch, rotate, or recolour.",
        "- Respect minimum clear space and minimum sizes defined in the brand guidelines.",
        "- Prefer vector formats (SVG, PDF, EPS) for print and scalable web use; never enlarge PNGs.",
        "",
    ]
    readme_text = "\n".join(readme_lines)

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, arcname=f"{brand_slug}-brand-assets/{f.name}")
        zf.writestr(f"{brand_slug}-brand-assets/README.txt", readme_text)

    print(f"packaged {len(files)} assets -> {zip_path}", file=sys.stderr if a.markdown else sys.stdout)
    if warnings:
        print("\nValidation warnings:", file=sys.stderr)
        for w in warnings:
            print(f"  ! {w}", file=sys.stderr)

    if a.markdown:
        prefix = a.rel_prefix.rstrip("/") if a.rel_prefix else src_dir.as_posix().rstrip("/")
        print("```assets")
        for f in files:
            label = humanize_filename(f.stem, brand_slug)
            bg = suggest_stage_bg(f.name)
            usage = suggest_usage(f.name)
            rel = f"{prefix}/{f.name}"
            print(f"{label} | {rel} | {bg} | {usage}")
        print("```")


if __name__ == "__main__":
    main()
