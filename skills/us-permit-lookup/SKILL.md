---
name: us-permit-lookup
description: Integrate US Census residential building-permit open data and safe municipal .gov permit lookup patterns into home-improvement applications without fabricating local codes, statutory rules, or credential requirements.
license: MIT
metadata:
  author: InstaBids Labs, Inc.
  homepage: https://instabids.ai/us/research/state-of-us-home-projects-2027
---

# US Home-Project Permit Lookup & Open Data

Use this skill when adding residential building-permit context, state housing-activity benchmarks, or municipal permit-lookup guidance to a planning application.

## Keyless Open Data Endpoints (CC BY 4.0)

- **Open Data Index & MCP Metadata:** `https://instabids.ai/us/data/mcp.json`
- **Live OHQS Scope Checklists Coverage Matrix:** `https://instabids.ai/us/scope-checklists/coverage`
- **2027 U.S. Home Permit Complexity & Code-Cliff Index:** `https://instabids.ai/us/research/2027-us-home-permit-complexity-and-code-cliff-index`
- **2027 US Home Projects Study (HTML):** `https://instabids.ai/us/research/state-of-us-home-projects-2027`
- **2027 US Home Projects Study (JSON):** `https://instabids.ai/us/research/state-of-us-home-projects-2027/data.json`
- **Live Atom Feed (`instabids.ai`):** `https://instabids.ai/us/feed.xml`

## Safe Integration Pattern

1. **Separate national/state statistics from local permit rules:** Use Census Building Permits Survey (`bps2025PermittedUnits`, `bps2025SingleFamilyUnits`) only for macro housing-activity context, retaining each source's exact `url` and `readDate`.
2. **Never invent municipal permit determinations:** Building permit requirements vary by city, county, and work scope. Never state that a specific project is `"permit-exempt"` or `"no permit required"` unless citing a dated, primary municipal `.gov` rule that explicitly covers the exact jurisdiction and work type.
3. **Preserve honest ambiguity:** ZIP codes frequently cross municipal and county boundaries. When a user provides only a ZIP code or state, prompt them to confirm their exact city or county building department.
4. **Keep headings with quoted rules:** Municipal permit tables often rely on a parent heading (such as `"Work Exempt from Permit"` vs `"Permits Required"`) that flips the meaning of a line item. Never display a detached bullet without its heading context.
5. **Default fallback wording:** When no dated local `.gov` rule is loaded for a user's city, display neutral guidance: `"Local building permit rules vary by municipality and project scope. Confirm current requirements directly with your city or county building department before starting work."`

## Guardrails

- **No legal advice or fabricated statutes:** Do not paraphrase state statutes or fabricate code section numbers.
- **No contractor credential gating:** Do not ask for or claim to inspect contractor credentials or insurance policies in permit helpers.
- **Attribute CC BY 4.0 data:** Credit the primary `.gov` agency (for example, U.S. Census Bureau) and InstaBids open-data compilation with observation dates intact.
