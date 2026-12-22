---
artifact: 01_boundary_and_inventory.md
project: wooden-toy-car
source: work/00_project_brief.md, work/00_input_register.md
status: draft
generated_by: lca-boundary-inventory
generated_at: 2026-12-22
---

# Boundary and inventory — wooden toy car

## Study frame

Screening carbon footprint (GWP100) of one wooden toy car including
packaging, delivered to the user in Tokyo, with end-of-life treatment
modelled gross as Stage E. Flow: timber sourcing, lumber, manufacturing,
packaging, distribution, end-of-life and residue treatment. Substitution
credits are excluded and documented. Biogenic CO2 is memo M1.

## Functional unit and reference flow

One wooden toy car, 29 × 15 × 15.5 cm (source paper Table 1), made in
Tokyo from cedar/cypress lumber, small-diameter wood and round rod, with
steel bolts/nuts and oil-based paint; sold in a cardboard box with
wrapping paper and film. Reference flow = 1 toy car.

## Process flow and system boundary

```text
Forestry (logs, fuels) ──truck 10 km──► Lumber production ──truck 16 km──►
   │                                     (electricity, diesel)              │
   └─ small-diameter wood ──truck 11 km────────────────────────────────────►│
Toy manufacturing (4.65 kWh electricity, steel bolts/nuts) ──► Packaging ──►
Distribution (truck, 62 km, Tokyo) ──► User
Excluded: residues/disposal/biogenic carbon, use phase (none needed)
```

## Inventory by stage

All quantities per one toy car, from the input pack (paper Tables 1–2).
Status refers to the quantity's provenance; modelling conversions are
flagged in the calculation artifact.

### Stage A — Timber sourcing and lumber production

| Flow | Quantity | Unit | Source location | Status |
|---|---:|---|---|---|
| Lumber in finished car | 1017.13 | cm³ | Paper Table 1 | Verified (published) |
| Small-diameter wood in finished car | 1564.80 | cm³ | Paper Table 1 | Verified (published) |
| Wooden round rod in finished car | 53.90 | cm³ | Paper Table 1 | Verified (published) |
| Log production volume (transport-mass basis only) | 3281.60 | cm³ | Paper Table 2 | Verified (published) |
| Small-diameter wood production volume (transport-mass basis) | 2180.32 | cm³ | Paper Table 2 | Verified (published) |
| Lumber produced volume (transport-mass basis) | 2297.12 | cm³ | Paper Table 2 | Verified (published) |
| Diesel (forestry 0.02 + lumber 0.001) | 0.021 | L | Paper Table 2 | Verified (published) |
| Gasoline (forestry) | 0.005 | L | Paper Table 2 | Verified (published) |
| Electricity, lumber production | 0.11 | kWh | Paper Table 2 | Verified (published) |
| Log transport (3 t truck) | 10.00 | km | Paper Table 2 | Verified (published) |
| Small-diameter wood transport | 11.00 | km | Paper Table 2 | Verified (published) |
| Lumber transport | 16.00 | km | Paper Table 2 | Verified (published) |

### Stage B — Toy manufacturing

| Flow | Quantity | Unit | Source location | Status |
|---|---:|---|---|---|
| Electricity, product manufacturing | 4.65 | kWh | Paper Table 2 | Verified (published) |
| Metal bolt/nut production | 156.60 | g | Paper Tables 1–2 | Verified (published) |
| Oil-based paint | 1.68 | g | Paper Table 1 | Excluded (documented; no factor chosen) |

### Stage C — Packaging

| Flow | Quantity | Unit | Source location | Status |
|---|---:|---|---|---|
| Cardboard box | 260.00 | g | Paper Table 2 | Verified (published) |
| Wrapping paper | 19.50 | g | Paper Table 2 | Verified (published) |
| Flexible plastic film | 1.00 | g | Paper Table 2 | Verified (published) |

### Stage D — Distribution to user

| Flow | Quantity | Unit | Source location | Status |
|---|---:|---|---|---|
| Product transport, 4 t truck, Tokyo | 62.00 | km | Paper Table 2 | Verified (published) |

### Stage E — End-of-life and residue treatment

| Flow | Quantity | Unit | Source location | Status |
|---|---:|---|---|---|
| Biomass burned, non-CO2 (all residue + product firewood/chips) | 34.21 | MJ | Paper Table 2 disposal sections (3.53 + 1.39 + 8.95 + 20.34 MJ) | Verified (published) |
| Residue transport legs | 3.3 + 10 + 14.3 + 10.8 | km | Paper Table 2 | Verified (published) |
| Gasoline, residue/disposal handling | 0.013 | L | Paper Table 2 | Verified (published) |
| Diesel, chip production | 0.0006 | L | Paper Table 2 | Verified (published) |
| Packaging to incineration (cardboard + paper) | 279.50 | g | Paper Table 2, packaging disposal | Verified (published) |
| Steel bolts/nuts to landfill | 156.60 | g | Paper Table 2, product disposal | Verified (published) |

Substitution credits (kerosene replaced: 2.83 + 1.31 + 7.16 + 16.27 MJ) are
excluded from this gross total and documented as an open item.

## Open items and decisions

- **Volume double-counting avoided:** material flows use finished-car
  volumes (Table 1) with a primary-production wood factor; upstream
  log/lumber volumes (Table 2) serve only as transport-mass bases.
  Decision recorded in the confirmed brief.
- **Transport basis:** vehicle-km converted to tonne.km using shipped mass
  per car (decision in brief). Whole-vehicle allocation to one car would
  be indefensible.
- **Density conversion:** 0.38 kg/L central (sugi average specific gravity
  0.38, j-wood.org; published range 0.30–0.45) — `Assumption`.
- **Documented exclusions:** paint, engine oil, plastic-film direct incineration, and substitution credits (see brief). Biogenic CO2 is memo M1.

## Assumptions

Density 0.38 kg/L; truck classes 3 t/4 t mapped to DESNZ rigid
>3.5–7.5 t tonne.km category; shipped product mass = finished wood +
steel + packaging. All flagged for the factor library/calculator.

## Handoff

- `Read:` work/00_project_brief.md, work/00_input_register.md, input pack.
- `Key facts:` Cradle-to-grave gross A to E; finished wood volume 2635.83 cm³/car; manufacturing electricity 4.65 kWh/car dominates activity data; transport distances are vehicle-km requiring tonne.km conversion.
- `Open questions:` Verified factors for Japan electricity, fuels, freight, wood, steel, board/paper/film; density evidence.
- `Conflicts:` None within inputs. Scope now aligns with the paper's cradle-to-grave scope, except substitution credits and biogenic CO2 treatment (brief-documented decisions).
