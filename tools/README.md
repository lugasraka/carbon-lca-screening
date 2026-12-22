# Tools

Deterministic helpers that complement the agent workflow (no LLM required):

- `verify_run.py` — re-check a finished run folder:
  `python3 tools/verify_run.py <run_dir> [--json]`
  Verifies JSON structure; flow arithmetic (`activity × factor`), stage
  subtotals, t-per-FU, screening/full totals, shares, per-m2 metrics and range
  ordering; emission-factor library consistency; scenario % recomputation;
  headline totals in `01_LCA_REPORT.md`; Excel sheets/formulas/check rows
  (via `openpyxl` when installed — skipped with a warning otherwise, never
  silently passed); figure presence/PNG validity, drawio XML, and Markdown
  image links; absence of unresolved placeholder tokens in the five
  deliverables. Exit code 0 = PASS, 1 = FAIL. Stdlib-only apart from the
  optional `openpyxl` Excel check.
- `generate_harness_adapters.py` — regenerates the Claude Code
  (`.claude/`) and GitHub Copilot (`.github/`) agent/command/skill adapters
  from the canonical OpenCode sources in `.opencode/`. Run
  `python3 tools/generate_harness_adapters.py --check` to fail if adapters
  are stale (the smoke test and CI do this). Never edit generated files by
  hand — edit `.opencode/` and re-run.
- `install_skill.py` — copies the canonical skill into a harness skill
  directory for global use outside this repo
  (`--target opencode|claude|copilot|all`, `--force`, `--dry-run`).
- `schemas/` — JSON Schema (draft 2020-12) for `model_inputs.json` and
  `scenario_inputs.json`, the machine-readable counterpart of
  `.opencode/skills/carbon-lca-screening/references/model-inputs-schema.md`.
  Validate with any JSON Schema validator if you have one; `verify_run.py`
  itself does not depend on one.
- `fixtures/minimal-run/` — a tiny, fully reconciled **synthetic** run
  (screening 4.3000, full 5.1000 kg CO2e/module) used to exercise the scripts.
  Every factor and flow in it is an invented placeholder, not real data.
- `smoke_test.py` — end-to-end test of the deterministic core: builds a
  scratch run from the fixture using the skill's script templates, runs the
  Excel/figure scripts, verifies the result, then checks that corrupted
  copies (broken arithmetic, placeholder token, missing figure) are rejected
  and that an edge-case run without ranges/`area_m2`/scenario baseline still
  builds. It also exercises the optional export branch when its dependencies
  are present: DOCX export (via `python-docx`) must embed the report figures,
  and PDF export (when Chrome/Chromium is found) must embed them too —
  skipped with a note, never silently, when a dependency is absent. The
  presentation branch (PPTAgent) was hardened separately on 2026-12-22:
  a 7-slide spec-driven deck from the toy-car example finalized with
  `complete: true` (PowerPoint-checked PPTX + PDF). Run with a Python that
  has `openpyxl` and `matplotlib`:
  ```bash
  python3 -m venv .venv
  .venv/bin/pip install openpyxl matplotlib
  .venv/bin/python tools/smoke_test.py   # add --keep to inspect the scratch run
  ```
