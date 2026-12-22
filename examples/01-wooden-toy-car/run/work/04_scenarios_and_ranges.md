---
artifact: 04_scenarios_and_ranges.md
project: wooden-toy-car
source: work/01_boundary_and_inventory.md, work/02_emission_factor_library.md, work/03_calculations_and_results.md, work/model_inputs.json
status: draft
generated_by: lca-scenario-analyst
generated_at: 2026-12-22
---

# Scenarios and ranges — wooden toy car

Baseline (`S0b`): paper-based result, 3.1753 kg CO2e/toy car
(0.0032 t/FU), scope = all included stages A to E (cradle-to-grave gross;
substitution credits excluded, biogenic CO2 memo only). All scenario values reconcile to
`work/scenario_inputs.json`.

## Downside — long-transport variant (paper Table 2)

Parameter changes vs baseline:

| Parameter | Baseline | Scenario |
|---|---|---|
| Log supply | Domestic logs; local truck legs (10/11/16 km) | Imported logs by container ship, Los Angeles → Tokyo, 9724 km (added leg on log mass 1.2470 kg → 12.126 t.km × EF10) |
| Product distribution | 62 km within Tokyo | 1135 km Tokyo → Hokkaidō use site (paper long-transport distance; replaces the 62 km leg on shipped mass 1.4387 kg) |

Result: **4.2889 kg CO2e/toy car (+35.1%)**. Simplification documented:
other local legs are unchanged rather than re-modelled for an import
supply chain; no disposal switch (paper's incineration variant) is
modelled, so Stage E stays at its central gross value (documented simplification).

## Improvement levers (hypothetical — Assumptions, not measured)

| ID | Lever | Change | Result kg CO2e/toy car | Δ vs baseline |
|---|---|---|---:|---:|
| L1 | Efficient manufacturing electricity | 4.65 to 2.0 kWh/car | 2.0543 | −35.3% |
| L2 | Lightweight packaging | Cardboard 260 to 125 g/car, incl. incineration transport | 3.0127 | −5.1% |

L1 targets the documented hotspot (manufacturing electricity, 65.1% of
baseline). Both lever quantities are scenario assumptions chosen to
illustrate magnitudes; neither is claimed as achievable for the paper's
manufacturer without further evidence.

## Combined improvement target

L1 + L2 combined: **1.8917 kg CO2e/toy car (−40.4%)**.

## Parameter-change matrix

| Parameter | Baseline | Downside S- | L1 | L2 |
|---|---|---|---|---|
| Log transport | truck 10 km leg | + ship 9724 km | — | — |
| Product transport | 62 km | 1135 km | — | — |
| Manufacturing electricity | 4.65 kWh | — | 2.0 kWh | — |
| Cardboard box | 260 g | — | — | 125 g |

## Range drivers (from calculation artifact)

Reconstructed range 3.0781 to 3.7291 kg CO2e per toy car: wood density
0.30–0.45 kg/L, electricity official-CO2-only vs lifecycle definition,
truck laden factor, steel proxy (ICE section vs DESNZ steel cans).
Ranges and scenarios answer different questions: ranges bound the
baseline against documented parameter alternatives; scenarios change
the system itself.

## Caveats

- Downside truck leg uses the central 50%-laden tonne.km factor; at
  100% laden the downside increment would be smaller.
- Levers are illustrative Assumptions. No lever is presented as a
  recommendation for the paper's manufacturer.
- Biogenic carbon and disposal remain outside every scenario, matching
  the baseline scope.

## Handoff

- `Read:` 01, 02, 03, model_inputs.json.
- `Key facts:` Baseline 3.1753; downside 4.2889 (+35.1%); L1 2.0543 (-35.3%); L2 3.0127 (-5.1%); combined 1.8917 (-40.4%). Better distribution logistics matter more than packaging in the downside; manufacturing electricity dominates improvement potential.
- `Open questions:` Whether a Japan-specific shipping/truck factor would change the downside materially (open item 1 in model_inputs).
- `Conflicts:` None.
