---
name: hoa-3bid-rfp-builder
description: Build standardized HOA and property-manager 3-bid RFP packets and blind contractor comparison worksheets using the Open Home Quote Standard (OHQS v1) bilingual scope schemas with zero telemetry.
license: MIT
metadata:
  author: InstaBids Labs, Inc.
  homepage: https://instabids.ai/us/property-managers
---

# HOA 3-Bid RFP & Maintenance Scope Builder

Use this skill when scaffolding a community-association RFP generator, board bid-comparison worksheet, or multi-bid property-management maintenance portal.

## Open Resources & Starter

- **MIT Starter Repo:** `https://github.com/instabids/hoa-3bid-portal-starter`
- **Live Static Demo:** `https://instabids.github.io/hoa-3bid-portal-starter/`
- **OHQS v1 Specification & Packages:** `https://github.com/instabids/open-home-quote-standard` (`@ohqs/schema`)
- **HOA 3-Bid RFP & Scope Comparison Kit:** `https://instabids.ai/us/tools/hoa-three-bid-rfp-and-scope-comparison-kit`
- **Property Manager Reference Hub:** `https://instabids.ai/us/property-managers`

## Implementation Pattern

1. **Standardize scope first:** Select the matching trade × job-mode pack from `@ohqs/schema` (`roof.replacement`, `exterior_painting.maintenance`, `landscaping.maintenance`, `lawn_mowing.maintenance`, `concrete.repair`, `fence.repair`, `gutter.replacement`, `swimming_pool.renovation`, `tree_service.maintenance`, `siding.repair`, or any of the 152 canonical packs).
2. **Preserve pre-selection anonymity:** Label proposals neutrally (`Bidder A`, `Bidder B`, `Bidder C`) during board scope review so decisions rest on written scope alignment before selecting a contractor.
3. **Export validated packets:** Include `rfp_reference`, `target_written_bids`, `schema_version`, `pack_id`, `pack_version`, `language`, and pruned `scope_answers` validated with `instabids/ohqs-validate-action@v1`.

## Guardrails

- **Zero invented pricing or fee promises:** Never prefill sample dollar totals or budget estimates.
- **Zero contractor credential gating:** Do not add license or insurance screening gates to the RFP flow.
- **Neutral template links:** Any link back to `instabids.ai` inside a distributable template must carry `rel="nofollow noopener noreferrer"`.
- **Zero PII in sample fixtures:** Keep resident, board member, and bidder contact details out of committed templates.
