<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/brandit-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./assets/brandit-logo-light.png">
    <img alt="Brandit logo" src="./assets/brandit-logo-light.png" width="96" height="96">
  </picture>
</p>

<h1 align="center">Brandit</h1>

An agent skill for building complete **brand worlds** and **production-ready brand style guides**—from scratch, by documenting an existing brand, or during a refresh.

A brand is not a logo slapped onto a white-label product. When AI automates everything digital and factories commoditize physical goods, **world building is your only durable moat**. Brandit walks you one decision at a time through strategy, brand world building, visual identity, voice, accessibility, and governance—then builds a multi-page HTML site, a single-file guide, a print-ready PDF, design tokens, and a one-page quick reference.

Built to work with any model and any agent. Zero bloated dependencies—just Markdown references and standard-library Python scripts.

## Installation (30-second setup)

A plugin updates itself. [skills.sh](https://skills.sh/sahejvirsingh/brandit) copies editable files into your project so you can hack on them directly. Pick one per agent so the skill isn't loaded twice.

<details>
<summary><strong>Claude Code</strong></summary>

```bash
claude plugin marketplace add sahejvirsingh/brandit
claude plugin install brandit@sahejvirsingh
```

Updates itself by default.

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add sahejvirsingh/brandit
codex plugin add brandit@sahejvirsingh
```

Updates itself at startup.

</details>

<details>
<summary><strong>GitHub Copilot</strong> (CLI and VS Code)</summary>

```bash
copilot plugin marketplace add sahejvirsingh/brandit
copilot plugin install brandit@sahejvirsingh
```

In VS Code, run **Chat: Install Plugin From Source** and enter `https://github.com/sahejvirsingh/brandit`.

</details>

<details>
<summary><strong>Gemini CLI</strong> (manual updates)</summary>

```bash
gemini skills install https://github.com/sahejvirsingh/brandit.git --path skills/brandit
```

Re-run to update.

</details>

<details>
<summary><strong>Antigravity, Cursor, Windsurf, OpenCode & any other agent</strong> (editable files)</summary>

```bash
npx skills@latest add sahejvirsingh/brandit
```

Pass `-a <agent>` (e.g. `cursor`, `windsurf`, `opencode`) or omit `-a` to choose interactively. To update, run `npx skills@latest update`.

</details>

## Usage

Once installed, prompt your agent naturally:

- *"Use brandit to build a brand from scratch for my new product."*
- *"Document our existing brand from this repo and publish a brand style guide."*
- *"Run brandit in refresh mode—keep our core equity, fix our contrast and voice."*

Your agent will inspect existing files first (if any), ask **one question at a time** with a concrete recommendation, log every choice in `brand-guide/decisions.md`, and publish the final deliverables.

## Why Brandit Exists

Most brand guides fail in one of two ways:

1. **Generic "vibe" docs with no specs** — adjectives like *"modern, clean, innovative"* with no clear-space units, contrast ratios, type scales, or voice rules, forcing designers and writers to guess.
2. **Shallow logo kits with no world** — a pretty palette slapped onto a commoditized product with no premise, hierarchy, rituals, insider lingo, or credibility engine.

Brandit solves both in one cohesive workflow:

- **Numbers, not vibes:** Every rule has a measurable spec—clear-space units, minimum sizes in `px` and `mm`, HEX/RGB/HSL/OKLCH/CMYK, WCAG contrast ratios, type scales, and colour proportions.
- **World building baked in:** Anchors visuals in a defensible brand world—contradiction premise (*"Yes, but..."*), archetypes, aspirational hierarchy, barriers to entry, signature rituals, cultural taboos, insider lingo, 3-tier lore, and borrowed credibility.
- **Scales to your stage:** Choose **Essentials** (8–12 pages for solo founders), **Standard** (20–40 pages), or **Enterprise** (40+ pages with architecture, co-branding, motion, and governance).
- **Publishes real artifacts:** Generates an on-brand multi-page HTML site, single-page HTML, PDF, one-page Quick Reference, W3C/CSS/Tailwind design tokens, and packaged ZIP asset kits.

## What's Inside

- **[brandit](./skills/brandit/SKILL.md)** — Full end-to-end brand builder and style-guide generator.

### Workflow Steps

| # | Step | Reference |
|---|---|---|
| 1–2 | **Intake & Discovery** (New / Existing / Refresh + automated extraction) | [00-intake-and-discovery.md](./skills/brandit/references/00-intake-and-discovery.md) |
| 3 | **Brand Foundation** (story, purpose/mission/vision, values, personas, positioning, boilerplates) | [01-foundation.md](./skills/brandit/references/01-foundation.md) |
| 3b | **Brand World Building** (16 pillars: contradiction premise, archetypes, hierarchy, barriers, lingo, rituals, shaming, mechanics, chance, everyday, borrowed credibility, lore, forking, tech, eras) | [01b-worldbuilding.md](./skills/brandit/references/01b-worldbuilding.md) |
| 4 | **Logo System** (lockups, clear space, min sizes, colour versions, misuse, co-branding) | [02-logo.md](./skills/brandit/references/02-logo.md) |
| 5 | **Colour System** (palette, specs, proportions, tints, WCAG contrast, UI states) | [03-colour.md](./skills/brandit/references/03-colour.md) |
| 6 | **Typography** (selection by brand/product archetype, 28-face catalog, roles & pairings, fallbacks, licences, scale, typesetting rules) | [04-typography.md](./skills/brandit/references/04-typography.md) |
| 7 | **Voice, Tone & Editorial** (voice traits, tone map, before/after, insider lingo, AI guardrails) | [05-voice-editorial.md](./skills/brandit/references/05-voice-editorial.md) |
| 8–11 | **Imagery, Motion, Digital/Social & Applications** (optional by scope) | [06–09 references](./skills/brandit/references/) |
| 12–13 | **Legal, Governance & Accessibility** | [10](./skills/brandit/references/10-legal-assets-governance.md) & [11](./skills/brandit/references/11-accessibility.md) |
| 14–15 | **Build, Automated Audit & Hand-off** | [qa-checklist.md](./skills/brandit/references/qa-checklist.md) |

### Included Standard-Library Python Scripts (Python 3.9+)

No `pip install` required:

- `extract_brand.py` — Automated discovery from a local repo or live URL (colours, CSS vars, fonts, logos, inconsistencies).
- `colour_convert.py` — Converts `palette.json` into RGB, HSL, OKLCH, approximate CMYK, and tint/shade ramps.
- `contrast.py` — Generates full WCAG AA/AAA contrast matrices and visual specimen cards.
- `export_tokens.py` — Exports `tokens.css`, `tailwind-v4.css`, W3C `tokens.json`, and `tailwind-theme.js`.
- `package_assets.py` — Validates SVGs/PNGs and bundles downloadable `.zip` logo kits + `README.txt`.
- `audit_guide.py` — Automated QA gate checking placeholders, HEX consistency, broken asset links, and contrast.
- `build.py` — Compiles `guide.md` (with 11 declarative visual blocks) into a multi-page static site, single HTML, PDF, and one-page Quick Reference.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for local validation commands and PR guidelines.

## License

[MIT](./LICENSE) © 2026 Sahejvir Singh
