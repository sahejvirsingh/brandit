# Patterns and rationale by section

Use these concrete patterns when explaining *why* you recommend a rule to the
user. Every pattern is grounded in measurable design-system and brand-ops
standards.

## Format, navigation and delivery
- **On-brand, navigable delivery:** Make the guide itself an on-brand document
  with a clickable TOC — never an 80-page unnavigable PDF. Always deliver **two
  files**: the full guide and a **one-page quick reference** (HEX codes, fonts,
  logo links).
- **PDF breadcrumb & owner footer:** Print a breadcrumb path or section title
  and the Brand Management contact email on the overview and final page.
- **Self-serve asset portal:** Combine the guidelines with a creative request
  intake form, template links, and date-stamped `Newest Assets` / `Recently
  Updated` feeds so teams trust files aren't stale.

## Brand foundation and architecture
- **Attribute-to-promise mapping:** Pair each brand attribute or design pillar
  (4–6 total) with a 1–2 sentence customer promise and a concrete visual/copy
  consequence.
- **Name etymology & boilerplate:** Document name origins, formal positioning
  statement, and official boilerplates (25 / 50 / 100 words) in one place.
- **Program/sub-brand naming grammar:** Define a strict formula (e.g. max 2
  modifiers + master brand) and a banned-cliché list (`Future`, `Digital`,
  `Smart`, `Tech`, `&`).
- **Tagline lockup rules:** Specify whether the tagline may appear standalone
  or must always accompany the logo/brand name, with max line count.

## Brand world building
- **Contradiction premise ("Yes, but…"):** Anchor the brand in a memorable
  tension between functional reality and elevated meaning so it never reads as
  a commoditized logo on a white-label product.
- **Frames of reference & aspirational ceilings:** Maintain a flagship tier
  above your volume entry tier so entry-level buyers have something visible to
  aspire toward, and use clear contrast to communicate status or scale.
- **Borrowed credibility:** New worlds start with zero trust—attach to existing
  worlds audiences already respect (creators, institutions, IP crossovers,
  high-trust stages) to bridge outsiders in.
- **Interpretation over exposition:** Document rules internally, but leave
  deliberate edges unsaid publicly so the community speculates, debates, and
  co-creates lore.
- **Story Machine over String of Pearls:** Build systems with real competing
  needs and recurring rituals that generate ongoing stories rather than relying
  solely on one-off scripted announcements.
- **Consistency over detail (and Believable ≠ Realistic):** Repeating 3–5 clear
  traits consistently builds far more trust than exhaustive realism; retcon
  messy early pivots into a clean linear origin story for newcomers.

## Logo, clear space, minimum size and co-branding
- **Clear-space units derived from the logo:** Never use fixed pixel counts.
  Derive the unit from a measurable glyph or symbol inside the mark (e.g.
  symbol height, wordmark x-height, width/height of a distinctive letter, or 2×
  a geometric unit), and label it as the **absolute minimum**.
- **Optical alignment:** Align asymmetrical marks by their visual focal point
  rather than the raw bounding box.
- **Small-size & special variants:**
  - Provide a simplified, more open-spaced icon/symbol variant below `30 px`
    so fine detail doesn't plug up.
  - Provide an outlined or monochrome-reversed version for coloured or busy
    backgrounds.
  - Provide a wordmark-only or symbol-only fallback for narrow physical items
    (pens, stamps) or compact UI navbars (`≤ 96 px`).
  - Fix `®`/`™` minimum size (e.g. `≥ 5 pt` diameter, on baseline at distance
    = radius).
  - For embedded product/video watermarks, define fixed sizes, safe-title
    margins, RTL mirroring rules, and auto-hide states.
- **Co-branding:**
  - Equal visual weight, optically balanced, gap measured in logo units (e.g.
    `1×` symbol width).
  - Brand-led vs partner-led ordering (`+` lockup for case studies vs
    clear-space lockup for events or `> 3` logos).
  - Never mix full-colour and B&W marks; avoid unapproved vertical or diagonal
    dividers.

## Colour
- **Memorable naming:** Give every colour an on-theme name (never generic
  "Blue" or "Orange").
- **Accessible web tweaks & UI states:**
  - Keep hero brand colours for fills/graphics, and define darker **accessible
    text variants** for links, body copy, and status states (success, warning,
    error, info) that pass WCAG AA (`≥ 4.5:1`).
  - Specify both coated (`C`) and uncoated (`U`) Pantone swatches (verified via
    physical proof) and adjusted on-screen reverse values for dark mode.
  - Use a restrained neutral frame (`60%` / `30%`) when partner or portfolio
    logos appear frequently so accents (`≤ 10%`) never clash.

## Typography
- **Emotional fit by classification:** Typography is a brand's visual
  handshake — serifs signal tradition, authority, and craftsmanship (with
  high-contrast Didones reserved strictly for luxury display); sans serifs
  signal modernity, clarity, and approachability; slab serifs bridge warmth and
  structural authority; condensed/heavy display faces signal bold impact in
  tight banner or poster spaces.
- **Role-disciplined pairing & platform checks:** Pair contrasting roles
  (expressive display/headline + legible screen workhorse body), never force
  high-contrast or condensed display faces into small body copy, test across
  web/mobile/print, and verify commercial licensing upfront.
- **Print vs web tracking:** Tighten tracking slightly on display headlines
  (`-0.02em`) and adjust optical weight on light vs dark backgrounds.
- **Print vs digital type split:** Keep one system where possible, or document
  the exact reason when print and digital faces differ, plus office fallbacks
  (`Arial`, `Helvetica`, `Georgia`, `Verdana`) for Docs/Slides.
- **Multilingual / non-Latin scripts:** Pair Latin brand faces with matched
  `Noto Sans` / script-specific fallbacks when publishing internationally.

## Voice, tone and editorial
- **Translation precedence rule:** Explicitly state that localisation rules
  override Voice & Grammar when copy will be translated (active SVO, no
  idioms, no synonyms for the same concept, ISO currency `25 USD`, repeat
  subjects).
- **Readability & mechanics:** Target grade 7–8 readability, ban stacked
  exclamation marks (`!!!!`) and corporate filler (`in order to`, `simply`,
  `very`, `utilize`), enforce one canonical casing table across headings and
  CTAs, and include a **breaking-news social pause rule** for scheduled posts.
- **Before/after calibration:** Provide concrete rewrites calibrated by
  audience persona and funnel stage.

## Imagery, motion, audio and applications
- **4-category visual decision tree:** Define when to use Photography (real
  stories), Illustration (abstract concepts/onboarding), Product Visuals
  (workflows), and Icons (`24/64/120 px` grids with corners matched to the
  brand typeface).
- **AI-imagery & representation policy:** State explicitly whether AI images are
  banned or restricted, and distinguish stylized illustration skin tones from
  natural photography.
- **Motion & Sound:** Pair concrete `cubic-bezier` curves and millisecond scales
  (`100–400 ms` UI, `1.5–3 s` logo sting) with a `prefers-reduced-motion`
  rule and audio-visual mood guidance.
- **Regulated & internal templates:** Bake mandatory legal/data-classification
  footers, email signature Do/Don't rules, and apparel/merch print specs into
  the templates themselves.
