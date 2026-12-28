---
name: home-project-calculators
description: Integrate keyless residential home-improvement calculators (paint, concrete, roof squares, HVAC BTU, gravel, decking, insulation, and 190+ more) into HTML, React, Next.js, or Astro apps using InstaBids public widgets or @instabids/home-calculators with zero API keys and zero telemetry.
license: MIT
metadata:
  author: InstaBids Labs, Inc.
  homepage: https://instabids.ai/us/calculators
---

# Home Project Calculators Integration

Use this skill when a user wants to add a residential construction, remodeling, or material-sizing calculator to a web page or application without running custom calculation backends or requiring API keys.

## Live Public Discovery Endpoints

- **Calculator catalog JSON (221 live tools across 11 category sub-hubs):** `https://instabids.ai/us/calculators/index.json`
- **shadcn/ui Registry (11 installable items):** `https://instabids.ai/us/r/registry.json` (`npx shadcn@latest add https://instabids.ai/us/r/concrete-calculator.json`)
- **Universal embed loader:** `https://instabids.ai/us/embed/w.js`
- **Directory:** `https://instabids.ai/us/calculators`
- **npm SDK (MIT):** `@instabids/home-calculators` (`https://github.com/instabids/home-calculators`)

Always look up the exact `slug` from `index.json` rather than guessing slug names. Examples of live slugs include `paint`, `concrete`, `roof-squares`, `btu-hvac-sizing`, `gravel`, `drywall`, `fence-materials`, `deck-boards`, and `attic-insulation-sizing`.

## Option 1: Zero-Dependency HTML Embed

Place a single script tag wherever the widget should mount. Keep `data-credit="off"` by default so attribution stays strictly opt-in:

```html
<script
  async
  src="https://instabids.ai/us/embed/w.js"
  data-widget="concrete"
  data-credit="off"
></script>
```

Or render a direct sandboxed iframe:

```html
<iframe
  src="https://instabids.ai/us/embed/calculators/btu-hvac-sizing"
  title="BTU / HVAC Sizing Calculator"
  width="100%"
  height="760"
  loading="lazy"
  sandbox="allow-scripts allow-forms allow-popups allow-popups-to-escape-sandbox allow-downloads"
  referrerpolicy="no-referrer-when-downgrade"
  style="border:1px solid #cbd5e1;border-radius:12px;"
></iframe>
```

## Option 2: React / Next.js SDK

```tsx
import { InstaBidsCalculator } from "@instabids/home-calculators/react";

export function ProjectSizingWidget() {
  return (
    <InstaBidsCalculator
      slug="roof-squares"
      credit="off"
      maxWidth={720}
    />
  );
}
```

## Guardrails

1. **No guessed prices:** Calculators output material quantities, areas, volumes, or engineering sizing values based on published formulas and standards. Never invent or hardcode contractor price quotes next to calculator outputs.
2. **Attribution hygiene:** Default to `data-credit="off"` / `credit="off"`. If the site owner opts into visible attribution, render neutral text (`"Powered by InstaBids"`) with `rel="nofollow"` and keep it removable.
3. **Zero PII or tracking:** Do not inject cookies, analytics beacons, or hidden contact forms into calculator embeds.
4. **Separate catalog counts:** The live website index (`index.json`) and any pinned npm SDK version may differ in total count; read the count from the artifact you actually use.
