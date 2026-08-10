"""Ablation Study Runner for TITAN Research.

Tests the isolated contribution of each architectural component by
removing exactly ONE factor at a time from the full composite model (G).

Ablations:
    A_hist:   Remove historical signal        → compare G vs A (static only)
    A_static: Remove static signal            → compare G vs F (historical only, with controls)
    A_decay:  Remove recency decay            → compare G vs model with no decay (E+static)
    A_bulk:   Remove bulk commit filtering    → compare G vs model with no filter (D+static)
    A_spf:    Remove support-first ordering   → compare G vs pure-static-distance ordering
    A_sfb:    Remove static-distance fallback → compare G vs F (historical only, no static)

For each ablation reports:
    - baseline model
    - modified configuration
    - changed variable
    - full metric suite (P@1, P@5, P@10, R@5, R@10, MRR, NDCG@5, NDCG@10)
    - Δ for every metric vs baseline G

All numbers derived from per-query results.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from research.run_metrics import METRIC_KEYS, aggregate_per_query


ABLATION_DEFINITIONS = {
    "A_hist": {
        "name": "Remove Historical Signal",
        "description": "Use static graph only (no co-change information).",
        "baseline_model": "G",
        "ablated_model": "A",
        "changed_variable": "historical_signal",
        "removed": True,
    },
    "A_static": {
        "name": "Remove Static Signal",
        "description": "Use historical + recency + bulk filtering only (no static graph).",
        "baseline_model": "G",
        "ablated_model": "F",
        "changed_variable": "static_graph",
        "removed": True,
    },
    "A_decay": {
        "name": "Remove Recency Decay",
        "description": "Replace decayed co-change with raw counts (no time-decay).",
        "baseline_model": "G",
        "ablated_model": "C_nodecay",  # Static + historical, no decay, with bulk filter
        "changed_variable": "recency_decay",
        "removed": True,
    },
    "A_bulk": {
        "name": "Remove Bulk Commit Filtering",
        "description": "Include all commits regardless of size (no max_files cap).",
        "baseline_model": "G",
        "ablated_model": "C_nobulk",   # Static + historical, with decay, no bulk filter
        "changed_variable": "bulk_commit_filtering",
        "removed": True,
    },
    "A_spf": {
        "name": "Remove Support-First Ordering",
        "description": "Use static graph distance as primary sort key (pure distance ordering).",
        "baseline_model": "G",
        "ablated_model": "A",          # Pure static ordering
        "changed_variable": "support_first_ordering",
        "removed": True,
        "note": "Same as removing historical signal; tests ordering strategy specifically",
    },
    "A_sfb": {
        "name": "Remove Static-Distance Fallback",
        "description": "Historical predictions only; no static fallback for zero-history files.",
        "baseline_model": "G",
        "ablated_model": "F",          # Historical + controls, no static
        "changed_variable": "static_distance_fallback",
        "removed": True,
    },
}


def compute_ablation_delta(
    baseline_agg: dict,
    ablated_agg: dict,
) -> dict:
    """Compute metric deltas: ablated - baseline (negative = ablation hurts)."""
    deltas = {}
    for key in METRIC_KEYS:
        if key in baseline_agg and key in ablated_agg:
            b_mean = baseline_agg[key].get("mean", 0.0)
            a_mean = ablated_agg[key].get("mean", 0.0)
            deltas[key] = {
                "baseline_mean": round(b_mean, 6),
                "ablated_mean": round(a_mean, 6),
                "delta": round(a_mean - b_mean, 6),
                "delta_pct": round(100 * (a_mean - b_mean) / max(b_mean, 1e-9), 2),
            }
    return deltas


def run_ablation_from_per_query(
    per_query_dir: Path,
    output_dir: Path,
    repos: list[str] | None = None,
    protocol: str = "A",
) -> dict:
    """Run ablation analysis from pre-computed per-query JSON files.

    Args:
        per_query_dir: Directory with per-query results.
        output_dir: Where to write ablation results.
        repos: Optional filter on repository names.
        protocol: Which temporal protocol to use for ablations (default: A = 80/20).

    Returns:
        Full ablation report.
    """

    def load_rows(model_id: str) -> list[dict]:
        rows = []
        pattern = f"**/model_{model_id}_per_query.json"
        for path in sorted(per_query_dir.glob(pattern)):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                data = [r for r in data if r.get("protocol") == protocol]
                if repos:
                    data = [r for r in data if r.get("repo") in repos]
                rows.extend(data)
            except (json.JSONDecodeError, OSError):
                continue
        return rows

    report: dict = {
        "protocol": protocol,
        "repos": repos,
        "ablations": {},
        "summary_table": [],
    }

    # Load baseline model G rows
    g_rows = load_rows("G")
    g_agg = aggregate_per_query(g_rows)

    for ablation_id, defn in ABLATION_DEFINITIONS.items():
        ablated_model_id = defn["ablated_model"]

        # Handle synthetic model IDs that require special matrices
        if ablated_model_id in ("C_nodecay", "C_nobulk"):
            # These require custom matrix configurations — mark as needing inline run
            report["ablations"][ablation_id] = {
                **defn,
                "status": "REQUIRES_INLINE_RUN",
                "note": (
                    f"Model '{ablated_model_id}' is a custom configuration requiring "
                    "inline evaluation (not a pre-built model). Run run_all_experiments.py."
                ),
            }
            continue

        ablated_rows = load_rows(ablated_model_id)
        if not ablated_rows:
            report["ablations"][ablation_id] = {
                **defn,
                "status": "NO_DATA",
                "note": f"No per-query data found for model {ablated_model_id}",
            }
            continue

        ablated_agg = aggregate_per_query(ablated_rows)
        deltas = compute_ablation_delta(g_agg, ablated_agg)

        entry = {
            **defn,
            "status": "COMPUTED",
            "n_baseline_queries": g_agg.get("n_queries", 0),
            "n_ablated_queries": ablated_agg.get("n_queries", 0),
            "baseline_metrics": {
                k: round(g_agg[k]["mean"], 6) for k in METRIC_KEYS if k in g_agg
            },
            "ablated_metrics": {
                k: round(ablated_agg[k]["mean"], 6) for k in METRIC_KEYS if k in ablated_agg
            },
            "metric_deltas": deltas,
        }
        report["ablations"][ablation_id] = entry

        # Summary table row
        for primary_metric in ["p1", "r5", "mrr"]:
            if primary_metric in deltas:
                report["summary_table"].append({
                    "ablation": ablation_id,
                    "name": defn["name"],
                    "changed_variable": defn["changed_variable"],
                    "metric": primary_metric,
                    "baseline": deltas[primary_metric]["baseline_mean"],
                    "ablated": deltas[primary_metric]["ablated_mean"],
                    "delta": deltas[primary_metric]["delta"],
                    "interpretation": (
                        "Component helps" if deltas[primary_metric]["delta"] < 0
                        else "Component hurts or neutral"
                    ),
                })

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / f"ablation_protocol_{protocol}.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Ablation report written to: {out_path}")
    return report


def format_ablation_table(report: dict) -> str:
    """Format ablation results as a markdown delta table."""
    lines = [
        "## Ablation Study — Component Contribution Analysis",
        f"Protocol: {report.get('protocol', '?')} | Baseline: Model G (Full Composite)",
        "",
        "| Ablation | Removed Component | Metric | Baseline | Ablated | Δ | Interpretation |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in report.get("summary_table", []):
        delta_str = f"{row['delta']:+.4f}"
        lines.append(
            f"| {row['ablation']} | {row['changed_variable']} | {row['metric']} | "
            f"{row['baseline']:.4f} | {row['ablated']:.4f} | {delta_str} | "
            f"{row['interpretation']} |"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    per_query_dir = REPO_ROOT / "research" / "results" / "per_query"
    output_dir = REPO_ROOT / "research" / "results" / "ablations"

    for proto in ["A", "B", "C"]:
        report = run_ablation_from_per_query(
            per_query_dir=per_query_dir,
            output_dir=output_dir,
            protocol=proto,
        )
        print(format_ablation_table(report))
        print()
