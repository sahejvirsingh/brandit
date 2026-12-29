#!/usr/bin/env python3
"""Build a brand style guide from Markdown into HTML (multi-page site and/or
single page) and PDF. Standard library only; uses the `markdown` package if it
is installed, otherwise a built-in converter that covers what the template uses.

Usage:
  python build.py guide.md --out dist --formats site,single,pdf,quickref

Formats:
  site      multi-page site: one page per "## " section, sidebar nav, clickable TOC
  single    one HTML file with sidebar TOC (good for sharing / printing)
  pdf       PDF printed from the single page with headless Edge/Chrome
  quickref  one-page quick reference (colours, fonts, logo files) as HTML + PDF

guide.md front matter (between --- lines at the top):
  brand: Acme
  title: Acme Brand Guidelines
  version: 1.0
  updated: 2026-12-25
  eyebrow: Official Brand Guidelines         # optional cover eyebrow label
  tagline: Clear, human software.            # optional cover tagline
  subtitle: Visual identity, voice & usage   # optional cover subtitle
  cover_image: assets/cover-hero.webp        # optional cover hero/origin image
  cover_caption: Fig. 01 — Brand origin      # optional caption under cover_image
  primary: "#1D4ED8"                         # brand accent used by the guide's own design
  ink: "#141413"                             # text colour
  paper: "#FFFFFF"                           # background
  heading_font: "'Plus Jakarta Sans', 'Helvetica Neue', Arial, sans-serif"
  body_font: "'Inter', 'Helvetica Neue', Arial, sans-serif"
  font_css: https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap
  logo: assets/logo.svg                      # relative to guide.md; copied into the output

Local fonts:
  Any .woff2, .woff, .ttf, or .otf files placed in assets/fonts/ (next to
  guide.md) are automatically registered via @font-face rules using filename
  conventions like FamilyName-Regular.ttf, FamilyName-Bold.woff2, etc.

Special fenced blocks inside guide.md:
  ```swatches     — Colour swatch cards (Name | #HEX | Role | Proportion)
  ```proportion   — Segmented colour proportion bar (Name | #HEX | Percentage)
  ```tints        — Horizontal tint-to-shade colour ramp (Name | #HEX  OR  Name | 100:#..., 500:#...)
  ```contrast     — Visual WCAG contrast cards (FG_HEX | BG_HEX | Headline | Note)
  ```type         — Live type-scale specimens (Role | Family | Weight | Size | LH | Track | Use [| Sample])
  ```clearspace   — Clear-space blueprint + minimum size strip
  ```assets       — Visual logo/asset kit download gallery
  ```specimens    — Visual Do / Don't specimen cards (images or styled text)
  ```pillars      — Editorial cards for Values, Principles, or Personality traits
  ```voice        — Visual Before / After copy rewrite cards
  ```dodont       — Side-by-side Do / Don't bullet lists
"""
import argparse
import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE_DIR = HERE.parent / "templates" / "site"


# ---------------------------------------------------------------- front matter
def split_front_matter(text):
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().splitlines():
                if ":" in line and not line.strip().startswith("#"):
                    k, v = line.split(":", 1)
                    v = v.strip()
                    if v[:1] in ("'", '"') and v[0] in v[1:]:
                        v = v[1:v.index(v[0], 1)]          # quoted: keep everything inside
                    else:
                        v = v.split(" #")[0].strip()        # unquoted: drop trailing comment
                    meta[k.strip()] = v
            text = text[end + 4:]
    return meta, text


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(str(s), quote=True)


def parse_hex(value):
    m = re.fullmatch(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value.strip())
    if not m:
        return None
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)


def mix_rgb(a, b, amount):
    return tuple(x + (y - x) * amount for x, y in zip(a, b))


def rel_luminance(rgb):
    def ch(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag_ratio(hex_a, hex_b):
    rgb_a, rgb_b = parse_hex(hex_a), parse_hex(hex_b)
    if not rgb_a or not rgb_b:
        return None
    la, lb = rel_luminance(rgb_a), rel_luminance(rgb_b)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


def pick_on_color(hex_bg):
    """Return #111111 or #FFFFFF whichever gives higher contrast on hex_bg."""
    r_dark = wcag_ratio("#111111", hex_bg) or 0
    r_light = wcag_ratio("#FFFFFF", hex_bg) or 0
    return "#111111" if r_dark >= r_light else "#FFFFFF"


def accessible_link_color(brand_hex, paper_hex):
    """Ensure brand_hex achieves >= 4.5:1 on paper_hex for readable UI links."""
    ratio = wcag_ratio(brand_hex, paper_hex)
    if ratio is None or ratio >= 4.5:
        return brand_hex
    rgb = parse_hex(brand_hex)
    paper_rgb = parse_hex(paper_hex)
    if not rgb or not paper_rgb:
        return brand_hex
    target = (10, 10, 10) if rel_luminance(paper_rgb) > 0.5 else (250, 250, 250)
    for step in range(1, 21):
        cand = to_hex(mix_rgb(rgb, target, step / 20.0))
        if (wcag_ratio(cand, paper_hex) or 0) >= 4.5:
            return cand
    return to_hex(target)


def wcag_badge(ratio):
    if ratio is None:
        return ("badge-warn", "CHECK", False)
    if ratio >= 7.0:
        return ("badge-do", f"PASS AAA · {ratio:.2f}:1", False)
    if ratio >= 4.5:
        return ("badge-do", f"PASS AA · {ratio:.2f}:1", False)
    if ratio >= 3.0:
        return ("badge-warn", f"AA LARGE · {ratio:.2f}:1", False)
    return ("badge-dont", f"FAIL · {ratio:.2f}:1", True)


WEIGHT_MAP = {
    "thin": 100, "hairline": 100,
    "extralight": 200, "ultralight": 200,
    "light": 300,
    "regular": 400, "normal": 400, "book": 400, "roman": 400,
    "medium": 500,
    "semibold": 600, "demibold": 600,
    "bold": 700,
    "extrabold": 800, "ultrabold": 800,
    "black": 900, "heavy": 900,
}

FONT_FORMATS = {
    ".woff2": "woff2",
    ".woff": "woff",
    ".ttf": "truetype",
    ".otf": "opentype",
}


def discover_local_fonts(out_dir):
    """Generate @font-face CSS rules for any font files in out_dir/assets/fonts/."""
    fonts_dir = out_dir / "assets" / "fonts"
    if not fonts_dir.is_dir():
        return ""
    rules = []
    for f in sorted(fonts_dir.iterdir()):
        ext = f.suffix.lower()
        if ext not in FONT_FORMATS:
            continue
        stem = f.stem
        style = "italic" if "italic" in stem.lower() or "oblique" in stem.lower() else "normal"
        clean_stem = re.sub(r"(?i)[-_]?(italic|oblique)$", "", stem)
        weight = 400
        family = clean_stem
        if "-" in clean_stem:
            fam_part, w_part = clean_stem.rsplit("-", 1)
            w_key = re.sub(r"[^a-z0-9]", "", w_part.lower())
            if w_key in WEIGHT_MAP:
                weight = WEIGHT_MAP[w_key]
                family = fam_part
            elif w_key.isdigit() and 100 <= int(w_key) <= 900:
                weight = int(w_key)
                family = fam_part
        fmt = FONT_FORMATS[ext]
        rules.append(
            f"@font-face{{font-family:'{family}';src:url('assets/fonts/{f.name}') format('{fmt}');"
            f"font-weight:{weight};font-style:{style};font-display:swap;}}"
        )
    return "\n".join(rules)


# ---------------------------------------------------------------- special blocks
def render_swatches(body):
    out = ['<div class="swatches">']
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            continue
        name, hexv = parts[0], parts[1]
        note = parts[2] if len(parts) > 2 else ""
        ratio = parts[3] if len(parts) > 3 else ""
        rgb = ""
        rgb_t = parse_hex(hexv)
        if rgb_t:
            r, g, b = rgb_t
            rgb = f"RGB {r} {g} {b}"
            fg = pick_on_color(hexv)
        else:
            fg = "#000"
        out.append(
            f'<figure class="swatch"><div class="chip" style="background:{esc(hexv)};color:{fg}">'
            f'<span>{esc(ratio)}</span></div><figcaption><strong>{esc(name)}</strong>'
            f'<code>{esc(hexv.upper())}</code><small>{rgb}</small><p>{esc(note)}</p></figcaption></figure>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_proportion(body):
    """Render a horizontal segmented colour proportion bar + legend.
    Syntax per line: Name | #HEX | 60%
    """
    segments = []
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 3:
            continue
        name, hexv, pct = parts[0], parts[1], parts[2]
        m = re.search(r"(\d+(?:\.\d+)?)", pct)
        val = float(m.group(1)) if m else 10.0
        segments.append((name, hexv, pct, val))
    if not segments:
        return ""
    total = sum(s[3] for s in segments) or 100.0
    bar = "".join(
        f'<span class="prop-seg" style="width:{(val / total) * 100:.2f}%;background:{esc(hexv)}" '
        f'title="{esc(name)} ({esc(pct)})"></span>'
        for name, hexv, pct, val in segments
    )
    legend = "".join(
        f'<span class="prop-item"><i style="background:{esc(hexv)}"></i>'
        f'<strong>{esc(name)}</strong> <code>{esc(pct)}</code></span>'
        for name, hexv, pct, _ in segments
    )
    return (
        f'<div class="proportion-block">'
        f'<div class="proportion-bar" role="img" aria-label="Brand colour proportion bar">{bar}</div>'
        f'<div class="proportion-legend">{legend}</div></div>'
    )


def render_tints(body):
    """Render horizontal tint-to-shade ramps.
    Syntax per line:
      Primary Blue | #1D4ED8                             (auto 7-step ramp)
      Primary Blue | 100:#DBEAFE, 300:#93C5FD, 500:#1D4ED8, 700:#1E40AF, 900:#1E3A8A
    """
    out = ['<div class="tints-list">']
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            continue
        name, spec = parts[0], parts[1]
        steps = []
        if ":" in spec:
            for item in spec.split(","):
                if ":" in item:
                    lbl, hx = item.split(":", 1)
                    steps.append((lbl.strip(), hx.strip().upper(), False))
        else:
            rgb = parse_hex(spec)
            if rgb:
                for pct, lbl in ((0.85, "100"), (0.6, "200"), (0.3, "300")):
                    steps.append((lbl, to_hex(mix_rgb(rgb, (255, 255, 255), pct)), False))
                steps.append(("500", to_hex(rgb), True))
                for pct, lbl in ((0.25, "700"), (0.5, "800"), (0.72, "900")):
                    steps.append((lbl, to_hex(mix_rgb(rgb, (0, 0, 0), pct)), False))
        if not steps:
            continue
        chips = "".join(
            f'<div class="tint-step{" is-base" if is_base else ""}" style="background:{esc(hx)};color:{pick_on_color(hx)}">'
            f'<span>{esc(lbl)}</span><code>{esc(hx)}</code></div>'
            for lbl, hx, is_base in steps
        )
        out.append(f'<div class="tint-row"><div class="tint-name">{esc(name)}</div><div class="tint-strip">{chips}</div></div>')
    out.append("</div>")
    return "\n".join(out)


def render_contrast(body):
    """Render visual WCAG foreground-on-background contrast specimen cards.
    Syntax per line: FG_HEX | BG_HEX | Sample Headline | Note [| Custom Badge]
    """
    out = ['<div class="contrast-grid">']
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            continue
        fg = parts[0]
        bg = parts[1]
        head = parts[2] if len(parts) > 2 and parts[2] else "Aa Bb Cc 123"
        note = parts[3] if len(parts) > 3 else ""
        custom_badge = parts[4] if len(parts) > 4 else ""
        ratio = wcag_ratio(fg, bg)
        badge_cls, badge_txt, is_fail = wcag_badge(ratio)
        if custom_badge:
            badge_txt = custom_badge
        fail_cls = " is-fail" if is_fail else ""
        bg_rgb = parse_hex(bg)
        border_style = "border:1px solid color-mix(in srgb, var(--ink) 16%, transparent);" if bg_rgb and rel_luminance(bg_rgb) > 0.75 else ""
        out.append(
            f'<div class="contrast-card{fail_cls}" style="background:{esc(bg)};color:{esc(fg)};{border_style}">'
            f'<div class="cc-top"><span class="{badge_cls}">{esc(badge_txt)}</span>'
            f'<span class="cc-hex">{esc(fg.upper())} on {esc(bg.upper())}</span></div>'
            f'<p class="cc-head">{inline(head)}</p>'
            f'<p class="cc-body">{inline(note)}</p></div>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_type(body):
    """Render live type-scale specimens.
    Syntax: Role | Family | Weight | Size | LH | Track | Use [| Custom Sample Text]
    """
    out = ['<div class="type-scale">']
    for line in body.strip().splitlines():
        p = [x.strip() for x in line.split("|")]
        if len(p) < 4:
            continue
        p += [""] * max(0, 8 - len(p))
        role, family, weight, size, lh, track, use, sample = p[:8]
        sample_txt = sample or "The quick brown fox jumps over the lazy dog"
        style = f"font-family:{family};font-weight:{weight};font-size:{size};line-height:{lh or 1.3};letter-spacing:{track or 'normal'}"
        out.append(
            f'<div class="type-row"><div class="type-meta"><strong>{esc(role)}</strong>'
            f'<small>{esc(family.split(",")[0].strip(chr(39)+chr(34)))} · {esc(weight)} · {esc(size)}/{esc(lh)} · {esc(track or "0")}</small>'
            f'<small>{esc(use)}</small></div><div class="type-sample" style="{esc(style)}">{esc(sample_txt)}</div></div>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_clearspace(body):
    """Render a visual clear-space blueprint and minimum-size spec strip."""
    logo = ""
    text_mark = ""
    unit = "1×"
    bg = "var(--paper)"
    note = ""
    mins = []
    for line in body.strip().splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip().lower(), v.strip()
        if k == "logo":
            logo = v
        elif k == "text":
            text_mark = v
        elif k == "unit":
            unit = v
        elif k == "bg":
            bg = v
        elif k == "note":
            note = v
        elif k == "min":
            parts = [p.strip() for p in v.split("|")]
            if len(parts) >= 2:
                mins.append((parts[0], parts[1], parts[2] if len(parts) > 2 else ""))

    if logo:
        mark_html = f'<img src="{esc(logo)}" alt="Logo clear space diagram">'
    else:
        mark_html = f'<span class="cs-wordmark">{esc(text_mark or "BRAND")}</span>'

    min_html = ""
    if mins:
        cells = "".join(
            f'<div><span class="cs-min-label">{esc(lbl)}</span>'
            f'<strong>{esc(dig)}{(" / " + esc(prt)) if prt else ""}</strong></div>'
            for lbl, dig, prt in mins
        )
        min_html = f'<div class="clearspace-min-grid">{cells}</div>'

    note_html = f'<p class="cs-note">{inline(note)}</p>' if note else ""
    return (
        f'<div class="clearspace-card">'
        f'<div class="clearspace-stage" style="background:{esc(bg)}">'
        f'<div class="clearspace-outer">'
        f'<span class="cs-unit cs-top">{esc(unit)}</span>'
        f'<span class="cs-unit cs-left">{esc(unit)}</span>'
        f'<span class="cs-unit cs-right">{esc(unit)}</span>'
        f'<span class="cs-unit cs-bottom">{esc(unit)}</span>'
        f'<div class="clearspace-inner">{mark_html}</div>'
        f'</div></div>{min_html}{note_html}</div>'
    )


def render_assets(body):
    """Render a visual logo / asset kit gallery with download links.
    Syntax per line: Name | PreviewSrc | StageBg | UsageNote [| DownloadHref]
    """
    out = ['<div class="asset-kit-grid">']
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            continue
        name = parts[0]
        src = parts[1]
        bg = parts[2] if len(parts) > 2 and parts[2] else "#FFFFFF"
        note = parts[3] if len(parts) > 3 else ""
        href = parts[4] if len(parts) > 4 and parts[4] else src
        fname = Path(src).name
        out.append(
            f'<figure class="asset-card">'
            f'<div class="asset-stage" style="background:{esc(bg)}">'
            f'<img src="{esc(src)}" alt="{esc(name)}"></div>'
            f'<figcaption><strong>{inline(name)}</strong>'
            f'<code>{esc(fname)}</code>'
            f'<p>{inline(note)}</p>'
            f'<a class="asset-dl" href="{esc(href)}" download>Download ↗</a>'
            f'</figcaption></figure>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_specimens(body):
    """Render visual Do / Don't specimen cards.
    Syntax per line:
      do|dont | Title | StageBg | img:<src> OR text:<sample> | [optional CSS style] | Caption
    """
    out = ['<div class="specimen-grid cols-2">']
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            continue
        kind = parts[0].lower()
        is_do = kind == "do"
        title = parts[1]
        bg = parts[2] or "var(--paper)"
        subject = parts[3]
        if len(parts) >= 6:
            extra_style = parts[4]
            caption = parts[5]
        elif len(parts) == 5:
            extra_style = ""
            caption = parts[4]
        else:
            extra_style = ""
            caption = ""

        style_attr = f' style="{esc(extra_style)}"' if extra_style else ""
        if subject.startswith("img:"):
            src = subject[4:].strip()
            stage_inner = f'<img src="{esc(src)}" alt="{esc(title)}"{style_attr}>'
        elif subject.startswith("text:"):
            txt = subject[5:].strip()
            stage_inner = f'<div class="spec-text"{style_attr}>{inline(txt)}</div>'
        else:
            stage_inner = f'<div class="spec-text"{style_attr}>{inline(subject)}</div>'

        card_cls = "is-do" if is_do else "is-dont"
        badge_cls = "badge-do" if is_do else "badge-dont"
        badge_lbl = "DO" if is_do else "DON'T"
        out.append(
            f'<figure class="spec-card {card_cls}">'
            f'<div class="spec-stage" style="background:{esc(bg)}">{stage_inner}</div>'
            f'<figcaption><span class="{badge_cls}">{badge_lbl}</span>'
            f'<strong>{inline(title)}</strong>'
            f'<p>{inline(caption)}</p></figcaption></figure>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_pillars(body):
    """Render editorial cards for Brand Values, Design Pillars, or Personality traits.
    Syntax per line: Title | Subtitle / "Not X" | Concrete consequence or description
    """
    out = ['<div class="pillars-grid">']
    idx = 0
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 2:
            continue
        idx += 1
        title = parts[0]
        sub = parts[1] if len(parts) >= 3 else ""
        desc = parts[2] if len(parts) >= 3 else parts[1]
        sub_html = f'<p class="pillar-sub">{inline(sub)}</p>' if sub else ""
        out.append(
            f'<div class="pillar-card">'
            f'<span class="pillar-num">{idx:02d}</span>'
            f'<h4>{inline(title)}</h4>'
            f'{sub_html}'
            f'<p class="pillar-desc">{inline(desc)}</p></div>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_voice(body):
    """Render visual Before / After copy rewrite cards.
    Syntax per line: Context | Before (off-brand) | After (on-brand) [| Why]
    """
    out = ['<div class="voice-grid">']
    for line in body.strip().splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 3:
            continue
        ctx, before, after = parts[0], parts[1], parts[2]
        why = parts[3] if len(parts) > 3 else ""
        why_html = f'<p class="voice-why">{inline(why)}</p>' if why else ""
        out.append(
            f'<div class="voice-card">'
            f'<div class="voice-ctx">{inline(ctx)}</div>'
            f'<div class="voice-before"><span class="badge-dont">BEFORE</span><p>{inline(before)}</p></div>'
            f'<div class="voice-after"><span class="badge-do">AFTER</span><p>{inline(after)}</p></div>'
            f'{why_html}</div>'
        )
    out.append("</div>")
    return "\n".join(out)


def render_dodont(body):
    dos, donts = [], []
    for line in body.strip().splitlines():
        k, _, v = line.partition(":")
        (dos if k.strip().lower() == "do" else donts).append(inline(v.strip()))
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return (f'<div class="dodont"><div class="do"><h4>Do</h4><ul>{li(dos)}</ul></div>'
            f'<div class="dont"><h4>Don\'t</h4><ul>{li(donts)}</ul></div></div>')


SPECIAL = {
    "swatches": render_swatches,
    "proportion": render_proportion,
    "tints": render_tints,
    "contrast": render_contrast,
    "type": render_type,
    "clearspace": render_clearspace,
    "assets": render_assets,
    "specimens": render_specimens,
    "pillars": render_pillars,
    "voice": render_voice,
    "dodont": render_dodont,
}


# ---------------------------------------------------------------- markdown
def inline(s):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    s = re.sub(r"`([^`]+)`", keep, s)
    s = esc(s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img alt="\1" src="\2">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{esc(codes[int(m.group(1))])}</code>", s)
    return s


def slugify(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[^\w\s-]", "", s.lower()).strip()
    return re.sub(r"[\s_]+", "-", s) or "section"


HTML_BLOCK_START = re.compile(r"^<(div|figure|section|article|aside|header|footer|table|svg|details)\b", re.I)


def md_to_html(text):
    """Small Markdown converter: headings, paragraphs, lists (one level of
    nesting), tables, fenced code, blockquotes/alerts, hr, images, links,
    single- and multi-line raw HTML blocks."""
    lines = text.replace("\r\n", "\n").split("\n")
    out, i, para = [], 0, []

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                body.append(lines[i])
                i += 1
            i += 1
            if lang in SPECIAL:
                out.append(SPECIAL[lang]("\n".join(body)))
            else:
                out.append(f'<pre><code class="lang-{esc(lang)}">{esc(chr(10).join(body))}</code></pre>')
            continue
        # Multi-line raw HTML block pass-through
        hm = HTML_BLOCK_START.match(s)
        if hm:
            flush()
            tag = hm.group(1).lower()
            open_re = re.compile(rf"<{tag}\b", re.I)
            close_re = re.compile(rf"</{tag}\s*>", re.I)
            depth = len(open_re.findall(s)) - len(close_re.findall(s))
            chunk = [line]
            i += 1
            while depth > 0 and i < len(lines):
                chunk.append(lines[i])
                depth += len(open_re.findall(lines[i])) - len(close_re.findall(lines[i]))
                i += 1
            out.append("\n".join(chunk))
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            lvl, txt = len(m.group(1)), m.group(2).strip()
            out.append(f'<h{lvl} id="{slugify(txt)}">{inline(txt)}</h{lvl}>')
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,})$", s):
            flush()
            out.append("<hr>")
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush()
            head = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = ["<div class='table-wrap'><table><thead><tr>"] + [f"<th>{inline(h)}</th>" for h in head] + ["</tr></thead><tbody>"]
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if s.startswith(">"):
            flush()
            body = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                body.append(lines[i].strip()[1:].strip())
                i += 1
            kind = ""
            if body and re.match(r"^\[!(\w+)\]$", body[0]):
                kind = body.pop(0)[2:-1].lower()
            out.append(f'<blockquote class="{kind}">{md_to_html(chr(10).join(body))}</blockquote>')
            continue
        if re.match(r"^([-*+]|\d+\.)\s+", s):
            flush()
            ordered = bool(re.match(r"^\d+\.", s))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines):
                ls = lines[i]
                if re.match(r"^([-*+]|\d+\.)\s+", ls.strip()) and (len(ls) - len(ls.lstrip())) < 2:
                    items.append([re.sub(r"^([-*+]|\d+\.)\s+", "", ls.strip())])
                elif ls.strip() and (len(ls) - len(ls.lstrip())) >= 2 and items:
                    items[-1].append(ls.strip())
                else:
                    break
                i += 1
            html_items = []
            for it in items:
                first, rest = it[0], it[1:]
                sub = ""
                if rest and re.match(r"^([-*+]|\d+\.)\s+", rest[0]):
                    sub = md_to_html("\n".join(rest))
                elif rest:
                    first += " " + " ".join(rest)
                box = re.match(r"^\[( |x|X)\]\s+(.*)", first)
                if box:
                    chk = " checked" if box.group(1).lower() == "x" else ""
                    first = f'<input type="checkbox" disabled{chk}> {inline(box.group(2))}'
                else:
                    first = inline(first)
                html_items.append(f"<li>{first}{sub}</li>")
            out.append(f"<{tag}>{''.join(html_items)}</{tag}>")
            continue
        if not s:
            flush()
            i += 1
            continue
        if s.startswith("<") and s.endswith(">"):
            flush()
            out.append(s)
            i += 1
            continue
        para.append(s)
        i += 1
    flush()
    return "\n".join(out)


SPECIAL_RE = re.compile(
    r"^```(" + "|".join(SPECIAL.keys()) + r")\n(.*?)^```",
    re.S | re.M,
)


def convert(text):
    # Special fenced blocks are always handled by our renderer.
    try:
        import markdown  # type: ignore
        parts, last = [], 0
        for m in SPECIAL_RE.finditer(text):
            parts.append(markdown.markdown(text[last:m.start()], extensions=["tables", "fenced_code", "toc"]))
            parts.append(SPECIAL[m.group(1)](m.group(2)))
            last = m.end()
        parts.append(markdown.markdown(text[last:], extensions=["tables", "fenced_code", "toc"]))
        return "\n".join(parts)
    except ImportError:
        return md_to_html(text)


# ---------------------------------------------------------------- pages
def split_sections(body):
    """Split on level-2 headings. Content before the first ## is the intro."""
    chunks = re.split(r"(?m)^##\s+", body)
    intro = chunks[0]
    sections = []
    for c in chunks[1:]:
        title, _, rest = c.partition("\n")
        sections.append((title.strip(), rest))
    return intro, sections


def subheads(md):
    return [h.strip() for h in re.findall(r"(?m)^###\s+(.*)$", md)]


def render_cover(meta):
    eyebrow = meta.get("eyebrow", "Official Brand Guidelines")
    logo = meta.get("logo_out", "")
    brand = meta.get("brand", "Brand")
    tagline = meta.get("tagline", "")
    subtitle = meta.get("subtitle", "")
    cover_img = meta.get("cover_image_out", "")
    cover_cap = meta.get("cover_caption", "")

    logo_block = (
        f'<div class="cover-logo"><img src="{esc(logo)}" alt="{esc(brand)} logo"></div>'
        if logo else f'<div class="cover-wordmark">{esc(brand)}</div>'
    )
    tagline_block = f'<p class="cover-tagline">{esc(tagline)}</p>' if tagline else ""
    fig_block = ""
    if cover_img:
        cap = f'<figcaption>{esc(cover_cap)}</figcaption>' if cover_cap else ""
        fig_block = f'<figure class="cover-figure"><img src="{esc(cover_img)}" alt="{esc(cover_cap or brand)}">{cap}</figure>'

    meta_parts = [f'Version {esc(meta.get("version", "1.0"))}']
    if meta.get("updated"):
        meta_parts.append(f'Updated {esc(meta["updated"])}')
    if subtitle:
        meta_parts.append(esc(subtitle))

    return (
        f'<section class="cover">'
        f'<div class="cover-top">'
        f'<p class="cover-eyebrow"><span class="cover-dot"></span>{esc(eyebrow)}</p>'
        f'{logo_block}{tagline_block}{fig_block}'
        f'</div>'
        f'<div class="cover-footer">'
        f'<h1>{esc(meta.get("title", f"{brand} Brand Guidelines"))}</h1>'
        f'<p class="cover-meta">{" · ".join(meta_parts)}</p>'
        f'</div></section>'
    )


SINGLE_WEIGHT_FONTS = {
    "instrument serif", "bebas neue", "archivo black",
    "ramaraja", "tenor sans", "gfs didot", "anton",
}


def parse_google_font_weights(font_css):
    """Return {lowercase_family: sorted_weights_list} parsed from a Google Fonts CSS2 URL."""
    if not font_css:
        return {}
    out = {}
    for m in re.finditer(r"family=([^&]+)", font_css):
        spec = m.group(1)
        fam_raw, _, axis = spec.partition(":")
        fam = re.sub(r"\+", " ", fam_raw).strip().lower()
        weights = set()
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
        if not weights:
            weights.add(400)
        out[fam] = sorted(out.get(fam, []) + list(weights))
    return {k: sorted(set(v)) for k, v in out.items()}


def resolve_heading_weights(meta):
    """Pick native heading weights so single-weight or max-600 fonts are never faux-bolded."""
    if meta.get("heading_weight"):
        w = int(re.sub(r"[^0-9]", "", meta["heading_weight"]) or 700)
        return w, min(w, 600)
    head_raw = meta.get("heading_font", "")
    primary = head_raw.split(",")[0].strip().strip("'\"").lower()
    if primary in SINGLE_WEIGHT_FONTS:
        return 400, 400
    loaded = parse_google_font_weights(meta.get("font_css", ""))
    if primary in loaded:
        ws = loaded[primary]
        bold_w = 700 if 700 in ws else max(w for w in ws if w <= 700) if any(w <= 700 for w in ws) else ws[0]
        semi_w = 600 if 600 in ws else max((w for w in ws if w <= 600), default=ws[0])
        return bold_w, semi_w
    return 700, 600


def page(meta, title, nav_html, content, toc_html="", css_href="style.css", extra_class=""):
    tpl = (TEMPLATE_DIR / "page.html").read_text(encoding="utf-8")
    logo = meta.get("logo_out", "")
    logo_html = f'<img src="{esc(logo)}" alt="{esc(meta.get("brand", ""))} logo">' if logo else f'<span class="wordmark">{esc(meta.get("brand", "Brand"))}</span>'
    font_link = f'<link rel="stylesheet" href="{esc(meta["font_css"])}">' if meta.get("font_css") else ""
    local_font_css = meta.get("local_font_css", "")
    primary = meta.get("primary", "#111111")
    ink = meta.get("ink", "#111111")
    paper = meta.get("paper", "#FFFFFF")
    brand_fg = pick_on_color(primary)
    brand_link = accessible_link_color(primary, paper)
    head_w, head_semi = resolve_heading_weights(meta)
    mono_font = meta.get("mono_font", 'ui-monospace, "SFMono-Regular", Consolas, monospace')
    vars_css = (
        f"{local_font_css}\n"
        f":root{{--brand:{primary};--brand-fg:{brand_fg};--brand-link:{brand_link};"
        f"--ink:{ink};--paper:{paper};"
        f"--font-head:{meta.get('heading_font', 'system-ui, sans-serif')};"
        f"--font-head-weight:{head_w};--font-head-semi:{head_semi};"
        f"--font-body:{meta.get('body_font', 'system-ui, sans-serif')};"
        f"--font-mono:{mono_font}}}"
    )
    repl = {
        "{{title}}": esc(title),
        "{{guide_title}}": esc(meta.get("title", f"{meta.get('brand', 'Brand')} Brand Guidelines")),
        "{{version}}": esc(meta.get("version", "1.0")),
        "{{updated}}": esc(meta.get("updated", "")),
        "{{logo}}": logo_html,
        "{{nav}}": nav_html,
        "{{toc}}": toc_html,
        "{{content}}": content,
        "{{css}}": css_href,
        "{{font_link}}": font_link,
        "{{vars}}": vars_css,
        "{{body_class}}": extra_class,
    }
    for k, v in repl.items():
        tpl = tpl.replace(k, v)
    return tpl


def build_site(meta, intro, sections, out, fmts):
    files = ["index.html"] + [f"{i:02d}-{slugify(t)}.html" for i, (t, _) in enumerate(sections, 1)]
    names = ["Overview"] + [t for t, _ in sections]

    extras = []
    if "quickref" in fmts:
        extras.append('<a href="quick-reference.html">1-Page Quick Ref ↗</a>')
    if "pdf" in fmts:
        extras.append('<a href="guide.pdf" download>Full Guide (PDF) ↓</a>')
    extras_html = f'<div class="sidebar-links">{"".join(extras)}</div>' if extras else ""

    def nav(active):
        return "<ol>" + "".join(
            f'<li><a href="{f}"{" aria-current=page" if j == active else ""}>{inline(n)}</a></li>'
            for j, (f, n) in enumerate(zip(files, names))) + "</ol>" + extras_html

    cards = "".join(f'<li><a href="{f}">{inline(n)}</a></li>' for f, n in zip(files[1:], names[1:]))
    index_body = convert(intro) + f'<h2 id="contents">Contents</h2><ol class="cards">{cards}</ol>'
    (out / "index.html").write_text(page(meta, "Overview", nav(0), index_body), encoding="utf-8")
    for j, (t, md) in enumerate(sections, 1):
        toc = "".join(f'<li><a href="#{slugify(h)}">{inline(h)}</a></li>' for h in subheads(md))
        prev_l = f'<a class="prev" href="{files[j - 1]}">← {inline(names[j - 1])}</a>'
        next_l = f'<a class="next" href="{files[j + 1]}">{inline(names[j + 1])} →</a>' if j + 1 < len(files) else ""
        content = f'<h1 id="{slugify(t)}">{inline(t)}</h1>' + convert(md) + f'<nav class="pager">{prev_l}{next_l}</nav>'
        (out / files[j]).write_text(page(meta, t, nav(j), content, f"<ul>{toc}</ul>" if toc else ""), encoding="utf-8")
    return out / "index.html"


def build_single(meta, intro, sections, out, name="guide.html"):
    nav = "<ol>" + "".join(f'<li><a href="#{slugify(t)}">{inline(t)}</a></li>' for t, _ in sections) + "</ol>"
    body = [
        render_cover(meta),
        convert(intro),
        f'<section class="print-toc"><h2>Contents</h2>{nav}</section>',
    ]
    for t, md in sections:
        body.append(f'<section class="chapter"><h2 id="{slugify(t)}">{inline(t)}</h2>{convert(md)}</section>')
    path = out / name
    path.write_text(page(meta, meta.get("title", "Brand Guidelines"), nav, "\n".join(body), extra_class="single"), encoding="utf-8")
    return path


def build_quickref(meta, body, out):
    """Pull swatches, type blocks and the '## Quick reference' section if present."""
    blocks = re.findall(r"^```(swatches|proportion|type)\n(.*?)^```", body, re.S | re.M)
    qr = re.search(r"(?ms)^##\s+Quick reference\s*\n(.*?)(?=^##\s|\Z)", body)
    brand = meta.get("brand", "Brand")
    ver = meta.get("version", "1.0")
    upd = meta.get("updated", "")
    parts = [
        f'<header class="qr-head"><h1>{esc(brand)} — Quick reference</h1>'
        f'<span class="qr-meta">v{esc(ver)}{(" · " + esc(upd)) if upd else ""}</span></header>'
    ]
    if qr:
        parts.append(convert(qr.group(1)))
    else:
        for kind, b in blocks:
            parts.append(SPECIAL[kind](b))
    path = out / "quick-reference.html"
    path.write_text(page(meta, "Quick reference", "", "\n".join(parts), extra_class="single quickref"), encoding="utf-8")
    return path


def find_browser():
    cands = [
        os.environ.get("BROWSER_BIN", ""),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for c in cands:
        if c and Path(c).exists():
            return c
    for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge"):
        p = shutil.which(n)
        if p:
            return p
    return None


def to_pdf(html_path, pdf_path):
    b = find_browser()
    if not b:
        print("! No Chrome/Edge found; skipping PDF. Open the HTML and Print → Save as PDF.", file=sys.stderr)
        return None
    cmd = [
        b,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=2000",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    return pdf_path if Path(pdf_path).exists() else None


def copy_asset_ref(src_dir, out_dir, rel_path):
    if not rel_path:
        return ""
    p = (src_dir / rel_path).resolve()
    if not p.exists():
        return rel_path
    try:
        rel_to_src = p.relative_to(src_dir.resolve())
        dest = out_dir / rel_to_src
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dest)
        return rel_to_src.as_posix()
    except ValueError:
        dest = out_dir / "assets" / p.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dest)
        return f"assets/{p.name}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("guide")
    ap.add_argument("--out", default="dist")
    ap.add_argument("--formats", default="site,single,pdf,quickref")
    a = ap.parse_args()

    src = Path(a.guide)
    meta, body = split_front_matter(src.read_text(encoding="utf-8-sig"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(TEMPLATE_DIR / "style.css", out / "style.css")

    for d in ("assets", "images", "downloads", "tokens"):
        sd = src.parent / d
        if sd.is_dir():
            shutil.copytree(sd, out / d, dirs_exist_ok=True)

    if meta.get("logo"):
        meta["logo_out"] = copy_asset_ref(src.parent, out, meta["logo"])
    if meta.get("cover_image"):
        meta["cover_image_out"] = copy_asset_ref(src.parent, out, meta["cover_image"])

    meta["local_font_css"] = discover_local_fonts(out)

    intro, sections = split_sections(body)
    fmts = {f.strip() for f in a.formats.split(",")}
    made = []
    if "site" in fmts:
        made.append(build_site(meta, intro, sections, out, fmts))
    single = None
    if "single" in fmts or "pdf" in fmts:
        single = build_single(meta, intro, sections, out)
        made.append(single)
    if "pdf" in fmts and single:
        p = to_pdf(single, out / "guide.pdf")
        if p:
            made.append(p)
    if "quickref" in fmts:
        q = build_quickref(meta, body, out)
        made.append(q)
        p = to_pdf(q, out / "quick-reference.pdf")
        if p:
            made.append(p)
    for m in made:
        print("built", m)


if __name__ == "__main__":
    main()
