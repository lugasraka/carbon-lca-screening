# Changelog

## v0.1.0 — 2026-12-22

First public release of the carbon-lca-screening kit.

### Workflow kit

- Multi-agent screening LCA workflow for OpenCode: hidden orchestrator,
  13 specialist subagents, `/lca-screen` command, and the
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
