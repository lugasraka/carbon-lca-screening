#!/usr/bin/env python3
"""Build the live Excel screening model from model/model_inputs.json and scenario_inputs.json.

Run from the run folder (or anywhere): python scripts/build_model.py
Output: model/<slug>_carbon_model.xlsx
Requires: openpyxl
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT / "model"
INPUTS = MODEL_DIR / "model_inputs.json"
SCENARIOS = MODEL_DIR / "scenario_inputs.json"
if not INPUTS.is_file():
    INPUTS = ROOT / "work" / "model_inputs.json"
if not SCENARIOS.is_file():
    SCENARIOS = ROOT / "work" / "scenario_inputs.json"

NAVY = "0B2A5B"
ACCENT = "0079B5"
LIGHT = "F2F5F9"
LINE = "D9E1EA"
WHITE = "FFFFFF"
INK = "16233A"
GREEN = "1F8A6D"
AMBER = "B26A10"

thin = Side(style="thin", color=LINE)
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEADER_FILL = PatternFill("solid", fgColor=NAVY)
HEADER_FONT = Font(bold=True, color=WHITE, size=10)
TITLE_FONT = Font(bold=True, color=NAVY, size=14)
SUB_FONT = Font(bold=True, color=NAVY, size=11)
BODY_FONT = Font(color=INK, size=10)
TOTAL_FILL = PatternFill("solid", fgColor="EAF6FD")
TOTAL_FONT = Font(bold=True, color=NAVY, size=10)
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)


def load_json(path: Path, default=None):
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    if default is not None:
        return default
    raise FileNotFoundError(path)


def title(ws, row, text, width_cols=8):
    ws.cell(row=row, column=1, value=text).font = TITLE_FONT
    ws.row_dimensions[row].height = 22


def header(ws, row, headers):
    for col, text in enumerate(headers, 1):
        c = ws.cell(row=row, column=col, value=text)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.border = BORDER
        c.alignment = CENTER
    ws.row_dimensions[row].height = 28


def body(cell, bold=False, fill=None, fmt=None, align=WRAP):
    cell.font = TOTAL_FONT if bold else BODY_FONT
    cell.border = BORDER
    cell.alignment = align
    if fill is not None:
        cell.fill = fill
    if fmt:
        cell.number_format = fmt


def widths(ws, values):
    for i, width in enumerate(values, 1):
        ws.column_dimensions[get_column_letter(i)].width = width


def build():
    data = load_json(INPUTS)
    scen = load_json(SCENARIOS, {})
    project = data["project"]
    fu = project["functional_unit"]
    if fu.get("modules") is None:
        raise ValueError("project.functional_unit.modules is required (units of the reference flow per functional unit)")
    modules = float(fu["modules"])
    if modules <= 0:
        raise ValueError("project.functional_unit.modules must be positive")
    area_raw = fu.get("area_m2")
    area = float(area_raw) if area_raw not in (None, "") else None
    if area is not None and area <= 0:
        area = None
    # Display label for the reference unit (JSON fields stay *_per_module).
    ref_label = str(fu.get("reference_unit_label") or "module").strip() or "module"
    unit_per_ref = f"kg CO2e/{ref_label}"
    per_ref_phrase = f"kg CO2e per {ref_label}"
    slug = project.get("slug", "lca")
    stages = data["stages"]
    boundary = data.get("boundary", {}) or {}
    full_stages = boundary.get("full_stages") or [s["id"] for s in stages]
    screening_stages = boundary.get("screening_stages") or list(full_stages)

    # --- validation of inputs ---
    for st in stages:
        total = 0.0
        for f in st["flows"]:
            calc = round(float(f["activity_value"]) * float(f["factor_value"]), 4)
            if abs(calc - float(f["kg_per_module"])) > 0.0002:
                raise ValueError(f"flow {f.get('ref')} activity*factor != kg_per_module")
            total += float(f["kg_per_module"])
        if abs(round(total, 4) - float(st["subtotal_kg_per_module"])) > 0.0002:
            raise ValueError(f"stage {st['id']} subtotal mismatch")

    wb = Workbook()
    ws = wb.active
    ws.title = "Guide"
    stage_sheets = {}
    stage_subtotal_rows = {}

    # --- stage sheets ---
    for st in stages:
        sid = st["id"]
        sheet_name = f"Stage {sid}"
        ws = wb.create_sheet(sheet_name)
        stage_sheets[sid] = sheet_name
        title(ws, 1, f"Stage {sid} — {st['name']}")
        ws.cell(row=2, column=1, value=st.get("description", "")).font = BODY_FONT
        headers = ["Ref", "Flow", "Activity", "Activity value", "Activity unit", "Factor",
                   "Factor value", "Factor unit", unit_per_ref, "Status", "Notes"]
        header(ws, 4, headers)
        row = 5
        first_flow_row = row
        for f in st["flows"]:
            ws.cell(row=row, column=1, value=f.get("ref", ""))
            ws.cell(row=row, column=2, value=f.get("flow", ""))
            ws.cell(row=row, column=3, value=f.get("activity", ""))
            ws.cell(row=row, column=4, value=float(f["activity_value"]))
            ws.cell(row=row, column=5, value=f.get("activity_unit", ""))
            ws.cell(row=row, column=6, value=f.get("factor_id", ""))
            ws.cell(row=row, column=7, value=float(f["factor_value"]))
            ws.cell(row=row, column=8, value=f.get("factor_unit", ""))
            ws.cell(row=row, column=9, value=f"=ROUND(D{row}*G{row},4)")
            ws.cell(row=row, column=10, value=f.get("status", ""))
            ws.cell(row=row, column=11, value=f.get("notes", ""))
            for col in range(1, 12):
                body(ws.cell(row=row, column=col))
            ws.cell(row=row, column=4).fill = INPUT_FILL
            ws.cell(row=row, column=7).fill = INPUT_FILL
            row += 1
        last_flow_row = row - 1
        subtotal_row = row
        stage_subtotal_rows[sid] = subtotal_row
        ws.cell(row=row, column=2, value="Stage subtotal")
        ws.cell(row=row, column=9, value=f"=ROUND(SUM(I{first_flow_row}:I{last_flow_row}),4)")
        ws.cell(row=row, column=11, value=per_ref_phrase)
        for col in range(1, 12):
            body(ws.cell(row=row, column=col), bold=True, fill=TOTAL_FILL)
        row += 1
        ws.cell(row=row, column=2, value="Stage subtotal per functional unit")
        ws.cell(row=row, column=9, value=f"=ROUND(I{subtotal_row}*{modules}/1000,4)")
        ws.cell(row=row, column=11, value="t CO2e per functional unit")
        for col in range(1, 12):
            body(ws.cell(row=row, column=col), bold=True, fill=TOTAL_FILL)
        widths(ws, [8, 30, 30, 13, 15, 9, 11, 18, 15, 14, 32])
        ws.freeze_panes = "A5"

    # --- Functional unit ---
    ws = wb.create_sheet("Functional unit")
    title(ws, 1, "Functional unit and reference flow")
    # Render whatever functional-unit fields the project actually provides,
    # in JSON order, rather than a fixed list from one historical project.
    _fu_labels = {
        "area_m2": "Area (m2)",
        "modules": "Modules (reference flow units per FU)",
        "reference_unit_label": "Reference unit label (display only)",
        "gwp_horizon": "GWP horizon",
    }
    rows = []
    for _key, _val in fu.items():
        _label = _fu_labels.get(_key, _key.replace("_", " ").strip().capitalize())
        if isinstance(_val, (dict, list)):
            _val = json.dumps(_val, ensure_ascii=False)
        rows.append((_label, _val))
    header(ws, 3, ["Parameter", "Value"])
    for r, (k, v) in enumerate(rows, 4):
        ws.cell(row=r, column=1, value=k)
        ws.cell(row=r, column=2, value=v)
        body(ws.cell(row=r, column=1)); body(ws.cell(row=r, column=2))
    widths(ws, [32, 50])

    # --- Emission factors ---
    ws = wb.create_sheet("Emission factors")
    title(ws, 1, "Emission factors")
    header(ws, 3, ["Ref", "Parameter", "Value", "Unit", "Source", "URL", "Evidence", "Notes"])
    for r, ef in enumerate(data.get("emission_factors", []), 4):
        vals = [ef.get("id", ""), ef.get("parameter", ""), ef.get("value", ""), ef.get("unit", ""),
                ef.get("source", ""), ef.get("url", ""), ef.get("evidence", ""), ef.get("notes", "")]
        for c, v in enumerate(vals, 1):
            ws.cell(row=r, column=c, value=v)
            body(ws.cell(row=r, column=c))
    widths(ws, [8, 30, 12, 18, 36, 30, 18, 30])
    ws.freeze_panes = "A4"

    # --- Summary ---
    ws = wb.create_sheet("Summary", 0)
    title(ws, 1, f"{project.get('name', 'LCA')} — screening carbon footprint")
    ws.cell(row=2, column=1, value=f"Functional unit: {fu.get('description', '')} | GWP horizon: {fu.get('gwp_horizon', 'GWP100')}").font = BODY_FONT
    header(ws, 4, ["Metric", "Value", "Unit", "Note"])
    screen_refs = ",".join(f"'{stage_sheets[s]}'!I{stage_subtotal_rows[s]}" for s in screening_stages if s in stage_subtotal_rows)
    full_refs = ",".join(f"'{stage_sheets[s]}'!I{stage_subtotal_rows[s]}" for s in full_stages if s in stage_subtotal_rows)
    ws.cell(row=5, column=1, value="Screening result (screening stages only)")
    ws.cell(row=5, column=2, value=f"=ROUND(SUM({screen_refs}),4)" if screen_refs else 0)
    ws.cell(row=5, column=3, value=unit_per_ref)
    ws.cell(row=5, column=4, value="Computed from stage subtotals")
    ws.cell(row=6, column=1, value="Screening result per functional unit")
    ws.cell(row=6, column=2, value="=ROUND(B5*" + str(modules) + "/1000,4)")
    ws.cell(row=6, column=3, value="t CO2e/FU")
    ws.cell(row=7, column=1, value="Full result (all full-scope stages)")
    ws.cell(row=7, column=2, value=f"=ROUND(SUM({full_refs}),4)" if full_refs else 0)
    ws.cell(row=7, column=3, value=unit_per_ref)
    ws.cell(row=8, column=1, value="Full result per functional unit")
    ws.cell(row=8, column=2, value="=ROUND(B7*" + str(modules) + "/1000,4)")
    ws.cell(row=8, column=3, value="t CO2e/FU")
    ws.cell(row=9, column=1, value="Screening per m2")
    ws.cell(row=9, column=2, value="=ROUND(B5*" + str(modules) + "/" + str(area) + ",2)" if area else "n/a - no area_m2 in functional unit")
    ws.cell(row=9, column=3, value="kg CO2e/m2")
    ws.cell(row=10, column=1, value="Full result per m2")
    ws.cell(row=10, column=2, value="=ROUND(B7*" + str(modules) + "/" + str(area) + ",2)" if area else "n/a - no area_m2 in functional unit")
    ws.cell(row=10, column=3, value="kg CO2e/m2")
    for r in range(5, 11):
        for c in range(1, 5):
            body(ws.cell(row=r, column=c), bold=(r in (5, 7)), fill=TOTAL_FILL if r in (5, 7) else None)
        ws.cell(row=r, column=2).number_format = "0.0000"
    # expected checks from JSON
    expected = data.get("totals", {})
    ws.cell(row=12, column=1, value="Check vs model_inputs.json").font = SUB_FONT
    checks = [
        (f"Screening kg/{ref_label}", "B5", expected.get("screening_kg_per_module")),
        (f"Full kg/{ref_label}", "B7", expected.get("full_kg_per_module")),
        ("Screening t/FU", "B6", expected.get("screening_t_per_fu")),
        ("Full t/FU", "B8", expected.get("full_t_per_fu")),
    ]
    check_row = 13
    for label, ref, exp in checks:
        if exp is None:
            continue
        ws.cell(row=check_row, column=1, value=label)
        ws.cell(row=check_row, column=2, value=f"=ROUND({ref}-{exp},4)")
        ws.cell(row=check_row, column=3, value="expected 0")
        body(ws.cell(row=check_row, column=1)); body(ws.cell(row=check_row, column=2)); body(ws.cell(row=check_row, column=3))
        check_row += 1
    # stage roll-up
    start = 20
    ws.cell(row=start - 1, column=1, value="Footprint by stage").font = SUB_FONT
    header(ws, start, ["Stage", "Stage name", unit_per_ref, "t CO2e/FU", "Share of full"])
    for i, st in enumerate(stages, start + 1):
        sid = st["id"]
        ws.cell(row=i, column=1, value=sid)
        ws.cell(row=i, column=2, value=st["name"])
        ws.cell(row=i, column=3, value=f"='{stage_sheets[sid]}'!I{stage_subtotal_rows[sid]}")
        ws.cell(row=i, column=4, value=f"=ROUND(C{i}*{modules}/1000,4)")
        ws.cell(row=i, column=5, value=f"=IF($B$7=0,\"\",ROUND(C{i}/$B$7*100,1))")
        for c in range(1, 6):
            body(ws.cell(row=i, column=c))
    # ranges
    rng = data.get("ranges", {})
    rstart = start + len(stages) + 3
    ws.cell(row=rstart, column=1, value="Low and high ranges").font = SUB_FONT
    header(ws, rstart + 1, ["Case", unit_per_ref, "t CO2e/FU", "Note"])
    range_rows = [
        ("Screening low", rng.get("screening_low_kg_per_module"), "Documented low case"),
        ("Screening high", rng.get("screening_high_kg_per_module"), "Documented high case"),
        ("Full low", rng.get("full_low_kg_per_module"), "Includes placeholder low"),
        ("Full high", rng.get("full_high_kg_per_module"), "Includes placeholder high"),
    ]
    for i, (name, val, note) in enumerate(range_rows, rstart + 2):
        ws.cell(row=i, column=1, value=name)
        ws.cell(row=i, column=2, value=val if val is not None else "")
        ws.cell(row=i, column=3, value=f"=ROUND(B{i}*{modules}/1000,4)" if val is not None else "")
        ws.cell(row=i, column=4, value=note if val is not None else "No value in model_inputs.json ranges")
        for c in range(1, 5):
            body(ws.cell(row=i, column=c))
    widths(ws, [44, 38, 16, 30, 16])

    # --- Hotspots ---
    ws = wb.create_sheet("Hotspots")
    title(ws, 1, "Hotspots — stage ranking and input flows")
    header(ws, 3, ["Stage", "Stage name", unit_per_ref, "Share of full"])
    for i, st in enumerate(stages, 4):
        sid = st["id"]
        ws.cell(row=i, column=1, value=sid)
        ws.cell(row=i, column=2, value=st["name"])
        ws.cell(row=i, column=3, value=f"='{stage_sheets[sid]}'!I{stage_subtotal_rows[sid]}")
        ws.cell(row=i, column=4, value=f"=IF(Summary!$B$7=0,\"\",ROUND(C{i}/Summary!$B$7*100,1))")
        for c in range(1, 5):
            body(ws.cell(row=i, column=c))
    frow = len(stages) + 7
    ws.cell(row=frow, column=1, value="Input flows by stage").font = SUB_FONT
    header(ws, frow + 1, ["Stage", "Flow", unit_per_ref, "Share of full"])
    rr = frow + 2
    for st in stages:
        for f in st["flows"]:
            ws.cell(row=rr, column=1, value=st["id"])
            ws.cell(row=rr, column=2, value=f.get("flow", ""))
            ws.cell(row=rr, column=3, value=float(f["kg_per_module"]))
            ws.cell(row=rr, column=4, value=f"=IF(Summary!$B$7=0,\"\",ROUND(C{rr}/Summary!$B$7*100,1))")
            for c in range(1, 5):
                body(ws.cell(row=rr, column=c))
            rr += 1
    widths(ws, [10, 38, 18, 16])

    # --- Scenarios ---
    ws = wb.create_sheet("Scenarios")
    title(ws, 1, "Scenarios and improvement levers")
    base = scen.get("baseline", {}) or {}
    base_kg = base.get("kg_per_module")
    has_base = isinstance(base_kg, (int, float)) and base_kg != 0
    if base:
        ws.cell(row=3, column=1, value="Baseline").font = SUB_FONT
        ws.cell(row=4, column=1, value=base.get("name", "Baseline"))
        ws.cell(row=4, column=2, value=base_kg if isinstance(base_kg, (int, float)) else "")
        ws.cell(row=4, column=3, value=f"=ROUND(B4*{modules}/1000,4)" if has_base else "")
        ws.cell(row=4, column=4, value=f"{unit_per_ref} / t CO2e/FU")
        for c in range(1, 5):
            body(ws.cell(row=4, column=c), bold=True, fill=TOTAL_FILL)
    else:
        ws.cell(row=3, column=1, value="No baseline in scenario_inputs.json - % change columns use pct_change values from JSON where provided.").font = BODY_FONT
    ws.cell(row=6, column=1, value="Scenarios").font = SUB_FONT
    header(ws, 7, ["ID", "Scenario", unit_per_ref, "t CO2e/FU", "% change vs baseline"])
    for i, sc in enumerate(scen.get("scenarios", []), 8):
        ws.cell(row=i, column=1, value=sc.get("id", ""))
        ws.cell(row=i, column=2, value=sc.get("name", ""))
        sc_kg = sc.get("kg_per_module")
        ws.cell(row=i, column=3, value=sc_kg if isinstance(sc_kg, (int, float)) else "")
        ws.cell(row=i, column=4, value=f"=ROUND(C{i}*{modules}/1000,4)" if isinstance(sc_kg, (int, float)) else "")
        if has_base and isinstance(sc_kg, (int, float)):
            ws.cell(row=i, column=5, value=f"=ROUND((C{i}/$B$4-1)*100,1)")
        else:
            ws.cell(row=i, column=5, value=sc.get("pct_change", ""))
        for c in range(1, 6):
            body(ws.cell(row=i, column=c))
    lrow = 8 + len(scen.get("scenarios", [])) + 2
    ws.cell(row=lrow, column=1, value="Levers").font = SUB_FONT
    header(ws, lrow + 1, ["ID", "Lever", "Change", unit_per_ref, "% change vs baseline"])
    for i, lev in enumerate(scen.get("levers", []), lrow + 2):
        ws.cell(row=i, column=1, value=lev.get("id", ""))
        ws.cell(row=i, column=2, value=lev.get("name", ""))
        ws.cell(row=i, column=3, value=lev.get("change", ""))
        lev_kg = lev.get("kg_per_module")
        ws.cell(row=i, column=4, value=lev_kg if isinstance(lev_kg, (int, float)) else "")
        if has_base and isinstance(lev_kg, (int, float)):
            ws.cell(row=i, column=5, value=f"=ROUND((D{i}/$B$4-1)*100,1)")
        else:
            ws.cell(row=i, column=5, value=lev.get("pct_change", ""))
        for c in range(1, 6):
            body(ws.cell(row=i, column=c))
    widths(ws, [10, 34, 46, 16, 18])

    # --- Open items ---
    ws = wb.create_sheet("Open items")
    title(ws, 1, "Open items — what is still missing")
    header(ws, 3, ["#", "Open item", "Why it matters", "Where to enter", "Status"])
    for r, item in enumerate(data.get("open_items", []), 4):
        vals = [item.get("id", ""), item.get("item", ""), item.get("why", ""), item.get("where", ""), item.get("status", "Open")]
        for c, v in enumerate(vals, 1):
            ws.cell(row=r, column=c, value=v)
            body(ws.cell(row=r, column=c))
    widths(ws, [6, 40, 46, 30, 14])

    # --- Guide ---
    ws = wb["Guide"]
    title(ws, 1, "Guide — how to read and use this model")
    lines = [
        "This workbook is a live screening model generated from model/model_inputs.json and model/scenario_inputs.json (copies of the work/ JSON inputs; the scripts also accept the work/ copies).",
        "Yellow-filled cells are editable inputs; totals and kg CO2e values are formulas.",
        f"Stage sheets contain flows, activity values, factors and computed {per_ref_phrase}.",
        "Summary totals are formulas that sum the relevant stage sheets; check rows should equal zero.",
        "Scenarios and open items are listed on their own sheets. Preserve formulas when editing.",
    ]
    for i, line in enumerate(lines, 3):
        ws.cell(row=i, column=1, value=line).font = BODY_FONT
    ws.column_dimensions["A"].width = 120

    wb.calculation.fullCalcOnLoad = True
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    out = MODEL_DIR / f"{slug}_carbon_model.xlsx"
    wb.save(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    build()
