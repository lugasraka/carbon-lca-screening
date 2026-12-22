# JSON input schema

`work/model_inputs.json` is produced by `lca-calculator` and `work/scenario_inputs.json` by `lca-scenario-analyst`. `lca-model-builder` copies **both** to `model/model_inputs.json` and `model/scenario_inputs.json`; those `model/` copies are canonical for reruns (the model and figure scripts read `model/` first and fall back to `work/`). The two copies must stay identical — `tools/verify_run.py` flags drift. Machine-readable versions of this schema live in `tools/schemas/model_inputs.schema.json` and `tools/schemas/scenario_inputs.schema.json` in the kit repository.

## `model_inputs.json`

```json
{
  "project": {
    "slug": "example-project",
    "name": "Example project",
    "location": "Site, country",
    "date": "YYYY-MM-DD",
    "inventory_date": "YYYY-MM-DD",
    "confidentiality": "Internal",
    "functional_unit": {
      "description": "500 m2 of built habitat in place",
      "area_m2": 500,
      "structures": 31.25,
      "modules_per_structure": 60,
      "modules": 1875,
      "module_mass_kg": 7,
      "fired_clay_t": 13.1,
      "reference_unit_label": "module",
      "gwp_horizon": "GWP100"
    }
  },
  "boundary": {
    "description": "Cradle-to-site boundary",
    "included_stages": ["A", "B", "C", "D", "E"],
    "screening_stages": ["A", "B", "D", "E"],
    "full_stages": ["A", "B", "C", "D", "E"],
    "excluded": ["Monitoring", "Training", "Administration", "Travel"]
  },
  "emission_factors": [
    {
      "id": "EF1",
      "parameter": "LPG combustion",
      "value": 63.1,
      "unit": "g CO2e/MJ",
      "source": "IPCC 2006, Table 2.2, p. 2.16",
      "url": "https://...",
      "evidence": "Verified",
      "notes": ""
    }
  ],
  "stages": [
    {
      "id": "A",
      "name": "Clay sourcing",
      "description": "Quarry extraction and preparation; truck to workshop",
      "flows": [
        {
          "ref": "A1",
          "flow": "Truck, pit to workshop",
          "activity": "8.4007 kg x 50 km x 2 round trip",
          "activity_value": 0.84007,
          "activity_unit": "t.km/module",
          "factor_id": "EF10",
          "factor_value": 0.10,
          "factor_unit": "kg CO2e/t.km",
          "kg_per_module": 0.0840,
          "status": "Assumption",
          "notes": "Round-trip factor 2"
        }
      ],
      "subtotal_kg_per_module": 0.0840,
      "subtotal_t_per_fu": 0.1575,
      "share_full_pct": 1.7
    }
  ],
  "totals": {
    "screening_kg_per_module": 4.1982,
    "screening_t_per_fu": 7.8717,
    "full_kg_per_module": 5.0444,
    "full_t_per_fu": 9.4582,
    "per_m2_screening_kg": 15.74,
    "per_m2_full_kg": 18.92
  },
  "ranges": {
    "screening_low_kg_per_module": 2.1287,
    "screening_high_kg_per_module": 6.5626,
    "full_low_kg_per_module": 2.5508,
    "full_high_kg_per_module": 7.7769,
    "drivers": ["Firing energy 3 to 10 MJ/kg", "Clay carbonate 0 to 10%"]
  },
  "open_items": [
    {"id": 1, "item": "Kiln fuel and load", "why": "Largest contributor", "where": "Stage B", "status": "Open"}
  ]
}
```

Rules:
- `activity_value * factor_value` must equal `kg_per_module` (within the stated rounding).
- `subtotal_kg_per_module` is the sum of flows in that stage; `subtotal_t_per_fu = subtotal_kg_per_module * modules / 1000`.
- `totals.screening_kg_per_module` is the sum of `screening_stages`; `totals.full_kg_per_module` is the sum of `full_stages`.
- `share_full_pct = stage subtotal / full total * 100`.
- `stages` must include a `description` for diagram labels.
- Preserve all values exactly; do not round differently between JSON and Markdown.
- `functional_unit.reference_unit_label` is an optional display label for one reference unit (e.g. `"toy car"`); the scripts default it to `"module"`. JSON field names (`kg_per_module`, `subtotal_kg_per_module`, …) never change — only human-facing labels in the workbook and figures do. `modules` is the count of reference units per functional unit (1 for a per-product functional unit).

## `scenario_inputs.json`

```json
{
  "baseline": {
    "id": "S0b",
    "name": "Current indicative baseline",
    "kg_per_module": 5.0444,
    "t_per_fu": 9.4582,
    "scope": "Full solution incl. Stage C placeholders"
  },
  "scenarios": [
    {
      "id": "S-",
      "name": "Downside stress case",
      "changes": [
        {"parameter": "Firing energy", "baseline": "6 MJ/kg", "scenario": "10 MJ/kg"},
        {"parameter": "Cement factor", "baseline": "0.75", "scenario": "0.90"}
      ],
      "kg_per_module": 8.14,
      "t_per_fu": 15.26,
      "pct_change": 61.4,
      "notes": "Documented high ranges"
    }
  ],
  "levers": [
    {"id": "L1", "name": "Efficient kiln", "change": "Firing energy 6 to 3 MJ/kg", "kg_per_module": 3.56, "pct_change": -29.4}
  ],
  "combined_target": {
    "name": "Combined improvement target",
    "kg_per_module": 2.97,
    "t_per_fu": 5.58,
    "pct_change": -41.0
  }
}
```

Rules: all scenario values must match `work/04_scenarios_and_ranges.md`; negative `pct_change` means reduction vs baseline; do not invent scenario numbers.
