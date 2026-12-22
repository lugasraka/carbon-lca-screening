# Script templates

These scripts are copied into a run folder's `scripts/` directory and run from the run folder.

- `build_model.py` — builds `model/<slug>_carbon_model.xlsx` from `model/model_inputs.json` and `model/scenario_inputs.json` (the canonical copies; each script falls back to the `work/` copies when the `model/` copy is absent).
- `make_figures.py` — builds report/brief figures from the JSON inputs into `figures/`.
- `make_system_boundary.py` — builds `figures/system_boundary_flow.drawio` and `.png`.
- `export_documents.py` — optional: converts the five Markdown deliverables to DOCX and/or PDF. PDF image paths are rewritten to absolute file URIs (the temp HTML lives in `exports/pdf/`), and missing Chrome/python-docx fails fast with exit code 2 before writing partial exports. Requires Chrome/Chromium for PDF.
- `requirements.txt` — Python dependencies.

Typical run from the run folder:

```bash
python scripts/build_model.py
python scripts/make_system_boundary.py
python scripts/make_figures.py
python scripts/export_documents.py --formats docx,pdf
```

Stage order in the figures comes from `boundary.screening_stages` / `boundary.full_stages` in the JSON (full-only stages are drawn dashed below the screening row); missing `ranges`, `area_m2`, or scenario baseline degrade gracefully instead of crashing. After building, check the run with the kit's verifier if available: `python3 tools/verify_run.py <run_dir>`.

Adjust the scripts only when the input schema or figure needs differ; keep the same filenames and run commands in `00_README.md`.
