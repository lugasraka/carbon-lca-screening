---
artifact: 00_project_brief.md
project: wooden-toy-car
source: work/00_input_register.md
status: confirmed
generated_by: lca-orchestrator
generated_at: 2026-12-22
---

# Project brief — wooden toy car (screening example)

## Project identity

- **Name:** Wooden toy car (screening example)
- **Slug:** `wooden-toy-car`
- **Purpose:** Public, relatable worked example for the carbon-lca-screening
  kit. Screening assessment only — not a certified or manufacturer LCA, and
  no comparative claim against other toys is made by this run.

## Goal and intended use

Demonstrate the full workflow end to end on a real product with published
foreground data: intake → confirmed brief → boundary/inventory → verified
factors → calculation → scenarios → Excel/figures/report → QA. Readers
should be able to replicate the process on their own product.

## Functional unit and reference flow

- **Functional unit:** One wooden toy car (29 × 15 × 15.5 cm, as specified in
  the source paper), including its packaging, delivered to the user in Tokyo.
- **Reference flow:** 1 toy car (`modules = 1`, `reference_unit_label = "toy car"`).
- No area-based metric applies (no `area_m2`); per-m² outputs are n/a.

## System boundary and exclusions

**Included (all life cycle stages by default):**

- A — Timber sourcing and lumber production (finished wood inputs, forestry
  and lumber fuels/electricity, inbound transport legs)
- B — Toy manufacturing (electricity, steel fasteners)
- C — Packaging production (cardboard box, wrapping paper, film)
- D — Distribution to user (62 km truck leg within Tokyo)
- E — End-of-life and residue treatment (residue transport and biomass burning, packaging incineration transport, steel landfill; biogenic CO2 as memo M1; substitution credits excluded)

**Excluded (documented, not silent):**

- Substitution credits for kerosene replaced by firewood/chips. Stage E is
  modelled gross, without the avoided-fuel credit the paper models in its
  net figure.
- Biogenic CO2 is reported as memo M1 (2.9326 kg per toy car), not folded
  into the total.
- Direct incineration emissions from the 1 g plastic film (no factor chosen).
- Use phase (toy requires no power).
- Oil-based paint (1.68 g/car) and engine oil (0.0001 L/car): documented
  exclusions; no factor was chosen rather than inventing one.

## Geography, reference year, data cut-off, GWP

- Foreground data: Tokyo, Japan; study published 2025 (survey/inventory
  circa 2023–2025 in the paper).
- Factors: Japan-specific for electricity where an official published
  coefficient exists; UK DESNZ 2025 and ICE-via-Cambridge values as labelled
  proxies elsewhere (see factor library).
- GWP100 throughout, per the kit convention.

## Source files and confidentiality

Single public input pack extracted (quantities only) from Yamane & Kayo
(2025), DOI https://doi.org/10.3390/su17062351 (CC BY 4.0). No confidential
or private project data. This run will be checked into the public repository
as the example.

## Confirmed parameters and key modelling decisions

1. **Wood material flows use finished-car volumes** (paper Table 1:
   lumber 1017.13 cm³, small-diameter wood 1564.80 cm³, round rod 53.90 cm³),
   converted at 0.38 kg/L (sugi dry specific-gravity average; range
   0.30–0.45). Upstream log/lumber volumes are used only for transport-mass
   legs, avoiding double-counting of material (source DESNZ wood factor is
   a primary-production factor).
2. **Transport is modelled in tonne.km**: paper vehicle-km distances × the
   shipped mass attributable per car. Whole-vehicle km per single car would
   over-allocate by more than an order of magnitude.
3. **Electricity** uses the official Japan national-average substitute
   coefficient (0.423 kg CO2/kWh, CO2 only); lifecycle intensity is a
   range-high alternative only.
4. Manufacturing electricity (4.65 kWh/car) is expected to dominate; the
   calculation must show this rather than bury it.

## Factor source hierarchy

1. Official national coefficients (Japan electricity).
2. UK Government DESNZ 2025 conversion factors (full set), Scope 1 + WTT
   where published — labelled UK proxies for Japan.
3. Peer-reviewed/institutional secondary citations of ICE v3.0 (steel),
   labelled as such.
Anything not traceable stays `Placeholder`/`Assumption`.

## Scenario and uncertainty assumptions

- Ranges are reconstructed from documented parameter alternatives (density
  range, electricity lifecycle vs official, truck laden variants, steel
  proxy variants) — listed in the calculation artifact.
- Downside scenario: the paper's long-transport variant. Improvement
  levers are hypothetical and labelled `Assumption`.

## Outputs and output slug

Five Markdown deliverables, live Excel model
(`model/wooden-toy-car_carbon_model.xlsx`), figures, scripts, QA review.
Slug: `wooden-toy-car`.

## Open questions

- Japan-specific wood/freight factors are not freely published with values
  (IDEA database used by the paper); UK proxies are used and flagged.
- Disposal/biogenic treatment remains open for any follow-up full-scope run.

## User confirmation

Confirmed by the project owner in chat on 2026-12-22: real wooden toy car
selected over a synthetic example; cradle-to-grave boundary including
end-of-life modelling, paper cross-check approach, and unit-label
parameterisation approved. Proceed to Phase 1.
