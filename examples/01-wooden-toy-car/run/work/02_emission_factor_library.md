---
artifact: 02_emission_factor_library.md
project: wooden-toy-car
source: work/00_project_brief.md, work/01_boundary_and_inventory.md
status: draft
generated_by: lca-emission-factors
generated_at: 2026-12-22
---

# Emission factor library — wooden toy car

Hierarchy applied (confirmed brief): official national coefficients →
UK Government DESNZ 2025 factors (labelled proxies for Japan) →
institutional secondary citations of ICE v3.0. DESNZ 2025 is the full
condensed/full conversion-factor set published 2025-06-10; its
"no longer provide overseas electricity factors" guidance (Overseas
electricity sheet) is why the Japan electricity factor below comes from
the official Japanese coefficient list instead.

| Ref | Parameter | Value | Unit | Source (exact location) | Evidence |
|---|---|---:|---|---|---|
| EF1 | Japan grid electricity, national-average substitute coefficient | 0.423 | kg CO2/kWh | Japan MOE/METI electricity coefficient list `r08_denki_coefficient_rev.pdf`, p.16: national average coefficient 0.000423 t-CO2/kWh (substitute used by general T&D operators excl. Okinawa) — https://policies.env.go.jp/earth/ghg-santeikohyo/files/calc/r08_denki_coefficient_rev.pdf | Verified |
| EF2 | Diesel (100% mineral), Scope 1 + WTT, UK proxy | 3.28564 | kg CO2e/L | DESNZ 2025 full set, Fuels sheet "Diesel (100% mineral diesel)" litres total 2.66155 + WTT-fuels sheet diesel litres 0.62409 — https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2025 | Verified |
| EF3 | Petrol/gasoline (100% mineral), Scope 1 + WTT, UK proxy | 2.94648 | kg CO2e/L | DESNZ 2025, Fuels petrol litres Scope 1 total 2.33984 + WTT-fuels petrol litres 0.60664 | Verified |
| EF4 | Rigid HGV >3.5–7.5 t, all diesel, 50% laden, direct + WTT, UK proxy | 0.56610 | kg CO2e/t.km | DESNZ 2025, Freighting goods tonne.km 50% laden 0.45916 + WTT-delivery vehs & freight 50% laden 0.10694 | Verified |
| EF5 | Wood, primary material production, UK proxy | 0.26950416 | kg CO2e/kg | DESNZ 2025, Material use sheet, "Wood" row: 269.50416 kg CO2e/tonne | Verified |
| EF6 | Steel section, world average (ICE v3.0 as quoted) | 1.55 | kg CO2e/kg | Drewniok, Campbell & Orr (Univ. of Cambridge MEICON supporting information), p.13: "According to ICE v3.0, embodied carbon for steel section was found as 1.55 kg CO2e/kg" (Module A1–A3) — https://api.repository.cam.ac.uk/server/api/core/bitstreams/c4925c11-cc5b-47be-92ed-44f1f04f2773/content | Published secondary |
| EF7 | Paper and board: board (cardboard), primary, UK proxy | 1.19972542 | kg CO2e/kg | DESNZ 2025, Material use: "Paper and board: board" 1199.72542 kg CO2e/tonne | Verified |
| EF8 | Paper and board: paper, primary, UK proxy | 1.3450779 | kg CO2e/kg | DESNZ 2025, Material use: "Paper and board: paper" 1345.0779 kg CO2e/tonne | Verified |
| EF9 | Plastics: average plastic film, primary, UK proxy | 2.91650513 | kg CO2e/kg | DESNZ 2025, Material use: "Plastics: average plastic film" 2916.50513 kg CO2e/tonne | Verified |
| EF10 | Container ship (average), direct + WTT, UK proxy — scenario only | 0.01977 | kg CO2e/t.km | DESNZ 2025, Freighting goods "Container ship — Average" 0.01612 + WTT-delivery Average 0.00365 | Verified |
| EF11 | Steel cans, primary — range-high proxy only | 2.86390131 | kg CO2e/kg | DESNZ 2025, Material use: "Metal: steel cans" 2863.90131 kg CO2e/tonne | Verified |
| EF12 | Japan electricity lifecycle intensity 2024 — range-high only | 0.48343 | kg CO2e/kWh | Our World in Data grapher `electricity-mix`, carbon_intensity metric, Japan 2024 row: 483.43 g/kWh (lifecycle series) — https://ourworldindata.org/grapher/electricity-mix?metric=carbon_intensity&country=JPN | Verified |
| EF13 | Biomass combustion, non-CO2 (wood logs/chips) | 0.0115 | kg CO2e/kWh | DESNZ 2025 full set, Bioenergy sheet: Wood logs kWh 0.0115, Wood chips kWh 0.0115 | Verified |
| EF14 | Biogenic CO2 from wood combustion, memo only | 1.43623 | kg CO2/kg | DESNZ 2025 full set, Outside of scopes sheet: Wood logs 1436.23 kg CO2 per tonne | Verified |
| EF15 | Paper/board incineration, transport to facility component | 0.00468568 | kg CO2e/kg | DESNZ 2025, Waste disposal sheet, Paper and board incineration column 4.68568 kg/tonne (transport only per guidance row 12) | Verified |
| EF16 | Metals landfill, gate to grave | 0.00126435 | kg CO2e/kg | DESNZ 2025, Waste disposal sheet, Construction Metals landfill column 1.26435 kg/tonne | Verified |

## Fuel selectors and switches

- Forecourt-fuel blends are **not** used: Japan forestry/manufacturing
  fuels are treated as 100% mineral diesel/petrol (EF2/EF3), consistent
  with the paper's Japanese fuel use. No biofuel blend is claimed.
- Electricity EF1 is CO2-only from the official substitute coefficient
  (excludes WTT, T&D losses, CH4/N2O). EF12 exists precisely to bound
  this choice in the range analysis.
- Truck EF4 trilogy: 50% laden is central; 100% laden total
  (0.24776 + 0.05775 = 0.30551 kg CO2e/t.km, same DESNZ sheets) is the
  range-low variant.

## Conversions (Assumptions, sourced densities)

- **Wood density 0.38 kg/L** (central): Japan Wood Products Export
  Association (j-wood.org), "Sugi" species page — dry specific gravity
  "ranges from 0.30 to 0.45, (0.38 on average)", characteristic table
  air-dry specific gravity 0.38. Treated as kg/L (specific gravity
  relative to water). Range endpoints 0.30/0.45 are the same page's
  published range. Paper logs are cedar/cypress; sugi (Japanese cedar)
  density is used as the documented proxy.
- **DESNZ tonne→kg**: material factors published per tonne are divided
  by 1000 (arithmetic, stated wherever used).
- **Vehicle-km → tonne.km**: shipped mass per car × distance (see
  calculation artifact). No whole-vehicle allocation.

## Placeholders and ranges

No central-result factor is a placeholder. Proxies are `Assumption` at
flow level where geography/product-form substitution occurs (UK to Japan,
section steel to fasteners, truck class mapping, density, waste factors).
Range variants EF11/EF12 and the laden/density variants are documented in
the calculation artifact; they are not source-reported ranges from the paper.
EF14 is memo-only and never enters the total.

## Verification notes

- DESNZ values were read from the official 2025 full-set spreadsheet
  (sheets/rows cited above), not from third-party summaries.
- EF1 was read from the official MOE-hosted coefficient PDF (p.16),
  not from aggregator sites.
- EF6: ICE Database downloads are form-gated/educational-only
  (Circular Ecology); the value is traced through the Cambridge
  supporting information quoting ICE v3.0 verbatim. Evidence is
  therefore "Published secondary", and the steel flow is `Assumption`.
- Japan-specific wood/freight IDEA intensities (used by the paper) are
  not freely published with values; UK proxies are flagged open.

## Handoff

- `Read:` work/00_project_brief.md, work/01_boundary_and_inventory.md, DESNZ 2025 full set, MOE coefficient list, Cambridge SI, j-wood.org sugi page, OWID grapher data.
- `Key facts:` Central factors EF1–EF9 all traceable with exact locations; EF10 scenario-only; EF11/EF12 range-only. Dominant flow (manufacturing electricity) uses the official Japan coefficient.
- `Open questions:` Japan-specific freight/wood factors (open item); fastener-specific steel factor (proxy accepted).
- `Conflicts:` None between verified sources; proxy substitutions are explicit.
