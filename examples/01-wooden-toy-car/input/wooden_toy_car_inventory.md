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

## Explicitly out of the screening boundary

The following are in the paper but are **not** screening inputs. They are
recorded here so the boundary decision is visible, not silent:

- Residue management (firewood/chip production and burning, residue
  incineration) and product disposal/recycling — Paper, Table 2, disposal
  sections.
- Biogenic carbon storage in the car, residues and packaging — the paper
  calculates this separately (§2.2.4) and does not include it in its climate
  headline.
- The "long transport" variant (imported logs by container ship,
  9724 km, and Tokyo → Hokkaidō product transport, 1135 km) — Paper, Table 2,
  "Toy car (long trans)". This may be used as a downside scenario if a
  traceable shipping factor is verified.

## Context from the paper (cross-check only, not a flow)

- Average lifespan of wooden toys (survey): 7.29 years (§3.1).
- Paper's climate result for the wooden toy car: 0.45 kg CO2e per product
  per year of lifespan, gross of biogenic carbon (§3.3). Multiplied by the
  lifespan this corresponds to roughly 3.3 kg CO2e per car under the paper's
  Japanese IDEA-database factors and full cradle-to-grave scope. Our
  screening result is **not** expected to match exactly: different factor
  sources, screening (production) boundary, and no disposal/biogenic terms.
  Use it only as an order-of-magnitude sanity check.
