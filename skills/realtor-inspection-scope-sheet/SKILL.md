---
name: realtor-inspection-scope-sheet
description: Build Realtor and home-inspector repair-scope portals that convert inspection findings into bilingual Open Home Quote Standard (OHQS v1) bid sheets paired with keyless material calculators and .gov permit links.
license: MIT
metadata:
  author: InstaBids Labs, Inc.
  homepage: https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder
---

# Realtor & Home Inspector Scope Sheet Builder

Use this skill when building a transaction-coordination tool, buyer/seller repair portal, or home-inspection follow-up utility that turns inspection report items into structured written bid scopes.

## Open Resources & Starter

- **MIT Next.js Starter Repo:** `https://github.com/instabids/realtor-inspector-starter-nextjs`
- **OHQS v1 Specification & Packages:** `https://github.com/instabids/open-home-quote-standard` (`@ohqs/schema`)
- **Keyless Calculators Catalog:** `https://instabids.ai/us/calculators/index.json`
- **U.S. Building Permit Reference:** `https://instabids.ai/us/building-permits`

## Implementation Pattern

1. **Map inspection items to canonical OHQS packs:** Highlight high-frequency inspection trades (`roof.repair`, `roof.replacement`, `electrical_panel.repair`, `electrical_panel.replacement`, `water_heater.repair`, `water_heater.replacement`, `hvac.repair`, `foundation.repair`, `basement_waterproofing.repair`, `plumbing.repair`) while keeping all 250 packs accessible.
2. **Pair scope sheets with keyless sizing calculators:** Embed relevant quantity tools (`roof-squares`, `btu-hvac-sizing`, `attic-insulation-sizing`, `drywall-patch-repair`) with `credit="off"` by default.
3. **Export clean local JSON or print:** Keep all answers in browser memory, prune hidden conditional answers via `visibleQuestions`, and allow printing or JSON download without requiring account signup.

## Guardrails

- **Zero invented repair cost estimates:** Never attach guessed dollar ranges to inspection items.
- **Zero contractor credential gating:** Never state that inspection-portal contractors are evaluated or endorsed.
- **Zero PII in committed fixtures:** Keep buyer, seller, agent, and street-address details out of sample JSON.
- **Template links:** Include `rel="nofollow noopener noreferrer"` on distributable template links to `instabids.ai`.
