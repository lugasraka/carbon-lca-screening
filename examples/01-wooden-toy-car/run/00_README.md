# Wooden toy car — screening LCA example

A public worked example for the carbon-lca-screening kit. Foreground data
for one wooden toy car are extracted (quantities only) from Yamane & Kayo
(2025), *Sustainability* 17(6):2351, DOI
https://doi.org/10.3390/su17062351 (CC BY 4.0). This is a **screening**
assessment, not a certified LCA and not a manufacturer footprint.

## Headline result

- **3.0216 kg CO2e per toy car** (0.0030 t CO2e per functional unit)
- Reconstructed range: 2.9259–3.5749 kg CO2e/toy car
- Dominant flow: manufacturing electricity (1.9670 kg, 65.1%)

Screening and full totals coincide here because the confirmed boundary is
a single production scope (disposal and biogenic carbon excluded and
documented — see `01_LCA_REPORT.md`).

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

## Rebuild

```bash
python scripts/build_model.py
python scripts/make_system_boundary.py
python scripts/make_figures.py
```

Requires `openpyxl` and `matplotlib` (see `scripts/requirements.txt`).
Verify a run with the kit verifier: `python3 tools/verify_run.py <run_dir>`
(from a kit checkout with the verifier available).
