#!/usr/bin/env python3
"""Generate figures/system_boundary_flow.drawio and .png from model/model_inputs.json."""
from __future__ import annotations

import json
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
FIG.mkdir(parents=True, exist_ok=True)
INPUTS = ROOT / "model" / "model_inputs.json"
if not INPUTS.is_file():
    INPUTS = ROOT / "work" / "model_inputs.json"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def stage_order(data):
    """Screening stages in boundary order, plus full-only stages as extras.

    Generic replacement for the old hard-coded A,B,D,E order with a special
    stage C: order comes from boundary.screening_stages / boundary.full_stages.
    """
    stages = {s["id"]: s for s in data.get("stages", [])}
    boundary = data.get("boundary", {}) or {}
    screening = [sid for sid in (boundary.get("screening_stages") or []) if sid in stages]
    order = screening or list(stages)
    full = [sid for sid in (boundary.get("full_stages") or []) if sid in stages]
    extras = [sid for sid in full if sid not in order]
    return stages, order, extras


def wrap_lines(text, width, max_lines):
    lines = textwrap.wrap(text or "", width=width, break_long_words=True, break_on_hyphens=False)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip("… ") + "…"
    return "\n".join(lines)


def draw_drawio(data):
    stages, order, extras = stage_order(data)
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    n = len(order)
    for i, sid in enumerate(order):
        st = stages[sid]
        x = 40 + i * 220
        cid = f"stage{sid}"
        cells.append(
            f'<mxCell id="{cid}" value="{escape(st["name"])}" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F2F5F9;strokeColor=#0B2A5B;fontSize=14;fontStyle=1;" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="80" width="190" height="110" as="geometry"/></mxCell>'
        )
        if i < n - 1:
            nid = f"edge{i}"
            cells.append(
                f'<mxCell id="{nid}" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;strokeColor=#0B2A5B;" edge="1" parent="1" source="{cid}" target="stage{order[i+1]}">'
                f'<mxGeometry relative="1" as="geometry"/></mxCell>'
            )
    for j, sid in enumerate(extras):
        st = stages[sid]
        cells.append(
            f'<mxCell id="stage{sid}" value="{escape(st["name"])}" style="rounded=1;whiteSpace=wrap;html=1;dashed=1;fillColor=#EAF6FD;strokeColor=#0079B5;fontSize=14;fontStyle=1;" vertex="1" parent="1">'
            f'<mxGeometry x="{40 + j * 430}" y="250" width="410" height="90" as="geometry"/></mxCell>'
        )
    excluded = (data.get("boundary", {}) or {}).get("excluded", [])
    if excluded:
        txt = "Outside the study: " + "; ".join(excluded)
        cells.append(
            f'<mxCell id="outside" value="{escape(txt)}" style="rounded=1;whiteSpace=wrap;html=1;dashed=1;fillColor=#F8FAFC;strokeColor=#9AA7B8;fontSize=12;" vertex="1" parent="1">'
            f'<mxGeometry x="40" y="{380 if extras else 250}" width="400" height="90" as="geometry"/></mxCell>'
        )
    xml = (
        '<mxfile host="app.diagrams.net"><diagram name="System boundary"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1200" pageHeight="600" math="0" shadow="0"><root>'
        + "".join(cells)
        + "</root></mxGraphModel></diagram></mxfile>"
    )
    out = FIG / "system_boundary_flow.drawio"
    out.write_text(xml, encoding="utf-8")
    return out


def draw_png(data):
    stages, order, extras = stage_order(data)
    fig, ax = plt.subplots(figsize=(10.8, 4.3), dpi=180)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    n = len(order)
    w = 0.2 if n == 4 else 0.8 / max(n, 1)
    gap = (0.96 - n * w) / max(n - 1, 1) if n > 1 else 0
    for i, sid in enumerate(order):
        x = 0.02 + i * (w + gap)
        ax.add_patch(Rectangle((x, 0.34), w, 0.54, facecolor="#F2F5F9", edgecolor="#8EA9DB", linewidth=1.4))
        ax.text(x + 0.012, 0.82, f"Stage {sid}", fontsize=8.5, fontweight="bold", color="#0079B5")
        ax.text(x + 0.012, 0.74, wrap_lines(stages[sid]["name"], 16, 3), fontsize=10.5, fontweight="bold", color="#0B2A5B", va="top")
        _desc = stages[sid].get("description", "")
        _first = (_desc.split(". ")[0].rstrip(".") + ".") if _desc else ""
        ax.text(x + 0.012, 0.52, wrap_lines(_first, 30, 5), fontsize=6.8, color="#16233A", va="top")
        if i < n - 1:
            ax.annotate("", xy=(x + w + gap - 0.004, 0.64), xytext=(x + w + 0.003, 0.64),
                        arrowprops=dict(arrowstyle="->", color="#0B2A5B", lw=1.8))
    if extras:
        ew = (0.96 - 0.04 - (len(extras) - 1) * 0.02) / len(extras)
        for j, sid in enumerate(extras):
            x = 0.02 + j * (ew + 0.02)
            ax.add_patch(Rectangle((x, 0.12), ew, 0.22, facecolor="#EAF6FD", edgecolor="#7CC7E8", linestyle="--", linewidth=1.3))
            ax.text(x + 0.012, 0.30, wrap_lines(f"{sid}. " + stages[sid]["name"], 34, 2), fontsize=9.5, fontweight="bold", color="#0B2A5B", va="top")
            ax.text(x + 0.012, 0.185, wrap_lines(stages[sid].get("description", "")[:120], 48, 2), fontsize=7.5, color="#16233A", va="top")
    excluded = (data.get("boundary", {}) or {}).get("excluded", [])
    if excluded:
        footer = wrap_lines("Outside the study: " + "; ".join(excluded), 115, 3)
        ax.text(0.02, 0.11, footer, fontsize=7.5, color="#5A6B7F", va="top")
    fig.tight_layout()
    out = FIG / "system_boundary_flow.png"
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return out


def main():
    data = load(INPUTS)
    print("wrote", draw_drawio(data))
    print("wrote", draw_png(data))


if __name__ == "__main__":
    main()
