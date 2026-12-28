---
brand: {{Brand}}
title: {{Brand}} Brand Guidelines
version: 1.0
updated: {{YYYY-MM-DD}}
eyebrow: Official Brand Guidelines
tagline: "{{Optional short tagline or brand promise}}"
subtitle: "Visual Identity, Voice & Usage"
cover_image: {{optional assets/cover-hero.webp}}
cover_caption: "{{optional Fig. 01 — Brand origin or hero visual}}"
primary: "{{#HEX primary}}"
ink: "{{#HEX text}}"
paper: "#FFFFFF"
heading_font: "'{{Heading font}}', {{fallback stack}}"
body_font: "'{{Body font}}', {{fallback stack}}"
font_css: {{optional Google Fonts / Adobe Fonts CSS URL — or drop local .woff2/.ttf files in assets/fonts/}}
logo: assets/logo-primary.svg
---

<!--
Source file for the brand style guide. build.py turns every "## " heading into
one page of the site and one chapter of the PDF. Delete any section marked
(optional) that the brand does not need, but never delete Quick reference.
Replace every {{placeholder}}. Run the QA checklist before publishing.
-->

# {{Brand}} Brand Guidelines

{{One welcoming paragraph in the brand's own voice: what this guide is, who it is for, and the single promise it protects.}}

> [!NOTE]
> **Who this is for:** {{designers, writers, partners, agencies, employees}}. **Need help or approval?** {{brand owner name, email}}. **Download assets:** {{link}}.

## Quick reference

```swatches
{{Primary name}} | {{#HEX}} | {{role}} | {{60%}}
{{Secondary name}} | {{#HEX}} | {{role}} | {{30%}}
{{Accent name}} | {{#HEX}} | {{role}} | {{10%}}
```

| Asset | Use | Get it |
|---|---|---|
| Primary logo | Default everywhere | {{link}} |
| Logo on dark | Dark / photo backgrounds | {{link}} |
| Headline font | {{Font}} {{weights}} | {{licence link}} |
| Body font | {{Font}} {{weights}} | {{licence link}} |
| Fallback fonts | Docs, Slides, email | {{Arial / Georgia / system}} |
| Templates | Slides, social, docs | {{link}} |

**Five rules to remember:** 1) {{rule}} 2) {{rule}} 3) {{rule}} 4) {{rule}} 5) {{rule}}

## Brand foundation

### Our story
{{Origin, founders, the problem, the turning point. 120–200 words. Include the story behind the name and the mark if there is one.}}

### Purpose, mission and vision
- **Purpose (why we exist):** {{…}}
- **Mission (what we do, for whom, how):** {{…}}
- **Vision (the future we are building):** {{…}}
- **Brand promise / tagline:** {{…}}

### Values
```pillars
{{Value 1}} | {{One-line meaning}} | {{Concrete behaviour or design/copy consequence}}
{{Value 2}} | {{One-line meaning}} | {{Concrete behaviour or design/copy consequence}}
{{Value 3}} | {{One-line meaning}} | {{Concrete behaviour or design/copy consequence}}
```

### Personality
```pillars
{{Trait 1}} | Not {{Opposite 1}} | {{What this sounds and looks like in practice}}
{{Trait 2}} | Not {{Opposite 2}} | {{What this sounds and looks like in practice}}
{{Trait 3}} | Not {{Opposite 3}} | {{What this sounds and looks like in practice}}
```

### Audience and personas
{{For each persona: name, role, goals, pains, objections, questions, where they seek help, what they need to hear from us.}}

### Positioning and messaging pillars
- **Positioning statement:** For {{audience}} who {{need}}, {{Brand}} is the {{category}} that {{benefit}} because {{reason to believe}}.
- **Pillars:** {{pillar → proof point}}
- **Boilerplate (50 words):** {{…}}
- **Boilerplate (100 words):** {{…}}

### Brand architecture (optional)
{{Master brand vs sub-brands/products/programmes; naming rules; which mark leads when.}}

## Brand world (optional)

### Core premise (the contradiction)
**Yes, but…** {{Functional reality}}, **but** {{unexpected elevation, meaning, or cultural stance}}.

### Characters and archetypes
```pillars
{{Archetype or Persona 1}} | Not {{Opposite 1}} | {{How they behave, speak, and what they care about}}
{{Archetype or Persona 2}} | Not {{Opposite 2}} | {{How they behave, speak, and what they care about}}
```

### Hierarchy, access and exit
| Dimension | Our rule | Why it matters |
|---|---|---|
| **Entry tier → Flagship ceiling** | {{Entry point → aspirational peak + frame of reference}} | {{Creates aspiration and clear navigation}} |
| **Barrier to entry** | {{Vetting, waitlist, certification, or earned milestone}} | {{Makes membership feel earned}} |
| **Exit penalty** | {{What status, access, or experience is lost on leaving}} | {{Protects active belonging}} |

### Insider lingo
| Term | Meaning | Used when |
|---|---|---|
| {{Term 1}} | {{Plain-English definition}} | {{Context or channel}} |

### Rituals and cultural code
| Ritual / Norm | Cadence or trigger | What happens |
|---|---|---|
| **Signature ritual** | {{Onboarding / launch / annual}} | {{Ceremony that adds gravitas}} |
| **Cultural taboo (shaming)** | {{Always enforced}} | {{What is unacceptable in this world}} |

### World engine (optional — Standard & Enterprise)
- **Mechanics & laws:** {{3–5 transparent cause-and-effect rules governing how the world works.}}
- **Chance & uncertainty:** {{Controlled unpredictability / dopamine loop (drops, surprises, rare unlocks).}}
- **The everyday:** {{How a believer uses or displays the brand on an ordinary Tuesday.}}
- **Borrowed credibility:** {{External worlds, creators, institutions, or IP associations that transfer early trust.}}

### Lore, eras and boundaries (optional — Enterprise)
- **Fixed canon (never changes):** {{…}}
- **Flexible canon (evolves / debated):** {{…}}
- **Legends (origin myths):** {{…}}
- **Named eras:** {{Past chapter 1 → Past chapter 2 → Current period (unnamed).}}
- **Forking & technology:** {{Controlled vs structured forking policy; signature tools or technological constraints.}}
- **Interpretation space:** {{What we deliberately leave unsaid so the community can speculate and co-create.}}

## Logo

### Logo system
{{Primary lockup, secondary/stacked lockup, symbol/icon, wordmark, small-use versions, sub-brand or tagline lockups. One sentence each on when to use it.}}

### Construction and meaning (optional)
{{Grid, geometry, what the shapes stand for.}}

### Clear space
Clear space on every side = **{{unit, e.g. height of the symbol / x-height of the wordmark / height of the letter N}}**. This is the minimum; give more where possible.

```clearspace
logo: assets/logo-primary.svg
unit: {{1× symbol height}}
bg: #F5F5F0
note: Absolute minimum clear space on all four sides — give more room wherever possible.
min: Primary | {{96 px}} | {{24 mm}}
min: Wordmark | {{72 px}} | {{18 mm}}
min: Symbol | {{24 px}} | {{8 mm}}
```

### Minimum size
| Version | Print | Digital |
|---|---|---|
| Primary | {{mm / in}} | {{px}} |
| Symbol | {{mm}} | {{px}} |

### Colour versions and backgrounds
| Version | Use on |
|---|---|
| Full colour | {{white, light neutrals}} |
| Reversed (white) | {{primary colour, dark, photos with calm dark area}} |
| One-colour black | {{single-colour print, fax, legal}} |

### Placement
{{Preferred corners, alignment, optical centering, size relative to format.}}

### Misuse
```dodont
do: Use the supplied artwork files only
do: Keep clear space and minimum size
dont: Stretch, squash, skew or rotate
dont: Recolour, add gradients, outlines, shadows or effects
dont: Rearrange, resize or separate the symbol and wordmark
dont: Place on busy or low-contrast backgrounds
dont: Recreate the wordmark in another typeface
dont: Use old versions
```

```specimens
do | Primary mark on light | #FFFFFF | img:assets/logo-primary.svg | Use approved artwork with generous clear space.
dont | Stretched or rotated | #FFFFFF | img:assets/logo-primary.svg | transform:scaleX(1.35) rotate(-5deg) | Never distort proportions or angle the mark.
dont | Glows or drop shadows | #111111 | img:assets/logo-reversed.svg | filter:drop-shadow(0 0 10px #FF3B30) | Never add outer glows, heavy shadows, or outlines.
dont | Wrong typeface | #FFFFFF | text:{{BRAND}} | font-family:Georgia,serif;letter-spacing:0.15em | Never recreate the wordmark in another font.
```

### Co-branding and partner lockups
{{Order (who leads), divider, spacing unit, size balance, alignment, approval process. Rule for partner-led vs {{Brand}}-led.}}

## Colour

### Palette
```swatches
{{Name}} | {{#HEX}} | {{role and where to use}} | {{ratio}}
```

### Colour specifications
| Name | HEX | RGB | CMYK | Pantone | Role |
|---|---|---|---|---|---|
| {{Name}} | {{#HEX}} | {{r g b}} | {{c m y k}} | {{PMS}} | {{primary/secondary/neutral/accent/functional}} |

### Proportion
{{e.g. 60% neutral / 30% primary / 10% accent.}}

```proportion
{{Neutral name}} | {{#FFFFFF}} | 60%
{{Primary name}} | {{#HEX}} | 30%
{{Accent name}} | {{#HEX}} | 10%
```

### Tints, shades and gradients
{{Allowed or forbidden. If allowed: exact steps (`colour_convert.py --tints-block`), approved gradient stops and angle.}}

```tints
{{Primary name}} | {{#HEX}}
```

### Accessible colour combinations
{{Paste the output of `contrast.py --markdown` and `contrast.py --cards`. Mark which pairs are approved for body text, headlines only, decorative only.}}

```contrast
{{#111111}} | {{#FFFFFF}} | Primary editorial pairing | Body copy and headings on light surfaces.
{{#FFFFFF}} | {{#111111}} | Reversed dark pairing | Body copy and headings on dark surfaces.
```

### Functional / UI colours (optional)
{{Success, warning, error, info, link, hover, focus, disabled.}}

## Typography

### Typefaces
| Role | Typeface | Weights | Fallback | Licence |
|---|---|---|---|---|
| Headlines | {{…}} | {{…}} | {{…}} | {{…}} |
| Body | {{…}} | {{…}} | {{…}} | {{…}} |
| Mono / data (optional) | {{…}} | {{…}} | {{…}} | {{…}} |

### Type scale
```type
Display | {{family}} | {{700}} | {{64px}} | {{1.05}} | {{-0.02em}} | Hero headlines | {{On-brand hero phrase}}
H1 | {{family}} | {{700}} | {{48px}} | {{1.1}} | {{-0.01em}} | Page titles | {{On-brand page title}}
H2 | {{family}} | {{700}} | {{32px}} | {{1.2}} | {{0}} | Section titles | {{On-brand section title}}
H3 | {{family}} | {{600}} | {{24px}} | {{1.3}} | {{0}} | Subsections | {{On-brand subsection}}
Body | {{family}} | {{400}} | {{16px}} | {{1.6}} | {{0}} | Paragraphs | {{On-brand body sentence}}
Small | {{family}} | {{400}} | {{13px}} | {{1.5}} | {{0.01em}} | Captions, legal | {{Caption or metadata line}}
```

### Typesetting rules
{{Case (sentence vs title), tracking, kerning, alignment (left), line length 45–75 characters, max two typefaces per layout, no faux bold/italic, numerals, hyphenation, all-caps rules.}}

## Voice and tone

### Our voice
| We are | We are not | Sounds like |
|---|---|---|
| {{trait}} | {{opposite}} | {{example line}} |

### Tone by situation
| Situation | Reader feels | Tone | Example |
|---|---|---|---|
| {{Onboarding}} | {{curious}} | {{warm, clear}} | {{…}} |
| {{Error message}} | {{frustrated}} | {{calm, helpful}} | {{…}} |

### Before and after
```voice
{{Onboarding}} | {{Off-brand corporate line}} | {{On-brand human line}} | {{Why it works}}
{{Error message}} | {{Cold technical error}} | {{Calm, helpful brand rewrite}} | {{Why it works}}
```

### AI writing guardrails (copy-paste system prompt)
```text
You are writing for {{Brand}}.
Voice: {{Trait 1 (not X)}}, {{Trait 2 (not Y)}}, {{Trait 3 (not Z)}}.
Always write "{{Brand}}" with exact spelling/casing. Use active voice, short sentences, and {{sentence case}} headings.
Never use: {{banned word 1}}, {{banned word 2}}, {{banned word 3}}.
```

### Writing by channel (optional)
{{Blog, case study, email, social, product UI, sales deck: structure and length rules.}}

## Editorial style

{{Base style guide (AP / Chicago / Oxford). Then house rules: company and product names, capitalisation, headings case, numbers, dates, times, currency, punctuation (Oxford comma, dashes, exclamation marks), abbreviations, links, emoji.}}

### Word list
| Use | Don't use | Note |
|---|---|---|
| {{term}} | {{wrong term}} | {{why}} |

## Imagery

### Photography
{{Subjects, authenticity, lighting, colour treatment, composition, diversity, what to avoid. Do/don't pairs.}}

### Illustration (optional)
{{Style, line weight, palette, characters, when to use instead of photos.}}

### Iconography
{{Grid, stroke, corner radius, fill vs outline, sizes, colour, labelling.}}

### Graphic elements and patterns (optional)
{{Shapes derived from the logo, frames, textures, how to crop and scale.}}

## Motion (optional)

{{Principles, easing curves, durations, logo animation, transitions, sound/sonic logo, reduced-motion rule.}}

## Digital and social (optional)

{{Layout grid and spacing scale, components (buttons, links, forms), favicon/app icon, email, social profile images and post sizes per channel, video and thumbnails.}}

## Applications (optional)

{{Templates and examples: presentations, documents, business cards, letterhead, email signature, signage, merchandise, packaging, events, vehicles. Link each template file.}}

## Accessibility and inclusion

{{Contrast minimums, minimum text sizes, alt text rules, link text, captions, colour-not-alone, motion, inclusive language list, representation in imagery.}}

## Legal and trademarks

{{Correct name usage, ™/® rules, trademark notice, what partners and the public may and may not do, disclaimers, merchandise rules, image licences.}}

## Assets and governance

### Downloads
{{Run `package_assets.py` to generate a ZIP bundle + `README.txt` and paste the `assets` gallery below.}}

```assets
Primary Logo (Light) | assets/logo-primary.svg | #FFFFFF | Default mark on light surfaces | downloads/brand-assets.zip
Reversed Logo (Dark) | assets/logo-reversed.svg | #111111 | Dark backgrounds and photography | downloads/brand-assets.zip
```

| Asset | Formats | Link |
|---|---|---|
| Complete logo kit | SVG, PNG, PDF (ZIP + README) | {{link}} |
| Design tokens | CSS, W3C JSON, Tailwind | {{link}} |

### Approvals and contacts
{{Who owns the brand, how to request approval, turnaround time, where to ask questions.}}

### Version history
| Version | Date | Changes |
|---|---|---|
| 1.0 | {{date}} | First release |
