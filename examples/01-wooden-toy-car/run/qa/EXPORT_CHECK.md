# Export check — wooden toy car

**Run:** `examples/01-wooden-toy-car/run`
**Date:** 2026-12-22
**Formats checked:** DOCX, PDF (plus presentation PPTX/PDF, checked separately below)

| Markdown source | DOCX exists | PDF exists | Pages / images | Numbers preserved | Notes |
|---|---:|---:|---|---:|---|
| `00_README.md` | Yes | Yes | 2 pp / 0 img | Yes | Headline 3.0216 present in both |
| `01_LCA_REPORT.md` | Yes | Yes | 6 pp / 5 img | Yes | All 5 report figures embedded in DOCX and PDF (regenerated 2026-12-22 with fixed chart scripts and rewritten report layout) |
| `02_LCA_DATA_AND_PARAMETERS.md` | Yes | Yes | 3 pp / 0 img | Yes | Tables render; headline present |
| `03_LCA_DATA_AND_PARAMETERS_BRIEF.md` | Yes | Yes | 2 pp / 1 img | Yes | Brief-flow figure embedded |
| `04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md` | Yes | Yes | 2 pp / 0 img | Yes | Headline present |

Method: `scripts/export_documents.py --formats docx,pdf` (fixed version:
relative figure paths rewritten to absolute file URIs for Chrome PDF
printing; dependency preflight exits 2 before partial writes when
Chrome/python-docx is missing). Verification read back every DOCX with
python-docx (paragraphs, tables, inline pictures) and every PDF with
PyMuPDF (page count, embedded large images, headline text).

## Presentation (same format gate)

- `presentation/wooden-toy-car.pptx` + `.pdf`: 9 slides, PPTAgent deck
  (Modern Consulting theme, dark cover) produced with the `pptagent`
  skill from this run's deliverables and JSON inputs only. Deck v2
  (2026-12-22 rebuild) adds native PowerPoint charts (stage ranking,
  top-flow Pareto with cumulative shares, scenario stepdown), a
  one-at-a-time uncertainty tornado, and a paper cross-check slide.
  Chart data lives in `presentation/workspace/assets/chart-specs.json`
  and was fidelity-checked against the run JSON (`source-inventory.json`).
- PowerPoint check: font families match, no SVG-picture fallbacks.
- `presentation/workspace/final-report.json`: `complete: true`,
  `delivery_ready: true`. Design lint passes with no failures.
- Trimmed workspace in this repo excludes intermediate QA renders
  generated during authoring; the deck generator (`build_deck_v2.py`),
  slides, design manifest, chart specs, and finalize evidence are included.

## Verdict

PASS — all selected formats exist, open correctly, embed their figures,
and preserve the headline numbers (3.0216 kg CO2e/toy car).

*Addendum note:* these exports and the presentation were produced after
the original Markdown-only QA PASS (`qa/QA_REVIEW.md`) during the
2026-12-22 hardening/release pass. The Markdown deliverables and model
were not modified by the export.
