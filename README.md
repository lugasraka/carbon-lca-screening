# carbon-lca-screening

[![CI](https://github.com/lugasraka/carbon-lca-screening/actions/workflows/ci.yml/badge.svg)](https://github.com/lugasraka/carbon-lca-screening/actions/workflows/ci.yml)

A multi-agent **screening** carbon-footprint LCA workflow: a hidden
orchestrator coordinates specialist subagents through intake, boundary and inventory,
emission-factor verification, calculation, scenarios, a live Excel model, figures,
reporting, independent QA, and an optional format gate (Word / PDF / presentation).
Native to OpenCode, with generated adapters for Claude Code and GitHub Copilot
(see [docs/portability.md](docs/portability.md)).

Every value carries provenance (source, location, status). Unknowns stay
`Open`, `Assumption`, `Placeholder`, `Not traceable` or `Needs reconciliation` —
the workflow never invents values, citations, URLs or units. Analysis starts only
after you confirm the project brief, and optional formats are produced only after
QA passes **and** you select them.

> Status: **v0.1.0**. The kit is ready to run in any supported harness; its
> deterministic core (script templates, JSON Schemas, `tools/verify_run.py`,
> smoke test, CI) is verified, the optional Word/PDF/presentation branches
> are tested, and a complete real-product example (wooden toy car, including
> Word/PDF/presentation outputs) is checked in under
> `examples/01-wooden-toy-car/`.

## Quickstart (zero install)

Clone or download this repo (release zips include the adapters), open it in
your harness, and run the same entry point everywhere — project-level
definitions are auto-discovered from the working directory:

| Harness | Entry point |
|---|---|
| OpenCode (V2) | `/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]` |
| Claude Code | `/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]` (`.claude/commands/`) |
| GitHub Copilot (VS Code) | Select the **lca-orchestrator** agent, or run the `/lca-screen` prompt (`.github/prompts/`) |
| Any other agent harness | Read `AGENTS.md`, then follow the canonical skill in `.opencode/skills/carbon-lca-screening/` |

For a global skill install outside this repo:
`python3 tools/install_skill.py --target all --dry-run` (then without
`--dry-run` for the harnesses you use). Details and honest support levels:
[docs/portability.md](docs/portability.md).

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

```mermaid
flowchart TD
    A["/lca-screen<br/>+ your LCI files"] --> B["Phase 0 · Intake<br/>you confirm the brief"]
    B --> C["Phase 1 · Discovery<br/>boundary/inventory + factor library"]
    C --> D["Phase 2 · Calculation<br/>model_inputs.json"]
    D --> E["Phase 3 · Scenarios + data docs"]
    E --> F["Phase 4 · Excel model + figures + report"]
    F --> G{"Phase 5 · Independent QA"}
    G -->|"FAIL: fix loop"| E
    G -->|"PASS"| H{"Format gate<br/>your choice"}
    H --> I["Word / PDF exporter"]
    H --> J["Presentation deck"]
    H --> K["Markdown only"]
```

## See the outputs

From the checked-in wooden toy car example — **3.0216 kg CO2e per toy car**,
manufacturing electricity alone 65.1% (full run:
[`examples/01-wooden-toy-car/run/`](examples/01-wooden-toy-car/run/)):

**Markdown report → Word/PDF export** — headline result, boundary diagram, stage table
([open the PDF](examples/01-wooden-toy-car/run/exports/pdf/01_LCA_REPORT.pdf) ·
[read the Markdown](examples/01-wooden-toy-car/run/01_LCA_REPORT.md)):

<img src="docs/assets/showcase/report-pdf.jpg" width="640" alt="Report PDF first page: headline result 3.0216 kg CO2e per toy car and the A-D system boundary diagram">

**Live Excel model** — formula-driven Summary; the check rows against
`model_inputs.json` read zero, screening and full totals reported separately
([open the workbook](examples/01-wooden-toy-car/run/model/wooden-toy-car_carbon_model.xlsx)):

<img src="docs/assets/showcase/excel-summary.jpg" width="720" alt="Excel Summary sheet: screening and full results 3.0216 kg CO2e per toy car with check rows reading zero">

**Presentation deck** — generated only at the format gate, from the Markdown
deliverables alone
([open the deck (PPTX)](examples/01-wooden-toy-car/run/presentation/wooden-toy-car.pptx) ·
[PDF](examples/01-wooden-toy-car/run/presentation/wooden-toy-car.pdf)):

<img src="docs/assets/showcase/presentation-stats.jpg" width="720" alt="Presentation slide: 3.0216 kg CO2e per toy car, 65.1% manufacturing electricity, 2.2097 kg stage B">
<img src="docs/assets/showcase/presentation-table.jpg" width="720" alt="Presentation slide: footprint by stage table, manufacturing 2.2097 kg and 73.1 percent">

## Repository layout

```text
.opencode/              canonical OpenCode sources: agents, command, skill
.claude/ .github/       GENERATED Claude Code / Copilot adapters (do not edit;
                        run tools/generate_harness_adapters.py — see docs/portability.md)
AGENTS.md CLAUDE.md     generic harness entry points (generated)
docs/                   anatomy-of-a-run walkthrough, portability matrix, showcase assets
tools/                  verify_run.py, JSON Schemas, adapter generator, install_skill.py,
                        smoke-test fixture + harness
examples/01-wooden-toy-car/  real-product example: input pack + checked-in run
                        (Markdown, Excel, figures, Word/PDF exports, presentation)
```

To use the kit globally instead of per-project, copy `.opencode/agents/*`,
`.opencode/commands/*` and `.opencode/skills/carbon-lca-screening/` into
`~/.config/opencode/agents/`, `~/.config/opencode/commands/` and
`~/.config/opencode/skills/` respectively.

## Examples and confidentiality

`examples/01-wooden-toy-car/` contains a complete example built on a real
product: an extracted published inventory (Yamane & Kayo 2025, CC BY) in
`input/`, and the finished workflow run in `run/` (five Markdown
deliverables, live Excel model, figures, scripts, QA PASS, plus Word/PDF
exports and a presentation deck from the format gate) so newcomers can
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
