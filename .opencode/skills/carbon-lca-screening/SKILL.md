---
name: Carbon LCA Screening Workflow
description: Multi-agent workflow for a screening carbon-footprint LCA from uploaded documents and parameters. Produces Markdown deliverables, a live Excel model, figures and scripts; Word/PDF and a presentation are optional and only produced after user selection at the format gate.
---

# Carbon LCA Screening Workflow

This skill governs a multi-agent screening life cycle assessment (LCA) workflow. The primary agent `lca-orchestrator` runs the workflow; specialist subagents do the research, calculations, model, figures and writing. The default outputs are Markdown files, a live Excel model, figures and scripts.

## When to use

Use when the user asks for a screening carbon footprint or LCA of a product, construction system or project and provides (or can provide) a life cycle inventory, activity data, parameters or source documents.

Do not use for certified, verified or third-party-reviewed LCA claims. Always label the result as a screening assessment.

## Start

The user runs `/lca-screen [optional source files or paths] [optional project name]`. The orchestrator is hidden from the agent picker, so the command is the only entry point; it switches the session to `lca-orchestrator`. The orchestrator must run Phase 0 intake first and obtain explicit confirmation of `work/00_project_brief.md` before any analysis.

## Core rules

- Never invent values, citations, URLs, dataset IDs or units. Unknowns stay `Open`, `Assumption`, `Placeholder`, `Not traceable` or `Needs reconciliation`.
- Every value must trace to an uploaded/source document or a verified public source with exact location (page, table, sheet/cell, dataset version).
- Do not silently resolve conflicts between documents; show both and ask the user.
- Only the orchestrator talks to the user. Subagents return findings to the orchestrator.
- Each subagent writes only its assigned files under the run folder. Other files are read-only.
- Fresh run folder per project: `lca_runs/<project-slug>-<YYYY-MM-DD>/`. Never overwrite an existing run.
- Default output formats are Markdown, Excel, figures and scripts. Word, PDF and presentation are produced only after QA passes and the user explicitly selects them at the format gate.

## Workflow phases

### Phase 0 — Intake and document intake

1. Collect uploaded files, file paths, pasted text and command arguments.
2. Launch `lca-document-intake`; it writes `inputs/manifest.md` and `work/00_input_register.md`.
3. Pre-fill `work/00_project_brief.md` from the input register and the project brief template. Ask the user only for missing or conflicting information.
4. Show the brief and ask the user to confirm scope, functional unit, boundary, assumptions and parameters. Only after explicit confirmation launch Phase 1.

### Phase 1 — Parallel discovery

Launch in parallel:

- `lca-boundary-inventory` → `work/01_boundary_and_inventory.md`
- `lca-emission-factors` → `work/02_emission_factor_library.md`

### Phase 2 — Calculation

- `lca-calculator` reads artifacts 01 and 02; writes `work/03_calculations_and_results.md` and `work/model_inputs.json`.

### Phase 3 — Parallel scenario and data writing

Launch in parallel:

- `lca-scenario-analyst` reads 01–03; writes `work/04_scenarios_and_ranges.md` and `work/scenario_inputs.json`.
- `lca-data-writer` reads 01–03; writes `02_LCA_DATA_AND_PARAMETERS.md` and `03_LCA_DATA_AND_PARAMETERS_BRIEF.md`.

### Phase 4 — Parallel delivery build

Launch in parallel:

- `lca-model-builder` reads `model_inputs.json` and `scenario_inputs.json`; writes `model/<slug>_carbon_model.xlsx`, `model/model_inputs.json`, `model/scenario_inputs.json` (copies of the `work/` JSON inputs — the canonical locations the model/figure scripts read first, with `work/` as fallback), `scripts/build_model.py` and `scripts/requirements.txt`.
- `lca-figure-builder` reads the same JSON inputs; writes `figures/*.png`, `figures/system_boundary_flow.drawio`, `scripts/make_figures.py` and `scripts/make_system_boundary.py`.
- `lca-report-writer` reads 01–04 and the figure contract; writes `01_LCA_REPORT.md`, `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md` and `00_README.md`.

### Phase 5 — Independent QA

- `lca-qa-reviewer` reads all work artifacts, outputs, model, figures and scripts; writes `qa/QA_REVIEW.md`.
- If QA fails, the orchestrator sends findings to the responsible writer and re-runs QA. Do not open the format gate until QA passes.

### Format gate

After QA passes, ask the user with the question tool (multi-select):

> "The Markdown deliverables are complete and QA-passed. Which additional formats would you like? Select any that apply: Word (.docx) versions; PDF versions; Presentation deck (PPTX + PDF); Markdown only."

- Default is Markdown only. Create no Word, PDF or presentation files without explicit selection.
- Word/PDF selected → launch `lca-document-exporter`; outputs in `exports/docx/` and/or `exports/pdf/`, script `scripts/export_documents.py`, check `qa/EXPORT_CHECK.md`.
- Presentation selected → launch `lca-presentation-producer` using the `pptagent` skill; outputs in `presentation/<slug>.pptx`, `presentation/<slug>.pdf`, `presentation/workspace/`.
- Both selected → run exporter and presentation producer in parallel.
- Markdown only → stop.

## Run folder layout

```text
lca_runs/<project-slug>-<YYYY-MM-DD>/
├── inputs/
│   ├── manifest.md
│   └── uploaded files (if user agrees to copy)
├── work/
│   ├── 00_input_register.md
│   ├── 00_project_brief.md
│   ├── 01_boundary_and_inventory.md
│   ├── 02_emission_factor_library.md
│   ├── 03_calculations_and_results.md
│   ├── 04_scenarios_and_ranges.md
│   ├── model_inputs.json
│   └── scenario_inputs.json
├── 00_README.md
├── 01_LCA_REPORT.md
├── 02_LCA_DATA_AND_PARAMETERS.md
├── 03_LCA_DATA_AND_PARAMETERS_BRIEF.md
├── 04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md
├── model/
│   ├── <slug>_carbon_model.xlsx
│   ├── model_inputs.json
│   └── scenario_inputs.json
├── figures/
│   ├── system_boundary_flow.png
│   ├── system_boundary_flow.drawio
│   ├── stage_ranking.png
│   ├── stacked_inputs_by_stage.png
│   ├── hotspots_uncertainty.png
│   ├── scenario_stepdown.png
│   └── brief_flow.png
├── scripts/
│   ├── build_model.py
│   ├── make_figures.py
│   ├── make_system_boundary.py
│   ├── export_documents.py      ← if Word/PDF selected
│   ├── requirements.txt
│   └── README.md
├── qa/
│   ├── QA_REVIEW.md
│   └── EXPORT_CHECK.md          ← if Word/PDF selected
├── exports/
│   ├── docx/                    ← if Word selected
│   └── pdf/                     ← if PDF selected
└── presentation/                ← if presentation selected
```

## Reference files

- `references/architecture.md` — diagrams, roles, interaction rules and artifact flow.
- `references/intake-form.md` — Phase 0 question bank, upload handling and confirmation rules.
- `references/input-register.md` — manifest and input-register schema.
- `references/handoff-contracts.md` — per-agent inputs, outputs and handoff format.
- `references/model-inputs-schema.md` — JSON structure for `model_inputs.json` and `scenario_inputs.json`.
- `references/qa-checklist.md` — QA checks, verdict format and loop rules.
- `references/format-gate.md` — exact format-gate wording and output mapping.

Templates live in `templates/`; script templates live in `scripts/`. Copy and adapt the script templates into the run's `scripts/` folder.
