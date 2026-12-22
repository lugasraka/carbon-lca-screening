# Architecture

## Overall flow

```text
User uploads files / runs /lca-screen
                |
                v
        lca-orchestrator (primary; only agent talking to user)
                |
  Phase 0: lca-document-intake -> inputs/manifest.md + work/00_input_register.md
           orchestrator pre-fills work/00_project_brief.md
           user resolves gaps/conflicts and confirms the brief
                |
  Phase 1 (parallel): lca-boundary-inventory || lca-emission-factors
                |                                  |
      work/01_boundary_and_inventory.md  work/02_emission_factor_library.md
                |                                  |
                +----------------+-----------------+
                                 v
  Phase 2: lca-calculator -> work/03_calculations_and_results.md + work/model_inputs.json
                                 |
  Phase 3 (parallel): lca-scenario-analyst || lca-data-writer
                |                                  |
   work/04_scenarios_and_ranges.md     02_LCA_DATA_AND_PARAMETERS.md
   work/scenario_inputs.json           03_LCA_DATA_AND_PARAMETERS_BRIEF.md
                |                                  |
                +----------------+-----------------+
                                 v
  Phase 4 (parallel): lca-model-builder || lca-figure-builder || lca-report-writer
                |                          |                          |
        model/*.xlsx + scripts    figures/* + scripts    01_LCA_REPORT.md
        model_inputs.json         .drawio                04_PROJECT_RECAP...md
                                                          00_README.md
                |                          |                          |
                +--------------------------+--------------------------+
                                           v
  Phase 5: lca-qa-reviewer -> qa/QA_REVIEW.md
                | fail -> route issues back to responsible writer -> re-review
                | pass
                v
  FORMAT GATE: orchestrator asks Word / PDF / presentation / Markdown only
                | Word/PDF -> lca-document-exporter -> exports/docx, exports/pdf
                | Presentation -> lca-presentation-producer -> presentation/*.pptx + .pdf
                | Markdown only -> stop
```

## Interaction rules

1. Only the orchestrator talks to the user. Subagents return reports and open questions to the orchestrator.
2. Subagents run with fresh context; they receive their role prompt, the project brief path and the paths of artifacts to read.
3. One writer per file. No subagent edits another agent's file.
4. Parallel groups write to different files. Inputs are frozen at the start of each phase.
5. Artifacts are the handoff. The orchestrator passes paths, not long context.
6. QA is independent: `lca-qa-reviewer` reviews but does not fix; the orchestrator routes findings to the responsible writer.
7. No analysis before the user confirms `work/00_project_brief.md`.
8. No Word, PDF or presentation files before QA passes and the user selects those formats at the format gate.

## Agent roles

| Agent | Mode | Role | Primary output |
|---|---|---|---|
| `lca-orchestrator` | primary | Runs intake, writes brief, dispatches agents, enforces gates and QA loop | `work/00_project_brief.md`; coordination |
| `lca-document-intake` | subagent | Reads uploaded files, extracts facts with provenance, flags conflicts and gaps | `inputs/manifest.md`, `work/00_input_register.md` |
| `lca-boundary-inventory` | subagent | Functional unit, boundary, process flow, LCI inventory, open items | `work/01_boundary_and_inventory.md` |
| `lca-emission-factors` | subagent | Factor library with exact sources and evidence status | `work/02_emission_factor_library.md` |
| `lca-calculator` | subagent | Stage calculations, totals, roll-up, ranges, checks | `work/03_calculations_and_results.md`, `work/model_inputs.json` |
| `lca-scenario-analyst` | subagent | Baseline, downside, levers, range drivers | `work/04_scenarios_and_ranges.md`, `work/scenario_inputs.json` |
| `lca-data-writer` | subagent | Detailed data/parameters doc and standalone brief | `02_LCA_DATA_AND_PARAMETERS.md`, `03_LCA_DATA_AND_PARAMETERS_BRIEF.md` |
| `lca-model-builder` | subagent | Live Excel workbook, model inputs copy, build script | `model/*.xlsx`, `model/model_inputs.json`, `scripts/build_model.py` |
| `lca-figure-builder` | subagent | Figures, editable boundary diagram, figure scripts | `figures/*`, `scripts/make_figures.py`, `scripts/make_system_boundary.py` |
| `lca-report-writer` | subagent | Main report, recap/replication guide, run README | `01_LCA_REPORT.md`, `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md`, `00_README.md` |
| `lca-qa-reviewer` | subagent | Independent scientific and consistency QA | `qa/QA_REVIEW.md` |
| `lca-document-exporter` | optional subagent | Word/PDF exports of the five Markdown deliverables | `exports/docx/*`, `exports/pdf/*`, `scripts/export_documents.py`, `qa/EXPORT_CHECK.md` |
| `lca-presentation-producer` | optional subagent | PPTX + PDF deck via PPTAgent | `presentation/<slug>.pptx`, `.pdf`, `presentation/workspace/` |

## Artifact consumers

| Artifact | Producer | Consumers |
|---|---|---|
| `inputs/manifest.md`, `work/00_input_register.md` | `lca-document-intake` | orchestrator, boundary, factors |
| `work/00_project_brief.md` | `lca-orchestrator` | all subagents |
| `work/01_boundary_and_inventory.md` | `lca-boundary-inventory` | calculator, scenario analyst, data writer, report writer |
| `work/02_emission_factor_library.md` | `lca-emission-factors` | calculator, scenario analyst, data writer, report writer |
| `work/03_calculations_and_results.md` | `lca-calculator` | scenario analyst, data writer, report writer |
| `work/model_inputs.json` | `lca-calculator` | model builder, figure builder, QA |
| `work/04_scenarios_and_ranges.md` | `lca-scenario-analyst` | report writer, QA |
| `work/scenario_inputs.json` | `lca-scenario-analyst` | model builder, figure builder, QA |
| `02_LCA_DATA_AND_PARAMETERS.md`, `03_LCA_DATA_AND_PARAMETERS_BRIEF.md` | `lca-data-writer` | QA, document exporter, presentation producer |
| `model/*`, `figures/*`, `scripts/*` | model and figure builders | QA, report writer, presentation producer |
| `01_LCA_REPORT.md`, `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md`, `00_README.md` | `lca-report-writer` | QA, document exporter, presentation producer |
| `qa/QA_REVIEW.md` | `lca-qa-reviewer` | orchestrator; blocks format gate on fail |
| `exports/docx/*`, `exports/pdf/*` | `lca-document-exporter` | user |
| `presentation/*.pptx`, `presentation/*.pdf` | `lca-presentation-producer` | user |
