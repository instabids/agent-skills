---
name: home-energy-rebate-checker
description: Integrate keyless residential energy-upgrade sizing calculators (HVAC BTU, attic insulation, solar PV) and primary .gov energy-rebate reference directories into home-electrification tools without inventing incentive amounts or tax advice.
license: MIT
metadata:
  author: InstaBids Labs, Inc.
  homepage: https://instabids.ai/us/rebates
---

# Home Energy Upgrade Sizing & Rebate Reference

Use this skill when building a residential heat-pump, insulation, weatherization, EV charger, or solar planning utility that pairs engineering sizing calculators with primary `.gov` incentive lookup links.

## Keyless Public Endpoints

- **U.S. Home Energy Rebates Directory:** `https://instabids.ai/us/rebates`
- **Live Energy Sizing Calculators (`index.json`):**
  - `btu-hvac-sizing` (`https://instabids.ai/us/calculators/btu-hvac-sizing`)
  - `attic-insulation-sizing` (`https://instabids.ai/us/calculators/attic-insulation-sizing`)
  - `crawlspace-insulation-sizing` (`https://instabids.ai/us/calculators/crawlspace-insulation-sizing`)
  - `spray-foam-insulation` (`https://instabids.ai/us/calculators/spray-foam-insulation`)
  - `solar-sizing` (`https://instabids.ai/us/calculators/solar-sizing`)
  - `solar-battery-sizing` (`https://instabids.ai/us/calculators/solar-battery-sizing`)
- **Matching OHQS v1 Scope Packs (`@ohqs/schema`):** `hvac.replacement`, `insulation.installation`, `insulation.replacement`, `ev_charger.installation`, `residential_solar.installation`, `water_heater.replacement`.

## Implementation Pattern

1. **Separate physical sizing from financial eligibility:** Run material/capacity calculations using keyless widgets (`data-credit="off"` / `credit="off"` default) and capture project scope cleanly with `@ohqs/schema`.
2. **Link primary `.gov` incentive programs with dates:** State energy offices, utility programs, and federal tax credits change frequently. Always link directly to official `.gov` program pages or `https://instabids.ai/us/rebates` with observation dates intact rather than hardcoding static dollar cap tables in application code.
3. **Display neutral eligibility notice:** Inform users that rebate availability, income thresholds, and tax-credit rules depend on current state/federal agency rules and utility program capacity; confirm directly with the administering agency or a qualified tax advisor.

## Guardrails

- **Zero invented rebate dollar figures or savings percentages:** Never state fixed utility bill savings or hardcoded cash-back amounts.
- **Zero tax or legal advice:** Do not paraphrase tax statutes or assert eligibility without primary dated `.gov` program records.
- **Zero contractor credential claims:** Keep equipment sizing and scope collection separate from contractor selection.
- **Attribution hygiene:** Default embeds to `credit="off"`; any optional credit caption uses neutral `"Powered by InstaBids"` with `rel="nofollow noopener noreferrer"`.
