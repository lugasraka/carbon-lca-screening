# Input manifest and input register

## `inputs/manifest.md`

Created by `lca-document-intake`. One row per input file or pasted source:

| Field | Meaning |
|---|---|
| File name | Original name or `pasted text` |
| Path / reference | Original path or run copy path; do not copy if user declines |
| Type | PDF, DOCX, XLSX, CSV, MD, TXT, image, text |
| SHA-256 | Hash of file for reproducibility; blank for pasted text |
| Received date | Date received |
| Owner / source | Who supplied it |
| Confidentiality | Internal / confidential / shareable |
| Read status | read / partly read / unreadable / OCR needed |
| Notes | Any version, date or access restriction |

## `work/00_input_register.md`

Created by `lca-document-intake`. Records extracted facts with provenance.

| Field | Meaning |
|---|---|
| Parameter / fact | Name or short description |
| Value | Numeric or text value as found; do not round |
| Unit | Unit as found |
| Source file | File name or `pasted text` |
| Location | Page, table, sheet!cell, paragraph or line |
| Status | User-provided / Internal / Literature / Assumption / Open / Conflict |
| Confidence | high / medium / low |
| Note | Context, caveat, version, conflict |

## Extraction rules

- Extract, do not calculate new results. If the source states a calculated result, label it as source-reported.
- Preserve exact numbers and units before rounding; record the stated rounding if any.
- For spreadsheets, cite `Sheet!Cell` and preserve formula notes if visible.
- For PDFs, cite printed page and PDF page when they differ.
- For images/scans, cite the image file and describe the visible evidence; mark OCR uncertainty.
- Conflicts are listed explicitly in a "Conflicts" section with both values and both sources.
- Missing information is listed in a "Gaps" section; do not fill with plausible values.
- At the end, include a "Handoff" section: files read, key facts, unresolved questions.
