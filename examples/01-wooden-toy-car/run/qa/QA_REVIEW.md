---
artifact: QA_REVIEW.md
project: wooden-toy-car
source: work/00_project_brief.md, work/01_boundary_and_inventory.md, work/02_emission_factor_library.md, work/03_calculations_and_results.md, work/04_scenarios_and_ranges.md, model/wooden-toy-car_carbon_model.xlsx, figures/, scripts/, 01_LCA_REPORT.md, 02_LCA_DATA_AND_PARAMETERS.md, 03_LCA_DATA_AND_PARAMETERS_BRIEF.md, 04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md
status: final
generated_by: lca-qa-reviewer
generated_at: 2026-12-22
---

# QA review — wooden toy car

> Numeric reconciliation note, 2026-12-22 (Option B): stale pre-v0.2.0 values
> in the checks below were reconciled to `model/model_inputs.json` and
> `model/scenario_inputs.json`, Excel check values were read from a
> LibreOffice recalculation of `model/wooden-toy-car_carbon_model.xlsx`, and
> the run was re-checked with `tools/verify_run.py` (PASS, 0 issues,
> 0 warnings). This note updates numbers only. It is not a replacement
> independent review.

## Verdict

**PASS** (after one fix cycle, documented below). The format gate may open
on this basis; Word/PDF/presentation remain off unless the user selects
them.

## Checks performed

### Numbers and arithmetic — PASS

- Independent recomputation of every flow from `model_inputs.json`
  (activity × factor, stage sums, total,
  t/car roll-ups, shares): all reconcile. Total 3.1753 kg CO2e/toy car,
  stage subtotals A 0.4204 / B 2.2097 / C 0.3410 / D 0.0505 / E 0.1537.
- Ranges recomputed from the documented parameter substitutions:
  low 3.0781, high 3.7291; low ≤ central ≤ high holds.
- Scenarios recomputed: downside 4.2889 (+35.1%), L1 2.0543 (−35.3%),
  L2 3.0127 (−5.1%), combined 1.8917 (−40.4%); percentages match JSON.
- `tools/verify_run.py` on this run: **PASS, 0 issues, 0 warnings**
  (JSON structure/drift between model/ and work/ copies, arithmetic,
  factor-library vs flow values, scenario percentages, headline presence
  in the report, Excel sheets/formulas, figure files and Markdown image
  links, placeholder-token scan).
- Both JSON inputs validate against `tools/schemas/*.schema.json`.

### Sources and provenance — PASS with flagged proxies

- Every central factor EF1–EF9 plus EF13, EF15, and EF16 has an exact
  published location (official MOE coefficient list p.16; DESNZ 2025
  full-set sheet/row values read directly from the spreadsheet, including
  Bioenergy and Waste disposal sheets for Stage E; steel via Cambridge SI
  quoting ICE v3.0). EF14 is a memo-only biogenic CO2 factor.
- Geography/product proxies (UK→Japan freight/wood/materials, section
  steel→fasteners, truck class mapping, sugi density) are labelled
  `Assumption` at flow level and carried as open items — not hidden.
- Foreground quantities trace to the input pack tables citing Yamane &
  Kayo (2025) Tables 1–2; no paper prose or figures were copied.
- Cross-check vs the paper (≈3.28 kg/car derived gross) is presented as
  sanity check with scope/factor differences explained; no input was
  tuned to match it.

### Excel model — PASS

- Sheets: Guide, Summary, Stage A–E, Functional unit, Emission factors,
  Hotspots, Scenarios, Open items — all present.
- Stage sheets carry live `ROUND(D*G,4)` flow formulas and SUM subtotals;
  Summary B5 sums the included stage subtotals (A to E); unit labels read
  "kg CO2e/toy car" (parameterised label works); check rows B13:B14 are
  formulas against `model_inputs.json` (the per-m2 check is skipped
  because the run defines no area).
- LibreOffice headless recalculation of a copy: cached Summary values
  B5 = 3.1753, B6 = 0.0032, B7 = n/a text (no area_m2), and both check
  rows B13:B14 = 0; no error cells.
  The checked-in workbook itself is the un-baked script output
  (`fullCalcOnLoad`), consistent with rebuild-by-script.

### Figures — PASS after fix cycle

- First render FAILED visual inspection: long stage names/descriptions
  overflowed the system-boundary and brief-flow boxes, the excluded-items
  footer ran off-canvas, and range-chart low labels clipped.
- Fix (in the kit script templates, then copied into this run):
  manual text wrapping for stage names/descriptions/extras/footer and
  padded range axes. Re-rendered figures were inspected visually:
  all labels inside boxes, footer wrapped to two lines, range labels
  readable. Bar values match JSON (stage ranking, scenarios, ranges).
- `system_boundary_flow.drawio` parses as XML (verifier).

### Documents — PASS

- Five deliverables present; headline 3.1753 appears consistently in
  JSON, Markdown, Excel-check formulas and figures.
- No unresolved `TODO`/`TBD`/`[insert]`/`{{...}}` tokens (verifier scan).
- Screening assessment labelling is explicit; no comparative claim
  against plastic toys is made by this run.

## Residual risks (accepted, documented in the run)

1. UK factors proxy for Japanese freight/wood/materials (open item 1).
2. Official electricity coefficient is CO2-only; lifecycle alternative
   bounds it in the range (open via EF12).
3. Steel fastener factor is a secondary-citation proxy.
4. Stage E is gross: substitution credits are excluded and biogenic CO2
   is memo-only (M1); results must not be quoted as net cradle-to-grave numbers.

## Handoff

- `Read:` all work artifacts, deliverables, model (incl. LibreOffice recalc), figures (visual), scripts.
- `Key facts:` Numerically reconciled end to end; one figure-render fix cycle completed and re-verified; proxies/open items explicit.
- `Open questions:` Japan-specific freight/wood/waste factors; substitution credits (open item 4).
- `Conflicts:` None outstanding.

## Addendum, 2026-12-22 (post-QA rebuilds)

After this review, the run's figures and report were rebuilt during the
hardening and v0.1.1 passes: chart scripts fixed (stacked grouping and
legend, sorted ranking, deduplicated ranges, scenario percent labels,
boundary wrapping), the report rewritten with numbered figures and
captions, and the Markdown deliverables humanized. The presentation deck
was rebuilt (v2, then v3 for the all-stages total, native charts) and the
Word/PDF exports regenerated; see `qa/EXPORT_CHECK.md`.

In v0.2.0 the JSON inputs changed deliberately: schema v2 (one total),
Stage E modelled, and the total moved to 3.1753 kg CO2e per toy car.
Stale figures from the original review were reconciled under the dated
note at the top of this file, with `tools/verify_run.py` passing on the
current files. Figures and prose were re-inspected visually after each
regeneration.
