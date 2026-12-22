# Data and parameters: wooden toy car

Detailed provenance for every quantity in the model. Headline:
**3.1753 kg CO2e/toy car** (all included stages A to E, cradle-to-grave gross),
range 3.0781 to 3.7291. Biogenic CO2 of 2.9326 kg per toy car is reported as
memo item M1 in `model_inputs.json` and is not part of the total.

## Foreground inventory (per toy car)

All quantities come from the input pack, which cites Yamane & Kayo (2025),
DOI https://doi.org/10.3390/su17062351. Table 1 covers finished-car materials
and Table 2 covers process quantities. Stage tables are in
`work/01_boundary_and_inventory.md`.

Key modelling conversions (Assumptions):

- Finished wood volume 2635.83 cm³ × 0.38 kg/L = 1.0016 kg wood.
  Density: Japan Wood Products Export Association sugi page, dry
  specific gravity 0.38 average (range 0.30 to 0.45)
  (https://j-wood.org/en/tree-species/sugi).
- Transport distances from the paper are vehicle-km. Multiplying by the
  shipped mass per car converts them to tonne.km. Legs: logs 10 km,
  small-diameter wood 11 km, lumber 16 km, product 62 km. Shipped product
  mass is 1.4387 kg.
- Upstream log and lumber volumes serve only as transport-mass bases.
  Material flows use finished-car volumes. That avoids double-counting
  under a primary-production wood factor.

## Emission factors

| Ref | Parameter | Value | Unit | Exact source location | Evidence |
|---|---|---:|---|---|---|
| EF1 | Japan electricity, national-average substitute, CO2 only | 0.423 | kg CO2/kWh | MOE/METI coefficient list `r08_denki_coefficient_rev.pdf` p.16, 0.000423 t-CO2/kWh. https://policies.env.go.jp/earth/ghg-santeikohyo/files/calc/r08_denki_coefficient_rev.pdf | Verified |
| EF2 | Diesel mineral, Scope 1 + WTT (UK proxy) | 3.28564 | kg CO2e/L | DESNZ 2025 full set, Fuels diesel litres 2.66155 + WTT-fuels 0.62409. https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2025 | Verified |
| EF3 | Petrol mineral, Scope 1 + WTT (UK proxy) | 2.94648 | kg CO2e/L | DESNZ 2025, Fuels petrol litres 2.33984 + WTT 0.60664 | Verified |
| EF4 | Rigid HGV >3.5 to 7.5 t, 50% laden, direct + WTT (UK proxy) | 0.56610 | kg CO2e/t.km | DESNZ 2025, Freighting goods 0.45916 + WTT-delivery 0.10694 (tonne.km, 50% laden) | Verified |
| EF5 | Wood, primary production (UK proxy) | 0.26950416 | kg CO2e/kg | DESNZ 2025, Material use "Wood" (269.50416 kg/tonne) | Verified |
| EF6 | Steel section world average (ICE v3.0 as quoted) | 1.55 | kg CO2e/kg | Cambridge MEICON SI p.13 quoting ICE v3.0. https://api.repository.cam.ac.uk/server/api/core/bitstreams/c4925c11-cc5b-47be-92ed-44f1f04f2773/content | Published secondary |
| EF7 | Board/cardboard, primary (UK proxy) | 1.19972542 | kg CO2e/kg | DESNZ 2025, Material use board (1199.72542 kg/tonne) | Verified |
| EF8 | Paper, primary (UK proxy) | 1.3450779 | kg CO2e/kg | DESNZ 2025, Material use paper (1345.0779 kg/tonne) | Verified |
| EF9 | Plastic film, average primary (UK proxy) | 2.91650513 | kg CO2e/kg | DESNZ 2025, Material use plastic film (2916.50513 kg/tonne) | Verified |
| EF10 | Container ship average, direct + WTT (scenario only) | 0.01977 | kg CO2e/t.km | DESNZ 2025, Freighting goods 0.01612 + WTT 0.00365 | Verified |
| EF11 | Steel cans primary (range-high proxy only) | 2.86390131 | kg CO2e/kg | DESNZ 2025, Material use steel cans (2863.90131 kg/tonne) | Verified |
| EF12 | Japan electricity lifecycle 2024 (range-high only) | 0.48343 | kg CO2e/kWh | OWID grapher electricity-mix carbon_intensity, Japan 2024 = 483.43 g/kWh. https://ourworldindata.org/grapher/electricity-mix?metric=carbon_intensity&country=JPN | Verified |
| EF13 | Biomass combustion, non-CO2 (wood logs/chips, Scope 1) | 0.0115 | kg CO2e/kWh | DESNZ 2025, Bioenergy sheet: Wood logs kWh 0.0115 and Wood chips kWh 0.0115 | Verified |
| EF14 | Biogenic CO2 from wood combustion, memo only | 1.43623 | kg CO2/kg | DESNZ 2025, Outside of scopes sheet: Wood logs 1436.23 kg CO2 per tonne | Verified |
| EF15 | Paper/board incineration, transport to facility component | 0.00468568 | kg CO2e/kg | DESNZ 2025, Waste disposal sheet, Paper and board incineration column 4.68568 kg/tonne (transport only per sheet guidance) | Verified |
| EF16 | Metals landfill, gate to grave | 0.00126435 | kg CO2e/kg | DESNZ 2025, Waste disposal sheet, Construction Metals landfill column 1.26435 kg/tonne | Verified |

## Calculation table (kg CO2e/toy car)

| Ref | Flow | Activity × factor | Result | Status |
|---|---|---|---:|---|
| A1 | Lumber in car | 0.386509 kg × EF5 | 0.1042 | Assumption |
| A2 | Small-diameter wood | 0.594624 kg × EF5 | 0.1603 | Assumption |
| A3 | Round rod | 0.020482 kg × EF5 | 0.0055 | Assumption |
| A4 | Diesel forestry+lumber | 0.021 L × EF2 | 0.0690 | Verified |
| A5 | Gasoline forestry | 0.005 L × EF3 | 0.0147 | Verified |
| A6 | Electricity, lumber | 0.11 kWh × EF1 | 0.0465 | Verified |
| A7 to A9 | Inbound transport legs | 0.012470 / 0.009114 / 0.013966 t.km × EF4 | 0.0071 / 0.0052 / 0.0079 | Assumption |
| B1 | Electricity, manufacturing | 4.65 kWh × EF1 | 1.9670 | Verified |
| B2 | Steel bolts/nuts | 0.1566 kg × EF6 | 0.2427 | Assumption |
| C1 | Cardboard box | 0.26 kg × EF7 | 0.3119 | Verified |
| C2 | Wrapping paper | 0.0195 kg × EF8 | 0.0262 | Verified |
| C3 | Plastic film | 0.001 kg × EF9 | 0.0029 | Verified |
| D1 | Product transport 62 km | 0.089200 t.km × EF4 | 0.0505 | Assumption |
| E1 | Biomass burning, non-CO2 | 9.502778 kWh (34.21 MJ / 3.6) × EF13 | 0.1093 | Assumption |
| E2 | Residue transport | 0.004620 t.km × EF4 | 0.0026 | Assumption |
| E3 | Gasoline, residue handling | 0.013 L × EF3 | 0.0383 | Verified |
| E4 | Diesel, chip production | 0.0006 L × EF2 | 0.0020 | Verified |
| E5 | Packaging incineration transport | 0.2805 kg × EF15 | 0.0013 | Assumption |
| E6 | Steel to landfill | 0.1566 kg × EF16 | 0.0002 | Verified |

Stage subtotals: A 0.4204, B 2.2097, C 0.3410, D 0.0505, E 0.1537; total
**3.1753 kg CO2e/toy car**. Memo M1 (not in total): biogenic CO2 2.9326 kg
per toy car from 1.7624 kg of burned wood plus 0.2795 kg of packaging paper,
using EF14. Full arithmetic in
`work/03_calculations_and_results.md` and the Excel model.

## Ranges and scenarios

- Range (reconstructed): low 3.0781 (density 0.30, truck 100% laden
  0.30551), high 3.7291 (density 0.45, lifecycle electricity EF12,
  steel EF11). Stage E flows stay central except its density-scaled
  transport term. Drivers listed in `model_inputs.json`.
- Downside (long transport): 4.2889 (+35.1%). Levers (hypothetical
  Assumptions): efficient manufacturing 2.0543 (−35.3%); lightweight
  packaging 3.0127 (−5.1%, includes incineration transport saving);
  combined 1.8917 (−40.4%).

## Open items

1. Japan-specific freight/wood factors (UK proxies used). Status: Assumption.
2. Density conversion, with published range. Status: Assumption.
3. Steel fastener proxy (secondary ICE citation). Status: Assumption.
4. Substitution credits for kerosene replaced by firewood/chips (excluded from this gross total). Status: Open.
5. Paint 1.68 g, engine oil, and direct plastic-film incineration (documented exclusions). Status: Open.
