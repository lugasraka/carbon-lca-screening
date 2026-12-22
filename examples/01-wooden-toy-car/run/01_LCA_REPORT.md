# Screening carbon footprint of a wooden toy car

## Summary

One wooden toy car (29 × 15 × 15.5 cm, Tokyo-made cedar/cypress), including
packaging and delivery to the user in Tokyo, has a screening footprint of
**3.0216 kg CO2e per toy car** (0.0030 t CO2e per functional unit). The
reconstructed range runs from 2.9259 to 3.5749 kg CO2e per toy car.
Foreground quantities come from Yamane and Kayo (2025), DOI
https://doi.org/10.3390/su17062351 (CC BY 4.0). Electricity uses the official
Japanese coefficient. Wood, fuels, freight, and packaging materials use UK
DESNZ 2025 factors or an ICE value traced through a Cambridge publication.
Each proxy is labelled as an assumption in the data appendix
(`02_LCA_DATA_AND_PARAMETERS.md`).

This is a screening assessment for learning and replication. It is not a
certified product footprint. It makes no comparative claim against plastic
toys. The source paper makes that comparison itself. The cross-check section
below compares our result with the paper's headline without reproducing its claim.

## Goal, functional unit, and boundary

| Item | Definition |
|---|---|
| Functional unit | One wooden toy car, including packaging, delivered to the user in Tokyo |
| Reference flow | 1 toy car (GWP100) |
| Included | Timber sourcing and lumber production (Stage A), toy manufacturing (B), packaging production (C), distribution to the user (D) |
| Excluded | Residue management, product disposal and recycling, biogenic carbon, and the use phase, which needs no power. Oil paint (1.68 g) and engine oil are also excluded. The brief records both as documented exclusions because no traceable factor was chosen for them |

Screening and full totals are the same number in this run, 3.0216 kg CO2e per
toy car, because the confirmed scope is a single production boundary. The model
still reports the two totals separately. A future run that adds disposal
would need to keep them apart the same way.

![System boundary](figures/system_boundary_flow.png)

**Figure 1.** System boundary for the screening scope. Stages A to D are
included. The footer lists what sits outside the study. The editable version
is `figures/system_boundary_flow.drawio`.

## Results by stage

Table 1 gives the stage totals. Stage B, toy manufacturing, accounts for
2.2097 kg, or 73.1% of the total. Timber and lumber add 0.4204 kg (13.9%).
Packaging adds 0.3410 kg (11.3%), and distribution is small at 0.0505 kg (1.7%)
once transport is allocated per tonne.km using the shipped mass per car.

**Table 1.** Stage totals per toy car. Screening and full totals coincide in
this run (see Goal section).

| Stage | kg CO2e per toy car | Share of total |
|---|---:|---:|
| A Timber sourcing and lumber production | 0.4204 | 13.9% |
| B Toy manufacturing | 2.2097 | 73.1% |
| C Packaging | 0.3410 | 11.3% |
| D Distribution to user | 0.0505 | 1.7% |
| Total | 3.0216 | 100% |

Figure 2 ranks the stages by size. Manufacturing electricity is the reason
Stage B dominates. At 4.65 kWh per car and 0.423 kg CO2 per kWh, that one flow
contributes 1.9670 kg, or 65.1% of the whole footprint.

![Stage ranking](figures/stage_ranking.png)

**Figure 2.** Stage totals ranked largest first, with each stage's share of
the total. Chart labels are rounded to two decimals. Exact values are in
Table 1.

Figure 3 breaks each stage into its largest flows. The seven largest flows
reach 96.2% of the total. The top three, manufacturing electricity, the
cardboard box (0.3119 kg), and the steel bolts and nuts (0.2427 kg), sum to
83.5%. Cutting manufacturing electricity moves the total more than any other
single change available here. Transport is small in comparison. All four
transport legs together contribute about 0.07 kg once they are allocated per
tonne.km instead of per vehicle.

![Stacked inputs by stage](figures/stacked_inputs_by_stage.png)

**Figure 3.** Composition of each stage total. The seven largest flows across
the model are named in the legend. All remaining flows are grouped as
"Other flows" (0.1160 kg in total). Stage totals are labelled at the bar ends
and rounded to two decimals.

## Uncertainty

The reconstructed range runs from 2.9259 to 3.5749 kg CO2e per toy car, which
is about 3% below and 18% above the central value. Figure 4 shows the range
as a single bar because the screening and full ranges are identical in this
run. The public data behind that identity is simple: both scopes contain the
same four stages here.

Four parameter choices drive the range. Changing the electricity factor from
the official CO2-only coefficient (0.423 kg per kWh) to a lifecycle intensity
(0.48343 kg per kWh) adds about 0.29 kg on the high side. Replacing the steel
factor with the DESNZ steel-cans proxy adds about 0.21 kg. Wood density moves
the result by roughly +0.06 kg at the top of its published range (0.45 kg/L)
and −0.07 kg at the bottom (0.30 kg/L), against the central 0.38 kg/L. The
truck laden assumption lowers the result by about 0.03 kg at 100% laden
compared with the central 50% laden factor. The high end of the range is the
sum of the three upward moves. The low end combines the density and truck
moves. This is a reconstructed range built from documented alternatives, not a
range reported by the source paper.

![Hotspots and uncertainty](figures/hotspots_uncertainty.png)

**Figure 4.** Reconstructed low to high range. The bar spans the low and high
estimates and the dot marks the central estimate of 3.0216 kg per toy car
(labelled 3.02 kg). Screening and full ranges are identical in this run, so
they share one bar.

## Scenarios

Table 2 compares the baseline with a downside case and two improvement levers.
The downside uses the source paper's long-transport variant. It adds a
container-ship leg for imported logs (9,724 km) and replaces the 62 km Tokyo
delivery with a 1,135 km leg. That raises the result to 4.1352 kg, up 36.9%.
Even that extreme transport case stays below what efficient manufacturing
would save.

The levers are hypothetical. Cutting manufacturing electricity from 4.65 to
2.0 kWh per car gives 1.9006 kg, down 37.1%. Halving the cardboard box from
260 g to 125 g gives 2.8596 kg, down 5.4%. Combined, the two levers give
1.7386 kg, down 42.5%. None of these lever quantities is a measured result
from the paper's manufacturer. They show the size of each opportunity if the
change could be made.

**Table 2.** Scenario results per toy car. Percent changes are against the
baseline.

| Scenario | kg CO2e per toy car | Change vs baseline |
|---|---:|---:|
| Baseline (paper-based screening) | 3.0216 | baseline |
| Long-transport variant | 4.1352 | +36.9% |
| Efficient manufacturing electricity (lever) | 1.9006 | −37.1% |
| Lightweight packaging (lever) | 2.8596 | −5.4% |
| Combined levers | 1.7386 | −42.5% |

![Scenario stepdown](figures/scenario_stepdown.png)

**Figure 5.** Scenario results from Table 2. Labels show each result and its
percent change against the baseline. The downside is drawn in blue and the
levers in green. Chart labels are rounded to two decimals.

## Cross-check against the source paper

The paper reports 0.45 kg CO2e per product per year over a 7.29-year lifespan.
Multiplied out, that is a derived 3.2805 kg CO2e per car, gross of biogenic
carbon. The paper's scope runs from cradle to grave and its factors come from
the Japanese IDEA database. Our screening boundary ends at delivery and uses
the factor sources listed in Section 1. The 3.0216 kg result sits 7.9% below
the paper's derived figure. That gap fits the scope and factor differences.
I treat it as a sanity check on the order of magnitude. No input was adjusted
to move our result toward the paper's number.

## Limitations and open items

UK DESNZ factors stand in for Japanese freight, wood, board, paper, film, and
fuels. The IDEA intensities behind the paper's own result are not published
with values that we could trace, so those flows carry an Assumption status.

Wood volumes convert to mass at 0.38 kg/L. That is the average dry specific
gravity for sugi in the Japan Wood Products Export Association species data,
with a published range of 0.30 to 0.45 kg/L.

Steel fasteners use a structural-section steel factor from ICE, traced through
a Cambridge publication. A fastener-specific factor would be better evidence,
and we did not find a freely traceable one.

Disposal, residues, and biogenic carbon stay outside this screening. The paper
handles biogenic carbon separately. A future full-scope run would need to
model those flows before quoting a cradle-to-grave number.

## Reproducibility

The JSON inputs are `work/model_inputs.json` and
`work/scenario_inputs.json`. Rebuild the workbook and figures with the commands
in `00_README.md`, then verify the run with `tools/verify_run.py`. The Excel
model at `model/wooden-toy-car_carbon_model.xlsx` carries the same numbers as
live formulas. Its Summary check rows compare the formulas against the JSON
inputs and should read zero after calculation.
