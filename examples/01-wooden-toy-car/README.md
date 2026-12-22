# 01 — Wooden toy car (real-product example)

A screening carbon footprint of a real, simple product — one wooden toy car
— worked end to end with this kit, so newcomers can read real outputs in
minutes and replicate the process on their own data.

**Headline result: 3.1753 kg CO2e per toy car** (reconstructed range
3.0781 to 3.7291), across all five stages A to E, from timber sourcing to
end-of-life treatment, including packaging and delivery to Tokyo.
Manufacturing electricity dominates (61.9%).

## Source of the inventory

Foreground quantities are extracted (numbers only, our own wording) from:

> Yamane, Y. & Kayo, C. (2025). *Environmental Impact Assessment of Toys
> Toward Sustainable Toy Production and Consumption in Japan.*
> Sustainability 17(6), 2351. © 2025 the authors, CC BY 4.0.
> https://doi.org/10.3390/su17062351

The paper is not redistributed here; `input/wooden_toy_car_inventory.md`
is the extracted input pack with per-table source locations. Emission
factors are official Japan (electricity) and UK DESNZ 2025 / ICE-via-
Cambridge values, each traced to an exact location in
`run/work/02_emission_factor_library.md`. UK proxies for Japan are labelled
as assumptions — nothing is invented.

## Read it in this order

1. `run/01_LCA_REPORT.md` — the main report (start here)
2. `run/03_LCA_DATA_AND_PARAMETERS_BRIEF.md` — one-page brief
3. `run/work/00_project_brief.md` — the confirmed brief and boundary decisions
4. `run/work/02_emission_factor_library.md` — factor provenance
5. `run/work/03_calculations_and_results.md` — flow-by-flow arithmetic
6. `run/04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md` — recap + replication
7. `run/model/wooden-toy-car_carbon_model.xlsx` — live model (open it and
   change the yellow input cells; Summary check rows should stay zero
   only while inputs still match the JSON)
8. `run/qa/QA_REVIEW.md` — independent QA verdict (PASS)
9. `run/exports/` + `run/presentation/` — Word/PDF exports and the
   PowerPoint deck (format-gate addendum, checked in `run/qa/EXPORT_CHECK.md`)

## Cross-check against the paper

The paper's climate headline (0.45 kg CO2e/product/year × 7.29-year
lifespan) derives to ≈3.28 kg CO2e per car, gross of biogenic carbon, full
cradle-to-grave with Japanese IDEA factors. Our cradle-to-grave gross
total of 3.1753 kg/toy car is 3.2% below that, same order of magnitude, with
the difference explained by excluded substitution credits and factor sources
in `run/01_LCA_REPORT.md`.
No input was tuned to match the paper. This run is a screening example,
not a replication of the paper and not a manufacturer footprint.

## Re-run it yourself

From the repository root in OpenCode:

```text
/lca-screen examples/01-wooden-toy-car/input/wooden_toy_car_inventory.md wooden-toy-car
```

Then confirm the brief when prompted. The deterministic core alone
rebuilds the checked-in run's model and figures:

```bash
python3 -m venv .venv && .venv/bin/pip install openpyxl matplotlib
.venv/bin/python examples/01-wooden-toy-car/run/scripts/build_model.py
.venv/bin/python examples/01-wooden-toy-car/run/scripts/make_system_boundary.py
.venv/bin/python examples/01-wooden-toy-car/run/scripts/make_figures.py
.venv/bin/python tools/verify_run.py examples/01-wooden-toy-car/run
```

## Layout

```text
examples/01-wooden-toy-car/
├── README.md          (this file)
├── input/             extracted foreground inventory (the /lca-screen input)
└── run/               checked-in finished run (reports, model, figures, scripts, QA)
```
