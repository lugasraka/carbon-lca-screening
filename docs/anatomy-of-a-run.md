# Anatomy of a run

What a finished `carbon-lca-screening` run folder contains, artifact by
artifact — using the checked-in wooden toy car example
(`examples/01-wooden-toy-car/run/`) as the specimen. Read this alongside
the example if you're new to the kit.

## The one idea to hold onto

Numbers flow in one direction, through files, never through chat:

```text
your documents ─► inventory (01) ─┐
                                  ├─► calculations (03) ─► model_inputs.json ─┬─► Excel model
verified public factors (02) ─────┘        │                                  ├─► figures
                                           └─► scenarios (04) ─► scenario_inputs.json
                                                                               └─► report + briefs
QA review reads everything and can send any artifact back to its writer.
```

Every value carries provenance (source, exact location, status), and
unknowns stay visibly `Open`/`Assumption`/`Placeholder` — the workflow
never invents a number to fill a gap.

## Artifact by artifact

| Artifact | Written by | What to look for |
|---|---|---|
| `inputs/manifest.md` | document-intake | What you gave the workflow, and where it came from |
| `work/00_input_register.md` | document-intake | Provenance register: every input, its location, its status |
| `work/00_project_brief.md` | orchestrator, **confirmed by you** | Scope, functional unit, boundary, exclusions — Phase 1 cannot start until you confirm this |
| `work/01_boundary_and_inventory.md` | boundary-inventory | Stage-by-stage activity data with source locations; no emission totals yet |
| `work/02_emission_factor_library.md` | emission-factors | Every factor with exact source location (sheet/row, page/table); proxies labelled, never hidden |
| `work/03_calculations_and_results.md` | calculator | Flow-by-flow arithmetic that reconciles to `model_inputs.json` |
| `work/model_inputs.json` | calculator | The deterministic core: stages, flows, totals, ranges — Excel and figures are generated from this, never the reverse |
| `work/04_scenarios_and_ranges.md` + `scenario_inputs.json` | scenario-analyst | Downside, improvement levers, combined target — hypotheticals labelled as such |
| `02_LCA_DATA_AND_PARAMETERS.md` + brief | data-writer | The auditable data appendix (and its short form) |
| `model/<slug>_carbon_model.xlsx` | model-builder | Live formulas: Summary checks against the JSON should read zero |
| `figures/*.png` + `.drawio` | figure-builder | Stage ranking, stacked inputs, uncertainty range, scenarios, editable boundary diagram |
| `01_LCA_REPORT.md`, `04_…_REPLICATION_GUIDE.md`, `00_README.md` | report-writer | The story, the recap, and the run map you are reading now |
| `qa/QA_REVIEW.md` | qa-reviewer (independent) | PASS/FAIL with evidence; FAIL sends artifacts back to their writers |
| `exports/`, `presentation/` *(optional)* | exporter / presentation producer | Only after QA PASS **and** your explicit format-gate selection; checked in `qa/EXPORT_CHECK.md` |

## Three things to check first in any run

1. **The brief** — does the confirmed scope match what you think you're
   getting? Exclusions are listed there, not buried.
2. **The factor library** — pick the largest factor and trace it to its
   exact location. If proxies were used (different geography, product
   form), they are labelled `Assumption` — decide if that's acceptable.
3. **The Excel Summary checks** — they compare the workbook's live
   formulas against `model_inputs.json`. Non-zero means the model and
   the JSON have drifted.

Then run the kit verifier for the mechanical pass:
`python3 tools/verify_run.py <run_dir>` re-checks arithmetic, totals,
scenario percentages, Excel formulas, figure links and placeholder
tokens without any LLM involved.

## One total, all included stages

A run reports one total over its included stages. By default that means
every life cycle stage, from raw materials to end of life. Anything left
out is named in the brief's excluded list with its reason, and the
boundary diagram shows it in the footer rather than dropping it silently.
The toy-car example now models end of life as Stage E, with biogenic CO2
reported as a separate memo line instead of being folded into the total.
