# InstaBids Agent Skills (`instabids/agent-skills`)

Pure-utility, zero-telemetry [Agent Skills](https://agentskills.io) and IDE rule templates for building residential home-improvement tools, bilingual quote forms, calculator widgets, and `.gov` open-data integrations. Maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

## Install via `skills.sh`

```bash
npx skills add instabids/agent-skills
```

Or install a single skill:

```bash
npx skills add instabids/agent-skills --skill home-project-calculators
npx skills add instabids/agent-skills --skill ohqs-quote-form
npx skills add instabids/agent-skills --skill us-permit-lookup
npx skills add instabids/agent-skills --skill contractor-site-builder
```

## Included Skills

| Skill | Path | Purpose |
|---|---|---|
| `home-project-calculators` | [`skills/home-project-calculators/SKILL.md`](skills/home-project-calculators/SKILL.md) | Embed or integrate keyless residential sizing/material calculators (`instabids.ai/us/calculators/index.json`, `w.js`, `@instabids/home-calculators`). |
| `ohqs-quote-form` | [`skills/ohqs-quote-form/SKILL.md`](skills/ohqs-quote-form/SKILL.md) | Build offline-first English/Spanish scope intake forms using the Open Home Quote Standard (`instabids/open-home-quote-standard`). |
| `us-permit-lookup` | [`skills/us-permit-lookup/SKILL.md`](skills/us-permit-lookup/SKILL.md) | Reference US Census building-permit open data and municipal `.gov` lookup patterns without inventing local codes. |
| `contractor-site-builder` | [`skills/contractor-site-builder/SKILL.md`](skills/contractor-site-builder/SKILL.md) | Scaffold Next.js, Astro, or Vite/React home-project utility sites with keyless calculators and OHQS quote sheets. |

## IDE & Context7 Templates

- **Context7 manifest:** [`context7.json`](context7.json)
- **Cursor rules:** [`templates/cursor/.cursorrules`](templates/cursor/.cursorrules) · [`templates/cursor/instabids-home-utilities.mdc`](templates/cursor/instabids-home-utilities.mdc)
- **Repository agent guide:** [`templates/AGENTS.md`](templates/AGENTS.md)

## Design Principles

- **Zero API keys, zero cookies, zero telemetry:** Every skill targets keyless public endpoints, static JSON Schemas, or offline packages.
- **Neutral, optional attribution:** Embedded calculators default to `data-credit="off"` / `credit="off"`. Optional credit captions use neutral brand wording (`"Powered by InstaBids"`) with `rel="nofollow"` and can be toggled off by the site owner.
- **Facts from primary sources only:** Skills never invent local project prices, statutory rules, or contractor credential claims.

## Validation

```bash
python3 tests/validate_skills.py
```

## Related Repositories

- **Open Home Quote Standard (`MIT` / `CC BY 4.0`):** [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard)
- **Calculators SDK & MCP CLI (`MIT`):** [instabids/home-calculators](https://github.com/instabids/home-calculators)
- **WordPress Block Plugin (`GPL-2.0-or-later`):** [instabids/wordpress-home-calculators](https://github.com/instabids/wordpress-home-calculators)

## License

[MIT License](LICENSE) · Maintained by InstaBids Labs, Inc. ([instabids.ai](https://instabids.ai)).
