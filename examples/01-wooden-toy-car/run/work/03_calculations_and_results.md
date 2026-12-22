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
`kg_per_module`; display label "toy car"). Screening and full totals are
identical in this example because the confirmed boundary has a single
production scope (disposal/biogenic excluded); they are still reported
separately and never mixed.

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

## Totals and roll-up

| Metric | kg CO2e/toy car | t CO2e/FU |
|---|---:|---:|
| Screening total (A+B+C+D) | 3.0216 | 0.0030 |
| Full total (A+B+C+D; same scope, see above) | 3.0216 | 0.0030 |

Stage shares of total: A 13.9%, B 73.1%, C 11.3%, D 1.7%.
Manufacturing electricity alone (B1, 1.9670) is 65.1% of the total —
the single dominant flow, as anticipated in the brief.

## Low and high ranges (reconstructed, not source-reported)

Parameter substitutions applied to the central flows:

- **Low = 2.9259:** wood density 0.30 kg/L (published range low);
  truck factor at 100% laden 0.30551 kg CO2e/t.km (DESNZ direct+WTT);
  electricity and steel at central values.
- **High = 3.5749:** wood density 0.45 kg/L (published range high);
  electricity at lifecycle 0.48343 kg/kWh (EF12); steel at DESNZ
  steel-cans primary 2.86390131 kg/kg (EF11, proxy); truck central.

Drivers (also in `model_inputs.json`): density, electricity-factor
definition, truck laden assumption, steel proxy choice. The range is
asymmetric (+0.55 / −0.10 around central) because the official
electricity coefficient is CO2-only and the density/truck low variants
move small flows.

## Rounding and checks

- Flow kg rounded to 4dp; stage subtotals are sums of rounded flows;
  totals are sums of stage subtotals (3.0216 exactly).
- Every flow recomputes as activity × factor within 0.0002 (Excel
  validation, phase 4); `tools/verify_run.py` re-checks all arithmetic.
- Stage t/FU values are subtotal/1000 (1 car per FU).

## Cross-check against the source paper (not a replication claim)

Paper climate headline: 0.45 kg CO2e/product/year × 7.29-year lifespan
= 3.2805 kg CO2e per car, gross of biogenic carbon, full cradle-to-grave
scope with Japanese IDEA-database factors and disposal/residue energy
credits. Our screening result 3.0216 kg/toy car (production scope,
official/UK-proxy factors, no disposal/biogenic terms) is 7.9% below
that derived figure — same order of magnitude, differences attributable
to scope and factor sources as documented. This is a sanity check only;
no input was tuned to match it.

## Handoff

- `Read:` brief, 01, 02; computed into work/model_inputs.json.
- `Key facts:` Total 3.0216 kg CO2e/toy car (screening = full); B dominates (73.1%); reconstructed range 2.9259–3.5749; JSON reconciles by construction and verifier.
- `Open questions:` Japan-specific freight/wood factors; disposal/biogenic scope (open items 1, 4).
- `Conflicts:` None. Paper cross-check difference explained, not hidden.
