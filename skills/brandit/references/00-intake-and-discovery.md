# 00 — Intake and discovery

Goal: know the job before designing anything. Get the mode, scope, audiences
and outputs right, then collect everything that already exists.

## Step 1 — Set-up questions (ask one at a time, with a recommendation)

| # | Question | Recommended default | Why it matters |
|---|---|---|---|
| 1 | Which mode? **New brand** (nothing decided), **Existing brand** (document what's there), **Refresh** (keep equity, fix problems) | Existing if a website or logo exists | Decides whether you extract or create |
| 2 | Brand name, legal entity name, one-line description, website | — | Names are used everywhere; legal name goes in Legal |
| 3 | Scope: **Essentials** (logo, colour, type, voice, quick ref ≈ 8–12 pages) / **Standard** (+ foundation, imagery, editorial, applications, accessibility ≈ 20–40) / **Enterprise** (+ architecture, co-branding, motion, digital, governance, legal ≈ 40+) | Standard | Controls which optional sections run |
| 4 | Who will use the guide? Internal designers, writers, sales, partners/resellers, agencies, press, developers, franchisees | Internal team + agencies | Partner-facing guides need legal + co-branding; internal ones need templates |
| 5 | Output formats: Markdown / multi-page HTML site / PDF / all | All (site + PDF + quick reference) | build.py does all from one source |
| 6 | Where are assets kept or will be? (Drive, Figma, Brandfolder, Canva, repo) | A single shared folder linked from the guide | Every guide links to downloads |
| 7 | Who owns the brand and approves exceptions? Contact email? | A named person + shared inbox | Governance section, every guide's last page |
| 8 | Sub-brands, products, programmes, regions or partners that need their own marks? | No, unless mentioned | Triggers brand architecture + co-branding |
| 9 | Industry rules? (finance, health, government, kids, alcohol — e.g. GDPR/HIPAA/CCPA messaging, regulator logos) | None | Regulated sectors require compliant-messaging rules and legal disclosures |
| 10 | Deadline and any must-haves (launch, investor deck, website build) | — | Prioritise sections |

Write the answers at the top of `brand-guide/decisions.md`.

## Step 2A — Existing brand: extract before you ask

Do as much as possible yourself, then show the user what you found and ask
them to confirm or correct it.

0. **Run automated discovery first:**
   ```bash
   python scripts/extract_brand.py --dir <project-dir> --write-palette brand-guide/palette.json
   # or for a live website:
   python scripts/extract_brand.py --url https://example.com --write-palette brand-guide/palette.json
   ```
   This extracts colours by frequency, CSS custom properties, near-duplicate
   colour inconsistencies, fonts, and candidate logos automatically.

1. **Website** (home, about, a product page, blog post, careers, footer):
   - Fetch HTML and CSS. Pull colours from CSS custom properties
     (`--color-*`, `--brand-*`), Tailwind config, `theme-color` meta, and the
     most-used `color`/`background` values. Count frequency to infer roles
     (most frequent dark = text, most frequent saturated = primary, etc.).
   - Fonts: `font-family` stacks, `@font-face`, Google Fonts / Adobe Fonts /
     Typekit links → typeface names, weights in use, fallbacks.
   - Type scale: computed `h1–h6`, `p`, `small` sizes and line-heights.
   - Logo: `<header>` SVG/IMG, favicon, `apple-touch-icon`, `og:image`.
     Save copies to `brand-guide/assets/found/`.
   - Voice: read the hero, about page, two product pages, an error/404 page,
     and an email if available. Note sentence length, person (we/you), formality,
     humour, jargon, punctuation habits (exclamation marks, Oxford comma,
     title vs sentence case in headings).
   - Imagery: photo vs illustration, people vs product, colour grading, icon
     style (outline/filled, stroke width, corner radius).
2. **Files the user has:** old guide, logo files (prefer SVG/AI/EPS/PDF),
   pitch deck, templates, social profiles, packaging, signage photos.
3. **Inconsistency report:** list every conflict (three different blues, two
   logo versions, mixed heading case). Each one becomes a question:
   "Your site uses #1A73E8 and #1967D2 for buttons — I recommend #1A73E8 as
   the single primary because it appears on 80% of CTAs. Agree?"
4. **Gap list:** which sections have nothing to document (e.g. no voice
   rules, no photo style). For each gap, switch to new-brand mode for that
   section only.

> Do not "improve" an existing brand silently. Documenting ≠ redesigning.
> If something is broken (e.g. brand blue fails contrast for text), document
> it as is, then propose a fix as a separate, clearly labelled recommendation
> (e.g. add a darker accessible text variant for links and body copy).

## Step 2B — New brand: intake interview

Ask in this order; each answer feeds the next section.

1. What do you sell, to whom, and what problem does it solve?
2. Why did you start it? (story raw material)
3. Who are the top 3 competitors and how do you want to be different?
4. Describe the brand as a person in 3–5 adjectives. Which adjectives would be
   wrong? (personality "X, not Y")
5. Brands you admire (any category) and why? Brands you never want to look like?
6. Where will the brand appear most? (website, app, social, print, packaging,
   retail, vehicles, events) — this sets which applications and specs matter.
7. Any fixed elements already? (name, domain, a logo sketch, a colour the
   founder loves, a font licence already bought)
8. Budget for fonts and photography? (free Google Fonts and stock vs licensed)

Then propose a short **creative direction** — 2 or 3 contrasting routes, each
with a name, 3 adjectives, a palette idea, a type pairing idea and reference
brands. The user picks one before Foundation is finalised.

## Step 2C — Brand Refresh Scorecard (when mode = Refresh)

Before changing anything on an existing brand, score each dimension `1–5` with
the user so you keep genuine equity and fix only real friction:

| Dimension | Keep (Equity) | Fix (Friction) | Decision |
|---|---|---|---|
| Logo & recognition | | | Keep / Refine / Redraw |
| Colour & contrast | | | Keep / Add dark-mode or AA variants / Replace |
| Typography & readability | | | Keep / Simplify weights / Swap |
| Voice & positioning | | | Keep / Sharpen / Reposition |
| Imagery & templates | | | Keep / Standardise / Build |
| Assets & governance | | | Keep / Package & centralise |

## Output of this step

- `decisions.md` with set-up answers, found assets, inconsistencies, gaps,
  chosen direction.
- `palette.json` draft (found or proposed colours).
- `assets/found/` with collected files.
