# Phase 0 intake form and rules

The orchestrator runs this intake before any analysis. It accepts uploaded files, file paths, pasted text and command arguments. It must not start Phase 1 until the user confirms `work/00_project_brief.md`.

## Intake sequence

1. **Collect inputs:** ask the user to upload or point to any documents, data, notes or parameters they already have. Accept PDF, DOCX, XLSX, CSV, MD, TXT, images/scans and free text.
2. **Inventory inputs:** launch `lca-document-intake`; wait for `inputs/manifest.md` and `work/00_input_register.md`.
3. **Pre-fill:** fill `work/00_project_brief.md` from the input register; do not ask the user to repeat values already present and unambiguous.
4. **Ask only for gaps and conflicts:** use the question tool (or a clear prompt if the tool is unavailable). Group questions, state sensible defaults, and let the user accept defaults.
5. **Confirmation gate:** show a concise summary of scope, functional unit, boundary, key parameters, factor source hierarchy, scenario/uncertainty assumptions and output slug. Ask: "Proceed with these scope and assumptions?" Only an explicit yes starts Phase 1.

## Question bank

### Study frame (required)

- Project name, site/location, operator and country/region.
- Goal and intended use: internal screening, client decision support, external reporting.
- Functional unit and reference flow: functional unit description; area; structures; modules per structure; module mass; fired clay.
- System boundary: stages included and excluded; process flow; geography; reference year; data cut-off date; GWP horizon (default GWP100).
- Confidentiality and sharing restrictions.

### Source data

- Paths or uploads of LCI PDF, spreadsheets, notes, supplier EPDs, prior studies.
- Any existing calculations or factor lists.
- Data owner/contact for open questions.
- Whether uploaded files may be copied into `inputs/` or should be referenced in place.

### Parameters and assumptions

Ask for any of these not found unambiguously in the source:

- Module mass, dry clay per module, firing/drying mass loss, breakage allowance, carbonate content.
- Kiln fuel, firing energy per kg fired ware, electricity use, drying method, plaster and mold assumptions.
- Transport distances, modes, return factors, load factors.
- Installation days, crew size, boat fuel and site assumptions.
- Connector material quantities and factors (cement, rebar, other).
- Anything unknown is recorded as `Open`, `Assumption`, `Placeholder` or `Not traceable`; do not silently fill.

### Emission factors

- Preferred source hierarchy (default: supplier EPD > peer-reviewed literature > national/international databases > documented placeholder).
- Any supplied EPDs, factor files or preferred sources.
- Whether placeholder ranges are acceptable where no factor exists.
- Whether the user requires exact public source links.

### Scenarios and uncertainty (optional)

- Baseline definition.
- Downside assumptions and improvement levers.
- Low/high ranges or uncertainty drivers.
- If not supplied, the analyst proposes documented defaults and marks them for user confirmation.

### Outputs

- Language and audience.
- Output slug / run folder name (default from project name and date).
- Default outputs: five Markdown deliverables + live Excel model + figures + scripts.
- Word, PDF and presentation are not chosen here; ask them again at the format gate after QA.

## Handling uploaded documents

- The input register records every extracted fact with file, location, value, unit, status and note.
- If two sources conflict, list both values and ask the user which to use; never silently choose.
- If a document has versions/dates, prefer the latest confirmed version; mark older versions superseded.
- If a file cannot be read, say so and ask for another format or pasted text.
- Never invent data to complete a missing field.

## What the confirmed brief must contain

Use `templates/00_project_brief.template.md`. It records: project identity; goal/use; functional unit and reference flow; boundary and exclusions; geography/date/GWP; source files and confidentiality; confirmed parameters; factor source preferences; scenario/uncertainty assumptions; deliverables/output slug; open questions and explicit user confirmation.
