# {{PROJECT_NAME}} — LCA screening results

**Reading guide and folder index | {{DATE}} | {{CONFIDENTIALITY}}**

This folder contains a screening carbon-footprint LCA for **{{PROJECT_NAME}}**. The assessment is cradle-to-site over the stages listed below and is based on the source life cycle inventory dated {{INVENTORY_DATE}}. It is a screening estimate, not a certified or third-party-verified LCA.

## Start here

1. **Read the report:** `01_LCA_REPORT.md`
2. **Check the data and calculations:** `02_LCA_DATA_AND_PARAMETERS.md` and `03_LCA_DATA_AND_PARAMETERS_BRIEF.md`
3. **Reproduce or extend:** `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md`, `model/`, `figures/` and `scripts/`
4. **Review the QA:** `qa/QA_REVIEW.md`

## Folder map

| Folder / file | What is inside |
|---|---|
| `01_LCA_REPORT.md` | Plain-language methodology, results, hotspots, scenarios and next steps |
| `02_LCA_DATA_AND_PARAMETERS.md` | Data-collection checklist, emission-factor library with exact sources, calculation walkthrough |
| `03_LCA_DATA_AND_PARAMETERS_BRIEF.md` | Short standalone brief |
| `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md` | Recap, inputs needed, scenarios, open items, caveats and draft email |
| `model/` | Live Excel model and `model_inputs.json` |
| `figures/` | Figures and editable system boundary diagram |
| `scripts/` | Reproducible model, figure and export scripts |
| `work/` | Intermediate analysis artifacts |
| `qa/` | QA review and export checks |
| `exports/` | Optional Word/PDF exports, only if selected |
| `presentation/` | Optional presentation, only if selected |

## Key results at a glance

{{KEY_RESULTS}}

## How to regenerate

Run from the run folder:

```bash
{{REGENERATION_COMMANDS}}
```

## Confidentiality

{{CONFIDENTIALITY_NOTE}}
