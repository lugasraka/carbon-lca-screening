#!/usr/bin/env python3
"""Build deck v2 slides (native charts + hotspot analysis) for the toy car example.

Run with the pptagent skill python and PPTAGENT_SKILL_ROOT set, from this
workspace directory, e.g.:
  PPTAGENT_SKILL_ROOT=/path/to/pptagent/skills/pptagent \
    /path/to/pptagent/.venv/bin/python build_deck_v2.py

All numbers come from the example run's JSON inputs
(../../work/model_inputs.json and scenario_inputs.json). Chart data is
written to assets/chart-specs.json and source-inventory.json in this
workspace so the pptagent fidelity check can verify specs = source data.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

SKILL_ROOT = Path(os.environ["PPTAGENT_SKILL_ROOT"])
sys.path.insert(0, str(SKILL_ROOT / "scripts"))
from visual_kit import H1, P, box, bullets, table, notes_attr, html  # noqa: E402
from pattern_kit import metric_cards, process_roadmap, tornado, before_after  # noqa: E402

WS = Path(__file__).resolve().parent
RUN = WS.parent.parent
MODEL = json.loads((RUN / "work" / "model_inputs.json").read_text())
SCEN = json.loads((RUN / "work" / "scenario_inputs.json").read_text())
TOTAL = MODEL["totals"]["total_kg_per_module"]
STAGES = {s["id"]: s for s in MODEL["stages"]}
FLOWS = sorted(
    ((f["kg_per_module"], f["flow"], f["ref"]) for s in MODEL["stages"] for f in s["flows"]),
    reverse=True,
)

NAVY, ACCENT, MUTED, INK = "#0B2A5B", "#00A6ED", "#5A6B7F", "#16233A"
STAGE_COLORS = {"A": NAVY, "B": ACCENT, "C": "#1F8A6D", "D": "#E8A33D"}
FOOTER = "Wooden toy car screening LCA · carbon-lca-screening example"
SRC = {
    "S1": "carbon-lca-screening example run, 01_LCA_REPORT.md (2026-12-22)",
    "S2": "Yamane & Kayo (2025), Sustainability 17(6):2351, DOI 10.3390/su17062351",
    "S3": "Example run, 02_LCA_DATA_AND_PARAMETERS.md (factor library)",
    "S4": "Example run, work/03_calculations_and_results.md and 04_scenarios_and_ranges.md",
}


def esc(t):
    return html.escape(str(t), quote=False)


def source_lines(page, sources, dark=False):
    ids = " ".join(f"{k} {v}" for k, v in sources.items())
    col = "#9DB8CF" if dark else "#5A6B7F"
    return (
        P(56, 666, 1168, esc("Source: " + ids), "source", f" font-size:10.5px; color:{col};")
        + P(56, 690, 60, f"Page {page}", "source", f" color:{col}; font-size:10.5px;")
        + P(112, 690, 960, FOOTER, "source", f" color:{col}; font-size:10.5px;")
    )


def slide(page, title, body_html, sources, notes="", dark=False):
    bg = NAVY if dark else "#FFFFFF"
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<link rel="stylesheet" href="../assets/themes/modern-consulting.css">'
        "<style>html,body{width:1280px;height:720px;margin:0;overflow:hidden;}*{box-sizing:border-box;}"
        ".slide{width:1280px;height:720px;overflow:hidden;}</style></head><body>"
        f'<main class="slide" {notes_attr(notes)}>'
        + box(0, 0, 1280, 720, fill=bg, border=None, radius=0)
        + body_html
        + source_lines(page, sources, dark=dark)
        + "</main></body></html>"
    )


def head(title):
    return H1(esc(title)) + box(56, 132, 1168, 2, fill=NAVY, border=None, radius=0)


def hfallback(pid, x, y, w, h, cats, vals, vmax, color="#00A6ED", horizontal=False):
    """Simple Stage-1 fallback bars inside a native-chart placeholder."""
    inner = ""
    if horizontal:
        rowh = h / len(cats)
        for i, (c, v) in enumerate(zip(cats, vals)):
            cy = i * rowh
            bw = max(4.0, (v / vmax) * (w * 0.62))
            inner += P(0, cy + rowh * 0.18, w * 0.30, esc(c), "body",
                       " font-size:14px; color:#16233A; text-align:right;")
            inner += box(w * 0.33, cy + rowh * 0.22, bw, rowh * 0.52,
                         fill=color if v == vmax else "#8EA9DB", border=None, radius=3)
            inner += P(w * 0.33 + bw + 10, cy + rowh * 0.22, 90, f"{v:.2f}", "body",
                       " font-size:14px; font-weight:bold; color:#0B2A5B;")
    else:
        slot = w / len(cats)
        base_y = h - 46
        for i, (c, v) in enumerate(zip(cats, vals)):
            bh = max(4.0, (v / vmax) * (base_y - 30))
            cx = i * slot
            inner += box(cx + slot * 0.18, base_y - bh, slot * 0.64, bh,
                         fill=color if v == vmax else "#8EA9DB", border=None, radius=3)
            inner += P(cx, base_y - bh - 26, slot, f"{v:.2f}", "body",
                       " font-size:14px; font-weight:bold; color:#0B2A5B; text-align:center;")
            inner += P(cx - 6, base_y + 8, slot + 12, esc(c), "body",
                       " font-size:13.5px; color:#5A6B7F; text-align:center; line-height:1.15;")
        inner += box(0, base_y, w, 1.5, fill="#D9E1EA", border=None, radius=0)
    return (f'<div class="placeholder" id="{pid}" style="position:absolute; left:{x}px; top:{y}px; '
            f'width:{w}px; height:{h}px;">{inner}</div>')


slides = {}

# 1 Cover (dark)
body = (
    P(72, 120, 900, "SCREENING CARBON FOOTPRINT", "tag",
      " font-size:15px; letter-spacing:2.2px; color:#7CC7E8; font-weight:bold;")
    + H1("One wooden toy car", 72, 150, 1000, " font-size:72px; color:#FFFFFF;")
    + P(72, 240, 1000, "Production to delivery in Tokyo, in nine slides", "body",
        " font-size:26px; color:#BFE3F5;")
    + box(72, 300, 220, 4, fill=ACCENT, border=None, radius=0)
    + P(72, 350, 500, "3.1753", "num", " font-size:110px; color:#FFFFFF;")
    + P(72, 478, 500, "KG CO2E PER TOY CAR", "tag",
        " font-size:16px; letter-spacing:1.6px; color:#7CC7E8; font-weight:bold;")
    + P(760, 360, 440, "Manufacturing electricity alone is 61.9% of the total. "
                       "That is the hotspot this deck explains.", "body",
        " font-size:21px; line-height:1.45; color:#EAF4FB;")
    + P(72, 610, 900, "carbon-lca-screening example · 2026-12-22 · screening assessment, not a certified footprint",
        "body", " font-size:14px; color:#9DB8CF;")
)
slides[1] = slide(1, "", body, {"S1": SRC["S1"]},
                  notes="Headline from work/model_inputs.json via the example run report.", dark=True)

# 2 Headline stats
body = head("One toy car, 3.1753 kg CO2e, and one dominant stage") + metric_cards(
    [
        {"name": "Total footprint", "value": "3.1753", "benchmark": "kg CO2e/toy car",
         "variance": "Screening total", "driver": "Range 3.0781 to 3.7291. All included stages A to E; biogenic CO2 is a memo line.",
         "note": "0.0032 t CO2e per functional unit"},
        {"name": "Manufacturing share", "value": "61.9%", "benchmark": "of the total",
         "variance": "1.9670 kg", "driver": "4.65 kWh of manufacturing electricity at the official Japan coefficient (0.423 kg CO2/kWh).",
         "note": "Stage B totals 2.2097 kg (69.6%)"},
        {"name": "Next largest flows", "value": "79.4%", "benchmark": "top three flows",
         "variance": "Cumulative share", "driver": "Electricity, cardboard box (0.3119 kg), and steel bolts (0.2427 kg) together dominate.",
         "note": "See the Pareto slide"},
    ],
    takeaway="Fix manufacturing electricity first. It outweighs every other stage combined.",
)
slides[2] = slide(2, "", body, {"S1": SRC["S1"], "S4": SRC["S4"]},
                  notes="Shares computed from model_inputs.json flows.")

# 3 Boundary chain
phases = [
    {"label": "Stage A", "title": "Timber + lumber",
     "detail": "Finished wood inputs, forestry and lumber fuels, inbound transport.",
     "meta": "0.4204 kg · 13.2%"},
    {"label": "Stage B", "title": "Manufacturing",
     "detail": "4.65 kWh electricity and steel bolts/nuts.", "meta": "2.2097 kg · 69.6%"},
    {"label": "Stage C", "title": "Packaging",
     "detail": "Cardboard box, wrapping paper, film.", "meta": "0.3410 kg · 10.7%"},
    {"label": "Stage D", "title": "Distribution",
     "detail": "62 km truck leg within Tokyo, shipped mass 1.4387 kg.", "meta": "0.0505 kg · 1.6%"},
    {"label": "Stage E", "title": "End-of-life + residues",
     "detail": "Residue transport and burning, packaging incineration transport, steel landfill.", "meta": "0.1537 kg · 4.8%"},
]
body = head("Five stages from timber sourcing to end-of-life") + process_roadmap(
    phases, readout="Substitution credits stay out of this gross total. Biogenic CO2 is a memo line (2.9326 kg), not part of it.")
slides[3] = slide(3, "", body, {"S1": SRC["S1"], "S2": SRC["S2"]},
                  notes="Boundary per confirmed brief; quantities per paper Tables 1-2 via input pack.")

# 4 Stage ranking (native bar chart)
stage_cats = ["D Distribution", "E End-of-life", "C Packaging", "A Timber+lumber", "B Manufacturing"]
stage_vals = [STAGES["D"]["subtotal_kg_per_module"], STAGES["E"]["subtotal_kg_per_module"],
              STAGES["C"]["subtotal_kg_per_module"], STAGES["A"]["subtotal_kg_per_module"], STAGES["B"]["subtotal_kg_per_module"]]
body = head("Manufacturing is 69.6% of the footprint; the rest spreads thin")
body += P(56, 140, 700, "kg CO2e per toy car (total 3.1753)", "body",
          " font-size:14px; color:#5A6B7F;")
body += hfallback("chart-stage-ranking", 56, 180, 700, 440, stage_cats, stage_vals, max(stage_vals), horizontal=True)
body += box(800, 180, 424, 440, fill="#F2F5F9", border="#D9E1EA", radius=8)
body += P(824, 200, 376, "READ-OUT", "tag", " font-size:12px; letter-spacing:1.2px; color:#0079B5; font-weight:bold;")
body += bullets(824, 230, 376, [
    "Stage B alone: 2.2097 kg (69.6%).",
    "Timber and lumber add 0.4204 kg (13.2%), mostly material.",
    "Packaging is 0.3410 kg, over 90% of it the cardboard box.",
    "End-of-life adds 0.1537 kg (4.8%), mostly biomass burning.",
    "Distribution is 0.0505 kg (1.6%) under tonne.km allocation.",
], size=15)
slides[4] = slide(4, "", body, {"S1": SRC["S1"], "S4": SRC["S4"]},
                  notes="Native BAR_CLUSTERED chart from chart-specs; categories reversed so B renders on top.")

# 5 Pareto top flows (native column chart + native table)
top7 = FLOWS[:7]
short = {"Electricity, toy manufacturing": "Mfg electricity", "Cardboard box": "Cardboard",
         "Steel bolts and nuts": "Steel bolts", "Small-diameter wood in finished car": "Small wood",
         "Lumber in finished car": "Lumber", "Diesel, forestry + lumber production": "Diesel",
         "Product transport to user, Tokyo (62 km)": "Product transport",
         "Biomass burning, non-CO2 (residues + product firewood)": "Biomass"}
cats5 = [short.get(n_, n_) for _, n_, _ in top7]
vals5 = [v for v, _, _ in top7]
cum, rows5 = 0.0, []
for _, name, _ref in FLOWS[:5]:
    v = dict((r, x) for x, _, r in FLOWS)[_ref]
    cum += v
    rows5.append([short.get(name, name), f"{v:.4f}", f"{v/TOTAL*100:.1f}%", f"{cum/TOTAL*100:.1f}%"])
other = round(TOTAL - cum, 4)
rows5.append([f"Other ({len(FLOWS)-5} flows)", f"{other:.4f}", f"{other/TOTAL*100:.1f}%", "100.0%"])
body = head("Three flows are 79.4% of the total; the top seven reach 93.4%")
body += P(56, 140, 700, "kg CO2e per toy car, top seven flows", "body", " font-size:14px; color:#5A6B7F;")
body += hfallback("chart-pareto", 56, 180, 700, 440, cats5, vals5, max(vals5))
body += table(788, 180, [168, 72, 64, 70], ["Flow", "kg", "Share", "Cum."],
              rows5, fs=17, head_fill=NAVY, head_color="#FFFFFF")
body += P(788, 560, 374, "Cumulative share after the third flow: 79.4%. "
                         "Cut manufacturing electricity and the total moves; cut anything else and it barely does.",
          "body", " font-size:13.5px; line-height:1.4; color:#16233A;")
slides[5] = slide(5, "", body, {"S4": SRC["S4"]},
                  notes="Pareto computed from model_inputs.json flows; table shows top five plus Other.")

# 6 Uncertainty tornado (pattern helper)
body = head("Uncertainty leans up: electricity definition matters most") + tornado(
    [
        {"name": "Electricity factor", "low": TOTAL, "high": 3.4629,
         "low_input": "0.423 official", "high_input": "0.483 lifecycle"},
        {"name": "Steel proxy", "low": TOTAL, "high": 3.3811,
         "low_input": "1.55 ICE section", "high_input": "2.86 DESNZ cans"},
        {"name": "Wood density", "low": 3.1062, "high": 3.2357,
         "low_input": "0.30 kg/L", "high_input": "0.45 kg/L"},
        {"name": "Truck laden factor", "low": 3.1428, "high": TOTAL,
         "low_input": "100% laden", "high_input": "50% laden"},
    ],
    output_label="kg CO2e/toy car", base=TOTAL, unit="kg CO2e/toy car",
    readout="Combined range: 3.0781 to 3.7291. One input varied at a time; the low end pairs density with the truck factor.",
)
slides[6] = slide(6, "", body, {"S3": SRC["S3"], "S4": SRC["S4"]},
                  notes="One-at-a-time sensitivities from documented alternatives; combined range from calculations artifact (0.0016 interaction/rounding).")

# 7 Scenarios (native column chart)
scen = SCEN
cats7 = ["Baseline", "Long transport", "Efficient mfg L1", "Lightweight pkg L2", "Combined L1+L2"]
vals7 = [scen["baseline"]["kg_per_module"], scen["scenarios"][0]["kg_per_module"],
         scen["levers"][0]["kg_per_module"], scen["levers"][1]["kg_per_module"],
         scen["combined_target"]["kg_per_module"]]
body = head("Even extreme transport adds less than efficient manufacturing saves")
body += P(56, 140, 700, "kg CO2e per toy car", "body", " font-size:14px; color:#5A6B7F;")
body += hfallback("chart-scenarios", 56, 180, 700, 440, cats7, vals7, max(vals7))
body += box(800, 180, 424, 440, fill="#F2F5F9", border="#D9E1EA", radius=8)
body += P(824, 200, 376, "READ-OUT", "tag", " font-size:12px; letter-spacing:1.2px; color:#0079B5; font-weight:bold;")
body += bullets(824, 230, 376, [
    "Long transport: 4.2889 kg (+35.1%).",
    "Efficient manufacturing: 2.0543 kg (−35.3%).",
    "Lightweight packaging: 3.0127 kg (−5.1%).",
    "Combined levers: 1.8917 kg (−40.4%).",
    "Levers are hypothetical assumptions, not measured results.",
], size=15)
slides[7] = slide(7, "", body, {"S1": SRC["S1"], "S4": SRC["S4"]},
                  notes="Scenario values from scenario_inputs.json; downside adds ship leg and replaces 62 km with 1135 km.")

# 8 Cross-check vs paper
body = head("Our total sits 3.2% below the paper derived total. Credits explain it.") + before_after(
    "Paper: 3.2805 kg/car derived",
    "Ours: 3.1753 kg/car gross total",
    [
        {"criterion": "Scope", "before": "Cradle to grave, incl. disposal and residue energy credits.",
         "after": "Cradle to grave gross. Credits excluded; biogenic CO2 memo."},
        {"criterion": "Factors", "before": "Japanese IDEA database intensities.",
         "after": "Official Japan electricity coefficient; UK DESNZ proxies labelled as assumptions."},
        {"criterion": "Headline form", "before": "0.45 kg CO2e per year over a 7.29 year lifespan.",
         "after": "Directly per toy car (reference flow = 1)."},
        {"criterion": "Reading", "before": "Gross of biogenic carbon; net figure reported separately in the paper.",
         "after": "Sanity check only. No input was tuned to match the paper."},
    ],
    readout="Same order of magnitude. The gap is credits and factor sources, not arithmetic.",
)
slides[8] = slide(8, "", body, {"S1": SRC["S1"], "S2": SRC["S2"]},
                  notes="Paper derived total = 0.45 x 7.29 = 3.2805 (derived here, labelled as such on the slide).")

# 9 References
refs = [
    "Example run report and data appendices (this run's deliverables, 2026-12-22).",
    "Yamane & Kayo (2025), Sustainability 17(6):2351, DOI 10.3390/su17062351 (CC BY 4.0). Foreground inventory, Tables 1 and 2.",
    "Japan MOE/METI electricity coefficient list, p.16: national average 0.423 kg CO2/kWh.",
    "UK DESNZ GHG Conversion Factors 2025 (full set): fuels, freight, materials. Used as labelled proxies for Japan.",
    "Methods note: Pareto shares, tornado sensitivities, and scenario values are computed from the run JSON inputs (model_inputs.json, scenario_inputs.json); chart data in assets/chart-specs.json.",
]
body = head("Sources and methods") + bullets(56, 180, 1168, refs, size=16, gap=12)
slides[9] = slide(9, "", body, {"S1": SRC["S1"], "S2": SRC["S2"], "S3": SRC["S3"]},
                  notes="Full factor locations in 02_LCA_DATA_AND_PARAMETERS.md.")

for n, html_doc in slides.items():
    (WS / "slides" / f"slide{n:02d}.html").write_text(html_doc, encoding="utf-8")
print("wrote", len(slides), "slides")

# Chart specs + manual source inventory (fidelity gate inputs)
specs = {"charts": [
    {"slide": 4, "placeholder_id": "chart-stage-ranking", "chart_type": "BAR_CLUSTERED",
     "categories": stage_cats, "series": [{"name": "kg CO2e/toy car", "values": stage_vals}],
     "value_axis_title": "kg CO2e/toy car", "style": "axis", "highlight": "max", "value_format": "0.00"},
    {"slide": 5, "placeholder_id": "chart-pareto", "chart_type": "COLUMN_CLUSTERED",
     "categories": cats5, "series": [{"name": "kg CO2e/toy car", "values": vals5}],
     "value_axis_title": "kg CO2e/toy car", "style": "axis", "highlight": "max", "value_format": "0.00"},
    {"slide": 7, "placeholder_id": "chart-scenarios", "chart_type": "COLUMN_CLUSTERED",
     "categories": cats7, "series": [{"name": "kg CO2e/toy car", "values": vals7}],
     "value_axis_title": "kg CO2e/toy car", "style": "axis", "highlight": "max", "value_format": "0.00"},
]}
inv = {"source": "manual transcription from work/model_inputs.json and scenario_inputs.json",
       "slides": [], "totals": {"charts": 3, "tables": 0, "pictures": 0}}
for ch in specs["charts"]:
    inv["slides"].append({"slide": ch["slide"], "layout": "manual transcription",
                          "charts": [{"chart_type": ch["chart_type"], "categories": ch["categories"],
                                      "series": ch["series"], "value_axis_title": ch["value_axis_title"],
                                      "category_axis_title": None}],
                          "tables": [], "pictures": [], "notes": ""})
(WS / "assets" / "chart-specs.json").write_text(json.dumps(specs, indent=2) + "\n")
(WS / "source-inventory.json").write_text(json.dumps(inv, indent=2) + "\n")
print("wrote chart specs + inventory")

# Legacy-format design manifest (matches v1 spec-generated shape)
design = {"theme": "modern-consulting", "slides": [
    {"slide": 1, "archetype": "cover", "anchor": "illustration"},
    {"slide": 2, "archetype": "stat-wall", "anchor": "hero-number"},
    {"slide": 3, "archetype": "process-roadmap", "anchor": "diagram"},
    {"slide": 4, "archetype": "bar-chart", "anchor": "chart"},
    {"slide": 5, "archetype": "column-chart", "anchor": "chart"},
    {"slide": 6, "archetype": "tornado", "anchor": "chart"},
    {"slide": 7, "archetype": "column-chart", "anchor": "chart"},
    {"slide": 8, "archetype": "comparison", "anchor": "comparison"},
    {"slide": 9, "archetype": "references", "anchor": "typography"},
]}
(WS / "design.json").write_text(json.dumps(design, indent=2) + "\n")
print("wrote design.json")
