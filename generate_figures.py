"""Figure Generation for TITAN Research.

Generates all 10 publication-quality figures from machine-generated result JSON files.
ALL figures are derived programmatically — no manually created data.

Figures:
    1. Static vs Historical vs Composite performance (bar chart + CI)
    2. Performance across temporal protocols (grouped bar)
    3. Per-repository improvement distribution (box plot)
    4. Ablation study (waterfall / delta chart)
    5. Sensitivity to recency half-life (line)
    6. Sensitivity to bulk commit threshold (line)
    7. Static coverage vs historical benefit (scatter)
    8. Leave-one-repository-out robustness (violin)
    9. Prediction performance vs computational cost (scatter)
    10. Per-query improvement distribution (histogram)

Usage:
    python research/generate_figures.py [--results-dir research/results] [--out research/figures]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

try:
    import matplotlib
    matplotlib.use("Agg")   # Non-interactive backend for server/CI
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    import numpy as np
    HAVE_MATPLOTLIB = True
except ImportError:
    HAVE_MATPLOTLIB = False

FIGURE_DPI = 200
FIGURE_FORMAT = "png"
MODEL_COLORS = {
    "A": "#4e79a7",   # Blue — Static Only
    "B": "#f28e2b",   # Orange — Historical Only
    "C": "#59a14f",   # Green — Static + Historical (no controls)
    "D": "#e15759",   # Red — Historical + Recency
    "E": "#76b7b2",   # Teal — Historical + Bulk Filter
    "F": "#edc948",   # Yellow — Historical + Recency + Bulk
    "G": "#b07aa1",   # Purple — Full Composite (research)
    "H": "#ff9da7",   # Pink — Production
}
MODEL_LABELS = {
    "A": "Static Only",
    "B": "Historical Only",
    "C": "Static+Hist (no ctrl)",
    "D": "Hist+Recency",
    "E": "Hist+BulkFilter",
    "F": "Hist+Recency+Bulk",
    "G": "Full Composite (G)",
    "H": "TITAN v1.2.0 (H)",
}
PRIMARY_MODELS = ["A", "B", "G", "H"]


def _load_json(path: Path) -> dict | list | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _save_fig(fig: "plt.Figure", out_dir: Path, name: str) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{name}.{FIGURE_FORMAT}"
    fig.savefig(path, dpi=FIGURE_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved: {path.name}")
    return path


# ---------------------------------------------------------------------------
# Figure 1 — Model Performance Comparison (Primary Metrics)
# ---------------------------------------------------------------------------

def fig1_model_performance(aggregate_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    agg_file = aggregate_dir / "model_summary.json"
    data = _load_json(agg_file)
    if not data:
        print(f"  [Fig1] Missing: {agg_file}")
        return None

    metrics = ["p1", "r5", "mrr"]
    metric_labels = ["P@1", "R@5", "MRR"]
    models = [m for m in PRIMARY_MODELS if m in data]
    if not models:
        return None

    x = np.arange(len(metrics))
    width = 0.8 / len(models)

    fig, ax = plt.subplots(figsize=(9, 5))
    for i, model_id in enumerate(models):
        vals = [data[model_id].get(m, {}).get("mean", 0) for m in metrics]
        cis = [data[model_id].get(m, {}).get("std", 0) for m in metrics]
        offset = (i - len(models) / 2 + 0.5) * width
        bars = ax.bar(x + offset, vals, width, label=MODEL_LABELS.get(model_id, model_id),
                      color=MODEL_COLORS.get(model_id, "#999"), alpha=0.85, zorder=3)
        ax.errorbar(x + offset, vals, yerr=cis, fmt="none", color="black",
                    capsize=3, linewidth=1.2, zorder=4)

    ax.set_xticks(x)
    ax.set_xticklabels(metric_labels, fontsize=11)
    ax.set_ylabel("Mean Metric Value", fontsize=11)
    ax.set_title("Figure 1 — Model Performance: Static vs Historical vs Composite", fontsize=12)
    ax.legend(loc="upper left", fontsize=9)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    ax.set_ylim(0, min(1.05, ax.get_ylim()[1] * 1.15))
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig1_model_performance")


# ---------------------------------------------------------------------------
# Figure 2 — Performance Across Temporal Protocols
# ---------------------------------------------------------------------------

def fig2_temporal_protocols(aggregate_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(aggregate_dir / "protocol_summary.json")
    if not data:
        print(f"  [Fig2] Missing protocol_summary.json")
        return None

    protocols = ["A", "B", "C", "D", "E"]
    proto_labels = ["80/20 (A)", "70/30 (B)", "90/10 (C)", "Rolling (D)", "2-Year (E)"]
    metric = "mrr"
    models = PRIMARY_MODELS

    x = np.arange(len(protocols))
    width = 0.8 / len(models)

    fig, ax = plt.subplots(figsize=(10, 5))
    for i, model_id in enumerate(models):
        vals = [data.get(p, {}).get(model_id, {}).get(metric, {}).get("mean", 0) for p in protocols]
        offset = (i - len(models) / 2 + 0.5) * width
        ax.bar(x + offset, vals, width, label=MODEL_LABELS.get(model_id, model_id),
               color=MODEL_COLORS.get(model_id, "#999"), alpha=0.85, zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels(proto_labels, fontsize=10)
    ax.set_ylabel("Mean MRR", fontsize=11)
    ax.set_title("Figure 2 — MRR Across Temporal Protocols", fontsize=12)
    ax.legend(fontsize=9)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig2_temporal_protocols")


# ---------------------------------------------------------------------------
# Figure 3 — Per-Repository Improvement Distribution
# ---------------------------------------------------------------------------

def fig3_per_repo_improvement(aggregate_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(aggregate_dir / "repo_summary.json")
    if not data:
        print(f"  [Fig3] Missing repo_summary.json")
        return None

    repos = sorted(data.keys())
    metric = "mrr"
    deltas = []
    repo_labels = []
    for r in repos:
        g_mrr = data[r].get("G", {}).get(metric, {}).get("mean")
        a_mrr = data[r].get("A", {}).get(metric, {}).get("mean")
        if g_mrr is not None and a_mrr is not None:
            deltas.append(g_mrr - a_mrr)
            repo_labels.append(r)

    if not deltas:
        return None

    colors = ["#59a14f" if d > 0 else "#e15759" for d in deltas]
    fig, ax = plt.subplots(figsize=(max(8, len(repos) * 1.2), 5))
    ax.bar(repo_labels, deltas, color=colors, alpha=0.85, zorder=3)
    ax.axhline(0, color="black", linewidth=1, zorder=4)
    ax.set_xlabel("Repository", fontsize=11)
    ax.set_ylabel("ΔMRR (Composite G − Static A)", fontsize=11)
    ax.set_title("Figure 3 — Per-Repository Improvement: Full Composite vs Static-Only (MRR)", fontsize=12)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    plt.xticks(rotation=30, ha="right", fontsize=10)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig3_per_repo_improvement")


# ---------------------------------------------------------------------------
# Figure 4 — Ablation Study
# ---------------------------------------------------------------------------

def fig4_ablation(ablation_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(ablation_dir / "ablation_protocol_A.json")
    if not data:
        print(f"  [Fig4] Missing ablation_protocol_A.json")
        return None

    ablations = [a for a, v in data.get("ablations", {}).items() if v.get("status") == "COMPUTED"]
    if not ablations:
        return None

    metric = "mrr"
    names = [data["ablations"][a]["changed_variable"].replace("_", "\n") for a in ablations]
    deltas = [
        data["ablations"][a].get("metric_deltas", {}).get(metric, {}).get("delta", 0)
        for a in ablations
    ]
    colors = ["#e15759" if d < 0 else "#adb5bd" for d in deltas]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.barh(names, deltas, color=colors, alpha=0.85, zorder=3)
    ax.axvline(0, color="black", linewidth=1, zorder=4)
    ax.set_xlabel("ΔMRR (removing component vs Full Composite G)", fontsize=11)
    ax.set_title("Figure 4 — Ablation Study: Component Contribution to MRR", fontsize=12)
    ax.xaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    red_patch = mpatches.Patch(color="#e15759", alpha=0.85, label="Component improves MRR")
    gray_patch = mpatches.Patch(color="#adb5bd", alpha=0.85, label="Component neutral or hurts")
    ax.legend(handles=[red_patch, gray_patch], fontsize=9)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig4_ablation")


# ---------------------------------------------------------------------------
# Figure 5 — Sensitivity to Recency Half-Life
# ---------------------------------------------------------------------------

def fig5_half_life_sensitivity(robustness_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(robustness_dir / "robustness_analysis.json")
    if not data:
        return None

    agg = data.get("aggregate", {}).get("half_life_sweep", {})
    labels = sorted(agg.keys(), key=lambda x: (999999 if x == "none" else int(x.rstrip("d"))))
    vals = [agg[l].get("mean_mrr", 0) for l in labels]
    x_labels = [l.replace("d", " days").replace("none", "No decay") for l in labels]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x_labels, vals, "o-", color="#b07aa1", linewidth=2, markersize=7, zorder=3)
    ax.set_xlabel("Recency Half-Life", fontsize=11)
    ax.set_ylabel("Mean MRR (across repos)", fontsize=11)
    ax.set_title("Figure 5 — Sensitivity to Recency Half-Life Parameter", fontsize=12)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig5_half_life_sensitivity")


# ---------------------------------------------------------------------------
# Figure 6 — Sensitivity to Bulk Commit Threshold
# ---------------------------------------------------------------------------

def fig6_bulk_sensitivity(robustness_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(robustness_dir / "robustness_analysis.json")
    if not data:
        return None

    agg = data.get("aggregate", {}).get("bulk_threshold_sweep", {})
    labels = sorted(agg.keys(), key=lambda x: (999999 if x == "unlimited" else int(x.replace("max", ""))))
    vals = [agg[l].get("mean_mrr", 0) for l in labels]
    x_labels = [l.replace("max", "max=").replace("unlimited", "∞") for l in labels]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x_labels, vals, "s-", color="#f28e2b", linewidth=2, markersize=7, zorder=3)
    ax.set_xlabel("Bulk Commit Max Files Threshold", fontsize=11)
    ax.set_ylabel("Mean MRR (across repos)", fontsize=11)
    ax.set_title("Figure 6 — Sensitivity to Bulk Commit Threshold", fontsize=12)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig6_bulk_sensitivity")


# ---------------------------------------------------------------------------
# Figure 7 — Static Coverage vs Historical Benefit
# ---------------------------------------------------------------------------

def fig7_coverage_vs_benefit(aggregate_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(aggregate_dir / "repo_summary.json")
    if not data:
        return None

    xs, ys, labels = [], [], []
    for repo, rdata in data.items():
        resolution = rdata.get("static_resolution_rate")
        delta_mrr = rdata.get("delta_mrr_G_vs_A")
        if resolution is not None and delta_mrr is not None:
            xs.append(resolution)
            ys.append(delta_mrr)
            labels.append(repo)

    if len(xs) < 3:
        return None

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(xs, ys, s=80, alpha=0.8, color="#4e79a7", zorder=3)
    for x, y, lbl in zip(xs, ys, labels):
        ax.annotate(lbl, (x, y), textcoords="offset points", xytext=(5, 5), fontsize=9)
    ax.axhline(0, color="gray", linewidth=1, linestyle="--", zorder=2)
    ax.set_xlabel("Static Resolution Rate", fontsize=11)
    ax.set_ylabel("ΔMRR (G − A)", fontsize=11)
    ax.set_title("Figure 7 — Static Coverage vs Historical Benefit", fontsize=12)
    ax.yaxis.grid(True, linestyle="--", alpha=0.4, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig7_coverage_vs_benefit")


# ---------------------------------------------------------------------------
# Figure 8 — Leave-One-Out Robustness
# ---------------------------------------------------------------------------

def fig8_leave_one_out(falsification_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    data = _load_json(falsification_dir / "leave_one_out.json")
    if not data:
        return None

    repos_removed = sorted([k for k, v in data.items() if isinstance(v, dict)])
    mrr_vals = [data[r].get("G_vs_A_delta_mrr", 0) for r in repos_removed]
    full_delta = data.get("_full_corpus_delta_mrr", 0) if isinstance(data.get("_full_corpus_delta_mrr"), (int, float)) else 0.0

    fig, ax = plt.subplots(figsize=(max(8, len(repos_removed) * 1.2), 5))
    colors = ["#e15759" if v < 0 else "#4e79a7" for v in mrr_vals]
    ax.bar(repos_removed, mrr_vals, color=colors, alpha=0.85, zorder=3)
    ax.axhline(full_delta, color="black", linewidth=2, linestyle="--",
               label=f"Full corpus ΔMRR = {full_delta:.4f}", zorder=4)
    ax.axhline(0, color="gray", linewidth=1, zorder=3)
    ax.set_xlabel("Repository Left Out", fontsize=11)
    ax.set_ylabel("ΔMRR (G − A) with repo removed", fontsize=11)
    ax.set_title("Figure 8 — Leave-One-Repository-Out Robustness", fontsize=12)
    ax.legend(fontsize=9)
    ax.yaxis.grid(True, linestyle="--", alpha=0.5, zorder=0)
    ax.set_axisbelow(True)
    plt.xticks(rotation=30, ha="right", fontsize=10)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig8_leave_one_out")


# ---------------------------------------------------------------------------
# Figure 9 — Prediction Performance vs Computational Cost
# ---------------------------------------------------------------------------

def fig9_perf_vs_cost(performance_dir: Path, aggregate_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    perf = _load_json(performance_dir / "cost_analysis.json")
    agg = _load_json(aggregate_dir / "model_summary.json")
    if not perf or not agg:
        return None

    models = [m for m in ["A", "B", "C", "G", "H"] if m in perf and m in agg]
    xs = [perf[m].get("query_latency_ms", 0) for m in models]
    ys = [agg[m].get("mrr", {}).get("mean", 0) for m in models]
    lbls = [MODEL_LABELS.get(m, m) for m in models]

    fig, ax = plt.subplots(figsize=(8, 6))
    for x, y, lbl, m in zip(xs, ys, lbls, models):
        ax.scatter(x, y, s=120, color=MODEL_COLORS.get(m, "#999"), alpha=0.9, zorder=3)
        ax.annotate(lbl, (x, y), textcoords="offset points", xytext=(6, 4), fontsize=9)
    ax.set_xlabel("Query Latency (ms)", fontsize=11)
    ax.set_ylabel("Mean MRR", fontsize=11)
    ax.set_title("Figure 9 — MRR vs Query Latency", fontsize=12)
    ax.xaxis.grid(True, linestyle="--", alpha=0.4, zorder=0)
    ax.yaxis.grid(True, linestyle="--", alpha=0.4, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig9_perf_vs_cost")


# ---------------------------------------------------------------------------
# Figure 10 — Per-Query Improvement Distribution (G - A)
# ---------------------------------------------------------------------------

def fig10_per_query_distribution(per_query_dir: Path, out_dir: Path) -> Path | None:
    if not HAVE_MATPLOTLIB:
        return None

    def load_mrr(model_id: str) -> dict:
        result = {}
        for path in sorted(per_query_dir.glob(f"**/model_{model_id}_per_query.json")):
            try:
                rows = json.loads(path.read_text(encoding="utf-8"))
                for r in rows:
                    key = (r.get("repo"), r.get("test_commit_sha"), r.get("query_file"))
                    result[key] = r["metrics"]["mrr"]
            except (OSError, json.JSONDecodeError):
                pass
        return result

    a_map = load_mrr("A")
    g_map = load_mrr("G")
    common = set(a_map) & set(g_map)
    if not common:
        return None

    diffs = [g_map[k] - a_map[k] for k in common]

    n_improve = sum(1 for d in diffs if d > 0)
    n_neutral = sum(1 for d in diffs if d == 0)
    n_hurt = sum(1 for d in diffs if d < 0)
    mean_diff = sum(diffs) / len(diffs)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(diffs, bins=40, color="#b07aa1", alpha=0.75, edgecolor="white", zorder=3)
    ax.axvline(0, color="black", linewidth=1.5, linestyle="--", zorder=4)
    ax.axvline(mean_diff, color="#e15759", linewidth=2, linestyle="-",
               label=f"Mean Δ = {mean_diff:+.4f}", zorder=5)
    ax.set_xlabel("Per-Query ΔMRR (G − A)", fontsize=11)
    ax.set_ylabel("Number of Queries", fontsize=11)
    ax.set_title(
        f"Figure 10 — Per-Query MRR Improvement Distribution\n"
        f"↑{n_improve} improved, ={n_neutral} neutral, ↓{n_hurt} degraded (n={len(diffs)})",
        fontsize=11,
    )
    ax.legend(fontsize=10)
    ax.yaxis.grid(True, linestyle="--", alpha=0.4, zorder=0)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return _save_fig(fig, out_dir, "fig10_per_query_distribution")


# ---------------------------------------------------------------------------
# Main runner
# ---------------------------------------------------------------------------

def generate_all_figures(results_dir: Path, out_dir: Path) -> list[Path]:
    generated = []
    print("Generating publication figures...")

    aggregate_dir = results_dir / "aggregate"
    per_query_dir = results_dir / "per_query"
    robustness_dir = results_dir / "robustness"
    ablation_dir = results_dir / "ablations"
    falsification_dir = results_dir / "falsification"
    performance_dir = results_dir / "performance"

    fig_funcs = [
        ("Fig1",  lambda: fig1_model_performance(aggregate_dir, out_dir)),
        ("Fig2",  lambda: fig2_temporal_protocols(aggregate_dir, out_dir)),
        ("Fig3",  lambda: fig3_per_repo_improvement(aggregate_dir, out_dir)),
        ("Fig4",  lambda: fig4_ablation(ablation_dir, out_dir)),
        ("Fig5",  lambda: fig5_half_life_sensitivity(robustness_dir, out_dir)),
        ("Fig6",  lambda: fig6_bulk_sensitivity(robustness_dir, out_dir)),
        ("Fig7",  lambda: fig7_coverage_vs_benefit(aggregate_dir, out_dir)),
        ("Fig8",  lambda: fig8_leave_one_out(falsification_dir, out_dir)),
        ("Fig9",  lambda: fig9_perf_vs_cost(performance_dir, aggregate_dir, out_dir)),
        ("Fig10", lambda: fig10_per_query_distribution(per_query_dir, out_dir)),
    ]

    for name, fn in fig_funcs:
        try:
            path = fn()
            if path:
                generated.append(path)
                print(f"  [{name}] Generated: {path.name}")
            else:
                print(f"  [{name}] Skipped (missing source data)")
        except Exception as e:
            print(f"  [{name}] ERROR: {e}")

    print(f"\nGenerated {len(generated)}/{len(fig_funcs)} figures.")
    return generated


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate TITAN research figures")
    parser.add_argument("--results-dir", default="research/results")
    parser.add_argument("--out", default="research/figures")
    args = parser.parse_args()

    results_dir = REPO_ROOT / args.results_dir
    out_dir = REPO_ROOT / args.out

    if not HAVE_MATPLOTLIB:
        print("ERROR: matplotlib not available. Install with: pip install matplotlib")
        sys.exit(1)

    generate_all_figures(results_dir=results_dir, out_dir=out_dir)
