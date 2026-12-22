# Screening carbon footprint of a wooden toy car

## Summary

One wooden toy car (29 × 15 × 15.5 cm, Tokyo-made cedar/cypress), including
packaging and delivery to the user in Tokyo, has a screening footprint of
**3.0216 kg CO2e/toy car** (0.0030 t CO2e/FU), with a reconstructed range
of 2.9259–3.5749 kg CO2e/toy car. Foreground data come from Yamane & Kayo
(2025) (DOI https://doi.org/10.3390/su17062351, CC BY 4.0); factors are
official Japanese (electricity) and UK DESNZ 2025 / ICE-via-Cambridge
(labelled proxies) values traced in `02_LCA_DATA_AND_PARAMETERS.md`.

This is a screening assessment for learning and replication. It is not a
certified product footprint and makes no comparative claim against plastic
toys (the source paper's comparison is its own finding, cross-checked
below — not reproduced as our result).

![System boundary](figures/system_boundary_flow.png)

## Goal, functional unit and boundary

- **Functional unit:** one wooden toy car incl. packaging, delivered in Tokyo.
- **Reference flow:** 1 toy car. GWP100.
- **Included:** timber sourcing and lumber production (A), toy manufacturing
  (B), packaging production (C), distribution to user (D).
- **Excluded (documented):** residue management, product disposal/recycling,
  biogenic carbon, use phase (none required), oil paint (1.68 g) and engine
  oil (documented de-minimis exclusions).

Screening and full totals are identical (3.0216 kg CO2e/toy car) because
the confirmed scope is a single production boundary; the two totals are
still reported separately in the model and must not be mixed with any
future disposal-inclusive scope.

## Results by stage

| Stage | kg CO2e/toy car | Share |
|---|---:|---:|
| A Timber sourcing and lumber production | 0.4204 | 13.9% |
| B Toy manufacturing | 2.2097 | 73.1% |
| C Packaging | 0.3410 | 11.3% |
| D Distribution to user | 0.0505 | 1.7% |
| **Total** | **3.0216** | **100%** |

![Stage ranking](figures/stage_ranking.png)

![Stacked inputs by stage](figures/stacked_inputs_by_stage.png)

The hotspot is unambiguous: **manufacturing electricity** (4.65 kWh/car ×
0.423 kg CO2/kWh = 1.9670 kg) is 65.1% of the footprint. Next are steel
bolts/nuts (0.2427 kg) and the cardboard box (0.3119 kg). Transport,
despite four legs, is small once allocation is done correctly in
tonne.km (0.0706 kg combined inbound + distribution).

![Hotspots and uncertainty](figures/hotspots_uncertainty.png)

## Uncertainty

Reconstructed range 2.9259–3.5749 kg CO2e/toy car (−3% / +18%). The
upward side is driven by the electricity-factor definition (official
CO2-only coefficient 0.423 vs lifecycle 0.48343 kg/kWh) and the steel
proxy; the downward side by wood density (0.30 vs 0.38 kg/L) and truck
laden assumptions. It is a documented parameter range, not a
source-reported range from the paper.

## Scenarios

- **Long-transport downside:** importing logs by container ship and
  delivering the car 1135 km (the paper's long-transport variant) raises
  the result to 4.1352 kg CO2e/toy car (+36.9%). Even extreme transport
  does not overtake manufacturing electricity in the baseline.
- **Efficient manufacturing (lever, hypothetical):** halving-plus
  manufacturing electricity to 2.0 kWh/car gives 1.9006 (−37.1%).
- **Lightweight packaging (lever, hypothetical):** halving the cardboard
  box gives 2.8596 (−5.4%).
- **Combined levers:** 1.7386 kg CO2e/toy car (−42.5%).

![Scenario stepdown](figures/scenario_stepdown.png)

## Cross-check against the source paper

The paper reports 0.45 kg CO2e per product per year over a 7.29-year
lifespan, i.e. a derived 3.2805 kg CO2e per car gross of biogenic carbon
under its full cradle-to-grave scope and Japanese IDEA-database factors.
Our production-screening 3.0216 kg/toy car sits 7.9% below that derived
figure. The gap is attributable to scope (no disposal/residue credits)
and factor sources, and is a sanity check only — no input was tuned to
match the paper.

## Limitations and open items

- UK DESNZ proxies are used for freight, wood, board/paper/film and
  fuels (Scope 1 + WTT); Japan-specific IDEA intensities used by the
  paper are not freely published with values. Flagged as Assumption.
- Wood volume→mass uses sugi density 0.38 kg/L (range 0.30–0.45).
- Steel fasteners use an ICE structural-section factor traced through a
  Cambridge publication (secondary).
- Disposal, residues and biogenic carbon remain open for a future
  full-scope run; the paper treats biogenic carbon separately and this
  screening neither credits nor debits it.

## Reproducibility

Inputs: `work/model_inputs.json`, `work/scenario_inputs.json`. Rebuild
the workbook and figures with the commands in `00_README.md`; verify with
`tools/verify_run.py`. The live Excel model
(`model/wooden-toy-car_carbon_model.xlsx`) contains the same numbers as
formulas — Summary check rows should read zero.
