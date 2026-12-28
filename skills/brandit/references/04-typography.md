# 04 — Typography

Purpose: give every headline, paragraph, label and slide a consistent voice
and comfortable reading rhythm across web, print, slides and international
scripts.

## Questions (ask one at a time, with a recommendation)

1. **Typeface roles:** How many font families will you use? — *Recommend: 1
   versatile family (e.g. `Inter`, `FiraGO`, `Geist`) OR 2 paired families —
   one for headlines, one for body (e.g. `Plus Jakarta Sans` + `Inter`, or a
   serif + sans pairing), plus an optional monospace for numbers/code/labels
   (e.g. `DM Mono`).*
2. **Budget & licensing:** Free open-source (Google Fonts) or commercial
   foundry? — *Recommend: open-source (Inter, Plus Jakarta Sans, Public Sans,
   Geist, FiraGO, DM Mono) for zero licensing friction across partners and
   agencies; if commercial, document who holds licences and how to request seats.*
3. **System / office fallbacks:** What should people use in Google Docs,
   PowerPoint, Word and email when brand fonts aren't installed? — *Recommend:
   name exact system substitutes per role (e.g. `Arial`, `Helvetica`, `Verdana`,
   or `Georgia` for internal docs).*
4. **Separate print vs digital type (optional):** Do you need different faces
   for print and web? — *Recommend: keep one system unless legacy print equity
   requires a split (e.g. classic print serif/sans vs digital sans + mono).*
5. **Multilingual / non-Latin scripts (if international):** Which scripts do
   you publish in? — *Recommend: pair with `Noto Sans` / script-matched
   fallbacks (e.g. `Noto Sans` for CJK, Devanagari, Korean, and Cyrillic).*
6. **Weights allowed:** Which weights are permitted? — *Recommend: restrict to
   2–3 weights so layouts stay crisp (e.g. Regular 400, Medium/SemiBold
   500–600, Bold 700).*

## Required specs

- **Typeface table:** Role | Typeface | Allowed weights | System fallback |
  Licence & download link | Why it was chosen.
- **Type scale block** (` ```type `): Display, H1, H2, H3, H4, Hero/Lead
  paragraph, Body, Small/Caption, Button/CTA, Pull quote — each with **font,
  weight, size (web px/rem and print pt), line-height/leading, and
  tracking/letter-spacing**. Note whether sizes are prescriptive or
  proportional (proportions and tracking fixed, exact point sizes adapt to format).
- **Kerning, tracking & optical rules:**
  - Print vs web letter-spacing (tighter negative tracking on large display
    headlines `-0.02em`, neutral `0` on body copy).
  - OpenType features if used (stylistic sets; tabular numerals for tables and
    pricing).
  - Variable font optical weight adjustment on light vs dark backgrounds.
- **Typesetting rules:**
  - Case: Sentence case vs Title Case per element (recommended: sentence case
    everywhere, or Title Case for page headers and sentence case for subheads
    and CTAs; never all-caps or all-lowercase prose).
  - Alignment: left-aligned default; centre only for short hero quotes; never
    justified (creates rivers).
  - Line length: 45–75 characters (use a 2/3–1/3 layout column if needed to
    prevent wide lines).
  - Minimum body size: ≥ 16 px web (≥ 15 px mobile), ≥ 9–10 pt print.
  - Forbidden: faux bold/italic, stretched/condensed type, underlined body text
    (looks like a link), text over faces or busy photos, angled/curved text,
    novelty fonts or fonts mimicking the logo.

## Common mistakes

- Naming a paid font without a system fallback — decks immediately revert to
  Calibri or Times New Roman.
- Listing font names without weights, line-heights or tracking.
- Contradicting heading/button casing rules between Typography and Voice/UI
  sections (pick **one** canonical casing table and reuse it).
- Setting body copy in Light (300) weight or under 14 px.
- Allowing too many weights and sizes so hierarchy collapses.

## Output snippet

```markdown
### Typefaces
| Role | Typeface | Weights | Fallback | Licence |
|---|---|---|---|---|
| Headlines | Plus Jakarta Sans | Bold (700), SemiBold (600) | Helvetica Neue, Arial, sans-serif | SIL OFL (Google Fonts) |
| Body | Inter | Regular (400), Medium (500) | System UI, Arial, sans-serif | SIL OFL (Google Fonts) |
| Data / labels | DM Mono | Regular (400) | Consolas, monospace | SIL OFL (Google Fonts) |

```type
H1 | 'Plus Jakarta Sans', sans-serif | 700 | 48px | 1.1 | -0.02em | Page titles
H2 | 'Plus Jakarta Sans', sans-serif | 700 | 32px | 1.2 | -0.01em | Section headings
Body | 'Inter', sans-serif | 400 | 16px | 1.6 | 0 | Body copy (max 70ch)
Label | 'DM Mono', monospace | 400 | 12px | 1.4 | 0.04em | Tags, metrics, captions
```
```
