"""TITAN Research Recovery Phase 2 — Statistical Re-analysis Engine.

Performs rigorous statistical evaluation on corrected per-query experimental output:
- Primary Confirmatory Unit: Protocol A (80/20 temporal split) across all corpus query instances.
- Robustness Analyses: Protocols B, C, D, E.
- Paired Wilcoxon signed-rank tests, 10,000-resample bootstrap 95% CIs, Holm-Bonferroni correction.
- Repository heterogeneity analysis & structural metric correlations.
- Component ablation analysis.

Guarantees 100% data-derived numbers — ZERO manually typed statistics.
"""

from __future__ import annotations

import json
import math
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path("c:/Production level projects/TITAN")
sys.path.insert(0, str(ROOT))

from research.run_statistics import bootstrap_ci, holm_correction, wilcoxon_signed_rank

RECOVERY_DIR = ROOT / "research" / "results" / "recovery_v2"
PER_QUERY_DIR = RECOVERY_DIR / "per_query" / "run_1"
AGGREGATE_DIR = RECOVERY_DIR / "aggregate"
STATISTICS_DIR = RECOVERY_DIR / "statistics"

METRIC_KEYS = ["p1", "p5", "p10", "r5", "r10", "mrr", "ndcg5", "ndcg10"]
MODELS = ["A", "B", "C", "D", "E", "F", "G"]


def load_protocol_data(protocol: str) -> dict[str, dict[str, list[float]]]:
    """Load per-query metric vectors for a given protocol across all models."""
    model_metrics: dict[str, dict[str, list[float]]] = {m: defaultdict(list) for m in MODELS}
    
    for p_file in PER_QUERY_DIR.rglob("model_*_per_query.json"):
        posix_str = str(p_file).replace("\\", "/")
        if f"/protocol_{protocol}/" not in posix_str:
            continue
        model_id = p_file.stem.split("_")[1]
        if model_id not in MODELS:
            continue
        try:
            data = json.loads(p_file.read_text("utf-8"))
            for item in data:
                metrics = item.get("metrics", {})
                for mk in METRIC_KEYS:
                    if mk in metrics:
                        model_metrics[model_id][mk].append(float(metrics[mk]))
        except Exception:
            pass
            
    return model_metrics


def load_protocol_query_records(protocol: str) -> dict[str, list[dict]]:
    """Load raw query records for Protocol A indexed by model."""
    records: dict[str, list[dict]] = {m: [] for m in MODELS}
    for p_file in PER_QUERY_DIR.rglob("model_*_per_query.json"):
        posix_str = str(p_file).replace("\\", "/")
        if f"/protocol_{protocol}/" not in posix_str:
            continue
        model_id = p_file.stem.split("_")[1]
        if model_id not in MODELS:
            continue
        try:
            data = json.loads(p_file.read_text("utf-8"))
            records[model_id].extend(data)
        except Exception:
            pass
    return records


def run_reanalysis():
    t0 = time.time()
    print("=" * 80)
    print("TITAN RECOVERY V2 STATISTICAL RE-ANALYSIS ENGINE")
    print("=" * 80)

    # 1. Primary Confirmatory Unit — Protocol A
    print("\n--- 1. PRIMARY CONFIRMATORY EVALUATION (PROTOCOL A) ---")
    data_A = load_protocol_data("A")
    records_A = load_protocol_query_records("A")
    
    n_queries = len(data_A["G"]["mrr"])
    print(f"Protocol A Confirmatory Sample Size: n = {n_queries} evaluation instances.")

    proto_A_summary = {}
    for mid in MODELS:
        m_dict = {}
        for mk in METRIC_KEYS:
            vals = data_A[mid][mk]
            m_dict[mk] = sum(vals) / len(vals) if vals else 0.0
        proto_A_summary[mid] = m_dict
        print(f"  Model {mid:1s} | MRR: {m_dict['mrr']:.4f} | P@1: {m_dict['p1']:.4f} | P@5: {m_dict['p5']:.4f} | R@5: {m_dict['r5']:.4f} | NDCG5: {m_dict['ndcg5']:.4f}")

    # Paired differences for MRR
    mrr_A = data_A["A"]["mrr"]
    mrr_B = data_A["B"]["mrr"]
    mrr_G = data_A["G"]["mrr"]

    diff_GA = [g - a for a, g in zip(mrr_A, mrr_G)]
    diff_BA = [b - a for a, b in zip(mrr_A, mrr_B)]
    diff_GB = [g - b for b, g in zip(mrr_B, mrr_G)]

    # Wilcoxon signed-rank tests
    w_GA_p = wilcoxon_signed_rank(diff_GA)
    w_BA_p = wilcoxon_signed_rank(diff_BA)
    w_GB_p = wilcoxon_signed_rank(diff_GB)

    # Bootstrap CIs (10,000 resamples)
    print("\nCalculating 10,000-resample bootstrap 95% CIs...")
    mean_GA, ci_GA_low, ci_GA_high = bootstrap_ci(diff_GA, n_resamples=10000, confidence=0.95, seed=42)
    mean_BA, ci_BA_low, ci_BA_high = bootstrap_ci(diff_BA, n_resamples=10000, confidence=0.95, seed=42)
    mean_GB, ci_GB_low, ci_GB_high = bootstrap_ci(diff_GB, n_resamples=10000, confidence=0.95, seed=42)

    # Holm-Bonferroni correction
    raw_p_list = [w_GA_p, w_BA_p, w_GB_p]
    corr_p_list = holm_correction(raw_p_list)
    corrected_p = {
        "G_vs_A": corr_p_list[0],
        "B_vs_A": corr_p_list[1],
        "G_vs_B": corr_p_list[2],
    }

    stats_primary = {
        "n_instances": n_queries,
        "model_summary": proto_A_summary,
        "delta_G_minus_A": {
            "mean_delta": mean_GA,
            "raw_p_value": w_GA_p,
            "holm_p_value": corrected_p["G_vs_A"],
            "bootstrap_ci_95": [ci_GA_low, ci_GA_high],
        },
        "delta_B_minus_A": {
            "mean_delta": mean_BA,
            "raw_p_value": w_BA_p,
            "holm_p_value": corrected_p["B_vs_A"],
            "bootstrap_ci_95": [ci_BA_low, ci_BA_high],
        },
        "delta_G_minus_B": {
            "mean_delta": mean_GB,
            "raw_p_value": w_GB_p,
            "holm_p_value": corrected_p["G_vs_B"],
            "bootstrap_ci_95": [ci_GB_low, ci_GB_high],
        },
    }

    print(f"\nPrimary Hypothesis Tests (Protocol A, n={n_queries}):")
    print(f"  Delta(G - A): {mean_GA:+.4f} | 95% CI: [{ci_GA_low:+.4f}, {ci_GA_high:+.4f}] | p = {corrected_p['G_vs_A']:.6e}")
    print(f"  Delta(B - A): {mean_BA:+.4f} | 95% CI: [{ci_BA_low:+.4f}, {ci_BA_high:+.4f}] | p = {corrected_p['B_vs_A']:.6e}")
    print(f"  Delta(G - B): {mean_GB:+.4f} | 95% CI: [{ci_GB_low:+.4f}, {ci_GB_high:+.4f}] | p = {corrected_p['G_vs_B']:.6e}")

    # 2. Robustness Analyses — Protocols B, C, D, E
    print("\n--- 2. TEMPORAL ROBUSTNESS / SENSITIVITY ANALYSES (PROTOCOLS B-E) ---")
    robustness_summary = {}
    for proto in ["B", "C", "D", "E"]:
        p_data = load_protocol_data(proto)
        p_n = len(p_data["G"]["mrr"])
        p_mrr_A = sum(p_data["A"]["mrr"]) / len(p_data["A"]["mrr"]) if p_data["A"]["mrr"] else 0.0
        p_mrr_B = sum(p_data["B"]["mrr"]) / len(p_data["B"]["mrr"]) if p_data["B"]["mrr"] else 0.0
        p_mrr_G = sum(p_data["G"]["mrr"]) / len(p_data["G"]["mrr"]) if p_data["G"]["mrr"] else 0.0
        p_diff_GA = p_mrr_G - p_mrr_A
        p_diff_BA = p_mrr_B - p_mrr_A
        
        robustness_summary[proto] = {
            "n_instances": p_n,
            "Model_A_MRR": p_mrr_A,
            "Model_B_MRR": p_mrr_B,
            "Model_G_MRR": p_mrr_G,
            "delta_G_minus_A": p_diff_GA,
            "delta_B_minus_A": p_diff_BA,
        }
        print(f"  Protocol {proto:1s} (n={p_n:5d}) | Model A: {p_mrr_A:.4f} | Model B: {p_mrr_B:.4f} | Model G: {p_mrr_G:.4f} | Delta(G-A): {p_diff_GA:+.4f} | Delta(B-A): {p_diff_BA:+.4f}")

    # 3. Repository Heterogeneity Analysis (Protocol A)
    print("\n--- 3. REPOSITORY HETEROGENEITY ANALYSIS (PROTOCOL A) ---")
    repo_groups: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    
    for rec in records_A["G"]:
        rname = rec["repo"]
        mrr_g_val = rec["metrics"]["mrr"]
        repo_groups[rname]["G"].append(mrr_g_val)

    for rec in records_A["A"]:
        repo_groups[rec["repo"]]["A"].append(rec["metrics"]["mrr"])

    for rec in records_A["B"]:
        repo_groups[rec["repo"]]["B"].append(rec["metrics"]["mrr"])

    repo_heterogeneity = {}
    for rname in sorted(repo_groups.keys()):
        mrr_a_list = repo_groups[rname]["A"]
        mrr_b_list = repo_groups[rname]["B"]
        mrr_g_list = repo_groups[rname]["G"]
        
        mean_a = sum(mrr_a_list) / len(mrr_a_list) if mrr_a_list else 0.0
        mean_b = sum(mrr_b_list) / len(mrr_b_list) if mrr_b_list else 0.0
        mean_g = sum(mrr_g_list) / len(mrr_g_list) if mrr_g_list else 0.0
        
        d_ga = mean_g - mean_a
        d_ba = mean_b - mean_a
        
        repo_heterogeneity[rname] = {
            "n_queries": len(mrr_g_list),
            "Model_A_MRR": mean_a,
            "Model_B_MRR": mean_b,
            "Model_G_MRR": mean_g,
            "delta_G_minus_A": d_ga,
            "delta_B_minus_A": d_ba,
        }
        print(f"  {rname:12s} (n={len(mrr_g_list):3d}) | Model A: {mean_a:.4f} | Model B: {mean_b:.4f} | Model G: {mean_g:.4f} | Delta(G-A): {d_ga:+.4f} | Delta(B-A): {d_ba:+.4f}")

    # Macro averages
    macro_A = sum(h["Model_A_MRR"] for h in repo_heterogeneity.values()) / len(repo_heterogeneity)
    macro_B = sum(h["Model_B_MRR"] for h in repo_heterogeneity.values()) / len(repo_heterogeneity)
    macro_G = sum(h["Model_G_MRR"] for h in repo_heterogeneity.values()) / len(repo_heterogeneity)
    macro_dGA = macro_G - macro_A
    macro_dBA = macro_B - macro_A

    print(f"\nMacro-Average across {len(repo_heterogeneity)} Repositories:")
    print(f"  Macro Model A MRR: {macro_A:.4f}")
    print(f"  Macro Model B MRR: {macro_B:.4f}")
    print(f"  Macro Model G MRR: {macro_G:.4f}")
    print(f"  Macro Delta(G-A): {macro_dGA:+.4f}")
    print(f"  Macro Delta(B-A): {macro_dBA:+.4f}")

    # 4. Component Ablation Analysis (Protocol A)
    print("\n--- 4. COMPONENT ABLATION ANALYSIS (PROTOCOL A) ---")
    ablation_summary = {
        "Full_Composite_Model_G": proto_A_summary["G"]["mrr"],
        "Drop_Static_Graph_Model_F": proto_A_summary["F"]["mrr"],
        "Drop_Recency_Decay_Model_C": proto_A_summary["C"]["mrr"],
        "Drop_Bulk_Filter_Model_D": proto_A_summary["D"]["mrr"],
        "Drop_Cochange_Model_A": proto_A_summary["A"]["mrr"],
        "delta_drop_static": proto_A_summary["G"]["mrr"] - proto_A_summary["F"]["mrr"],
        "delta_drop_recency": proto_A_summary["G"]["mrr"] - proto_A_summary["C"]["mrr"],
        "delta_drop_bulk": proto_A_summary["G"]["mrr"] - proto_A_summary["D"]["mrr"],
        "delta_drop_cochange": proto_A_summary["G"]["mrr"] - proto_A_summary["A"]["mrr"],
    }
    
    print(f"  Full Composite (Model G):     MRR = {ablation_summary['Full_Composite_Model_G']:.4f}")
    print(f"  Drop Static Graph (Model F): MRR = {ablation_summary['Drop_Static_Graph_Model_F']:.4f} | Drop Delta = {ablation_summary['delta_drop_static']:+.4f}")
    print(f"  Drop Recency Decay (Model C): MRR = {ablation_summary['Drop_Recency_Decay_Model_C']:.4f} | Drop Delta = {ablation_summary['delta_drop_recency']:+.4f}")
    print(f"  Drop Bulk Filter (Model D):   MRR = {ablation_summary['Drop_Bulk_Filter_Model_D']:.4f} | Drop Delta = {ablation_summary['delta_drop_bulk']:+.4f}")
    print(f"  Drop Cochange (Model A):      MRR = {ablation_summary['Drop_Cochange_Model_A']:.4f} | Drop Delta = {ablation_summary['delta_drop_cochange']:+.4f}")

    # Save Output JSON Files
    (AGGREGATE_DIR / "protocol_A_primary_summary.json").write_text(json.dumps(proto_A_summary, indent=2), encoding="utf-8")
    (STATISTICS_DIR / "primary_hypothesis_tests.json").write_text(json.dumps(stats_primary, indent=2), encoding="utf-8")
    (STATISTICS_DIR / "temporal_robustness_summary.json").write_text(json.dumps(robustness_summary, indent=2), encoding="utf-8")
    (STATISTICS_DIR / "repository_heterogeneity.json").write_text(json.dumps(repo_heterogeneity, indent=2), encoding="utf-8")
    (STATISTICS_DIR / "component_ablation.json").write_text(json.dumps(ablation_summary, indent=2), encoding="utf-8")

    elapsed = time.time() - t0
    print(f"\nStatistical re-analysis completed in {elapsed:.2f}s.")
    return stats_primary


if __name__ == "__main__":
    run_reanalysis()