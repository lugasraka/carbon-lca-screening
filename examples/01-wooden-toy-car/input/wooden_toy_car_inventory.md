# Input inventory — wooden toy car (screening example)

Foreground inventory for one wooden toy car, extracted from a published
open-access study (quantities only; wording is our own):

- Yamane, Y. & Kayo, C. (2025). *Environmental Impact Assessment of Toys Toward
  Sustainable Toy Production and Consumption in Japan.* Sustainability 17(6),
  2351. DOI: https://doi.org/10.3390/su17062351 (CC BY 4.0)

This file is the input document for `/lca-screen`. It contains activity data
only — no emission factors. Factor selection happens in the workflow and
every factor must trace to a verified public source.

## Product

| Item | Value | Source location |
|---|---:|---|
| Size (L × W × H) | 29 × 15 × 15.5 cm | Paper, Table 1 (wooden toy car) |
| Manufactured in | Japan (Tokyo) | Paper, Table 1; §2.2.1 |
| Lumber in finished car | 1017.13 cm³ | Paper, Table 1 |
| Small-diameter wood (forest residue) in car | 1564.80 cm³ | Paper, Table 1 |
| Wooden round rod in car | 53.90 cm³ | Paper, Table 1 |
| Metal bolt/nut in car | 156.60 g | Paper, Table 1 |
| Oil-based paint in car | 1.68 g | Paper, Table 1 |

## Screening-boundary activity data (per one toy car)

Quantities below are the paper's Table 2 foreground data for the wooden toy
car and its packaging, limited to production and transport. Note the upstream
volumes (logs, lumber produced) are larger than the finished-car volumes
because sawing and shaping generate residues — the workflow must choose a
flow structure that does not double-count volumes (record the decision in
the project brief).

### A — Timber sourcing and lumber production

| Flow | Quantity | Unit | Source location |
|---|---:|---|---|
| Log (cedar/cypress) production | 3281.60 | cm³ | Paper, Table 2, Log production |
| Small-diameter wood production | 2180.32 | cm³ | Paper, Table 2, Log production |
| Gasoline consumption (forestry) | 0.005 | L | Paper, Table 2, Log production |
| Diesel consumption (forestry) | 0.02 | L | Paper, Table 2, Log production |
| Electricity, lumber production (Japan) | 0.11 | kWh | Paper, Table 2, Lumber production |
| Diesel, lumber production | 0.001 | L | Paper, Table 2, Lumber production |
| Log transport, 3 t truck (logging site → lumber site, Tokyo) | 10.00 | vehicle-km | Paper, Table 2, Log transportation |
| Small-diameter wood transport, 3 t truck | 11.00 | vehicle-km | Paper, Table 2, Small-diameter wood transportation |
| Lumber transport, 3 t truck (→ drying → manufacturing, Tokyo) | 16.00 | vehicle-km | Paper, Table 2, Lumber transportation |
| Wooden round rod production | 53.90 | cm³ | Paper, Table 2, Other raw material procurement |

### B — Toy manufacturing

| Flow | Quantity | Unit | Source location |
|---|---:|---|---|
| Electricity, product manufacturing (Japan) | 4.65 | kWh | Paper, Table 2, Product manufacturing |
| Metal bolt and nut production | 156.60 | g | Paper, Table 2, Other raw material procurement |

### C — Packaging

| Flow | Quantity | Unit | Source location |
|---|---:|---|---|
| Cardboard box production | 260.00 | g | Paper, Table 2, Packaging |
| Wrapping paper production | 19.50 | g | Paper, Table 2, Packaging |
| Flexible plastic film production | 1.00 | g | Paper, Table 2, Packaging |

### D — Distribution to user

| Flow | Quantity | Unit | Source location |
|---|---:|---|---|
| Product transport, 4 t truck (manufacturing site → site of use, Tokyo) | 62.00 | vehicle-km | Paper, Table 2, Product transportation |

Oil-based paint (1.68 g per car, Table 1) is part of the product but is
listed here only as context; include it as a flow only if a traceable factor
is found, otherwise record it as a documented exclusion.

### E — End-of-life and residue treatment (extension, 2026-12-22)

Quantities per toy car from the paper's Table 2 disposal sections, added so
the example covers the full life cycle by default. The modelling choices
for this stage (gross burdens, no substitution credits, biogenic CO2 as a
memo line) are recorded in the run brief.

| Flow | Quantity | Unit | Source location |
|---|---:|---|---|
| Lumber residue to firewood | 505.37 | cm³ | Paper, Table 2, Disposal and recycling of lumber residue |
| Firewood residue transport, 3 t truck | 3.30 | vehicle-km | Paper, Table 2 |
| Firewood transport to use site, 3 t truck | 10.00 | vehicle-km | Paper, Table 2 |
| Gasoline, firewood handling (lumber residue) | 0.001 | L | Paper, Table 2 |
| Kerosene replaced by firewood (lumber residue) | 2.83 | MJ | Paper, Table 2 (credit, excluded from gross total) |
| Firewood burned (lumber residue) | 3.53 | MJ | Paper, Table 2 |
| Chip residue generated (lumber) | 216.59 | cm³ | Paper, Table 2 |
| Residue transport to chip site, 3 t truck | 14.30 | vehicle-km | Paper, Table 2 |
| Diesel, chip production | 0.0006 | L | Paper, Table 2 |
| Chip transport to use site, 3 t truck | 10.80 | vehicle-km | Paper, Table 2 |
| Kerosene replaced by chips | 1.31 | MJ | Paper, Table 2 (credit, excluded from gross total) |
| Chips burned | 1.39 | MJ | Paper, Table 2 |
| Residue for disposal generated (lumber) | 262.53 | cm³ | Paper, Table 2 (quantity context; no separate transport listed) |
| Product residue to firewood | 1279.99 | cm³ | Paper, Table 2, Disposal of product residue |
| Gasoline, product-residue firewood | 0.002 | L | Paper, Table 2 |
| Kerosene replaced by product-residue firewood | 7.16 | MJ | Paper, Table 2 (credit, excluded from gross total) |
| Firewood burned (product residue) | 8.95 | MJ | Paper, Table 2 |
| Waste wood at product disposal | 2635.82 | cm³ | Paper, Table 2, Disposal and recycling |
| Gasoline, product disposal firewood | 0.01 | L | Paper, Table 2 |
| Kerosene replaced at product disposal | 16.27 | MJ | Paper, Table 2 (credit, excluded from gross total) |
| Firewood burned at product disposal | 20.34 | MJ | Paper, Table 2 |
| Steel bolts/nuts to landfill | 156.60 | g | Paper, Table 2, product disposal |
| Cardboard and paper incineration | 279.50 | g | Paper, Table 2, packaging disposal |
| Plastic film incineration | 1.00 | g | Paper, Table 2, packaging disposal (direct emissions excluded in the run, documented) |

## Explicitly excluded from the quantified total

Recorded here so the boundary decisions stay visible, not silent:

- Substitution credits for kerosene replaced by firewood or chips (the paper
  models these in its net figure; this run reports gross burdens).
- Biogenic carbon storage and release. The paper calculates storage
  separately (§2.2.4). This run reports biogenic CO2 from burning as memo
  item M1, outside the GWP total.
- Direct incineration emissions from the 1 g plastic film (no factor chosen).
- The "long transport" variant (imported logs by container ship,
  9724 km, and Tokyo to Hokkaido product transport, 1135 km) is not a
  baseline input. Paper, Table 2, "Toy car (long trans)". The run uses it
  as the downside scenario with a verified shipping factor.

## Context from the paper (cross-check only, not a flow)

- Average lifespan of wooden toys (survey): 7.29 years (§3.1).
- Paper's climate result for the wooden toy car: 0.45 kg CO2e per product
  per year of lifespan, gross of biogenic carbon (§3.3). Multiplied by the
  lifespan this corresponds to roughly 3.3 kg CO2e per car under the paper's
  Japanese IDEA-database factors and full cradle-to-grave scope. Our result
  is **not** expected to match exactly: different factor sources, no
  substitution credits, and biogenic CO2 handled as a memo line. Use the
  paper figure only as an order-of-magnitude sanity check.
