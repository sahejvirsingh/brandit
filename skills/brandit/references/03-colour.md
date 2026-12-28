# 03 — Colour

Purpose: make the brand recognisable at a glance across web, app, print,
packaging and signage while guaranteeing readable, accessible contrast.

## Questions (ask one at a time, with a recommendation)

1. **Palette tiers:** How many colours do you need? — *Recommend: 1–2 Primary
   hero colours, 2–3 Neutrals (ink, paper, subtle grey), 1–2 Secondary/Accent
   colours, plus Functional UI colours (success, warning, error, info) if you
   have a digital product (e.g. 4 core colours, or 3 core + an extended
   accent/grey scale).*
2. **Colour naming:** What should each colour be called? — *Recommend: give
   every colour a memorable, on-theme name — never just "Blue" or "Orange"
   (e.g. `Midnight Ink`, `Warm Paper`, `Signal Amber`, `Cobalt`).*
3. **Proportions (colour ratio):** How much of each colour should appear on a
   typical page or asset? — *Recommend: 60% neutral / 30% primary / 10% accent
   (primary prominent, secondary used sparingly, tertiary < 10% for section
   breaks and accents).*
4. **Tints, shades & gradients:** Are tints/shades and gradients allowed? —
   *Recommend: either forbid tints completely (avoid creating ad-hoc tints; no
   gradients except hero image scrims) OR specify exact tint steps (e.g.
   50–1000 scale or Light/Medium/Dark) and exact gradient stops + angle.*
5. **Accessible text variants:** Do any hero colours fail WCAG AA (4.5:1) for
   body text on white or dark? — *Recommend: run `scripts/contrast.py` now. Keep
   the hero colour for fills/graphics, and define an **accessible text variant**
   (e.g. a darker shade of the brand blue for links and body text).*
6. **Print & physical specs:** Do you print packaging, signage or collateral? —
   *Recommend: run `scripts/colour_convert.py` for HEX/RGB/HSL/approx CMYK,
   then flag CMYK and Pantone (coated `C` and uncoated `U`) as
   `{{TODO: verify with Pantone Color Bridge / print proof}}`.*

## Required specs

- **Swatches visual block** (` ```swatches `) showing every core colour with
  name, HEX, role and proportion.
- **Full specification table** from `colour_convert.py --markdown`:
  Name | Role | HEX | RGB | HSL | CMYK (approx. or proofed) | Pantone (C/U).
  Include Pantone legal disclaimer if Pantone codes are cited.
- **Proportion / balance rule:** Exact percentages or hierarchy rules
  (Primary vs Secondary vs Neutral vs Accent; what colours are **never** used
  for large fills or text — e.g. forbid bright accent colours for body text/fields).
- **Approved & prohibited pairings:** Paste the `contrast.py --markdown` table
  and group pairings into **Approved for body text (≥ 4.5:1)**, **Headlines /
  icons only (3.0–4.49:1)**, and **Prohibited / Do Not combine** (a 3-column
  Combined / Tonal / Do-Not pairing matrix plus explicit light-mode vs
  dark-mode headline/body rules).
- **Tints, shades & gradients policy:** Explicit allow/forbid + exact hex steps
  (from `colour_convert.py --tints`) or approved gradient stops/angles.
- **Functional / UI states (if digital):** Link, hover, active, focus ring,
  disabled, success, warning, error, info.
- **Dark mode / reverse on-screen values (if digital):** Adjusted values so
  colours stay legible on dark backgrounds (e.g. lightened neutral/metallic
  values for dark-mode contrast).

- **Dark mode / multi-surface systems (if digital):** Define explicit surface
  roles (`surface-light`, `surface-dark`, `surface-elevated`, `border-subtle`)
  and document which ink colour sits on each accent (e.g. dark ink on bright
  yellow/cyan accents, light ink on deep brand fills). Never assume inverting
  light-mode colours works — test every dark-surface pair with `contrast.py`.
- **Visual blocks & design tokens:**
  - Use ` ```proportion ` to render a visual horizontal proportion bar (e.g.
    60/30/10) right under the palette.
  - Run `python scripts/contrast.py --palette brand-guide/palette.json --cards`
    to generate visual ` ```contrast ` cards with auto-computed WCAG badges
    (`PASS AAA`, `PASS AA`, `AA LARGE`, `FAIL`) alongside the full `--markdown`
    table.
  - Run `python scripts/export_tokens.py --palette brand-guide/palette.json --guide brand-guide/guide.md --out brand-guide/tokens`
    to export `tokens.css`, W3C `tokens.json`, and `tailwind-theme.js`.

## Common mistakes

- Publishing only HEX codes — printers guess CMYK and get muddy colours.
- Inventing Pantone numbers from an online formula — **never invent Pantone
  codes**; mark them TODO until verified with a physical swatch book.
- Bright yellow, cyan or lime brand colours used for text on white without an
  accessible text alternative.
- Giving designers 12 colours with no proportion rule — every slide turns into a
  rainbow.
- Retyping HEX codes manually across sections and introducing typos (always
  generate tables from `brand-guide/palette.json`).

## Output snippet

```markdown
```swatches
Primary | #1D4ED8 | Primary. Headers, backgrounds, primary buttons | 30%
Paper | #FFFFFF | Neutral. Page backgrounds, breathing room | 60%
Signal Amber | #F59E0B | Accent. Highlights and illustrations only — never text | 10%
```

| Colour | Role | HEX | RGB | CMYK (proofed) | Pantone |
|---|---|---|---|---|---|
| Primary | Primary | `#1D4ED8` | 29 78 216 | 87-64-0-15 | PMS 2728 C |
```
