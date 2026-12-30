---
name: ohqs-quote-form
description: Build bilingual (English and Spanish) residential project scope intake forms using the Open Home Quote Standard (OHQS v1) Draft 2020-12 JSON Schema, 175 trade x job-mode packs, and conditional question branching without network calls or vendor lock-in.
license: MIT
metadata:
  author: InstaBids Labs, Inc.
  homepage: https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder
---

# Open Home Quote Standard (OHQS) Form Builder

Use this skill when building a homeowner scope checklist, printable bid sheet, or structured quote intake form in JavaScript, TypeScript, or Python.

## Canonical Specification & Artifacts

- **Repository & RFC 0001:** `https://github.com/instabids/open-home-quote-standard` (`v1.21.2`: 175 adaptive forms with `complexity_tier` & `permit_relevance`, 173 live 5-module trade packs, 77 flagship municipal permit overlays across 45 states + DC / 63 cities, plus MIT zero-dep CRM import/export adapters & `ohqs-crm` CLI for Jobber, Housecall Pro, ServiceTitan, Buildertrend, Contractor Foreman, Roofr & QuickBooks)
- **Live Scope Checklists Hub & Coverage Matrix:** `https://instabids.ai/us/scope-checklists` · `https://instabids.ai/us/scope-checklists/coverage`
- **Live Reference Implementations:** `https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder` · `https://instabids.ai/us/tools/contractor-written-scope-and-change-order-builder`
- **Hosted Public Feed & Atom Updates:** `https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder/data.json` · `https://instabids.ai/us/feed.xml`
- **Packages:** `@ohqs/schema` (Node ESM/CJS + TypeScript types) and `ohqs-schema` (Python 3.9+)

## Core Data Model (RFC 0001)

- Every pack is uniquely identified by `(pack_id, pack_version)` where `pack_id` ends in one of five canonical lowercase job modes: `.repair`, `.replacement`, `.installation`, `.renovation`, `.maintenance`.
- Every prompt provides paired English (`en`) and Spanish (`es`) text for `label`, `ask`, and choice `options`.
- Every answer supports an explicit unknown path (`unsure_ok: true` — render `"Not sure"` / `"No estoy seguro"`).
- Conditional questions declare `when: { question, any_of }` referencing a strictly earlier question in the same form.

## JavaScript / TypeScript Pattern

```ts
import { getForm, listForms, visibleQuestions } from "@ohqs/schema";

const catalog = listForms(); // 175 forms in v1.21.2 snapshot
const form = getForm("water_heater.repair");

const activeQuestions = visibleQuestions("water_heater.repair", {
  repair_symptom: "Fuga de agua",
});
```

## Python Pattern

```python
from ohqs_schema import get_form, list_forms, visible_questions

catalog = list_forms()
form = get_form("roof.replacement")
active = visible_questions("water_heater.repair", {"repair_symptom": "Leaking water"})
```

## Implementation Rules

1. **Validate Draft 2020-12 + relational checks:** Validate closed form records against `form.v1.schema.json` with `format: date` enabled, enforce strictly ascending `order`, unique `id` per form, and strictly earlier `when.question` parents.
2. **Whole-word conditional matching:** Normalize choice and open-text values to lowercase Unicode word tokens before matching `when.any_of` so substrings (such as `"bleak"` for `"leak"`) never trigger conditional questions.
3. **Prune stale hidden answers:** When an earlier answer changes and hides a follow-up question, drop the hidden answer before exporting or printing the scope sheet.
4. **Match hosted revisions before linking:** The hosted `data.json` feed has its own release cadence. Compare both `pack_id` and `pack_version` before linking a hosted form; otherwise keep the form local.
5. **Scope only — zero PII or prices & honest source labels:** OHQS exchanges structured U.S. residential project scope only. Keep personal contact details out of fixtures, never invent price estimates or contractor credential claims, and label captured public-record citations honestly as `Source Captured • SHA-256` (never implying official verification).
6. **CRM & Webhook Interop (`@ohqs/schema/adapters` & `ohqs_schema.adapters`):** Use `exportToCrmCsv` / `export_to_crm_csv`, `buildWebhookPayload` / `build_webhook_payload`, `importFromCrmCsv` / `import_from_crm_csv`, or the `ohqs-crm` CLI to map `included | excluded | optional` scope lines into Jobber, Housecall Pro, ServiceTitan, Buildertrend, Contractor Foreman, Roofr, or QuickBooks with blank contractor-owned price fields, validating webhook payloads against `crm-webhook.v1.schema.json`.

## Interoperability Notice

Third-party product names (Jobber, Housecall Pro, ServiceTitan, Buildertrend, Contractor Foreman, Roofr, QuickBooks, Zapier, Make, n8n) are trademarks of their respective owners and are referenced solely to document open CSV/JSON column mappings for U.S. residential project scope interoperability. InstaBids Labs, Inc. is not affiliated with, endorsed by, or sponsored by any listed vendor.
