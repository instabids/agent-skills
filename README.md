# InstaBids Agent Skills (`instabids/agent-skills`)

Pure-utility, zero-telemetry [Agent Skills](https://agentskills.io) and IDE rule templates for building residential home-improvement tools, bilingual quote forms, calculator widgets, HOA 3-bid RFP portals, civic storm-recovery kits, and `.gov` open-data integrations. Maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)).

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
npx skills add instabids/agent-skills --skill hoa-3bid-rfp-builder
npx skills add instabids/agent-skills --skill disaster-recovery-permit-kit
npx skills add instabids/agent-skills --skill realtor-inspection-scope-sheet
npx skills add instabids/agent-skills --skill home-energy-rebate-checker
```

## Included Skills (`8` Pure-Utility Skills)

| Skill | Path | Purpose |
|---|---|---|
| `home-project-calculators` | [`skills/home-project-calculators/SKILL.md`](skills/home-project-calculators/SKILL.md) | Embed or integrate keyless residential sizing/material calculators (`instabids.ai/us/calculators/index.json`, `w.js`, `@instabids/home-calculators`). |
| `ohqs-quote-form` | [`skills/ohqs-quote-form/SKILL.md`](skills/ohqs-quote-form/SKILL.md) | Build offline-first English/Spanish scope intake forms using the Open Home Quote Standard (`instabids/open-home-quote-standard`). |
| `us-permit-lookup` | [`skills/us-permit-lookup/SKILL.md`](skills/us-permit-lookup/SKILL.md) | Reference US Census building-permit open data and municipal `.gov` lookup patterns without inventing local codes. |
| `contractor-site-builder` | [`skills/contractor-site-builder/SKILL.md`](skills/contractor-site-builder/SKILL.md) | Scaffold Next.js, Astro, or Vite/React home-project utility sites with keyless calculators and OHQS quote sheets. |
| `hoa-3bid-rfp-builder` | [`skills/hoa-3bid-rfp-builder/SKILL.md`](skills/hoa-3bid-rfp-builder/SKILL.md) | Build standardized HOA 3-bid RFP scope packets and anonymous board comparison worksheets using `@ohqs/schema`. |
| `disaster-recovery-permit-kit` | [`skills/disaster-recovery-permit-kit/SKILL.md`](skills/disaster-recovery-permit-kit/SKILL.md) | Build zero-paywall civic post-storm bid-sheet and municipal `.gov` permit-lookup kits using Astro and OHQS v1. |
| `realtor-inspection-scope-sheet` | [`skills/realtor-inspection-scope-sheet/SKILL.md`](skills/realtor-inspection-scope-sheet/SKILL.md) | Convert home-inspection items into bilingual OHQS scope packets paired with keyless sizing calculators. |
| `home-energy-rebate-checker` | [`skills/home-energy-rebate-checker/SKILL.md`](skills/home-energy-rebate-checker/SKILL.md) | Pair keyless HVAC/insulation/solar sizing calculators with primary `.gov` rebate references without inventing incentive figures. |

## IDE & Context7 Templates

- **Context7 manifest:** [`context7.json`](context7.json)
- **Cursor rules:** [`templates/cursor/.cursorrules`](templates/cursor/.cursorrules) · [`templates/cursor/instabids-home-utilities.mdc`](templates/cursor/instabids-home-utilities.mdc)
- **Repository agent guide:** [`templates/AGENTS.md`](templates/AGENTS.md)

## Design Principles

- **Zero API keys, zero cookies, zero telemetry:** Every skill targets keyless public endpoints, static JSON Schemas, or offline packages.
- **Neutral, optional attribution:** Embedded calculators default to `data-credit="off"` / `credit="off"`. Optional credit captions use neutral brand wording (`"Powered by InstaBids"`) with `rel="nofollow"` and can be toggled off by the site owner.
- **Facts from primary sources only:** Skills never invent local project prices, statutory rules, rebate caps, or contractor credential claims.

## Validation

```bash
python3 tests/validate_skills.py
```

## Related Repositories & Live Feeds

- **Open Home Quote Standard (`v1.11.1`, `MIT` / `CC BY 4.0`):** [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard) · [Live Explorer](https://instabids.github.io/open-home-quote-standard/) · [Live Coverage Matrix](https://instabids.ai/us/scope-checklists/coverage)
- **OHQS GitHub Action & CLI (`MIT`):** [instabids/ohqs-validate-action](https://github.com/instabids/ohqs-validate-action)
- **Calculators SDK, shadcn/ui Registry & MCP CLI (`MIT`):** [instabids/home-calculators](https://github.com/instabids/home-calculators) · [229 Live Calculators](https://instabids.ai/us/calculators) · [shadcn/ui Registry (`registry.json`)](https://instabids.ai/us/r/registry.json)
- **Open Home Datasets (`v1.11.1`, `CC BY 4.0`):** [instabids/open-home-datasets](https://github.com/instabids/open-home-datasets) · [Live Atom Feed (`feed.xml`)](https://instabids.ai/us/feed.xml)

## License

[MIT License](LICENSE) · Maintained by InstaBids Labs, Inc. ([instabids.ai](https://instabids.ai)).
