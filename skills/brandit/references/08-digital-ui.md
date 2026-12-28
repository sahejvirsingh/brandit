# 08 — Digital, UI and social (optional)

Include when the brand has a website, app, email or active social channels.
Give clear specs for every channel you use, choose web-accessible colours and
platform-friendly formats, and keep the brand consistent across channels
without forcing print-only rules onto digital UI.

## Questions
1. Which digital surfaces exist? (marketing site, product UI, mobile app, email, social, ads)
2. Is there a design system / component library already (Figma, Storybook, Tailwind)?
   — *Recommend: link to it and keep only brand-level rules in the guide.*
3. Which social channels matter most? — *Recommend: spec only active channels.*

## Decisions to record
### Layout and spacing
- Grid: columns, gutters, margins per breakpoint (recommended: 12 cols desktop / 8 tablet / 4 mobile; 24/16/16 px gutters).
- Spacing scale based on 4 or 8 px (recommended: 4, 8, 12, 16, 24, 32, 48, 64, 96).
- Max content width and line length (recommended: 1200–1440 px layout, 60–75 characters text).
- Corner radius and border tokens; elevation/shadow rules (or "flat — no shadows").

### Components (brand level only)
- Buttons: primary/secondary/tertiary; colours for default, hover, active, focus, disabled; radius; padding; label case.
- Links: colour, underline rule, visited, focus ring (≥ 3:1 against background, ≥ 2 px).
- Forms: label position, error colour + icon + text (never colour alone).
- Cards, tags, badges if they carry brand expression.

### Design tokens & multi-surface handoff
Generate production tokens directly from `brand-guide/palette.json` and `guide.md` so code and guide never drift:
```bash
python scripts/export_tokens.py --palette brand-guide/palette.json --guide brand-guide/guide.md --out brand-guide/tokens
```
This outputs:
- `tokens.css` — `:root` CSS custom properties (`--color-*`, `--font-*`, `--space-*`, `--radius-*`)
- `tokens.json` — W3C Design Tokens Community Group (DTCG) format for Figma Tokens Studio / Style Dictionary
- `tailwind-theme.js` — drop-in Tailwind `theme.extend` snippet

For **dark mode / multi-surface apps**, define semantic surface roles (`canvas`, `surface`, `surface-elevated`, `ink-primary`, `ink-muted`, `border`) for both light and dark modes, and verify every dark-surface pairing passes WCAG AA (≥ 4.5:1 for text, ≥ 3:1 for UI graphics).

### Local custom fonts
If the brand uses custom/self-hosted fonts (`.woff2`, `.woff`, `.ttf`, `.otf`), place them in `brand-guide/assets/fonts/` named `FamilyName-Weight.ext` (e.g. `BrandSans-Regular.woff2`, `BrandSans-Bold.woff2`). `build.py` automatically generates `@font-face` rules so the HTML guide and PDF render the real typeface offline.

### Icons and favicons
- Favicon (SVG + 32×32 + 16×16 ICO/PNG), Apple touch icon 180×180, Android 192×192 and 512×512, maskable icon with safe zone, app store icon 1024×1024.
- Use the small-size optimised mark (simplified grid/stroke) when the symbol
  renders below ~30 px.

### Email
- Email-safe font fallbacks (Arial, Helvetica, Georgia), max width 600–640 px, logo as PNG at 2× with alt text, dark-mode logo variant, signature spec (see Applications).

### Social
For each active channel: profile image (use the symbol, centred in a circle-safe area), cover/banner, post sizes, story/reel sizes, safe zones, caption voice, hashtag rules, emoji policy, handle naming.
- Mark the table with the date checked — platform sizes change. Re-check current official sizes before publishing.
- Typical (verify): square post 1080×1080, portrait 1080×1350, story/reel 1080×1920 with ~250 px top/bottom safe zones, LinkedIn/X banner ~1584×396 / 1500×500, YouTube thumbnail 1280×720.

### Product screenshots and UI in marketing
- How to present UI (device frames or none, shadows, crop, dummy data rules, no real personal data). Provide clean press-ready product screens.

## Common mistakes
- Brand colours used for UI states with no contrast check.
- Social sizes without a date.
- Logo used as a profile image with the full wordmark (illegible at 40 px).
- A separate "digital palette" that drifts from the brand palette instead of tints of it.
