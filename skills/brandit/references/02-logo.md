# 02 — Logo

Purpose: protect the brand's most recognisable mark across every medium, size,
background and partnership so no one ever stretches, recolours or improvises it.

## Questions (ask one at a time, with a recommendation)

1. **Logo anatomy & lockups:** What versions exist or are needed? — *Recommend:
   Horizontal (primary), Stacked (vertical/large spaces), Symbol/icon only
   (social avatars, favicons, places where the brand is already established),
   Wordmark only (narrow promotional items like pens).*
2. **Small-size / optical variants:** Does the mark get muddy below 30 px? —
   *Recommend: if the mark has fine detail, create a simplified small-use
   version (a simplified grid/stroke mark below 30 px) and an outlined version
   if it sits on coloured backgrounds.*
3. **Clear space unit:** Which part of the logo defines the minimum buffer? —
   *Recommend: pick one measurable glyph from the logo itself — never an
   arbitrary pixel count (e.g. symbol height, wordmark x-height, or the width/height
   of a distinctive letter in the wordmark).*
4. **Minimum size:** What is the smallest legible size in print and digital? —
   *Recommend: Primary lockup ≥ 90–120 px digital / 22–25 mm print; Symbol ≥
   16–24 px digital / 8–10 mm print.*
5. **Colour versions & backgrounds:** Which logo colour goes on light, dark,
   brand-colour and photo backgrounds? — *Recommend: Full-colour on white/light
   neutrals; Reversed (white) on dark/primary brand colour; One-colour black or
   white on busy photos, single-colour print, embroidery and secondary colours.*
6. **Placement & optical alignment:** Where does the logo sit on layouts, and
   is it asymmetrical? — *Recommend: specify preferred corners (e.g. top-left
   or bottom-right) and note optical centering if asymmetrical (align by the
   visual focal point, not the raw bounding box).*
7. **Registration / trademark mark (`®` / `™`):** Is it attached to the logo?
   — *Recommend: if yes, fix its minimum size and position (e.g. min 5 pt
   diameter, on baseline at a distance equal to its radius).*
8. **Co-branding & partner lockups:** How does the logo pair with partners,
   customers or sub-brands? — *Recommend: equal visual weight, optically
   aligned, fixed gap measured in logo units, and clear leadership order (gap =
   symbol width; master brand left/above when brand-led; `+` lockup for case
   studies vs clear-space lockup for >3 logos/events; no unapproved dividers).*

## Required specs

- **Lockup table:** Version | When to use | When NOT to use | File formats.
- **Construction & meaning (optional):** Grid, optical baseline alignment
  between symbol and wordmark, and what the shapes represent.
- **Clear space:** Exact unit from the logo, explicitly labelled as the
  **absolute minimum** ("in most cases, give even more room").
- **Minimum size table:** Print (mm and inches) + Digital (px) for each lockup.
- **Background matrix:** Approved pairings for White, Light Neutral, Primary
  Brand Colour, Dark/Black, Secondary Colours, Photography.
- **Misuse list (at least 8 explicit rules, ideally visual):**
  1. Do not stretch, squash, skew or alter proportions.
  2. Do not rotate or angle (always 0°).
  3. Do not recolour or shuffle logo colours.
  4. Do not add drop shadows, gradients, glows, outlines or effects.
  5. Do not separate, resize or rearrange symbol and wordmark.
  6. Do not recreate the wordmark in another typeface.
  7. Do not place full-colour logo on busy/low-contrast photos or clashing
     colours, or use as a watermark/background.
  8. Do not lock up with unauthorised text, department names, badges or
     taglines.
  9. Do not change opacity/transparency or crop the logo.
  10. Do not use retired/legacy logo versions.
- **Co-branding rules:** Ordering (brand-led vs partner-led), separator (`+`,
  `|`, or clear space), spacing unit, vertical alignment, colour matching
  (never mix full-colour and B&W), multi-brand (>3 logos) rule,
  approval contact.
- **File format guide:** Explain SVG/AI/EPS (vector, scalable, print/web) vs
  PNG (raster, transparent, never enlarge) and RGB vs CMYK.

## Common mistakes

- Defining clear space in fixed pixels ("20 px") — breaks when the logo scales.
- Forgetting a dark-background or single-colour version (embroidery, fax,
  stamps, merch).
- Leaving partner co-branding vague — partners then put their logo twice as big
  or invent dividers.
- Allowing the symbol alone before the brand has recognition.
- Omitting watermarks/map/product overlay rules when the product embeds a mark
  (specify fixed sizes, RTL flip, and hiding during active navigation).

## Visual blocks & asset packaging

- Use ` ```clearspace ` to render a visual clear-space blueprint and minimum-size
  strip directly in `guide.md`.
- Use ` ```specimens ` alongside ` ```dodont ` so misuse rules are **shown
  visually** (stretched, rotated, wrong font, glowing, low-contrast) rather than
  only described in bullets.
- **Outline fonts in SVGs:** Never ship logo SVGs containing live `<text>`
  elements — convert all wordmark letterforms to vector `<path>` outlines so
  anyone can open, scale, or print the SVG without installing brand fonts.
- Run `python scripts/package_assets.py brand-guide/assets/logos --brand "<Brand>" --out brand-guide/downloads --markdown`
  to validate SVGs (catches missing `viewBox` and live `<text>` tags), generate
  a downloadable `.zip` + `README.txt`, and emit a ready-to-paste ` ```assets `
  visual gallery block.

## Output snippet

```markdown
### Clear space and minimum size
Clear space on all four sides = **1× the height of the symbol**. This is the
absolute minimum; give more room wherever possible.

| Version | Digital min | Print min | Use when |
|---|---|---|---|
| Horizontal (primary) | 100 px wide | 25 mm | Default everywhere |
| Stacked | 80 px wide | 20 mm | Square/tall spaces only |
| Symbol only | 20 px | 8 mm | Favicons, avatars, brand already shown |
```
