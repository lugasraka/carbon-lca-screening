# Changelog

## v0.2.0 — 2026-12-22

Breaking schema change. A run now covers all life cycle stages by default
and reports one total. Anything excluded is named in the brief with its reason.

- `model_inputs.json` v2: `totals.total_*`, single low/high range,
  `boundary.included_stages`, stage `share_pct`. The `screening_*` and
  `full_*` fields are removed. Update scripts, schemas, verifier, and
  fixture accordingly (all shipped in this release).
- Excel Summary, range chart, and verifier follow the single-total model.
- Toy car example gains Stage E (end-of-life and residue treatment)
  modelled gross from the paper's disposal inventory, with biogenic CO2
  as memo item M1 (2.9326 kg per toy car) outside the total. New headline:
  3.1753 kg CO2e per toy car.
- Presentation rebuilt (v3) on the new totals with five stages.
- "Screening" now names only the assessment level, not a stage subset.

## v0.1.1 — 2026-12-22

- README workflow diagram now names the responsible agent in each phase,
  including parallel branches and the QA fix loop.
- Presentation rebuilt (v2, 9 slides) with native PowerPoint charts,
  a top-flow Pareto hotspot analysis, an uncertainty tornado with
  quantified driver swings, and a cross-check slide against the source paper.
- Chart scripts fixed: stacked inputs group to named categories plus Other
  with unique colours and an external legend, stage ranking sorts by size
  with shares, identical screening/full ranges draw once, scenario labels
  carry percent changes, and boundary descriptions wrap in full.
- Example report rebuilt with numbered, captioned figures, quantified
  uncertainty drivers, and a scenario table.
- Example Markdown deliverables humanized and Word/PDF exports regenerated.

## v0.1.0 — 2026-12-22

First public release of the carbon-lca-screening kit.

### Workflow kit

- Multi-agent screening LCA workflow for OpenCode: hidden orchestrator,
  twelve specialist subagents, `/lca-screen` command, and the
  `carbon-lca-screening` skill (references, templates, script templates).
- Human gates enforced by design: confirmed project brief before any
  analysis; optional Word/PDF/presentation formats only after independent
  QA passes and explicit user selection at the format gate.
- Provenance-first rules: no invented values, citations, URLs or units;
  unknowns stay Open/Assumption/Placeholder/Not traceable.

### Deterministic core

- Generic script templates (`build_model.py`, `make_figures.py`,
  `make_system_boundary.py`, `export_documents.py`) driven by
  `model_inputs.json` / `scenario_inputs.json`, with a parameterised
  reference-unit display label.
- JSON Schemas for both inputs (`tools/schemas/`).
- `tools/verify_run.py` (stdlib-only): arithmetic, totals, scenarios,
  Excel formulas, figures, image links and placeholder-token checks.
- Smoke test (`tools/smoke_test.py`) including negative/corrupted-copy
  tests and optional DOCX/PDF export-branch checks; GitHub Actions CI.

### Portability

- Generated adapters for Claude Code (`.claude/`) and GitHub Copilot
  (`.github/`) from the canonical OpenCode sources via
  `tools/generate_harness_adapters.py`, with drift checks in CI.
- Generic `AGENTS.md` / `CLAUDE.md` entry points; Agent Skills-conformant
  skill identifier; `tools/install_skill.py` for global installs.
- Support matrix and honest validation levels in `docs/portability.md`.

### Example

- `examples/01-wooden-toy-car/`: complete checked-in run for a real
  product (wooden toy car, published inventory from Yamane & Kayo 2025,
  CC BY) — five Markdown deliverables, live Excel model, figures,
  Word/PDF exports and a PPTAgent presentation deck.
  Headline: 3.0216 kg CO2e/toy car (screening, QA PASS).
