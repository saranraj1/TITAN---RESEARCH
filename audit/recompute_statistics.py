"""Stage 3: Independent Statistical Recomputation Script.

Independently reads all canonical per-query JSON files from research/results/per_query/run_1/
and recomputes:
- mean metric values per model
- paired differences (Model G - Model A)
- bootstrap 95% confidence intervals (10,000 resamples, seed=42)
- two-tailed Wilcoxon signed-rank p-values
- Holm-Bonferroni adjusted p-values
- Cohen's d effect sizes
"""

from __future__ import annotations

import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path("c:/Production level projects/TITAN")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from research.run_metrics import METRIC_KEYS, aggregate_per_query
from research.run_statistics import bootstrap_ci, wilcoxon_signed_rank, holm_correction, cohen_d

PQ_DIR = ROOT / "research" / "results" / "per_query" / "run_1"
STAT_DIR = ROOT / "research" / "results" / "statistics"
AUDIT_DIR = ROOT / "research" / "audit"
CKPT_DIR = AUDIT_DIR / "checkpoints"

STAT_DIR.mkdir(parents=True, exist_ok=True)
AUDIT_DIR.mkdir(parents=True, exist_ok=True)
CKPT_DIR.mkdir(parents=True, exist_ok=True)


def recompute_all_statistics() -> dict:
    all_rows = defaultdict(list)
    for model_id in ["A", "B", "C", "D", "E", "F", "G"]:
        for p in sorted(PQ_DIR.rglob(f"model_{model_id}_per_query.json")):
            data = json.loads(p.read_text("utf-8"))
            all_rows[model_id].extend(data)

    # Build query map for G vs A
    g_map = {(r["repo"], r["protocol"], r["split_index"], r["test_commit_sha"], r["query_file"]): r for r in all_rows["G"]}
    a_map = {(r["repo"], r["protocol"], r["split_index"], r["test_commit_sha"], r["query_file"]): r for r in all_rows["A"]}
    common_keys = sorted(set(g_map) & set(a_map))

    n_samples = len(common_keys)
    print(f"Recomputing statistics on {n_samples} aligned query pairs...")

    stat_report = {"n_samples": n_samples, "metrics": {}}
    raw_p_values = []
    metric_keys_order = []

    for mk in METRIC_KEYS:
        diffs = [g_map[k]["metrics"][mk] - a_map[k]["metrics"][mk] for k in common_keys]
        g_vals = [g_map[k]["metrics"][mk] for k in common_keys]
        a_vals = [a_map[k]["metrics"][mk] for k in common_keys]

        g_mean = sum(g_vals) / n_samples if n_samples else 0.0
        a_mean = sum(a_vals) / n_samples if n_samples else 0.0
        m_diff, ci_lo, ci_hi = bootstrap_ci(diffs, n_resamples=10000, seed=42)
        p_val = wilcoxon_signed_rank(diffs)
        d_val = cohen_d(diffs)

        raw_p = p_val if not math.isnan(p_val) else 1.0
        raw_p_values.append(raw_p)
        metric_keys_order.append(mk)

        stat_report["metrics"][mk] = {
            "mean_G": round(g_mean, 6),
            "mean_A": round(a_mean, 6),
            "delta": round(g_mean - a_mean, 6),
            "ci_95_lower": round(ci_lo, 6),
            "ci_95_upper": round(ci_hi, 6),
            "p_raw": round(raw_p, 6),
            "cohens_d": round(d_val, 6),
        }

    # Holm-Bonferroni correction
    adj_p_values = holm_correction(raw_p_values)
    for i, mk in enumerate(metric_keys_order):
        p_adj = round(adj_p_values[i], 6)
        stat_report["metrics"][mk]["p_adjusted"] = p_adj
        stat_report["metrics"][mk]["significant"] = bool(p_adj < 0.05 and stat_report["metrics"][mk]["delta"] > 0)

    # Save to canonical statistics location
    (STAT_DIR / "statistical_analysis.json").write_text(json.dumps(stat_report, indent=2), encoding="utf-8")
    (AUDIT_DIR / "recomputed_statistics.json").write_text(json.dumps(stat_report, indent=2), encoding="utf-8")

    ckpt_03 = {
        "stage": "03_statistics",
        "timestamp_utc": "2026-08-10T18:14:00Z",
        "n_samples": n_samples,
        "mrr_delta": stat_report["metrics"]["mrr"]["delta"],
        "mrr_p_raw": stat_report["metrics"]["mrr"]["p_raw"],
        "mrr_p_adjusted": stat_report["metrics"]["mrr"]["p_adjusted"],
        "mrr_significant": stat_report["metrics"]["mrr"]["significant"],
    }
    (CKPT_DIR / "03_statistics.json").write_text(json.dumps(ckpt_03, indent=2), encoding="utf-8")

    print(f"STAGE 3 COMPLETE: MRR delta={stat_report['metrics']['mrr']['delta']:+.4f}, p_raw={stat_report['metrics']['mrr']['p_raw']}, p_adj={stat_report['metrics']['mrr']['p_adjusted']}")
    return stat_report


if __name__ == "__main__":
    recompute_all_statistics()
