# AGENTS.md — Home-Project Utility Template

This project uses open, keyless residential construction utilities:

- **Scope Forms (OHQS v1):** `@ohqs/schema` / `ohqs-schema` (`https://github.com/instabids/open-home-quote-standard`) for offline bilingual (`en`/`es`) project scope checklists.
- **Material & Sizing Calculators:** `@instabids/home-calculators` or `https://instabids.ai/us/embed/w.js` with live slugs from `https://instabids.ai/us/calculators/index.json`.

## Coding Conventions
1. Keep calculator embeds keyless, cookie-free, and default `credit="off"` (`data-credit="off"`).
2. Validate OHQS forms against Draft 2020-12 JSON Schema (`form.v1.schema.json`) and resolve conditional branching with `visibleQuestions`.
3. Never invent project prices, permit exemptions, contractor credential claims, or synthetic customer testimonials.
4. Never commit real homeowner names, emails, phone numbers, or addresses into fixtures or tests.
