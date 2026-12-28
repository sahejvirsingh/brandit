# 09 — Applications and templates (optional but strongly recommended)

Templates are what actually keep a brand consistent, because not everyone
using the guide is a designer. Lock the structure (logo position, fonts,
margins) and leave only content editable. Ship ready-to-use files for slides,
documents, email signatures, business cards, social posts, and physical
collateral — plus clear instructions on how to find, resize, and crop assets.

## Questions
1. Which touchpoints exist now, and which in the next 12 months? (pick from the list below)
   — *Recommend: start with slides, documents, social, email signature, business card.*
2. What tools will non-designers use? (Google Slides/Docs, PowerPoint/Word, Canva, Figma)
   — *Recommend: build templates in the tool people already use; Canva/Slides lock features help.*
3. Are physical applications needed? (signage, vehicles, packaging, merch, uniforms, events)

## Touchpoint menu — for each chosen item write: purpose, spec, template link, example image
| Group | Items and key specs |
|---|---|
| Presentations | Title, section, content, quote, chart, image, closing slides; 16:9; logo placement; type sizes ≥ 18 pt; chart colour order |
| Documents | Letterhead (A4 + US Letter), report cover, one-pager, proposal, invoice; margins; logo position; footer legal line |
| Stationery | Business card (85×55 mm EU / 3.5×2 in US, bleed 3 mm / 0.125 in), envelopes, notecards, name badges |
| Email signature | Name, title, pronouns (optional), phone, link; logo as hosted PNG ≤ 200 px wide at 2×; no images-only signatures; no quotes/taglines unless approved |
| Social templates | Quote, announcement, event, hiring, stat, carousel; per-channel sizes (see 08) |
| Marketing | Ads (display sizes), flyers, posters, brochures, banners, trade-show booth, landing page hero |
| Product / packaging | Packaging hierarchy (brand → product → variant → claims), labels, regulatory panel, unboxing |
| Environments | Signage (exterior, wayfinding, minimum viewing distances), office graphics, retail |
| Vehicles | Wrap positions (logo legible from 30 m), colour per fleet/sub-brand |
| Merchandise and apparel | Allowed items, print methods, embroidery logo version (simplified, min stitch size), colour of garments |
| Events | Stage screens, lanyards, badges, step-and-repeat, swag |
| Internal culture | Employee programmes, ERGs, cultural initiatives |

## Domain-specific application blueprints
Pick the blueprint that matches the brand's primary industry and spec 2–4 concrete applications (ideally with visual Do / Don't cards):

| Domain | Signature applications to spec |
|---|---|
| **SaaS / Software Product** | Product UI shell & nav, marketing hero + screenshot framing, changelog/release card, transactional email header, documentation callouts, app icon / favicon |
| **Film / Media / Creative Studio** | Cinema end card (`2.39:1` / `16:9`), corner video watermark (opacity + safe-title margin), production slate / lower-third, social reel cover, press kit |
| **Consumer / Retail / Packaging** | Primary packaging hierarchy (brand → product → variant → claims), shipping box / unboxing tissue, hang tag / sticker, retail shelf talker, care label |
| **Editorial / Agency / B2B** | Pitch deck master (`16:9`), case-study layout, one-pager / proposal cover, LinkedIn carousel template, email signature, event booth / banner |

## Bespoke mockup utility classes (HTML inside `guide.md`)
For standard visual rules, use the declarative ` ```specimens ` block. When a brand needs a custom visual mockup (such as a cinema end card, SaaS dashboard card, or packaging label), `style.css` provides ready-to-use utility classes you can drop directly into `guide.md`:

- Grid wrapper: `<div class="specimen-grid cols-2">` (or `cols-3`)
- Card: `<figure class="spec-card is-do">` or `<figure class="spec-card is-dont">`
- Stage surface: `<div class="spec-stage stage-light">` (`stage-paper`, `stage-dark`, `stage-brand`)
- Badges: `<span class="badge-do">DO</span>`, `<span class="badge-dont">DON'T</span>`, `<span class="badge-warn">NOTE</span>`

## Template rules
- Locked: logo, brand fonts, colour palette, margins/grid.
- Partly locked: image frames, text boxes (swap content, keep layout).
- Free: copy, photos chosen from the approved library.
- Every template has a "how to use" note: what to edit, what not to touch.
- Name files consistently: `brand_asset-type_variant_size_version.ext` (e.g. `acme_slides_master_16x9_v1.potx`).

## Output snippet
```
### Email signature
**Use:** all employees, all external email.
**Spec:** Name (bold, 14 px) · Title (12 px) · Phone · Website. Logo 160 px wide (hosted PNG, 320 px source), 16 px below text.
**Don't:** add quotes, extra images, other fonts or colours.
**Template:** {{link}}
```

## Common mistakes
- Describing applications with no actual template files.
- Templates that let people change fonts and logo size.
- Print specs without bleed, safe area and colour mode (CMYK / spot).
- Forgetting embroidery and one-colour logo versions for merch.
