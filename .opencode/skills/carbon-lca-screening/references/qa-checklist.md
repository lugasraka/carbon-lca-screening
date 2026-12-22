# QA checklist and verdict rules

`lca-qa-reviewer` writes `qa/QA_REVIEW.md` using `templates/QA_REVIEW.template.md`. It does not edit deliverables. It returns a verdict to the orchestrator.

## Checks

### Scope and boundary
- Functional unit and reference flow match the confirmed project brief in every output.
- Boundary stages and exclusions are stated and consistent.
- No use-phase, offset or uptake claims are mixed into construction emissions unless in the brief.

### Numbers and units
- All units are stated and consistent (kg CO2e per reference unit — using the project's `reference_unit_label`, default "module" — t CO2e/functional unit, kg CO2e/m2 only where an area is defined).
- Every stage total equals the sum of its flows.
- Screening and full-solution totals are separate and not mixed.
- Low/high ranges are arithmetically consistent with the stated inputs.
- Rounding is consistent across Markdown, JSON, Excel and figures.
- Headline numbers are identical in all final Markdown files.

### Sources and traceability
- Every emission factor has value, unit, source and exact location, or is marked `Placeholder`, `Not traceable` or `Needs reconciliation`.
- No invented citations, URLs or dataset IDs.
- Discrepancies between source and public data are disclosed, not hidden.
- Placeholders and open items remain visible.

### Cross-document consistency
- Report, data file, brief and recap guide agree on scope, numbers, assumptions and caveats.
- Brief is standalone: no references to local Markdown or Excel files unless the user requested cross-links.
- No unresolved `TODO`, `TBD`, `[insert]` or `{{placeholder}}` text.

### Figures and links
- Every Markdown image link resolves to an existing non-empty file.
- Figure captions and numbers match `model_inputs.json` / `scenario_inputs.json`.
- System boundary diagram matches stages and exclusions in the brief.

### Excel model
- Required sheets exist (Summary, Hotspots, Scenarios, Guide, Functional unit, Emission factors, stages, Open items).
- Key totals in Summary match Markdown.
- Formulas are present in stage/subtotal/total cells; no `#REF!`, `#VALUE!`, `#NAME?`, `#DIV/0!` or missing cached values.
- Check rows equal zero; scenario values match `scenario_inputs.json`.
- Editable input cells are visibly distinguishable and open items are listed.

### Scripts and reproducibility
- `scripts/build_model.py`, `scripts/make_figures.py`, `scripts/make_system_boundary.py` exist, compile and run from the run folder using the JSON inputs.
- Rerunning the model/figure scripts reproduces the delivered outputs or values.
- `scripts/requirements.txt` exists and includes required packages.
- `00_README.md` regeneration commands use the actual script names.

### Format exports (only after format gate)
- `exports/docx/*.docx` open, contain headings/tables/figures and preserve numbers.
- `exports/pdf/*.pdf` have non-zero pages and render figures.
- `qa/EXPORT_CHECK.md` exists and lists files checked.

## Verdict

- `PASS` only when all critical checks pass. Warnings may remain if clearly listed.
- `FAIL` if any critical check fails. List each issue with: ID, severity, file, location, problem, responsible agent.
- The orchestrator routes FAIL issues to the responsible writer; after fixes, QA is repeated. Do not open the format gate until PASS.
