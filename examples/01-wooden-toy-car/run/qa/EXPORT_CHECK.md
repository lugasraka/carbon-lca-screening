# Export check — wooden toy car

**Run:** `examples/01-wooden-toy-car/run`
**Date:** 2026-12-22
**Formats checked:** DOCX, PDF (plus presentation PPTX/PDF, checked separately below)

| Markdown source | DOCX exists | PDF exists | Pages / images | Numbers preserved | Notes |
|---|---:|---:|---|---:|---|
| `00_README.md` | Yes | Yes | 1 pp / 0 img | Yes | Headline 3.0216 present in both |
| `01_LCA_REPORT.md` | Yes | Yes | 4 pp / 5 img | Yes | All 5 report figures embedded in DOCX and PDF |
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

- `presentation/wooden-toy-car.pptx` + `.pdf`: 7 slides, PPTAgent
  spec-driven deck (Modern Consulting theme), produced with the
  `pptagent` skill from this run's Markdown deliverables only.
- PowerPoint check: font families match, no SVG-picture fallbacks.
- `presentation/workspace/final-report.json`: `complete: true`,
  `delivery_ready: true`. Design lint passed with three disclosed
  contrast warnings on accent-coloured hero text.
- Trimmed workspace in this repo excludes intermediate QA renders
  (~2.4 MB) generated during that test; spec, slides, design manifest
  and finalize evidence are included.

## Verdict

PASS — all selected formats exist, open correctly, embed their figures,
and preserve the headline numbers (3.0216 kg CO2e/toy car).

*Addendum note:* these exports and the presentation were produced after
the original Markdown-only QA PASS (`qa/QA_REVIEW.md`) during the
2026-12-22 hardening/release pass. The Markdown deliverables and model
were not modified by the export.
