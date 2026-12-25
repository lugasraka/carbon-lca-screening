# carbon-lca-screening

[![CI](https://github.com/lugasraka/carbon-lca-screening/actions/workflows/ci.yml/badge.svg)](https://github.com/lugasraka/carbon-lca-screening/actions/workflows/ci.yml)

A multi-agent screening carbon-footprint LCA workflow. A hidden orchestrator
coordinates specialist subagents from intake to QA, then an optional format
gate for Word, PDF, and presentations. Native to OpenCode, with generated
adapters for Claude Code and GitHub Copilot ([docs/portability.md](docs/portability.md)).

Every number traces to a source document, or it is marked Open, Assumption, or
Placeholder. The workflow does not invent values, citations, or units to fill
gaps. Analysis starts only after you confirm the project brief. Optional
formats are made only after QA passes and you choose them.

> v0.2.0. CI verifies the deterministic core on every push, and a complete
> example run is checked in at `examples/01-wooden-toy-car/`.

## Quickstart

**Ask your agent to install it.** Copy this into OpenCode, Claude Code, or
Copilot:

```text
Install the carbon-lca-screening workflow globally for my agent:
1. Clone https://github.com/lugasraka/carbon-lca-screening.git to a folder you choose.
2. Run `python3 tools/install_skill.py --target all --dry-run` in the clone, show me the plan, then run it without --dry-run. Use --force only if I confirm.
3. Copy the agent and command definitions for my harness into its global config folder (OpenCode: ~/.config/opencode/agents and ~/.config/opencode/commands. Claude Code: ~/.claude/agents and ~/.claude/commands. Copilot: copy .github/ into my workspace instead).
4. Run `python3 tools/smoke_test.py` in the clone and report the installed paths and the result.
```

To run it from a clone instead, open the repo in your harness and use the same
entry point. Project-level definitions load from the working directory, so
there is nothing to copy first:

| Harness | Entry point |
|---|---|
| OpenCode (V2) | `/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]` |
| Claude Code | `/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]` (`.claude/commands/`) |
| GitHub Copilot (VS Code) | Select the `lca-orchestrator` agent, or run the `/lca-screen` prompt (`.github/prompts/`) |
| Any other agent harness | Read `AGENTS.md`, then follow the canonical skill in `.opencode/skills/carbon-lca-screening/` |

Answer the Phase 0 questions and confirm the brief. Outputs land in
`lca_runs/<project-slug>-<YYYY-MM-DD>/` (git-ignored): five Markdown deliverables,
an Excel model, figures, scripts, and a QA review. Runs need `openpyxl` and
`matplotlib`. LibreOffice is optional. Presentations also use the `pptagent` skill.

## How it works

```mermaid
flowchart TD
    START["/lca-screen + your LCI files"]
    subgraph P0["Phase 0 · Intake"]
        O0["lca-orchestrator<br/>run folder + project brief"]
        I["lca-document-intake<br/>manifest + input register"]
        U{{"You confirm the brief"}}
        O0 --> I --> O0 --> U
    end
    subgraph P1["Phase 1 · Discovery, in parallel"]
        B["lca-boundary-inventory<br/>01 boundary + inventory"]
        E["lca-emission-factors<br/>02 factor library"]
    end
    subgraph P2["Phase 2 · Calculation"]
        C["lca-calculator<br/>03 calculations + model_inputs.json"]
    end
    subgraph P3["Phase 3 · Scenarios + data, in parallel"]
        S["lca-scenario-analyst<br/>04 scenarios + scenario_inputs.json"]
        W["lca-data-writer<br/>data and parameters docs"]
    end
    subgraph P4["Phase 4 · Delivery, in parallel"]
        M["lca-model-builder<br/>Excel model + scripts"]
        F["lca-figure-builder<br/>figures + boundary diagram"]
        R["lca-report-writer<br/>report, recap, run README"]
    end
    subgraph P5["Phase 5 · Independent QA"]
        Q["lca-qa-reviewer<br/>qa/QA_REVIEW.md"]
        D{"PASS?"}
        Q --> D
    end
    subgraph GATE["Format gate · your choice"]
        H{"Choose formats"}
        X["lca-document-exporter<br/>Word / PDF"]
        P["lca-presentation-producer<br/>presentation deck"]
        K["Markdown only"]
        H --> X & P & K
    end
    START --> O0
    U --> B & E
    B & E --> C
    C --> S & W
    J3["Phase 3 outputs frozen<br/>01 to 04 input set"]
    S --> J3
    W --> J3
    J3 --> M & F & R
    M & F & R --> Q
    D -->|"PASS"| H
    D -.->|"FAIL: orchestrator routes fixes to the responsible writer"| C
```

Phase details, roles, and handoff contracts:
`.opencode/skills/carbon-lca-screening/references/architecture.md` and
`handoff-contracts.md`.

## Outputs from the example run

The wooden toy car example totals 3.1753 kg CO2e per toy car across all five
stages. Manufacturing electricity accounts for 61.9% of that. The run includes
Markdown, Word and PDF documents, the Excel model, figures, and two presentation
decks: the original Modern Consulting deck and a fresh 11-slide Field Guide V2
with a factor-provenance table and bibliography. Full run:
[`examples/01-wooden-toy-car/run/`](examples/01-wooden-toy-car/run/).

<table>
<tr><td width="50%"><img src="docs/assets/showcase/report-pdf.jpg" alt="Report PDF page: Figure 1 system boundary diagram for stages A to D with caption"><br><sub>Report. <a href="examples/01-wooden-toy-car/run/exports/pdf/01_LCA_REPORT.pdf">PDF</a> · <a href="examples/01-wooden-toy-car/run/01_LCA_REPORT.md">Markdown</a></sub></td>
<td width="50%"><img src="docs/assets/showcase/excel-summary.jpg" alt="Excel Summary sheet: total result 3.1753 kg CO2e per toy car with check rows reading zero"><br><sub>Excel model (live formulas, checks against the JSON read zero). <a href="examples/01-wooden-toy-car/run/model/wooden-toy-car_carbon_model.xlsx">Workbook</a></sub></td></tr>
<tr><td width="50%"><img src="docs/assets/showcase/presentation-v2-answer.jpg" alt="V2 Field Guide presentation slide: 3.1753 kg CO2e per toy car with the counting contract and biogenic CO2 memo line"><br><sub>Presentation V2 (Field Guide), headline answer. <a href="examples/01-wooden-toy-car/run/presentation_v2/wooden-toy-car-v2.pptx">PPTX</a> · <a href="examples/01-wooden-toy-car/run/presentation_v2/wooden-toy-car-v2.pdf">PDF</a></sub></td>
<td width="50%"><img src="docs/assets/showcase/presentation-v2-factors.jpg" alt="V2 presentation slide: table of eight key emission factors with exact values, contributions and source locations, driving 99.0% of the total"><br><sub>Presentation V2, factor provenance (8 key factors = 99.0% of the total); the deck ends with a bibliography.</sub></td></tr>
</table>

## Repository layout

```text
.opencode/              canonical sources: agents, command, skill
.claude/ .github/       generated Claude Code and Copilot adapters (do not edit)
AGENTS.md CLAUDE.md     generic harness entry points (generated)
docs/                   anatomy of a run, portability matrix, showcase images
tools/                  verifier, JSON Schemas, adapter generator, install script, smoke test
examples/01-wooden-toy-car/  input pack plus checked-in run (all deliverable types)
```

## Examples and confidentiality

The toy car example uses a published inventory (Yamane and Kayo 2025, CC BY) in
`examples/01-wooden-toy-car/input/`, with the finished run checked in. A larger
flagship case study exists privately. It will be published only with the project
owner's written permission, and nothing from private projects is included here.

## Design principles

Numbers trace to a source with an exact location, or they are marked unknown.
Analysis starts only after you confirm the brief, and optional formats are made
only after QA passes and you choose them. Numbers flow through
`model_inputs.json`, so the Excel model, figures, and exports rebuild without an
LLM. Source-reported and reconstructed ranges stay separate. Excluded stages are
named with their reasons, never dropped silently.

## License

MIT (see `LICENSE`). Outputs you generate with this kit are yours to use.
