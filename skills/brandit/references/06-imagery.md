# 06 — Imagery, illustration, iconography and graphic elements

Purpose: define *when* to use photos, illustrations, product UI or icons, and
make every visual asset look like it belongs to the same family.

## Questions (ask one at a time, with a recommendation)

1. **Visual decision tree:** Which visual types will the brand use, and when
   should a designer choose each? — *Recommend: adopt a 4-way split:
   **Photography** (real-world customer stories/human context), **Illustration**
   (abstract/complex concepts, onboarding, softening errors), **Product
   Visuals** (showing how the product works — full UI, focused UI, concept UI),
   and **Icons** (navigation, quick scanning).*
2. **Photography style:** What should photos look and feel like? — *Recommend:
   natural light, candid real-life moments over posed stock, authentic people,
   uncluttered backgrounds — never dark, overprocessed, or "1-2-3-smile!".*
3. **Photo composition & treatments:** Do photos carry overlaid text or brand
   frames? — *Recommend: specify safe areas for text overlay (e.g. keep
   subjects off the left side for hero text; semi-transparent dark scrim only
   when needed), minimum resolution (`72 dpi` web / `300 dpi` print),
   and any signature crop/frame treatment.*
4. **AI-generated imagery & licensing policy:** Is AI imagery allowed, and what
   stock licences are OK? — *Recommend: state an explicit policy (e.g. ban
   AI-generated images until copyright/provenance is clear, or restrict to
   concepts only; distinguish Commercial with model releases vs Editorial vs
   Owned; never pull unverified images from search).*
5. **Illustration style (optional):** If you use illustrations, what are the
   rules? — *Recommend: specify style (flat/editorial/line/3D), 3 scale tiers
   (Hero / Spot / Mini), palette restriction, line weight, and character/skin-tone
   rules (stylized palette tones vs natural skin tones).*
6. **Iconography:** Custom set or open-source library (Lucide, Phosphor,
   Heroicons)? — *Recommend: name the library or custom grid sizes (e.g.
   `120 px` Spot / `64 px` Pictogram / `24 px` UI, corner radii matched to brand
   typeface), stroke weight, corner radius, fill vs outline, approved colours,
   and when icons need text labels.*
7. **Graphic elements & patterns (optional):** Are there signature shapes,
   frames, dividers or patterns derived from the logo? — *Recommend: extract
   1–2 motifs from the logo (e.g. a signature frame, divider line weight,
   geometric motif, or subtle dot/grid pattern).*

## Required specs

- **Visual choice table:** Visual type | Best for | Avoid for.
- **Photography:**
  - Approved categories (e.g. lifestyle, portrait, still life, in the field,
    environments).
  - Lighting, colour grading, depth of field, retouching (natural vs stylised).
  - Composition (headroom/sideroom for portraits, left/right negative space for
    text overlay, bleed rules — photos may bleed while logos/type stay inside).
  - Technical: min resolution (72 dpi web / 300 dpi print), aspect ratios,
    approved photo treatments (scrims, crops, frames).
  - Licensing & AI policy (Commercial / Editorial / Owned; model releases; AI
    allowed / restricted / banned).
  - Representation & DEI (see [11-accessibility.md](11-accessibility.md)).
  - Do / Don't list (no clichés, no posed stock, no text over faces, no
    distorted lenses, no legacy branding visible).
- **Illustration (if used):** Principles, tiers (Hero / Spot / Mini), palette,
  stroke/geometry, character/skin-tone guidance, where to get source files.
- **Iconography:** Library/source, grid sizes (e.g. 24 px UI, 64 px pictogram),
  stroke weight (e.g. 1.5 px or 2 px), corner radius, colour rules, minimum
  contrast ≥ 3:1, labelling rules.
- **Graphic elements / patterns (if used):** Construction, min/max stroke,
  gradient angles (vary angles on adjacent shapes for edge contrast), safe
  clearance from text and logo.
- **Product visuals / screenshots (if SaaS):** Tightly cropped around the
  action, dummy data only (never real user PII), device frame rule.

## Common mistakes

- Describing photography with vague words ("modern, inspiring") and no concrete
  Do/Don't rules or composition guidance.
- Mixing three icon packs with different stroke weights and corner radii.
- Silent AI-imagery gap — teams generate inconsistent or legally risky images.
- Placing text over bright/busy photos or people's faces with no scrim rule.
- Forgetting photo licensing and credit rules (especially editorial vs
  commercial).

## Output snippet

```markdown
### When to use which visual
| Type | Use for | Avoid for |
|---|---|---|
| Photography | Customer stories, team, real-world outcomes | Abstract software concepts |
| Illustration | Onboarding, empty states, softening errors | Replacing real people in case studies |
| Product UI | Showing exact workflows and features | Decorative backgrounds |
| Icons (24 px) | Navigation, actions, scannable feature lists | Complex storytelling |
```
