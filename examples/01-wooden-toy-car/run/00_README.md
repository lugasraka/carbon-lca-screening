# Wooden toy car: screening LCA example

A public worked example for the carbon-lca-screening kit. Foreground data
for one wooden toy car are extracted (quantities only) from Yamane & Kayo
(2025), *Sustainability* 17(6):2351, DOI
https://doi.org/10.3390/su17062351 (CC BY 4.0). This is a screening
assessment. It is not a certified LCA or a manufacturer footprint.

## Headline result

- **3.1753 kg CO2e per toy car** (0.0032 t CO2e per functional unit)
- Reconstructed range: 3.0781 to 3.7291 kg CO2e per toy car
- Manufacturing electricity dominates: 1.9670 kg (61.9%)

The total covers all included stages, A to E, including end-of-life and
residue treatment. Substitution credits are excluded and documented in
`01_LCA_REPORT.md`. Biogenic CO2 (2.9326 kg) is a memo line in the JSON
inputs, not part of the total.

## Contents

| Path | What it is |
|---|---|
| `01_LCA_REPORT.md` | Main report |
| `02_LCA_DATA_AND_PARAMETERS.md` | Detailed data, factors, provenance |
| `03_LCA_DATA_AND_PARAMETERS_BRIEF.md` | Short brief |
| `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md` | Recap + how to replicate |
| `work/` | Brief, inventory, factor library, calculations, scenarios, JSON inputs |
| `model/` | Live Excel model and canonical JSON copies |
| `figures/` | Report figures and editable system-boundary diagram (.drawio) |
| `scripts/` | Rebuild scripts |
| `qa/QA_REVIEW.md` | Independent QA verdict |
| `exports/docx/`, `exports/pdf/` | Word and PDF versions of the five deliverables (format-gate addendum, see below) |
| `presentation/` | Presentation deck (PPTX + PDF) with trimmed PPTAgent workspace evidence |
| `qa/EXPORT_CHECK.md` | Export verification for the addendum formats |

## Rebuild

```bash
python scripts/build_model.py
python scripts/make_system_boundary.py
python scripts/make_figures.py
```

Requires `openpyxl` and `matplotlib` (see `scripts/requirements.txt`).
Verify a run with the kit verifier from a kit checkout:
`python3 tools/verify_run.py <run_dir>`.

> Format-gate addendum, 2026-12-22. After the original Markdown QA PASS,
> the optional formats were also produced for this public example. Word and
> PDF exports are in `exports/` and checked in `qa/EXPORT_CHECK.md`. The
> presentation deck is in `presentation/` (PPTAgent, `finalize: complete: true`).
> The report and figures were rebuilt later the same day (chart fixes and a
> layout rewrite). Headline numbers did not change, and `verify_run.py`
> passes on the current files. Regenerate the exports with
> `python scripts/export_documents.py --formats docx,pdf`. PDF export needs
> Chrome or Chromium.
