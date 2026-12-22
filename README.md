# carbon-lca-screening

[![CI](https://github.com/lugasraka/carbon-lca-screening/actions/workflows/ci.yml/badge.svg)](https://github.com/lugasraka/carbon-lca-screening/actions/workflows/ci.yml)

A multi-agent **screening** carbon-footprint LCA workflow for OpenCode: a hidden
orchestrator coordinates specialist subagents through intake, boundary and inventory,
emission-factor verification, calculation, scenarios, a live Excel model, figures,
reporting, independent QA, and an optional format gate (Word / PDF / presentation).

Every value carries provenance (source, location, status). Unknowns stay
`Open`, `Assumption`, `Placeholder`, `Not traceable` or `Needs reconciliation` —
the workflow never invents values, citations, URLs or units. Analysis starts only
after you confirm the project brief, and optional formats are produced only after
QA passes **and** you select them.

> Status: work in progress. The kit below is ready to run in this repo; its
> deterministic core (script templates, JSON Schemas, `tools/verify_run.py`,
> smoke test) is verified, and a complete real-product example (wooden toy
> car) is checked in under `examples/01-wooden-toy-car/`. Docs are being
> filled in.

## Quickstart (zero install)

Open this repository in OpenCode (V2). Project-level `.opencode/` definitions are
auto-discovered from the working directory, so nothing needs copying:

```text
/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]
```

Then answer the Phase 0 questions, confirm the brief, and let the agents run.
Outputs land in `lca_runs/<project-slug>-<YYYY-MM-DD>/` (git-ignored):
five Markdown deliverables, a formula-driven Excel model, figures, scripts and a
QA review. Word, PDF and presentation files are offered only at the format gate
after QA passes.

Optional runtime dependencies per generated run (see the run's
`scripts/requirements.txt`): `openpyxl`, `matplotlib`. LibreOffice is optional
(used to bake cached values into the Excel model). The presentation branch
additionally uses the companion `pptagent` skill.

## Architecture at a glance

| Phase | What happens | Who |
|---|---|---|
| 0 Intake | Read inputs, build provenance register, pre-fill brief, **user confirms brief** | `lca-document-intake` + orchestrator |
| 1 Discovery | Boundary + LCI inventory; verified factor library (parallel) | `lca-boundary-inventory`, `lca-emission-factors` |
| 2 Calculation | Stage calculations, screening & full totals, ranges, `model_inputs.json` | `lca-calculator` |
| 3 Scenarios & data | Downside/levers/target; data & parameters docs (parallel) | `lca-scenario-analyst`, `lca-data-writer` |
| 4 Delivery | Excel model, figures, report/README (parallel) | `lca-model-builder`, `lca-figure-builder`, `lca-report-writer` |
| 5 QA | Independent review: numbers, sources, model, figures, scripts → PASS/FAIL loop | `lca-qa-reviewer` |
| Format gate | You choose Word / PDF / presentation / Markdown only | `lca-document-exporter`, `lca-presentation-producer` |

Handoff contracts (front matter, `## Handoff`, one writer per file) are in
`.opencode/skills/carbon-lca-screening/references/handoff-contracts.md`.

## Repository layout

```text
.opencode/agents/       13 agent prompts (orchestrator is hidden/primary)
.opencode/commands/     lca-screen.md  (/lca-screen …)
.opencode/skills/       carbon-lca-screening skill: references, templates, scripts
docs/                   architecture and design notes (growing)
tools/                  verify_run.py, JSON Schemas, smoke-test fixture + harness
examples/01-wooden-toy-car/  real-product example: input pack + checked-in run
```

To use the kit globally instead of per-project, copy `.opencode/agents/*`,
`.opencode/commands/*` and `.opencode/skills/carbon-lca-screening/` into
`~/.config/opencode/agents/`, `~/.config/opencode/commands/` and
`~/.config/opencode/skills/` respectively.

## Examples and confidentiality

`examples/01-wooden-toy-car/` contains a complete example built on a real
product: an extracted published inventory (Yamane & Kayo 2025, CC BY) in
`input/`, and the finished workflow run in `run/` (five Markdown
deliverables, live Excel model, figures, scripts, QA PASS) so newcomers can
read real outputs in minutes and replicate the process on their own data.
A larger flagship case study exists privately; it will only be published
with the project owner's written permission — until then, nothing from
private projects is included here.

## Design principles

- **Provenance first** — every number traces to a source document with page/table
  location, or is explicitly marked open/assumed/placeholder.
- **Human gates** — confirmed brief before analysis; QA PASS before optional formats.
- **One writer per file** — subagents write only their assigned artifacts; handoffs are files, not chat.
- **Deterministic core** — numbers flow through `model_inputs.json`; the Excel model,
  figures and exports regenerate without an LLM.
- **Honest uncertainty** — source-reported vs reconstructed ranges are kept separate;
  screening and full totals are never mixed.

## License

MIT (see `LICENSE`). Outputs you generate with this kit are yours to use.
