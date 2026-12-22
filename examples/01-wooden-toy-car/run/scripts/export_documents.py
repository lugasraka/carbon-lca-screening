#!/usr/bin/env python3
"""Optional Markdown -> DOCX / PDF exporter.

Usage (from run folder):
  python scripts/export_documents.py --formats docx,pdf
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FILES = [
    "00_README.md",
    "01_LCA_REPORT.md",
    "02_LCA_DATA_AND_PARAMETERS.md",
    "03_LCA_DATA_AND_PARAMETERS_BRIEF.md",
    "04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md",
]


def find_chrome():
    candidates = [
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path(shutil.which("google-chrome") or ""),
        Path(shutil.which("chromium") or ""),
        Path(shutil.which("chromium-browser") or ""),
    ]
    for p in candidates:
        if p and p.is_file():
            return str(p)
    raise FileNotFoundError("Google Chrome / Chromium not found for PDF export")


def md_to_html(md: str, title: str, base_dir: Path) -> str:
    try:
        import markdown as mdlib
        body = mdlib.markdown(md, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])
    except Exception:
        # minimal fallback: headings and paragraphs only
        lines = []
        for line in md.splitlines():
            if line.startswith("# "):
                lines.append(f"<h1>{html.escape(line[2:])}</h1>")
            elif line.startswith("## "):
                lines.append(f"<h2>{html.escape(line[3:])}</h2>")
            elif line.startswith("### "):
                lines.append(f"<h3>{html.escape(line[4:])}</h3>")
            elif line.strip():
                lines.append(f"<p>{html.escape(line)}</p>")
        body = "\n".join(lines)
    # Resolve relative image sources against the Markdown file's folder.
    # The temporary HTML lives in exports/pdf/, so bare "figures/..." paths
    # would otherwise break in Chrome's PDF rendering.
    def _abs_src(m):
        src = m.group(1)
        if src.startswith(("http://", "https://", "data:", "file:")):
            return m.group(0)
        target = (base_dir / src.split("#")[0]).resolve()
        return f'src="{target.as_uri()}"' if target.is_file() else m.group(0)

    body = re.sub(r'src="([^"]+)"', _abs_src, body)
    css = """
    @page { size: A4; margin: 16mm; }
    body { font-family: Calibri, Arial, sans-serif; font-size: 10pt; line-height: 1.4; color: #16233A; }
    h1 { color: #0B2A5B; font-size: 22pt; } h2 { color: #0B2A5B; border-bottom: 1px solid #00A6ED; padding-bottom: 4px; }
    table { border-collapse: collapse; width: 100%; font-size: 8pt; margin: 8px 0; }
    th { background: #0B2A5B; color: white; padding: 5px; text-align: left; }
    td { border: 1px solid #D9E1EA; padding: 4px; vertical-align: top; }
    tr:nth-child(even) td { background: #F2F5F9; }
    img { max-width: 100%; }
    code { background: #F2F5F9; padding: 1px 3px; }
    """
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{css}</style></head><body>{body}</body></html>'


def pdf_export(md_path: Path, out_path: Path):
    md = md_path.read_text(encoding="utf-8")
    doc = md_to_html(md, md_path.stem, md_path.parent)
    tmp = out_path.with_suffix(".html")
    tmp.write_text(doc, encoding="utf-8")
    chrome = find_chrome()
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=4000", f"--print-to-pdf={out_path}", tmp.as_uri()],
                   check=True, capture_output=True, timeout=180)
    tmp.unlink(missing_ok=True)


def add_inline(par, text: str):
    # simple bold/code handling
    for token in re.split(r"(\*\*.+?\*\*|`.+?`)", text):
        if not token:
            continue
        if token.startswith("**") and token.endswith("**"):
            run = par.add_run(token[2:-2]); run.bold = True
        elif token.startswith("`") and token.endswith("`"):
            run = par.add_run(token[1:-1]); run.font.name = "Consolas"
        else:
            par.add_run(token)


def docx_export(md_path: Path, out_path: Path):
    from docx import Document
    from docx.shared import Pt, Inches
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    doc = Document()
    style = doc.styles["Normal"]; style.font.name = "Calibri"; style.font.size = Pt(10)
    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1; continue
        if s.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                p = doc.add_paragraph(lines[i]); p.style = doc.styles["Normal"]
                for r in p.runs: r.font.name = "Consolas"; r.font.size = Pt(8)
                i += 1
            i += 1; continue
        if s.startswith("#"):
            level = len(s) - len(s.lstrip("#"))
            text = s[level:].strip()
            if level == 1:
                p = doc.add_heading(text, level=0)
            else:
                p = doc.add_heading(text, level=min(level - 1, 3))
            i += 1; continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            if len(rows) >= 2:
                rows = [rows[0]] + rows[2:]
                table = doc.add_table(rows=len(rows), cols=len(rows[0])); table.style = "Table Grid"
                for r_idx, row in enumerate(rows):
                    for c_idx, val in enumerate(row):
                        cell = table.cell(r_idx, c_idx)
                        cell.text = ""
                        add_inline(cell.paragraphs[0], val)
                        if r_idx == 0:
                            for run in cell.paragraphs[0].runs: run.bold = True
            continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", s)
        if m:
            img = (md_path.parent / m.group(2)).resolve()
            if img.is_file():
                try: doc.add_picture(str(img), width=Inches(6.2))
                except Exception: pass
            i += 1; continue
        if s.startswith("- ") or s.startswith("* "):
            p = doc.add_paragraph(style="List Bullet"); add_inline(p, s[2:]); i += 1; continue
        # paragraph (join until blank)
        para = [s]; i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("#", "|", "```", "- ", "* ")):
            para.append(lines[i].strip()); i += 1
        p = doc.add_paragraph(); add_inline(p, " ".join(para))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--formats", default="docx,pdf")
    ap.add_argument("--files", nargs="*", default=DEFAULT_FILES)
    ap.add_argument("--output-dir", default="exports")
    args = ap.parse_args()
    formats = [f.strip().lower() for f in args.formats.split(",") if f.strip()]
    unknown = [f for f in formats if f not in ("docx", "pdf")]
    if unknown:
        print(f"unknown format(s): {', '.join(unknown)} (expected docx and/or pdf)", file=sys.stderr)
        return 2
    # Preflight dependencies so a missing tool fails before any partial exports.
    if "pdf" in formats:
        try:
            find_chrome()
        except FileNotFoundError as exc:
            print(f"PDF export unavailable: {exc}", file=sys.stderr)
            return 2
    if "docx" in formats:
        try:
            import docx  # noqa: F401
        except ImportError:
            print("DOCX export unavailable: python-docx not installed (pip install python-docx)", file=sys.stderr)
            return 2
    out_dir = ROOT / args.output_dir
    for name in args.files:
        md = ROOT / name
        if not md.is_file():
            print("missing:", md, file=sys.stderr); continue
        if "docx" in formats:
            out = out_dir / "docx" / (md.stem + ".docx")
            docx_export(md, out); print("wrote", out)
        if "pdf" in formats:
            out = out_dir / "pdf" / (md.stem + ".pdf")
            out.parent.mkdir(parents=True, exist_ok=True)
            pdf_export(md, out); print("wrote", out)


if __name__ == "__main__":
    sys.exit(main() or 0)
