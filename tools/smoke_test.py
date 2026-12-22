#!/usr/bin/env python3
"""End-to-end smoke test for the deterministic core (no LLM involved).

Builds a scratch run from tools/fixtures/minimal-run/ exactly the way the
model-builder/figure-builder subagents would (copy JSONs to model/, copy the
script templates into scripts/, run them), then verifies it with
tools/verify_run.py. Also runs corrupted-copy negative tests (each must FAIL
verification) and an edge-case run with ranges/area/baseline removed (the
scripts must still exit 0).

Usage: python3 tools/smoke_test.py [--keep]
Requires: openpyxl, matplotlib. Optional (skipped with a note when absent):
python-docx + markdown for the DOCX export check, Chrome/Chromium for PDF.
(e.g. in a venv:
  python3 -m venv .venv && .venv/bin/pip install openpyxl matplotlib
  .venv/bin/python tools/smoke_test.py)

Exit code: 0 = all expectations met, 1 = something failed, 2 = missing deps.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FIXTURE = REPO / "tools" / "fixtures" / "minimal-run"
SCRIPT_TEMPLATES = REPO / ".opencode" / "skills" / "carbon-lca-screening" / "scripts"
BUILD_SCRIPTS = ["build_model.py", "make_system_boundary.py", "make_figures.py"]


def run_cmd(args, cwd=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)


def build_run(dest: Path) -> Path:
    """Assemble a scratch run folder from the fixture and build all outputs."""
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(FIXTURE, dest)
    (dest / "model").mkdir(parents=True, exist_ok=True)
    (dest / "scripts").mkdir(parents=True, exist_ok=True)
    # canonical model/ copies, as lca-model-builder does
    for name in ("model_inputs.json", "scenario_inputs.json"):
        shutil.copy2(dest / "work" / name, dest / "model" / name)
    for name in BUILD_SCRIPTS + ["requirements.txt", "README.md"]:
        shutil.copy2(SCRIPT_TEMPLATES / name, dest / "scripts" / name)
    for name in BUILD_SCRIPTS:
        r = run_cmd([sys.executable, str(dest / "scripts" / name)], cwd=dest)
        if r.returncode != 0:
            raise RuntimeError(f"{name} failed:\n{r.stdout}\n{r.stderr}")
    return dest


def mutate_json(run: Path, filename: str, fn):
    for sub in ("model", "work"):
        p = run / sub / filename
        if p.is_file():
            data = json.loads(p.read_text(encoding="utf-8"))
            fn(data)
            p.write_text(json.dumps(data, indent=2), encoding="utf-8")


def verify(run: Path):
    r = run_cmd([sys.executable, str(REPO / "tools" / "verify_run.py"), str(run)])
    return r.returncode, (r.stdout + r.stderr).strip()


def main(argv=None):
    ap = argparse.ArgumentParser(description="Smoke-test the deterministic LCA core.")
    ap.add_argument("--keep", action="store_true", help="Keep the scratch directory and print its path")
    args = ap.parse_args(argv)

    try:
        import matplotlib  # noqa: F401
        import openpyxl  # noqa: F401
    except ImportError:
        print("Missing dependencies. Create a venv and install openpyxl + matplotlib, e.g.:")
        print("  python3 -m venv .venv && .venv/bin/pip install -r .opencode/skills/carbon-lca-screening/scripts/requirements.txt")
        return 2

    failures: list[str] = []
    tmp_ctx = tempfile.TemporaryDirectory(prefix="lca-smoke-") if not args.keep else None
    if tmp_ctx is not None:
        root = Path(tmp_ctx.name)
    else:
        root = Path(tempfile.mkdtemp(prefix="lca-smoke-"))
        print(f"scratch dir (kept): {root}")

    def step(label, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" - {detail}" if detail and not ok else ""))
        if not ok:
            failures.append(label)

    try:
        # harness adapters must be current with their canonical sources
        r = run_cmd([sys.executable, str(REPO / "tools" / "generate_harness_adapters.py"), "--check"])
        step("harness adapters are current (generate_harness_adapters.py --check)", r.returncode == 0, (r.stdout + r.stderr).strip())

        # schemas are at least well-formed JSON
        for schema_name in ("model_inputs.schema.json", "scenario_inputs.schema.json"):
            try:
                json.loads((REPO / "tools" / "schemas" / schema_name).read_text(encoding="utf-8"))
                step(f"schema parses: {schema_name}", True)
            except Exception as exc:
                step(f"schema parses: {schema_name}", False, str(exc))

        # 1. happy path: build + verify
        happy = build_run(root / "happy")
        code, out = verify(happy)
        step("happy-path run verifies PASS", code == 0, out)

        # 2. corrupted arithmetic must FAIL
        bad = root / "bad-arithmetic"
        shutil.copytree(happy, bad)
        def break_flow(d):
            for st in d["stages"]:
                if st["id"] == "B":
                    st["flows"][0]["kg_per_module"] += 1.0
        mutate_json(bad, "model_inputs.json", break_flow)
        code, out = verify(bad)
        step("corrupted flow arithmetic is rejected", code != 0 and "activity*factor" in out, out)

        # 3. banned placeholder token must FAIL
        bad2 = root / "bad-placeholder"
        shutil.copytree(happy, bad2)
        with open(bad2 / "01_LCA_REPORT.md", "a", encoding="utf-8") as fh:
            fh.write("\nTODO: fill this in\n")
        code, out = verify(bad2)
        step("placeholder token in report is rejected", code != 0 and "placeholder" in out, out)

        # 4. missing figure must FAIL
        bad3 = root / "bad-figure"
        shutil.copytree(happy, bad3)
        (bad3 / "figures" / "stage_ranking.png").unlink()
        code, out = verify(bad3)
        step("missing figure is rejected", code != 0 and "stage_ranking" in out, out)

        # 5. edge cases: no ranges, no area_m2, no scenario baseline -> scripts still exit 0
        edge = root / "edge"
        shutil.copytree(FIXTURE, edge)
        (edge / "model").mkdir(parents=True, exist_ok=True)
        (edge / "scripts").mkdir(parents=True, exist_ok=True)
        for name in ("model_inputs.json", "scenario_inputs.json"):
            shutil.copy2(edge / "work" / name, edge / "model" / name)
        for name in BUILD_SCRIPTS + ["requirements.txt", "README.md"]:
            shutil.copy2(SCRIPT_TEMPLATES / name, edge / "scripts" / name)
        mutate_json(edge, "model_inputs.json", lambda d: (d.pop("ranges", None), d["project"]["functional_unit"].pop("area_m2", None), d["project"]["functional_unit"].update({"reference_unit_label": "toy car"})))
        mutate_json(edge, "scenario_inputs.json", lambda d: d.pop("baseline", None))
        edge_ok = True
        edge_detail = ""
        for name in BUILD_SCRIPTS:
            r = run_cmd([sys.executable, str(edge / "scripts" / name)], cwd=edge)
            if r.returncode != 0:
                edge_ok = False
                edge_detail = f"{name}:\n{r.stdout}\n{r.stderr}"
                break
        if edge_ok:
            # the parameterised reference-unit label must reach the workbook
            from openpyxl import load_workbook
            wb = load_workbook(edge / "model" / "minimal-fixture_carbon_model.xlsx")
            unit_text = wb["Summary"]["C5"].value or ""
            wb.close()
            if "toy car" not in unit_text:
                edge_ok = False
                edge_detail = f"Summary unit label is {unit_text!r}, expected it to contain 'toy car'"
        step("edge-case run (no ranges/area/baseline, custom unit label) builds without crashing", edge_ok, edge_detail)

        # 7. optional export branch (docx always when deps present; pdf when Chrome exists)
        export_run = root / "export-test"
        shutil.copytree(happy, export_run)
        shutil.copy2(SCRIPT_TEMPLATES / "export_documents.py", export_run / "scripts" / "export_documents.py")
        try:
            import docx  # noqa: F401
            import markdown  # noqa: F401
            have_docx_deps = True
        except ImportError:
            have_docx_deps = False
        if have_docx_deps:
            r = run_cmd([sys.executable, str(export_run / "scripts" / "export_documents.py"), "--formats", "docx"], cwd=export_run)
            docx_ok = r.returncode == 0
            detail = (r.stdout + r.stderr)[-500:] if not docx_ok else ""
            if docx_ok:
                import zipfile
                docxs = sorted((export_run / "exports" / "docx").glob("*.docx"))
                if len(docxs) != 5:
                    docx_ok, detail = False, f"expected 5 docx files, found {len(docxs)}"
                else:
                    with zipfile.ZipFile(export_run / "exports" / "docx" / "01_LCA_REPORT.docx") as zf:
                        media = [n for n in zf.namelist() if n.startswith("word/media/")]
                    if not media:
                        docx_ok, detail = False, "report docx embeds no images (figures missing)"
            step("export branch: DOCX export embeds figures", docx_ok, detail)
        else:
            print("SKIP: export branch DOCX (python-docx/markdown not installed)")

        chrome = None
        for cand in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
                     "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
            if Path(cand).is_file():
                chrome = cand
                break
        if chrome:
            r = run_cmd([sys.executable, str(export_run / "scripts" / "export_documents.py"), "--formats", "pdf"], cwd=export_run)
            pdf_ok = r.returncode == 0
            detail = (r.stdout + r.stderr)[-500:] if not pdf_ok else ""
            if pdf_ok:
                pdfs = sorted((export_run / "exports" / "pdf").glob("*.pdf"))
                if len(pdfs) != 5:
                    pdf_ok, detail = False, f"expected 5 pdf files, found {len(pdfs)}"
                else:
                    report_pdf = (export_run / "exports" / "pdf" / "01_LCA_REPORT.pdf").read_bytes()
                    if b"/Subtype /Image" not in report_pdf:
                        pdf_ok, detail = False, "report pdf embeds no images (relative figure paths broken?)"
            step("export branch: PDF export embeds figures", pdf_ok, detail)
        else:
            print("SKIP: export branch PDF (no Chrome/Chromium found)")
    finally:
        if tmp_ctx is not None:
            tmp_ctx.cleanup()

    if failures:
        print(f"SMOKE FAIL ({len(failures)} expectation(s) unmet): {failures}")
        return 1
    print("SMOKE PASS: deterministic core builds and verifies; corrupted copies are rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
