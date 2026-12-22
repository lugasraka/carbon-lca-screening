# Handoff contracts

## Common rules

- Run folder root: `<RUN_DIR>`; all paths below are relative to it.
- Every subagent reads `<RUN_DIR>/work/00_project_brief.md` first (except `lca-document-intake`, which reads the raw inputs).
- Every work artifact starts with this front matter:

```yaml
---
artifact: <file name>
project: <slug>
source: <source paths>
status: draft
generated_by: <agent id>
generated_at: <YYYY-MM-DD>
---
```

- Every work artifact ends with a `## Handoff` section containing:
  - `Read:` files actually read;
  - `Key facts:` 3–8 bullet facts the next agent needs;
  - `Open questions:` unresolved items;
  - `Conflicts:` any conflicts found.
- Subagents write only their assigned files. Never edit another agent's file.
- No invented values, citations, URLs or dataset IDs. Mark unknowns explicitly.

## File ownership

| Agent | Writes | Reads |
|---|---|---|
| `lca-orchestrator` | `work/00_project_brief.md`, run-folder scaffolding | all |
| `lca-document-intake` | `inputs/manifest.md`, `work/00_input_register.md` | uploaded files / paths |
| `lca-boundary-inventory` | `work/01_boundary_and_inventory.md` | brief, input register, source files |
| `lca-emission-factors` | `work/02_emission_factor_library.md` | brief, input register, source files, public sources |
| `lca-calculator` | `work/03_calculations_and_results.md`, `work/model_inputs.json` | brief, 01, 02 |
| `lca-scenario-analyst` | `work/04_scenarios_and_ranges.md`, `work/scenario_inputs.json` | brief, 01, 02, 03 |
| `lca-data-writer` | `02_LCA_DATA_AND_PARAMETERS.md`, `03_LCA_DATA_AND_PARAMETERS_BRIEF.md` | brief, 01, 02, 03 |
| `lca-model-builder` | `model/<slug>_carbon_model.xlsx`, `model/model_inputs.json`, `model/scenario_inputs.json`, `scripts/build_model.py`, `scripts/requirements.txt`, `scripts/README.md` | brief, 03, 04, JSON inputs, script templates |
| `lca-figure-builder` | `figures/*`, `scripts/make_figures.py`, `scripts/make_system_boundary.py` | brief, 03, 04, JSON inputs, script templates |
| `lca-report-writer` | `01_LCA_REPORT.md`, `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md`, `00_README.md` | brief, 01–04, figure contract |
| `lca-qa-reviewer` | `qa/QA_REVIEW.md` | all work artifacts, outputs, model, figures, scripts |
| `lca-document-exporter` | `exports/docx/*`, `exports/pdf/*`, `scripts/export_documents.py`, `qa/EXPORT_CHECK.md` | five Markdown deliverables, figures |
| `lca-presentation-producer` | `presentation/<slug>.pptx`, `.pdf`, `presentation/workspace/` | five Markdown deliverables, figures, model inputs |

## Required sections by artifact

### `work/00_project_brief.md`
Project identity; goal and intended use; functional unit and reference flow; system boundary and exclusions; geography, reference year, data cut-off, GWP; source files and confidentiality; confirmed parameters; factor source hierarchy; scenario/uncertainty assumptions; outputs and output slug; open questions; user confirmation line.

### `work/01_boundary_and_inventory.md`
Study frame; functional unit/reference flow; process flow and system boundary; inventory by stage (A–E) with quantities, units, source location and status; open items and decisions; assumptions; handoff. Do not compute final emission totals.

### `work/02_emission_factor_library.md`
Published factors; fuel selectors/switches; placeholders and ranges; source verification notes; handoff. Every factor has ref, parameter, value, unit, exact source and location, hyperlink if available, evidence status.

### `work/03_calculations_and_results.md`
Fixed conversions; stage calculation tables with formulas; stage subtotals; total over included stages; roll-up by stage; low/high ranges; rounding and check results; handoff. Must reconcile to `work/model_inputs.json`.

### `work/04_scenarios_and_ranges.md`
Baseline; downside; levers; scenario results; parameter-change matrix; range drivers; caveats; handoff. Must reconcile to `work/scenario_inputs.json`.

### Final outputs
Use the templates in `templates/`. Final outputs must not contain unresolved placeholders such as `TODO`, `TBD`, `[insert]` or `{{...}}`. Mark data gaps explicitly as open items instead.
