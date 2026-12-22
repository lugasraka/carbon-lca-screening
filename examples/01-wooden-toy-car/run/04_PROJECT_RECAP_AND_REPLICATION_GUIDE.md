# Project recap and replication guide: wooden toy car

## Recap

The question was the screening carbon footprint of one real wooden toy car,
worked end to end as a public example for this kit. The answer is 3.0216 kg
CO2e per toy car, with a reconstructed range from 2.9259 to 3.5749 kg. The
scope runs from production to delivery in Tokyo.

Manufacturing electricity dominates at 65.1%. Cardboard packaging and steel
fasteners come next. Transport stays small once it is allocated per tonne.km.

The source paper's derived gross total is about 3.28 kg per car under a full
cradle-to-grave scope with IDEA factors. Our narrower screening scope sits
7.9% below that figure. I read that as an order-of-magnitude check, and no
input was tuned to get closer.

## Decisions made along the way

1. Real published inventory, not invented flows. Quantities were
   extracted from Yamane & Kayo (2025) Tables 1 to 2 into a small input pack
   with source locations. The paper itself is not redistributed.
2. Finished volumes for materials, upstream volumes for transport
   masses only. That avoids double-counting under a primary-production wood
   factor.
3. Tonne.km transport. Paper distances are vehicle-km. Allocating a
   whole truck to one 1.4 kg car would inflate transport by more than
   twenty times. Mass-based allocation is the defensible screening choice.
4. Official Japan electricity coefficient (0.423 kg CO2/kWh,
   CO2-only) centrally, with the lifecycle intensity (0.48343) used only
   as the range high.
5. UK DESNZ proxies, labelled as such. Japan-specific freight and wood
   IDEA values are not freely published. Proxies carry Assumption status
   and the gap stays on the open-items list.
6. Disposal and biogenic carbon excluded from screening and documented
   throughout. The paper treats biogenic carbon separately, and this run
   does not credit it.

## Replication guide

From a kit checkout, in this repository:

```text
/lca-screen examples/01-wooden-toy-car/input/wooden_toy_car_inventory.md wooden-toy-car
```

Confirm the Phase 0 brief when prompted (scope, FU = 1 toy car, exclusions
above). The deterministic core can be re-run without agents at any time:

```bash
python scripts/build_model.py
python scripts/make_system_boundary.py
python scripts/make_figures.py
python3 tools/verify_run.py <run_dir>   # kit verifier, from repo root
```

To adapt this example to your own product, replace the input inventory.
Keep every factor traceable to an exact published location. Keep transport
in tonne.km. Leave untraceable items as Assumption, Placeholder, or Open,
and do not fill the gaps silently.

## Files produced by the original run

Work artifacts (`work/00` to `04`, both JSON inputs), canonical JSON copies
and the live workbook (`model/`), figures and the editable drawio
(`figures/`), rebuild scripts (`scripts/`), the QA review (`qa/QA_REVIEW.md`),
and the five Markdown deliverables at the run root. Word and PDF exports
(`exports/`) and the presentation deck (`presentation/`) were added later
as a format-gate addendum. `qa/EXPORT_CHECK.md` records their verification.
