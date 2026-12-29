# QA checklist — run before hand-off

First run the automated QA gate and fix every error it reports:
```bash
python scripts/audit_guide.py brand-guide/guide.md --palette brand-guide/palette.json
```

Then verify every remaining manual item below, or record it as a `{{TODO: …}}` with an owner.

## Completeness
- [ ] Every section chosen in set-up is present; optional sections not needed are removed (not left empty).
- [ ] No `{{placeholder}}` left except deliberate `{{TODO: …}}` items, which are listed at hand-off.
- [ ] Quick reference section exists and fits on one page (colours, fonts, logo files, 5 rules, contact).
- [ ] Contact / approval owner and asset download link appear on the overview and the last page.
- [ ] Version number, last-updated date and version history table are filled.

## Foundation
- [ ] Purpose, mission, vision are each one sentence and are different from each other.
- [ ] Every value has a "what it looks like in our work" consequence.
- [ ] Personality is written as "X, not Y" pairs.
- [ ] Personas include objections and the question they need answered.
- [ ] Boilerplate exists in at least two lengths.

## Brand world (if included)
- [ ] Core premise is written as a clear "Yes, but…" contradiction.
- [ ] Characters or aspirational customer archetypes have unmistakable boundaries.
- [ ] Hierarchy, barrier to entry, signature rituals, and cultural taboos (shaming) are concrete, not vague slogans.
- [ ] Insider lingo is cross-referenced in the Editorial Word List.
- [ ] Borrowed credibility anchors and deliberate interpretation gaps are documented (if Standard/Enterprise).

## Logo
- [ ] Every logo version has a "use when" sentence.
- [ ] Clear space uses a unit taken from the logo (symbol height, x-height, a letter) and says it is a minimum.
- [ ] Minimum sizes given in both px (digital) and mm/in (print), per version.
- [ ] Background rules cover light, dark, brand colour and photography.
- [ ] At least 6 misuse examples, ideally shown visually.
- [ ] Co-branding rule says who leads, spacing unit, divider, size balance, approval (if partners exist).
- [ ] Logo files exist in SVG + PNG (transparent) + PDF/EPS, positive and reversed, packaged via `package_assets.py` (with outlined SVG paths, no live `<text>`), and the guide links to them.

## Colour
- [ ] Every colour has a name, role, HEX, RGB, CMYK and Pantone (or a TODO saying Pantone needs a proof).
- [ ] Proportion / ratio guidance exists.
- [ ] Tint/gradient policy is explicit (allowed with exact steps, or forbidden).
- [ ] `contrast.py` table included; body text pairs are ≥ 4.5:1; any brand colour that fails has an accessible text variant or a "never for text" rule.
- [ ] Functional colours (success/error/warning/link/focus) defined if there is a digital product.

## Typography
- [ ] Each typeface has a role, weights, a fallback stack and licence info (and where to get it).
- [ ] A system-font fallback is named for Docs/Slides/email.
- [ ] Type scale gives size, line-height, weight and tracking for every level from display to caption.
- [ ] Typesetting rules: case, alignment, line length, all-caps rule, no faux styles.
- [ ] Every CSS weight used (`400`/`500`/`600`/`700`) is natively shipped by the chosen font AND loaded in `font_css` / `@font-face`, with `font-synthesis: none` enforced (zero blurred faux-bold pixels at 11–14 px on light or dark surfaces; single-weight display fonts locked to `400`).

## Voice and editorial
- [ ] Voice traits have "we are / we are not / sounds like" examples.
- [ ] Tone map covers at least: marketing, onboarding, error/problem, support, legal or serious news.
- [ ] At least 3 before → after rewrites.
- [ ] Base style guide named (AP/Chicago/Oxford) plus house rules for names, numbers, dates, capitalisation, punctuation.
- [ ] Word list with preferred and banned terms, including the brand/product names written correctly.

## Imagery and other sections
- [ ] Photography has subject, light, colour, composition rules and do/don't examples.
- [ ] Icon spec gives grid, stroke, corner radius, sizes.
- [ ] Motion (if included) gives curves and durations in numbers and a reduced-motion rule.
- [ ] Social specs list current sizes per channel and are dated (sizes change).
- [ ] Templates are linked, not just described.

## Accessibility and inclusion
- [ ] Contrast, minimum text size, alt text, link text, captions, colour-not-alone and motion rules present.
- [ ] Inclusive language list and representation guidance present.

## Legal and governance
- [ ] Correct name usage (spelling, capitals, possessives, legal vs trading name).
- [ ] ™/® usage rule confirmed by the user (never assumed).
- [ ] Third-party use rules (no implied endorsement, no use in names/domains, merch).
- [ ] Approval process and turnaround time.
- [ ] Review cadence (recommend every 12 months).

## The guide itself
- [ ] Uses the brand's own fonts, colours and logo (on-brand document).
- [ ] Written in the brand voice — read the intro aloud.
- [ ] Every rule says *why* in one line.
- [ ] Clickable navigation; no section longer than one screen without subheadings.
- [ ] Site: all pages open, nav works, swatches show correct colours, no horizontal scroll at 375px.
- [ ] PDF: cover, contents, each chapter starts a new page, no cut-off tables or swatches, colours print.
- [ ] Spelling and every HEX code checked twice (copy from `palette.json`, never retype).
