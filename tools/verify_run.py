#!/usr/bin/env python3
"""Deterministically verify a finished LCA run folder.

Checks (no LLM, no network):
- model_inputs.json / scenario_inputs.json locate, parse, and (when both the
  model/ and work/ copies exist) agree with each other;
- flow arithmetic: activity_value * factor_value == kg_per_module;
- stage subtotals, t-per-FU roll-ups, screening/full totals from the boundary
  stage lists, shares of full, per-m2 metrics, range ordering;
- emission-factor library values match the flow factor_value/factor_unit;
- scenario/lever/combined pct_change and t-per-FU recompute from the baseline;
- headline totals appear in 01_LCA_REPORT.md (4dp / 2dp / trimmed formats);
- the Excel workbook exists with the expected sheets and live formulas
  (requires openpyxl if available; otherwise this check is skipped with a
  warning, never silently passed);
- expected figures exist, are non-empty PNGs, the .drawio parses as XML, and
  every Markdown image link resolves;
- the five Markdown deliverables exist and contain no unresolved placeholder
  tokens (TODO, TBD, [insert], {{...}}).

Usage: python3 tools/verify_run.py <run_dir> [--json]
Exit code: 0 = PASS, 1 = FAIL.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

TOL = 0.001          # kg/t arithmetic, values are published rounded to 4dp
TOL_PCT = 0.11       # percentages are published rounded to 1dp
TOL_PER_M2 = 0.011   # per-m2 values are published rounded to 2dp

DELIVERABLES = [
    "00_README.md",
    "01_LCA_REPORT.md",
    "02_LCA_DATA_AND_PARAMETERS.md",
    "03_LCA_DATA_AND_PARAMETERS_BRIEF.md",
    "04_PROJECT_RECAP_AND_REPLICATION_GUIDE.md",
]
ALWAYS_FIGURES = [
    "system_boundary_flow.png",
    "system_boundary_flow.drawio",
    "stage_ranking.png",
    "stacked_inputs_by_stage.png",
    "brief_flow.png",
]
BANNED = [
    ("TODO", re.compile(r"\bTODO\b")),
    ("TBD", re.compile(r"\bTBD\b")),
    ("[insert]", re.compile(r"\[insert\]", re.IGNORECASE)),
    ("{{...}}", re.compile(r"\{\{[^}]*\}\}")),
]


def is_num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


class Checker:
    def __init__(self, run_dir: Path):
        self.run = run_dir
        self.issues: list[str] = []
        self.warnings: list[str] = []

    def issue(self, msg: str):
        self.issues.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)

    # -- JSON inputs -----------------------------------------------------
    def load_pair(self, name: str):
        """Return parsed JSON preferring model/, falling back to work/."""
        model_p = self.run / "model" / name
        work_p = self.run / "work" / name
        loaded = {}
        for label, path in (("model", model_p), ("work", work_p)):
            if path.is_file():
                try:
                    loaded[label] = json.loads(path.read_text(encoding="utf-8"))
                except (json.JSONDecodeError, UnicodeDecodeError) as exc:
                    self.issue(f"{name} ({label}/) is not valid JSON: {exc}")
        if not loaded:
            self.issue(f"{name} not found (looked in model/ and work/)")
            return None
        if "model" in loaded and "work" in loaded and loaded["model"] != loaded["work"]:
            self.issue(f"{name}: model/ and work/ copies differ (copy drift)")
        return loaded.get("model", loaded.get("work"))

    # -- arithmetic ------------------------------------------------------
    def check_model(self, data) -> dict:
        info = {"modules": None, "area": None, "screening": None, "full": None}
        if not isinstance(data, dict):
            self.issue("model_inputs.json: top level is not an object")
            return info
        project = data.get("project") or {}
        fu = project.get("functional_unit") or {}
        modules = fu.get("modules")
        if not is_num(modules) or modules <= 0:
            self.issue("model_inputs.json: project.functional_unit.modules missing or not positive")
            modules = None
        info["modules"] = modules
        area = fu.get("area_m2")
        info["area"] = area if is_num(area) and area > 0 else None

        stages = data.get("stages")
        if not isinstance(stages, list) or not stages:
            self.issue("model_inputs.json: stages missing or empty")
            return info
        boundary = data.get("boundary") or {}
        all_ids = [s.get("id") for s in stages if isinstance(s, dict)]
        screening_ids = [s for s in (boundary.get("screening_stages") or all_ids) if s in all_ids]
        full_ids = [s for s in (boundary.get("full_stages") or all_ids) if s in all_ids]
        if not screening_ids:
            self.issue("model_inputs.json: no screening stages resolve against stages[]")
        if not full_ids:
            self.issue("model_inputs.json: no full stages resolve against stages[]")

        factors = {}
        for ef in data.get("emission_factors", []) or []:
            if isinstance(ef, dict) and ef.get("id"):
                factors[ef["id"]] = ef

        subtotals: dict[str, float] = {}
        for st in stages:
            if not isinstance(st, dict):
                self.issue("model_inputs.json: a stage entry is not an object")
                continue
            sid = st.get("id", "?")
            flows = st.get("flows") or []
            flow_sum = 0.0
            for f in flows:
                ref = f.get("ref", "?") if isinstance(f, dict) else "?"
                if not all(is_num(f.get(k)) for k in ("activity_value", "factor_value", "kg_per_module")):
                    self.issue(f"stage {sid} flow {ref}: activity_value/factor_value/kg_per_module must be numbers")
                    continue
                calc = round(f["activity_value"] * f["factor_value"], 4)
                if abs(calc - f["kg_per_module"]) > TOL:
                    self.issue(f"stage {sid} flow {ref}: activity*factor={calc} != kg_per_module={f['kg_per_module']}")
                flow_sum += f["kg_per_module"]
                fid = f.get("factor_id")
                if fid and fid in factors:
                    lib = factors[fid]
                    if is_num(lib.get("value")) and abs(lib["value"] - f["factor_value"]) > TOL:
                        self.issue(f"stage {sid} flow {ref}: factor {fid} value {lib['value']} != flow factor_value {f['factor_value']}")
                    if lib.get("unit") and f.get("factor_unit") and lib["unit"] != f["factor_unit"]:
                        self.issue(f"stage {sid} flow {ref}: factor {fid} unit '{lib['unit']}' != flow factor_unit '{f['factor_unit']}'")
            sub = st.get("subtotal_kg_per_module")
            if not is_num(sub):
                self.issue(f"stage {sid}: subtotal_kg_per_module missing or not a number")
                sub = flow_sum
            elif abs(round(flow_sum, 4) - sub) > TOL:
                self.issue(f"stage {sid}: flows sum to {round(flow_sum, 4)} != subtotal_kg_per_module={sub}")
            subtotals[sid] = sub
            if modules and is_num(st.get("subtotal_t_per_fu")):
                exp = round(sub * modules / 1000, 4)
                if abs(exp - st["subtotal_t_per_fu"]) > TOL:
                    self.issue(f"stage {sid}: subtotal_t_per_fu={st['subtotal_t_per_fu']} != expected {exp}")

        totals = data.get("totals") or {}
        screening = sum(subtotals[s] for s in screening_ids if s in subtotals)
        full = sum(subtotals[s] for s in full_ids if s in subtotals)
        info["screening"], info["full"] = screening, full

        def check_total(key, expected):
            got = totals.get(key)
            if not is_num(got):
                self.issue(f"totals.{key} missing or not a number")
            elif abs(round(expected, 4) - got) > TOL:
                self.issue(f"totals.{key}={got} != recomputed {round(expected, 4)}")

        if modules:
            check_total("screening_kg_per_module", screening)
            check_total("full_kg_per_module", full)
            check_total("screening_t_per_fu", screening * modules / 1000)
            check_total("full_t_per_fu", full * modules / 1000)
            if info["area"]:
                for key, base in (("per_m2_screening_kg", screening), ("per_m2_full_kg", full)):
                    if is_num(totals.get(key)):
                        exp = base * modules / info["area"]
                        if abs(exp - totals[key]) > TOL_PER_M2:
                            self.issue(f"totals.{key}={totals[key]} != recomputed {round(exp, 2)}")
        for st in stages:
            if is_num(st.get("share_full_pct")) and full:
                exp = st["subtotal_kg_per_module"] / full * 100 if is_num(st.get("subtotal_kg_per_module")) else None
                if exp is not None and abs(exp - st["share_full_pct"]) > TOL_PCT:
                    self.issue(f"stage {st.get('id')}: share_full_pct={st['share_full_pct']} != recomputed {round(exp, 1)}")

        ranges = data.get("ranges") or {}
        triples = [
            ("screening", ranges.get("screening_low_kg_per_module"), totals.get("screening_kg_per_module"), ranges.get("screening_high_kg_per_module")),
            ("full", ranges.get("full_low_kg_per_module"), totals.get("full_kg_per_module"), ranges.get("full_high_kg_per_module")),
        ]
        for label, lo, mid, hi in triples:
            if is_num(lo) and is_num(mid) and is_num(hi) and not (lo <= mid <= hi):
                self.issue(f"ranges ({label}): low={lo}, central={mid}, high={hi} are not ordered low <= central <= high")
        return info

    def check_scenarios(self, scen, modules):
        if scen is None:
            return False  # missing file already recorded as an issue
        if not isinstance(scen, dict):
            self.issue("scenario_inputs.json: top level is not an object")
            return False
        base = scen.get("baseline") or {}
        base_kg = base.get("kg_per_module")
        has_rows = bool(scen.get("scenarios") or scen.get("levers") or scen.get("combined_target"))
        if base and not is_num(base_kg):
            self.issue("scenario_inputs.json: baseline.kg_per_module missing or not a number")
        if modules and is_num(base.get("t_per_fu")) and is_num(base_kg):
            exp = base_kg * modules / 1000
            if abs(exp - base["t_per_fu"]) > TOL:
                self.issue(f"scenario baseline: t_per_fu={base['t_per_fu']} != recomputed {round(exp, 4)}")

        def check_entry(label, entry):
            kg = entry.get("kg_per_module")
            if not is_num(kg):
                self.issue(f"scenario {label}: kg_per_module missing or not a number")
                return
            if modules and is_num(entry.get("t_per_fu")):
                exp = kg * modules / 1000
                if abs(exp - entry["t_per_fu"]) > TOL:
                    self.issue(f"scenario {label}: t_per_fu={entry['t_per_fu']} != recomputed {round(exp, 4)}")
            if is_num(entry.get("pct_change")) and is_num(base_kg) and base_kg:
                exp = (kg / base_kg - 1) * 100
                if abs(exp - entry["pct_change"]) > TOL_PCT:
                    self.issue(f"scenario {label}: pct_change={entry['pct_change']} != recomputed {round(exp, 1)}")

        for sc in scen.get("scenarios", []) or []:
            check_entry(str(sc.get("id", sc.get("name", "?"))), sc)
        for lev in scen.get("levers", []) or []:
            check_entry(str(lev.get("id", lev.get("name", "?"))), lev)
        if isinstance(scen.get("combined_target"), dict):
            check_entry("combined_target", scen["combined_target"])
        return has_rows

    # -- deliverables ----------------------------------------------------
    def number_candidates(self, v):
        cands = {f"{v:.4f}", f"{v:.2f}", f"{v:.1f}", f"{v:g}"}
        trimmed = f"{v:.4f}".rstrip("0").rstrip(".")
        if trimmed:
            cands.add(trimmed)
        return cands

    def check_markdown(self, info):
        texts = {}
        for name in DELIVERABLES:
            p = self.run / name
            if not p.is_file():
                self.issue(f"deliverable missing: {name}")
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            texts[name] = text
            for label, rx in BANNED:
                m = rx.search(text)
                if m:
                    self.issue(f"{name}: unresolved placeholder token {label} present")
                    break
        report = texts.get("01_LCA_REPORT.md")
        if report is not None:
            for label, val in (("screening_kg_per_module", info.get("screening")), ("full_kg_per_module", info.get("full"))):
                if is_num(val) and not any(c in report for c in self.number_candidates(val)):
                    self.issue(f"01_LCA_REPORT.md: headline {label}={round(val, 4)} not found in any common format (4dp/2dp/trimmed)")
        # image links resolve
        for name, text in texts.items():
            for target in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
                target = target.strip().strip("<>")
                if target.startswith(("http://", "https://", "data:")):
                    continue
                local = target.split("#")[0]
                if local and not (self.run / local).is_file():
                    self.issue(f"{name}: image link does not resolve: {target}")

    # -- figures ---------------------------------------------------------
    def check_figures(self, scen_has_rows, ranges_complete):
        required = list(ALWAYS_FIGURES)
        if scen_has_rows:
            required.append("scenario_stepdown.png")
        if ranges_complete:
            required.append("hotspots_uncertainty.png")
        for name in required:
            p = self.run / "figures" / name
            if not p.is_file():
                self.issue(f"figure missing: figures/{name}")
                continue
            if p.stat().st_size == 0:
                self.issue(f"figure empty: figures/{name}")
                continue
            if name.endswith(".png") and p.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
                self.issue(f"figure is not a PNG: figures/{name}")
            if name.endswith(".drawio"):
                try:
                    ET.parse(p)
                except ET.ParseError as exc:
                    self.issue(f"figures/{name}: drawio XML does not parse: {exc}")

    # -- Excel -----------------------------------------------------------
    def check_excel(self, stage_ids):
        xlsx_list = sorted((self.run / "model").glob("*_carbon_model.xlsx")) if (self.run / "model").is_dir() else []
        if not xlsx_list:
            self.issue("Excel model missing: model/*_carbon_model.xlsx")
            return
        path = xlsx_list[0]
        try:
            import openpyxl  # noqa: F401
        except ImportError:
            self.warn("openpyxl not installed; Excel sheet/formula checks skipped (install with: pip install openpyxl)")
            return
        from openpyxl import load_workbook

        try:
            wb = load_workbook(path, data_only=False)
        except Exception as exc:  # corrupt zip, bad xml, ...
            self.issue(f"Excel model unreadable ({path.name}): {exc}")
            return
        expected = ["Guide", "Summary", "Functional unit", "Emission factors", "Hotspots", "Scenarios", "Open items"]
        expected += [f"Stage {sid}" for sid in stage_ids]
        for sheet in expected:
            if sheet not in wb.sheetnames:
                self.issue(f"Excel: missing sheet '{sheet}'")
        if "Summary" in wb.sheetnames:
            ws = wb["Summary"]
            for cell in ("B5", "B6", "B7", "B8"):
                v = ws[cell].value
                if not (ws[cell].data_type == "f" or v == 0):
                    self.issue(f"Excel Summary!{cell} should be a live formula (or 0 when no stages resolve), got {v!r}")
            # check rows directly under the 'Check vs model_inputs.json' block:
            # at least the first check row (row 13) should be a formula when present.
            labels = [ws.cell(row=r, column=1).value for r in range(13, 20)]
            if any(isinstance(x, str) and "kg/module" in x or isinstance(x, str) and "t/FU" in x for x in labels):
                if ws["B13"].data_type != "f":
                    self.issue("Excel Summary check row B13 should be a formula (expected 0)")
        for sid in stage_ids:
            sheet = f"Stage {sid}"
            if sheet not in wb.sheetnames:
                continue
            ws = wb[sheet]
            # flow rows start at row 5 with formulas in column I (=ROUND(D*G,4))
            row = 5
            seen_formula = False
            while True:
                label = ws.cell(row=row, column=2).value
                if label == "Stage subtotal":
                    break
                ival = ws.cell(row=row, column=9).value
                if isinstance(ival, str) and ival.startswith("="):
                    seen_formula = True
                    row += 1
                    continue
                break
            if not seen_formula:
                self.issue(f"Excel sheet '{sheet}': no flow formulas found in column I starting at row 5")
            sub_label = ws.cell(row=row, column=2).value
            sub_val = ws.cell(row=row, column=9).value
            if sub_label != "Stage subtotal" or not (isinstance(sub_val, str) and sub_val.startswith("=")):
                self.issue(f"Excel sheet '{sheet}': stage subtotal row/formula not found after flows (row {row})")
        wb.close()

    # -- driver ----------------------------------------------------------
    def run_checks(self):
        if not self.run.is_dir():
            self.issue(f"run directory not found: {self.run}")
            return
        data = self.load_pair("model_inputs.json")
        scen = self.load_pair("scenario_inputs.json")
        info = {"modules": None, "area": None, "screening": None, "full": None}
        stage_ids = []
        ranges_complete = False
        if data is not None:
            info = self.check_model(data)
            stage_ids = [s.get("id") for s in (data.get("stages") or []) if isinstance(s, dict) and s.get("id")]
            ranges = data.get("ranges") or {}
            totals = data.get("totals") or {}
            ranges_complete = all(is_num(ranges.get(k)) for k in (
                "screening_low_kg_per_module", "screening_high_kg_per_module",
                "full_low_kg_per_module", "full_high_kg_per_module")) and \
                is_num(totals.get("screening_kg_per_module")) and is_num(totals.get("full_kg_per_module"))
        scen_has_rows = self.check_scenarios(scen, info.get("modules"))
        self.check_markdown(info)
        self.check_figures(scen_has_rows, ranges_complete)
        self.check_excel(stage_ids)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Verify a finished LCA run folder deterministically.")
    ap.add_argument("run_dir", help="Path to the run folder (containing work/, model/, figures/, deliverables)")
    ap.add_argument("--json", action="store_true", dest="json_output", help="Emit the verdict as JSON")
    args = ap.parse_args(argv)

    checker = Checker(Path(args.run_dir))
    checker.run_checks()
    verdict = "FAIL" if checker.issues else "PASS"
    if args.json_output:
        print(json.dumps({
            "run_dir": str(args.run_dir),
            "verdict": verdict,
            "issues": checker.issues,
            "warnings": checker.warnings,
        }, indent=2))
    else:
        for w in checker.warnings:
            print(f"WARN: {w}")
        for i in checker.issues:
            print(f"FAIL: {i}")
        print(f"{verdict}: {args.run_dir} ({len(checker.issues)} issue(s), {len(checker.warnings)} warning(s))")
    return 1 if checker.issues else 0


if __name__ == "__main__":
    sys.exit(main())
