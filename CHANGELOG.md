# Changelog

All notable changes to this repository are documented here.

## 2.4.0

- Expanded `references/04-typography.md` with a 5-point typeface selection framework, brand/product archetype guidance, a 28-face curated catalog with native weight ranges (including full-weight monospace guidance for `IBM Plex Mono`, `JetBrains Mono`, `Source Code Pro`, and `DM Mono`), and faux-bold prevention rules.
- Added automated font-weight and faux-synthesis checks in `scripts/audit_guide.py` (validating Google Fonts `font_css` requests, `type` blocks, and inline styles against native weights).
- Updated `scripts/build.py` and `templates/site/style.css` to resolve native heading weights (`--font-head-weight`, `--font-head-semi`), expose `--font-mono`, and enforce `font-synthesis: none` so single-weight or restricted fonts are never faux-bolded.
- Added typography classification and font-weight hygiene checks to `references/examples.md` and `references/qa-checklist.md`.

## 2.3.0

- Packaged `brandit` as a standalone multi-agent skills repository with Claude Code / Codex / Copilot plugin manifests (`.claude-plugin/`) and `skills.sh` compatibility.
- Integrated the 16-pillar **Brand World Building** module (`references/01b-worldbuilding.md`), covering contradiction premises, characters/archetypes, hierarchy & frames of reference, barriers to entry, insider lingo, rituals & shaming, mechanics, chance, everyday habits, borrowed credibility, 3-tier lore, forking, technology, eras, aesthetic contrast, and interpretation space.
- Added the `Brand world (optional)` chapter to `templates/guide.md`, insider lingo & persona boundaries to `references/05-voice-editorial.md`, and QA checks to `references/qa-checklist.md`.

## 2.2.0

- Complete brand style guide workflow covering Intake & Discovery, Foundation, Logo, Colour, Typography, Voice & Editorial, Imagery, Motion, Digital/Social, Applications, Legal/Governance, and Accessibility.
- Standard-library Python build pipeline (`extract_brand.py`, `colour_convert.py`, `contrast.py`, `export_tokens.py`, `package_assets.py`, `audit_guide.py`, `build.py`) with 11 declarative visual blocks.
