# Contributing

Contributions, bug fixes, and improvements to the `brandit` skill and its build scripts are welcome.

## Repository Layout

- `skills/brandit/SKILL.md` — Main skill entrypoint and workflow table.
- `skills/brandit/references/` — Step-by-step reference checklists and frameworks.
- `skills/brandit/scripts/` — Zero-dependency Python 3.9+ scripts for discovery, colour/contrast, token export, asset packaging, QA auditing, and HTML/PDF building.
- `skills/brandit/templates/` — Guide Markdown template and static site HTML/CSS.
- `.claude-plugin/` — Plugin & marketplace manifests for Claude Code, Codex, and Copilot.

## Validation Before Opening a PR

Run the built-in checks from the repo root:

```bash
npm run check
python -m py_compile skills/brandit/scripts/*.py
```

When bumping the version in `package.json`, run:

```bash
npm run sync-version
```

This keeps `package.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `skills/brandit/SKILL.md` in sync.
