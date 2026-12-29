# 04 — Typography

Purpose: give every headline, paragraph, label and slide a consistent voice
and comfortable reading rhythm across web, print, slides and international
scripts. Typography is a brand's **visual handshake** — it signals competence,
clarity, and trust before a reader processes a single sentence.

## Selection framework (how to choose the right typeface)

Run through these five checks before recommending fonts to the user:

1. **Match brand identity:** Anchor the font in the brand's personality and
   values (modern vs classic, warm vs austere, technical vs editorial,
   authoritative vs approachable).
2. **Match emotional signal to type classification:**
   - **Neutral / humanist sans serif:** clarity, efficiency, openness,
     modernity, and accessibility.
   - **Geometric / warm sans serif:** contemporary polish, friendliness,
     transparency, and digital-first confidence.
   - **Editorial / old-style serif:** tradition, credibility, warmth,
     authority, and comfortable long-form reading.
   - **Slab serif:** grounded authority paired with approachability and
     distinctive character.
   - **High-contrast (Didone / vintage) serif:** prestige, luxury, fashion,
     craftsmanship, and dramatic statement headlines (*display only*).
   - **Condensed / heavy display sans:** urgency, power, industrial
     confidence, and space-efficient visual punch (*display/banners only*).
3. **Test across platforms:** Verify legibility and rendering across desktop
   web, mobile viewports, responsive UI sizes, slide decks, and print before
   locking the choice.
4. **Pair for contrast and hierarchy:** If using two families, combine
   complementary roles (e.g. expressive or high-contrast serif headline +
   clean screen sans body; bold condensed display + neutral workhorse sans) so
   hierarchy is effortless to scan. Never pair two nearly identical sans
   serifs.
5. **Verify commercial licensing upfront:** Confirm commercial-use rights for
   web, desktop, app embedding, and print before shipping assets.
6. **Verify native weight availability (zero blurred faux-bold pixels):**
   Never choose a typeface whose native weight range cannot cover every weight
   your UI and collateral actually use, and **never** request an unloaded weight
   (e.g., `font-weight: 600` or `700` on `DM Mono`, which only ships
   `300/400/500`, or bolding single-weight display faces like `Instrument Serif`
   or `Bebas Neue`). When CSS asks for a weight a font does not ship or did not
   load, browsers synthesize **faux bold** by double-striking glyphs horizontally
   — producing fuzzy, blurred pixel edges (especially severe at 11–14 px on
   Windows DirectWrite and high-contrast badges). Always:
   - Load **every** weight and italic style actually used in `font_css` / `@font-face`.
   - Set `font-synthesis: none;` in your base CSS so the browser can never
     fabricate blurry faux bold or faux oblique strokes.
   - Lock single-weight display faces (`Instrument Serif`, `Bebas Neue`,
     `Archivo Black`, `Tenor Sans`, `GFS Didot`, `Ramaraja`) strictly to
     `font-weight: 400`.
   - When UI badges, table headers, or KPIs need `600` (SemiBold) or `700`
     (Bold) monospace, pick **`IBM Plex Mono`** or **`JetBrains Mono`** (native
     `400–700`) — never `DM Mono` or `Space Mono`.

## Brand & product type → typeface strategy

Use this matrix to recommend concrete families based on what the brand builds
and who it serves:

| Brand / product archetype | Recommended style | Strong candidates | How to use them |
|---|---|---|---|
| **Government, civic, healthcare & accessibility-first** | Open, neutral, high-distinction sans | `Public Sans`, `Inclusive Sans` | Use as a single-family system across UI, portals, and docs; prioritize open counters and clear glyph differentiation (`I/l/1`, `0/O`). |
| **Global & multilingual platforms** | Cross-script universal sans | `Noto Sans` (plus script-matched Noto families) | Use standalone or as the harmonized non-Latin companion so typography stays consistent across every language and script. |
| **SaaS, dashboards, data tools & mobile apps** | Screen-optimized geometric/grotesk sans | `Work Sans`, `Source Sans Pro`, `Urbanist`, `Hind`, `Inter` | Pair clean UI legibility at small sizes with crisp weight contrast for metrics, tables, and responsive screens. |
| **Modern corporate, B2B & startups** | Balanced contemporary or warm sans | `Plus Jakarta Sans`, `Rethink Sans`, `Albert Sans`, `Lato`, `Tenor Sans`, `Schibsted Grotesk`, `Roboto` | Use refined/warm faces (`Plus Jakarta Sans`, `Lato`, `Tenor Sans`) for approachable branding & marketing, or neutral grotesks (`Schibsted Grotesk`, `Roboto`) for reports, decks, and corporate comms. |
| **Editorial, publishing, academia & thought leadership** | Readable long-form & authoritative serif | `Source Serif 4`, `Libre Baskerville`, `Lora`, `EB Garamond`, `Crimson Text`, `Domine` | Use optical-sized or moderate-contrast serifs for long-form articles, books, and institutional sites; optionally pair with a neutral sans (`Work Sans`, `Public Sans`, `Source Sans Pro`) for UI chrome and captions. |
| **Distinctive consumer, studio & modern editorial** | Contemporary slab serif or refined geometric sans | `Aleo`, `Raleway` | Use `Aleo` across headlines and body when a brand needs warmth plus structural authority; use `Raleway` primarily for polished headlines and editorial display (avoid thin weights in body copy). |
| **Luxury, fashion, prestige & high-end hospitality** | High-contrast classical serif (display) + neutral sans (body) | `Bodoni Moda`, `GFS Didot` | Reserve extreme thick/thin contrast strictly for large headlines, editorial titles, and prestige branding; pair with a quiet sans (`Tenor Sans`, `Albert Sans`, `Lato`) for body text and UI. |
| **Artisanal, heritage & packaging-led brands** | Expressive / vintage-character serif | `Ramaraja`, `EB Garamond`, `Instrument Serif` | Lead with distinctive display serifs on packaging, hero headlines, and editorial features; pair with a restrained body face so details stay legible. |
| **Bold campaigns, advertising, media & posters** | Heavy or condensed display (headlines) + clean sans (body) | `Bebas Neue`, `Archivo Black`, `Instrument Serif` | Use condensed/heavy display faces for high-impact banners, posters, and tight horizontal headline slots; always pair with a legible body sans (`Roboto`, `Source Sans Pro`, `Work Sans`). |

## Curated professional typeface library (28 reference faces)

All 28 reference faces below are widely accessible open-source/web-ready
choices suited to professional brand systems. Match **role** carefully —
display faces must not be forced into small body copy.

### 1. Neutral, civic, corporate-comms & accessibility-first sans
| Typeface | Visual character & tone | Roles | Best for |
|---|---|---|---|
| **Public Sans** | Strong, neutral, open letterforms, generous spacing; reliable without stiffness | Headlines, Body, UI | Government websites, UIs, documentation, accessibility-first communication |
| **Inclusive Sans** | Open counters, unmistakable glyph distinctions for visual impairments & cognitive differences; friendly | Headlines, Body, UI | Accessibility-focused websites, educational materials, inclusive UIs |
| **Noto Sans** | Universal multi-script family built for cross-language visual harmony | Headlines, Body, Multilingual fallback | Multilingual websites/apps/docs, i18n products, global inclusive brands |
| **Schibsted Grotesk** | Clear, neutral, functional grotesk; consistent in print and on screen; reliable & efficient | Headlines, Body, Comms | Corporate communications, presentations, reports, emails |
| **Roboto** | Clean, open letterforms, familiar and inviting; safe workhorse readability | Headlines, Body, UI, Comms | Corporate communications, presentations, reports, emails, web & UI |

### 2. Screen-optimized UI, product & contemporary brand sans
| Typeface | Visual character & tone | Roles | Best for |
|---|---|---|---|
| **Work Sans** | Geometric, clean lines, wide weight range; tuned for on-screen efficiency and modernity | Headlines, Body, UI | Professional UIs, digital dashboards, web design |
| **Source Sans Pro** | Purpose-built for UI; clean geometric forms clear at every size; neutral yet approachable | Headlines, Body, UI | User interfaces, web design, mobile apps, technical documentation |
| **Urbanist** | Built for screens; geometric, open letterforms scaling crisply across devices; modern & refined | Headlines, Body, UI | Mobile apps, UIs, web design, data visualizations |
| **Hind** | Geometric shapes, open letterforms, strong cross-screen legibility; neutral with subtle personality | Headlines, Body, UI | UIs, web design, mobile apps, branding, print |
| **Rethink Sans** | Modern, functional, neutral and adaptable across media; contemporary trustworthiness | Headlines, Body, UI | Modern websites, corporate branding, professional UIs |
| **Plus Jakarta Sans** | Refined geometric proportions with slightly rounded corners; friendly, modern, trustworthy | Headlines, Body, UI | Modern corporate branding, professional UI design, app interfaces |
| **Albert Sans** | Balanced, subtle geometry; clean simplicity without over-stylization | Display, Headlines, Body, UI | UIs, branding, marketing materials, web design |
| **Lato** | Warm, semi-rounded details and clean lines; signals transparency, trust, and friendliness | Headlines, Body, UI | Corporate branding, websites, UIs, marketing materials |
| **Tenor Sans** | Open letterforms and clean lines blending clarity with subtle sophistication *(single weight: 400 only — never bold)* | Display, Headlines, Body (400 only) | Branding, websites, UIs, marketing materials |
| **Raleway** | Refined geometry, graceful curves, stylish thin weights; elegant across digital and print | Display, Headlines *(avoid light weights in body)* | Polished branding, websites, headlines, editorial design |

### 3. Editorial, long-form & authoritative serifs
| Typeface | Visual character & tone | Roles | Best for |
|---|---|---|---|
| **Source Serif 4** | Designed for digital reading; optical sizes and balanced authority + clarity | Headlines, Long-form Body | Long-form digital content, academic publications, e-books, corporate websites |
| **Libre Baskerville** | Classic elegance, traditional craftsmanship, balanced proportions, distinct serifs | Headlines, Long-form Body | Long-form articles, editorial design, e-books, academic institutions, heritage credibility |
| **Lora** | Calligraphic roots, brushed curves, moderate contrast; refined storytelling warmth | Headlines, Long-form Body | Blogs, online magazines, e-books, literary websites, narrative brands |
| **EB Garamond** | Classic, sophisticated, moderate contrast; tradition and authority with clean modern poise | Display, Headlines, Long-form Body | Books, magazines, websites, branding, editorial design |
| **Crimson Text** | Old-style serif warmth and delicate serifs; balances tradition with editorial clarity | Long-form Body, Headlines | Books, articles, academic papers, literary websites |
| **Domine** | Strong, structured traditional-meets-contemporary serif; clear and authoritative | Headlines, Branding, Editorial | Headlines, branding, editorial design, institutional websites |

### 4. Contemporary slab serif
| Typeface | Visual character & tone | Roles | Best for |
|---|---|---|---|
| **Aleo** | Semi-rounded slab details on a strong structure; distinctive warmth plus authority | Display, Headlines, Body | Headlines, branding, editorial design, web interfaces needing unique personality with high readability |

### 5. High-impact display, condensed & luxury serifs *(headlines & campaigns only — check native weights)*
| Typeface | Visual character & tone | Native weights | Roles | Best for |
|---|---|---|---|---|
| **Instrument Serif** | Bold, condensed geometric serif commanding attention; signals ambition and innovation | **400, 400i only** *(never 500–700)* | Display, Headlines (`≥ 40 px`, `400` only) | Headlines, posters, branding, advertising, ambitious/innovative campaigns |
| **Ramaraja** | High-contrast, expressive vintage-inspired serif; distinctive timeless elegance | **400 only** *(never bold)* | Display, Headlines (`400` only) | Headlines, branding, packaging design, characterful editorial display |
| **Bodoni Moda** | Extreme thick/thin stroke contrast and sharp unbracketed serifs; dramatic prestige | 400–900 (+ italic) | Display, Headlines *(never small body)* | Fashion magazines, luxury branding, high-end advertising, dramatic editorial |
| **GFS Didot** | Classical refined contrast evoking luxury, craftsmanship, and prestige | **400 only** *(never bold)* | Display, Headlines (`400` only, *never body*) | Fashion magazines, luxury branding, high-end advertising, prestige editorial |
| **Bebas Neue** | Tall, clean, condensed display sans; bold, modern, highly space-efficient | **400 only** *(never bold)* | Display, Headlines, Banners (`400` only) | Headlines, posters, branding, website banners, tight horizontal layouts |
| **Archivo Black** | Heavy-weight, slightly condensed geometric sans; industrial power and confidence | **400 only** *(never bold)* | Display, Headlines (`400` only) | Headlines, posters, branding, advertising, high-impact visual statements |

### 6. Monospace, telemetry & code faces *(choose by required weight range)*
| Typeface | Visual character & tone | Native weights | Roles | Best for |
|---|---|---|---|---|
| **IBM Plex Mono** | Swiss engineering clarity, crisp Windows/macOS hinting, architectural balance | **400, 500, 600, 700** (+ italic) | Telemetry, Badges, Tables, Code, KPIs | Industrial, editorial-tech, enterprise & architectural brands needing `600`/`700` monospace without faux bold |
| **JetBrains Mono** | Tall x-height, slashed zero, ultra-crisp 11–13 px legibility (`0/O`, `1/l/I` unmistakable) | **400, 500, 600, 700** (variable + italic) | Dashboards, Hardware Codes, Field Telemetry, Badges | SaaS, control rooms, HVAC/IoT instruments, dense tables, outdoor mobile screens |
| **Source Code Pro** | Neutral, clean Adobe workhorse monospace with balanced stroke weight | **400, 500, 600, 700** (+ italic) | Technical Docs, UI Labels, Code | Developer tools, documentation portals, neutral B2B interfaces |
| **DM Mono** | Geometric, light-touch editorial monospace *(limited weights)* | **300, 400, 500 ONLY** *(NO 600 or 700!)* | Quiet Captions & Regular Metadata (`400`/`500` strictly) | Editorial labels ONLY — **never** use for `600`/`700` badges, pills, or table headers (triggers blurred faux bold) |

## Questions (ask one at a time, with a recommendation)

1. **Typeface roles:** How many font families will you use? — *Recommend: 1
   versatile family (e.g. `Public Sans`, `Work Sans`, `Plus Jakarta Sans`,
   `Inter`, `FiraGO`, `Geist`) OR 2 paired families — one for headlines, one
   for body (e.g. `Plus Jakarta Sans` + `Inter`, `Instrument Serif` + `Work
   Sans`, or `Libre Baskerville` + `Source Sans Pro`), plus an optional
   full-weight monospace for numbers/code/badges (`IBM Plex Mono` or
   `JetBrains Mono`, 400–700; use `DM Mono` only if strictly capped at 400/500).*
2. **Budget & licensing:** Free open-source (Google Fonts) or commercial
   foundry? — *Recommend: open-source (`Public Sans`, `Inclusive Sans`, `Work
   Sans`, `Plus Jakarta Sans`, `Source Serif 4`, `Lato`, `Inter`, `Geist`,
   `IBM Plex Mono`, `JetBrains Mono`) for zero licensing friction across
   partners and agencies; if commercial, document who holds licences,
   permitted channels (web/app/print), and how to request seats.*
3. **System / office fallbacks:** What should people use in Google Docs,
   PowerPoint, Word and email when brand fonts aren't installed? — *Recommend:
   name exact system substitutes per role (e.g. `Arial`, `Helvetica`, `Verdana`,
   or `Georgia` for internal docs).*
4. **Separate print vs digital type (optional):** Do you need different faces
   for print and web? — *Recommend: keep one system tested across web, mobile,
   and print unless legacy print equity requires a split (e.g. classic print
   serif/sans vs digital sans + mono).*
5. **Multilingual / non-Latin scripts (if international):** Which scripts do
   you publish in? — *Recommend: pair with `Noto Sans` / script-matched
   fallbacks (e.g. `Noto Sans` for CJK, Devanagari, Korean, and Cyrillic).*
6. **Weights allowed:** Which weights are permitted? — *Recommend: restrict to
   2–3 weights so layouts stay crisp (e.g. Regular 400, Medium/SemiBold
   500–600, Bold 700).*

## Required specs

- **Typeface table:** Role | Typeface | Allowed weights | System fallback |
  Licence & download link | Why it was chosen (tied to brand personality and
  product context).
- **Type scale block** (` ```type `): Display, H1, H2, H3, H4, Hero/Lead
  paragraph, Body, Small/Caption, Button/CTA, Pull quote — each with **font,
  weight, size (web px/rem and print pt), line-height/leading, and
  tracking/letter-spacing**. Note whether sizes are prescriptive or
  proportional (proportions and tracking fixed, exact point sizes adapt to format).
- **Kerning, tracking & optical rules:**
  - Print vs web letter-spacing (tighter negative tracking on large display
    headlines `-0.02em`, neutral `0` on body copy).
  - OpenType features if used (stylistic sets; tabular numerals for tables and
    pricing; optical sizing where supported, e.g. `Source Serif 4`).
  - Variable font optical weight adjustment on light vs dark backgrounds.
- **Typesetting rules:**
  - Case: Sentence case vs Title Case per element (recommended: sentence case
    everywhere, or Title Case for page headers and sentence case for subheads
    and CTAs; never all-caps or all-lowercase prose; reserve all-caps display
    faces like `Bebas Neue` strictly for short headlines/banners).
  - Alignment: left-aligned default; centre only for short hero quotes; never
    justified (creates rivers).
  - Line length: 45–75 characters (use a 2/3–1/3 layout column if needed to
    prevent wide lines).
  - Minimum body size: ≥ 16 px web (≥ 15 px mobile), ≥ 9–10 pt print.
  - Forbidden: faux bold/italic, stretched/condensed type, underlined body text
    (looks like a link), text over faces or busy photos, angled/curved text,
    display/high-contrast serifs (`Bodoni Moda`, `GFS Didot`, `Ramaraja`) or
    heavy/condensed display sans (`Archivo Black`, `Bebas Neue`) in body copy,
    novelty fonts or fonts mimicking the logo.

## Common mistakes

- Naming a paid font without a system fallback — decks immediately revert to
  Calibri or Times New Roman.
- Picking a font on aesthetics alone without testing web, mobile, and print
  legibility or checking commercial licensing.
- Using high-contrast Didone serifs (`Bodoni Moda`, `GFS Didot`), condensed
  all-caps (`Bebas Neue`), or heavy display sans (`Archivo Black`) for body
  paragraphs or dense UI labels.
- Pairing two nearly identical sans serifs instead of creating deliberate
  contrast and hierarchy.
- Listing font names without weights, line-heights or tracking.
- Contradicting heading/button casing rules between Typography and Voice/UI
  sections (pick **one** canonical casing table and reuse it).
- Setting body copy in Light/Thin (100–300) weight (e.g. thin `Raleway`) or
  under 14 px.
- **Applying `font-weight: 600` or `700` to fonts that do not ship those
  weights** (most commonly `DM Mono`, which stops at `500`, or single-weight
  display faces like `Instrument Serif`, `Bebas Neue`, `Archivo Black`,
  `Tenor Sans`, `GFS Didot`, `Ramaraja`). Browsers synthesize faux bold by
  smearing glyphs horizontally, creating blurred pixel halos. Always match
  loaded native weights to every CSS weight used and enforce
  `font-synthesis: none;`.
- Allowing too many weights and sizes so hierarchy collapses.

## Output snippet

```markdown
### Typefaces
| Role | Typeface | Weights | Fallback | Licence |
|---|---|---|---|---|
| Headlines | Plus Jakarta Sans | Bold (700), SemiBold (600) | Helvetica Neue, Arial, sans-serif | SIL OFL (Google Fonts) |
| Body | Inter | Regular (400), Medium (500) | System UI, Arial, sans-serif | SIL OFL (Google Fonts) |
| Data / labels | IBM Plex Mono | Regular (400), Medium (500), SemiBold (600) | Consolas, monospace | SIL OFL (Google Fonts) |

```type
H1 | 'Plus Jakarta Sans', sans-serif | 700 | 48px | 1.1 | -0.02em | Page titles
H2 | 'Plus Jakarta Sans', sans-serif | 700 | 32px | 1.2 | -0.01em | Section headings
Body | 'Inter', sans-serif | 400 | 16px | 1.6 | 0 | Body copy (max 70ch)
Label | 'IBM Plex Mono', monospace | 500 | 12px | 1.4 | 0.04em | Tags, metrics, captions
```
```
