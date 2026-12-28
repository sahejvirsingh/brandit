# 11 — Accessibility and inclusion

Check this across every section, then write a dedicated chapter covering
inclusive visual and language standards, plus accessible alternatives for any
brand colours that fail contrast.

## Rules to write (with recommended defaults)

### Colour and contrast (WCAG 2.2)
- Body text ≥ **4.5:1**; large text (≥ 24 px, or ≥ 18.66 px bold) ≥ **3:1**; icons, borders, focus rings and chart elements ≥ **3:1**. AAA targets: 7:1 / 4.5:1.
- Run `scripts/contrast.py --markdown` and publish the approved-pairs table.
- If a hero brand colour fails for text, keep it for fills/graphics and add an **accessible text variant** (a darker shade) — never quietly drop the brand colour.
- Never use colour alone to carry meaning (add icon, label or pattern) — charts, form errors, status.

### Type
- Minimum body size 16 px web / 9–10 pt print; captions ≥ 12 px.
- Line-height ≥ 1.5 for body; paragraph spacing ≥ 1.5× font size; line length ≤ 80 characters.
- Avoid long passages in all caps, italics or light weights (< 400) at small sizes.
- Left-align text (no justified text — it creates rivers).

### Content
- Alt text: describe purpose, not decoration; decorative images get empty alt.
- Links describe the destination ("Download the logo pack", not "click here").
- Headings in order (H1 → H2 → H3), one H1 per page.
- Plain language: aim for reading age 12–14 for public content; explain jargon.
- Video: captions always, transcripts for audio, audio description where meaning is visual.
- Motion: respect reduced-motion; nothing flashes more than 3 times per second.

### Inclusive language (word list examples)
| Prefer | Avoid |
|---|---|
| everyone, folks, team | guys |
| person with a disability / disabled person (ask preference) | handicapped, wheelchair-bound |
| they (when gender unknown) | he/she, s/he |
| allowlist / blocklist | whitelist / blacklist |
| primary / replica | master / slave |
| staffed, crewed | manned |
| check, review | sanity check |
| uses a wheelchair | confined to a wheelchair |

### Representation in imagery
- Show a realistic range of ages, ethnicities, body types, abilities, genders and family structures — in leadership roles too, not as tokens.
- Avoid stereotypes (e.g. women only in support roles, disability as tragedy).
- Use real people or models with consent; no AI-generated people presented as real customers.

### Documents and the guide itself
- The HTML guide must pass its own rules (build.py's template has skip link, focus styles, semantic headings, responsive layout).
- PDFs: real text (not images of text), logical reading order, bookmarks from headings.

## Common mistakes
- A palette where only one pairing passes contrast — fix in the Colour step, not later.
- Accessibility as a single page at the end with no consequences in other sections.
- Inclusive word list without explanations — always give the reason.
