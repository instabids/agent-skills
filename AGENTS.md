# Agent Guide — InstaBids Agent Skills

This repository holds MIT Agent Skills (`skills/*/SKILL.md`) and IDE rule templates (`templates/`) maintained by InstaBids Labs, Inc.

## Maintenance Rules

1. Every folder under `skills/` must contain a `SKILL.md` whose YAML frontmatter `name` matches the directory name in lowercase kebab-case and includes a concise `description`.
2. Skills must remain pure utility, keyless, and zero-telemetry. Never add tracking pixels, paid endpoints, hidden backlinks, or fake testimonials.
3. Run `python3 tests/validate_skills.py` before opening a pull request or tagging a release.
