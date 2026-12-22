---
artifact: 03_calculations_and_results.md
project: wooden-toy-car
source: work/00_project_brief.md, work/01_boundary_and_inventory.md, work/02_emission_factor_library.md
status: draft
generated_by: lca-calculator
generated_at: 2026-12-22
---

# Calculations and results — wooden toy car

All results are per reference unit = 1 toy car (JSON field
`kg_per_module`; display label "toy car"). One total covers all included
stages A to E. Biogenic CO2 is memo M1, not part of the total.

## Fixed conversions

- Wood volume → mass: finished-car volumes (paper Table 1) × 0.38 kg/L
  (sugi average specific gravity; Assumption). Total finished wood
  2635.83 cm³ → 1.0016 kg.
- Transport: vehicle-km (paper) × shipped mass per car → tonne.km.
  Shipped product mass = wood 1.0016 + steel 0.1566 + packaging 0.2805
  = 1.4387 kg.
- DESNZ per-tonne material factors ÷ 1000 → per kg (in EF library).
- t/FU = kg/toy car × 1 / 1000. No area metric (no `area_m2`).

## Stage calculation tables

Formula per flow: activity value × factor value = kg CO2e/toy car,
rounded to 4dp; stage subtotal = sum of rounded flows.

### Stage A — Timber sourcing and lumber production

| Ref | Flow | Activity | × Factor | = kg CO2e/toy car | Status |
|---|---|---|---:|---:|---|
| A1 | Lumber in finished car | 0.386509 kg (1017.13 cm³ × 0.38 kg/L) | 0.26950416 kg/kg (EF5) | 0.1042 | Assumption |
| A2 | Small-diameter wood in finished car | 0.594624 kg (1564.80 cm³ × 0.38) | 0.26950416 (EF5) | 0.1603 | Assumption |
| A3 | Wooden round rod | 0.020482 kg (53.90 cm³ × 0.38) | 0.26950416 (EF5) | 0.0055 | Assumption |
| A4 | Diesel, forestry + lumber | 0.021 L | 3.28564 kg/L (EF2) | 0.0690 | Verified |
| A5 | Gasoline, forestry | 0.005 L | 2.94648 kg/L (EF3) | 0.0147 | Verified |
| A6 | Electricity, lumber production | 0.11 kWh | 0.423 kg/kWh (EF1) | 0.0465 | Verified |
| A7 | Log transport 10 km | 0.012470 t.km (1.2470 kg × 10 km) | 0.56610 kg/t.km (EF4) | 0.0071 | Assumption |
| A8 | Small-diameter wood transport 11 km | 0.009114 t.km | 0.56610 (EF4) | 0.0052 | Assumption |
| A9 | Lumber transport 16 km | 0.013966 t.km | 0.56610 (EF4) | 0.0079 | Assumption |
| | **Stage A subtotal** | | | **0.4204** | |

### Stage B — Toy manufacturing

| Ref | Flow | Activity | × Factor | = kg CO2e/toy car | Status |
|---|---|---|---:|---:|---|
| B1 | Electricity, manufacturing | 4.65 kWh | 0.423 kg/kWh (EF1) | 1.9670 | Verified |
| B2 | Steel bolts and nuts | 0.1566 kg | 1.55 kg/kg (EF6) | 0.2427 | Assumption |
| | **Stage B subtotal** | | | **2.2097** | |

### Stage C — Packaging

| Ref | Flow | Activity | × Factor | = kg CO2e/toy car | Status |
|---|---|---|---:|---:|---|
| C1 | Cardboard box | 0.26 kg | 1.19972542 kg/kg (EF7) | 0.3119 | Verified |
| C2 | Wrapping paper | 0.0195 kg | 1.3450779 kg/kg (EF8) | 0.0262 | Verified |
| C3 | Plastic film | 0.001 kg | 2.91650513 kg/kg (EF9) | 0.0029 | Verified |
| | **Stage C subtotal** | | | **0.3410** | |

### Stage D — Distribution to user

| Ref | Flow | Activity | × Factor | = kg CO2e/toy car | Status |
|---|---|---|---:|---:|---|
| D1 | Product transport, Tokyo 62 km | 0.089200 t.km (1.4387 kg × 62 km) | 0.56610 kg/t.km (EF4) | 0.0505 | Assumption |
| | **Stage D subtotal** | | | **0.0505** | |

### Stage E — End-of-life and residue treatment

| Ref | Flow | Activity | × Factor | = kg CO2e/toy car | Status |
|---|---|---|---:|---:|---|
| E1 | Biomass burning, non-CO2 | 9.502778 kWh (34.21 MJ / 3.6) | 0.0115 kg/kWh (EF13) | 0.1093 | Assumption |
| E2 | Residue transport | 0.004620 t.km | 0.56610 kg/t.km (EF4) | 0.0026 | Assumption |
| E3 | Gasoline, residue handling | 0.013 L | 2.94648 kg/L (EF3) | 0.0383 | Verified |
| E4 | Diesel, chip production | 0.0006 L | 3.28564 kg/L (EF2) | 0.0020 | Verified |
| E5 | Packaging incineration transport | 0.2805 kg | 0.00468568 kg/kg (EF15) | 0.0013 | Assumption |
| E6 | Steel to landfill | 0.1566 kg | 0.00126435 kg/kg (EF16) | 0.0002 | Verified |
| | **Stage E subtotal** | | | **0.1537** | |

Memo M1 (not in total): biogenic CO2 2.9326 kg per toy car from 1.7624 kg
of burned wood plus 0.2795 kg of packaging paper, using EF14.

## Totals and roll-up

| Metric | kg CO2e/toy car | t CO2e/FU |
|---|---:|---:|
| Total (A+B+C+D+E, all included stages) | 3.1753 | 0.0032 |

Stage shares of total: A 13.2%, B 69.6%, C 10.7%, D 1.6%, E 4.8%.
Manufacturing electricity alone (B1, 1.9670) is 61.9% of the total,
the single dominant flow, as anticipated in the brief.

## Low and high ranges (reconstructed, not source-reported)

Parameter substitutions applied to the central flows:

- **Low = 3.0781:** wood density 0.30 kg/L (published range low);
  truck factor at 100% laden 0.30551 kg CO2e/t.km (DESNZ direct+WTT);
  electricity and steel at central values.
- **High = 3.7291:** wood density 0.45 kg/L (published range high);
  electricity at lifecycle 0.48343 kg/kWh (EF12); steel at DESNZ
  steel-cans primary 2.86390131 kg/kg (EF11, proxy); truck central.

Drivers (also in `model_inputs.json`): density, electricity-factor
definition, truck laden assumption, steel proxy choice. Stage E flows stay
central except the density-scaled residue transport term. The range is
asymmetric (+0.55 / −0.10 around central) because the official
electricity coefficient is CO2-only and the density/truck low variants
move small flows.

## Rounding and checks

- Flow kg rounded to 4dp; stage subtotals are sums of rounded flows;
  totals are sums of stage subtotals (3.1753 exactly).
- Every flow recomputes as activity × factor within 0.0002 (Excel
  validation, phase 4); `tools/verify_run.py` re-checks all arithmetic.
- Stage t/FU values are subtotal/1000 (1 car per FU).

## Cross-check against the source paper (not a replication claim)

Paper climate headline: 0.45 kg CO2e/product/year × 7.29-year lifespan
= 3.2805 kg CO2e per car, gross of biogenic carbon, full cradle-to-grave
scope with Japanese IDEA-database factors and disposal/residue energy
credits. Our cradle-to-grave gross total of 3.1753 kg per toy car (official
and UK-proxy factors, substitution credits excluded, biogenic CO2 as memo
M1) is 3.2% below that derived figure, same order of magnitude, with the
remaining difference attributable to the excluded credits and factor
sources as documented. This is a sanity check only; no input was tuned
to match it.

## Handoff

- `Read:` brief, 01, 02; computed into work/model_inputs.json.
- `Key facts:` Total 3.1753 kg CO2e/toy car (all included stages A to E); B dominates (69.6%); reconstructed range 3.0781 to 3.7291; memo biogenic CO2 2.9326 kg not in total; JSON reconciles by construction and verifier.
- `Open questions:` Japan-specific freight/wood/waste factors; substitution credits (open items 1, 4).
- `Conflicts:` None. Paper cross-check difference explained, not hidden.
