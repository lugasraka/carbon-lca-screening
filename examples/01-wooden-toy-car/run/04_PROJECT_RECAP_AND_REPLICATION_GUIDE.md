# Project recap and replication guide — wooden toy car

## Recap

- **Question:** What is the screening carbon footprint of one real wooden
  toy car, worked end to end as a public example for this kit?
- **Answer:** 3.0216 kg CO2e/toy car (range 2.9259–3.5749), production
  scope to delivery in Tokyo.
- **Hotspot:** manufacturing electricity (65.1%). Packaging cardboard and
  steel fasteners follow; transport is minor under correct tonne.km
  allocation.
- **Cross-check:** the source paper's derived gross total is ≈3.28 kg/car
  (full cradle-to-grave, IDEA factors). Our narrower screening scope at
  −7.9% is consistent as an order-of-magnitude check; no tuning was done.

## Decisions made along the way (with reasons)

1. **Real published inventory, not invented flows.** Quantities were
   extracted from Yamane & Kayo (2025) Tables 1–2 into a small input pack
   with source locations. The paper itself is not redistributed.
2. **Finished volumes for materials, upstream volumes for transport
   masses only.** Avoids double-counting under a primary-production wood
   factor.
3. **Tonne.km transport.** Paper distances are vehicle-km; allocating a
   whole truck to one 1.4 kg car would inflate transport >20×. Mass-based
   allocation is the defensible screening choice.
4. **Official Japan electricity coefficient** (0.423 kg CO2/kWh,
   CO2-only) centrally, lifecycle intensity (0.48343) only as range-high.
5. **UK DESNZ proxies labelled.** Japan-specific freight/wood IDEA values
   are not freely published; proxies are `Assumption`, with the gap kept
   as an open item instead of papered over.
6. **Disposal/biogenic excluded from screening**, documented everywhere —
   the paper's separate biogenic treatment is not credited here.

## Replication guide

From a kit checkout, in this repository:

```text
/lca-screen examples/01-wooden-toy-car/input/wooden_toy_car_inventory.md wooden-toy-car
```

Then confirm the Phase 0 brief (scope, FU = 1 toy car, exclusions above).
The deterministic core can be re-run without agents at any time:

```bash
python scripts/build_model.py
python scripts/make_system_boundary.py
python scripts/make_figures.py
python3 tools/verify_run.py <run_dir>   # kit verifier, from repo root
```

To adapt this example to your own product: replace the input inventory,
keep every factor traceable to an exact published location, keep
transport in tonne.km, and let untraceable items stay
`Assumption`/`Placeholder`/`Open` — never fill gaps silently.

## Files produced by the original run

Work artifacts (`work/00`–`04`, both JSON inputs), canonical JSON copies
and the live workbook (`model/`), figures + editable drawio (`figures/`),
rebuild scripts (`scripts/`), QA review (`qa/QA_REVIEW.md`), and the five
Markdown deliverables at the run root.
