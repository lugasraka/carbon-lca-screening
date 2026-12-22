#!/usr/bin/env python3
"""Generate report and brief figures from model/model_inputs.json and scenario_inputs.json."""
from __future__ import annotations

import json
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
FIG.mkdir(parents=True, exist_ok=True)
INPUTS = ROOT / "model" / "model_inputs.json"
SCENARIOS = ROOT / "model" / "scenario_inputs.json"
if not INPUTS.is_file():
    INPUTS = ROOT / "work" / "model_inputs.json"
if not SCENARIOS.is_file():
    SCENARIOS = ROOT / "work" / "scenario_inputs.json"

NAVY = "#0B2A5B"
ACCENT = "#00A6ED"
MUTED = "#5A6B7F"
PALETTE = ["#0B2A5B", "#00A6ED", "#1F8A6D", "#E8A33D", "#D64545", "#8EA9DB", "#7C3AED", "#B26A10"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#BFBFBF"})


def load(path, default=None):
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    if default is not None:
        return default
    raise FileNotFoundError(path)


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


def reference_label(data):
    """Display label for the reference unit (default 'module')."""
    fu = ((data.get("project") or {}).get("functional_unit") or {})
    label = str(fu.get("reference_unit_label") or "module").strip()
    return label or "module"


def stage_order(data):
    """Screening stages in boundary order, plus full-only stages as extras.

    Generic replacement for the old hard-coded A,B,D,E order with a special
    stage C: the order now comes from boundary.screening_stages /
    boundary.full_stages in model_inputs.json.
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


def stage_ranking(data):
    stages = data.get("stages", [])
    if not stages:
        return
    # Rank descending by subtotal so the chart answers "which stage is biggest".
    ranked = sorted(stages, key=lambda s: -float(s["subtotal_kg_per_module"]))
    names = [f"{s['id']}. {s['name']}" for s in ranked]
    vals = [float(s["subtotal_kg_per_module"]) for s in ranked]
    total = float((data.get("totals") or {}).get("full_kg_per_module") or sum(vals))
    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=180)
    colors = [PALETTE[i % len(PALETTE)] for i in range(len(ranked))]
    ax.barh(names, vals, color=colors, height=0.6)
    ax.set_xlim(0, max(vals) * 1.22)
    for i, v in enumerate(vals):
        share = f" ({v/total*100:.1f}%)" if total else ""
        ax.text(v + max(vals) * 0.015, i, f"{v:.2f}{share}", va="center", fontsize=10, fontweight="bold", color="#262626")
    ax.invert_yaxis()
    ax.set_xlabel(f"kg CO₂e per {reference_label(data)}", color=MUTED)
    ax.grid(axis="x", color="#E5E7EB", zorder=0)
    ax.set_axisbelow(True)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "stage_ranking.png", facecolor="white")
    plt.close(fig)


def stacked_inputs(data):
    stages = data.get("stages", [])
    if not stages:
        return
    # Group flow names across stages, keep the largest 7 contributors named,
    # and aggregate the rest as "Other flows". This caps the legend at 8
    # categories so every colour is used once (the old palette cycling made
    # different flows share colours), and the legend sits below the axes
    # instead of on top of the bars.
    totals_by_flow = {}
    for s in stages:
        for f in s["flows"]:
            totals_by_flow[f["flow"]] = totals_by_flow.get(f["flow"], 0.0) + float(f["kg_per_module"])
    ranked = sorted(totals_by_flow, key=lambda n: -totals_by_flow[n])
    top_names = [n for n in ranked[:7] if totals_by_flow[n] > 0]
    has_other = sum(totals_by_flow[n] for n in ranked[7:]) > 0 if len(ranked) > 7 else False
    categories = top_names + (["Other flows"] if has_other else [])

    fig, ax = plt.subplots(figsize=(9.2, 5.4), dpi=180)
    labels = [f"{s['id']}. {s['name']}" for s in stages]
    left = [0.0] * len(stages)
    for j, name in enumerate(categories):
        vals = []
        for s in stages:
            if name == "Other flows":
                v = sum(float(f["kg_per_module"]) for f in s["flows"] if f["flow"] not in top_names)
            else:
                v = sum(float(f["kg_per_module"]) for f in s["flows"] if f["flow"] == name)
            vals.append(v)
        if sum(vals) == 0:
            continue
        ax.barh(labels, vals, left=left, color=PALETTE[j % len(PALETTE)], height=0.6,
                label=wrap_lines(name, 34, 2))
        left = [a + b for a, b in zip(left, vals)]
    max_total = max(left) if left else 0.0
    ax.set_xlim(0, max_total * 1.14 if max_total else 1)
    for i, s in enumerate(stages):
        ax.text(left[i] + max_total * 0.015, i, f"{float(s['subtotal_kg_per_module']):.2f}",
                va="center", fontsize=9, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlabel(f"kg CO₂e per {reference_label(data)}", color=MUTED)
    ax.grid(axis="x", color="#E5E7EB", zorder=0)
    ax.set_axisbelow(True)
    clean(ax)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(FIG / "stacked_inputs_by_stage.png", facecolor="white", bbox_inches="tight")
    plt.close(fig)


def range_chart(data):
    t = data.get("totals", {}) or {}
    r = data.get("ranges", {}) or {}
    candidates = [
        ("Screening scope", r.get("screening_low_kg_per_module"), t.get("screening_kg_per_module"), r.get("screening_high_kg_per_module")),
        ("Full scope", r.get("full_low_kg_per_module"), t.get("full_kg_per_module"), r.get("full_high_kg_per_module")),
    ]
    rows = [row for row in candidates if all(isinstance(v, (int, float)) for v in row[1:])]
    if not rows:
        return
    # When screening and full ranges are numerically identical (single-scope
    # runs), draw one bar and say so, instead of repeating the same range twice.
    if len(rows) == 2 and all(abs(a - b) < 1e-9 for a, b in zip(rows[0][1:], rows[1][1:])):
        rows = [("Screening and full (identical in this run)",) + rows[0][1:]]
    fig, ax = plt.subplots(figsize=(8.6, 4.0), dpi=180)
    all_vals = [v for row in rows for v in row[1:]]
    span = (max(all_vals) - min(all_vals)) or 1.0
    pad = span * 0.18
    for i, (name, lo, mid, hi) in enumerate(rows):
        ax.barh(i, hi - lo, left=lo, height=0.42, color="#D9E2F3", edgecolor="#8EA9DB", linewidth=1.1)
        ax.plot([mid], [i], "o", color=NAVY, markersize=10)
        ax.text(mid, i - 0.34, f"{mid:.2f} kg", ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=NAVY)
        ax.text(lo - span * 0.02, i, f"{lo:.2f}", ha="right", va="center", fontsize=9.5, color=MUTED)
        ax.text(hi + span * 0.02, i, f"{hi:.2f}", ha="left", va="center", fontsize=9.5, color=MUTED)
    ax.set_xlim(min(all_vals) - pad, max(all_vals) + pad)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows], fontsize=10)
    ax.set_ylim(len(rows) - 0.5, -0.8)
    ax.set_xlabel(f"kg CO₂e per {reference_label(data)} (bar = low to high, dot = central estimate)", color=MUTED)
    ax.grid(axis="x", color="#E5E7EB", zorder=0)
    ax.set_axisbelow(True)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "hotspots_uncertainty.png", facecolor="white")
    plt.close(fig)


def scenario_chart(data, scen):
    if not scen:
        return
    rows = []
    base = scen.get("baseline", {})
    if base:
        rows.append((base.get("name", "Baseline"), float(base.get("kg_per_module", 0)), NAVY))
    for sc in scen.get("scenarios", []):
        rows.append((sc.get("name", "Scenario"), float(sc.get("kg_per_module", 0)), ACCENT))
    for lev in scen.get("levers", []):
        rows.append((lev.get("name", "Lever"), float(lev.get("kg_per_module", 0)), "#1F8A6D"))
    comb = scen.get("combined_target")
    if comb:
        rows.append((comb.get("name", "Combined target"), float(comb.get("kg_per_module", 0)), "#1F8A6D"))
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(9.0, 4.8), dpi=180)
    names = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    colors = [r[2] for r in rows]
    ax.barh(names, vals, color=colors, height=0.6)
    ax.set_xlim(0, max(vals) * 1.24 if vals else 1)
    base_val = float(base.get("kg_per_module")) if isinstance(base.get("kg_per_module"), (int, float)) else (vals[0] if vals else 0)
    for i, v in enumerate(vals):
        if i == 0 or not base_val:
            label = f"{v:.2f} (baseline)"
        else:
            label = f"{v:.2f} ({(v/base_val-1)*100:+.1f}%)"
        ax.text(v + max(vals) * 0.012, i, label, va="center", fontsize=9.5, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlabel(f"kg CO₂e per {reference_label(data)}", color=MUTED)
    ax.grid(axis="x", color="#E5E7EB", zorder=0)
    ax.set_axisbelow(True)
    clean(ax)
    fig.tight_layout()
    fig.savefig(FIG / "scenario_stepdown.png", facecolor="white")
    plt.close(fig)


def brief_flow(data):
    stages, order, extras = stage_order(data)
    if not order and not extras:
        return
    fig, ax = plt.subplots(figsize=(10.5, 3.8), dpi=180)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    n = len(order)
    w = 0.8 / max(n, 1) if n != 4 else 0.19
    gap = (1 - 0.04 - n * w) / max(n - 1, 1) if n > 1 else 0
    for i, sid in enumerate(order):
        x = 0.02 + i * (w + gap)
        ax.add_patch(Rectangle((x, 0.34), w, 0.54, facecolor="#F2F5F9", edgecolor="#8EA9DB", linewidth=1.4))
        ax.text(x + 0.015, 0.82, f"Stage {sid}", fontsize=9, fontweight="bold", color=ACCENT)
        ax.text(x + 0.015, 0.74, wrap_lines(stages[sid]["name"], 16, 3), fontsize=10.5, fontweight="bold", color=NAVY, va="top")
        desc = stages[sid].get("description", "")
        first_sentence = (desc.split(". ")[0].rstrip(".") + ".") if desc else ""
        ax.text(x + 0.015, 0.52, wrap_lines(first_sentence, 30, 5), fontsize=7.2, color="#16233A", va="top")
        if i < n - 1:
            ax.annotate("", xy=(x + w + gap - 0.005, 0.64), xytext=(x + w + 0.004, 0.64),
                        arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.8))
    if extras:
        ew = (0.96 - 0.04 - (len(extras) - 1) * 0.02) / len(extras)
        for j, sid in enumerate(extras):
            x = 0.02 + j * (ew + 0.02)
            ax.add_patch(Rectangle((x, 0.12), ew, 0.22, facecolor="#EAF6FD", edgecolor="#7CC7E8", linestyle="--", linewidth=1.3))
            ax.text(x + 0.015, 0.30, wrap_lines(f"{sid}. " + stages[sid]["name"], 34, 2), fontsize=9.5, fontweight="bold", color=NAVY, va="top")
            ax.text(x + 0.015, 0.185, wrap_lines(stages[sid].get("description", "")[:120], 48, 2), fontsize=7.5, color="#16233A", va="top")
    excluded = (data.get("boundary", {}) or {}).get("excluded", [])
    if excluded:
        footer = wrap_lines("Outside the study: " + "; ".join(excluded), 115, 3)
        ax.text(0.02, 0.11, footer, fontsize=7.5, color=MUTED, va="top")
    fig.tight_layout()
    fig.savefig(FIG / "brief_flow.png", facecolor="white")
    plt.close(fig)


def main():
    data = load(INPUTS)
    scen = load(SCENARIOS, {})
    stage_ranking(data)
    stacked_inputs(data)
    range_chart(data)
    scenario_chart(data, scen)
    brief_flow(data)
    print("figures written to", FIG)


if __name__ == "__main__":
    main()
