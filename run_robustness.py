"""Robustness / Sensitivity Analysis for TITAN Research.

Sweeps:
    recency_half_lives: [30, 90, 180, 365, None]  (days)
    bulk_thresholds:    [5, 10, 20, 50, None]
    history_windows:    [182, 365, 730, None]      (days back from train cutoff)

Reports the complete sensitivity surface — no cherry-picking.
Identifies: stable regions, unstable regions, failure regions.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from research.baselines.models import build_cochange_matrix, rank_model_G
from research.run_metrics import compute_metrics, parse_commits, METRIC_KEYS

# ── PRE-REGISTERED SWEEP CONFIGURATIONS ───────────────────────────────────────
HALF_LIFE_SWEEP = [30.0, 90.0, 180.0, 365.0, None]       # days; None = no decay
BULK_THRESHOLD_SWEEP = [5, 10, 20, 50, None]               # max files; None = unlimited
HISTORY_WINDOW_DAYS_SWEEP = [182, 365, 730, None]          # days back; None = full history
PRIMARY_METRIC = "mrr"
REPORT_METRICS = ["p1", "r5", "mrr"]
# ──────────────────────────────────────────────────────────────────────────────


def _quick_eval(
    query_cases: list[dict],
    cochange_matrix: dict,
    static_graph: dict,
    known_files: set[str],
    max_rank: int = 50,
) -> dict[str, float]:
    """Quick evaluation of a single matrix config on pre-built query cases."""
    metric_accum: dict[str, list[float]] = defaultdict(list)
    for case in query_cases:
        query_file = case["query_file"]
        ground_truth = set(case["ground_truth"])
        predictions = rank_model_G(
            query=query_file,
            static_graph=static_graph,
            cochange_matrix=cochange_matrix,
            known_files=known_files,
        )
        m = compute_metrics(predictions, ground_truth)
        for k, v in m.items():
            metric_accum[k].append(v)

    n = len(query_cases) or 1
    return {k: sum(v) / len(v) for k, v in metric_accum.items()} if metric_accum else {}


def run_robustness_on_repo(
    repo_path: Path,
    train_commits: list[dict],
    test_commits: list[dict],
    known_files: set[str],
    static_graph: dict,
    repo_sha: str,
) -> dict:
    """Sweep all robustness configurations for a single repository."""
    repo_name = repo_path.name
    ref_time = train_commits[-1]["time"] if train_commits else 0

    # Pre-build query cases from test commits (avoid rebuilding each sweep)
    query_cases = []
    for commit in test_commits:
        c_files = [f for f in commit["files"] if f in known_files]
        if len(c_files) < 2 or len(c_files) > 25:
            continue
        for query_file in c_files:
            ground_truth = list(set(c_files) - {query_file})
            if ground_truth:
                query_cases.append({
                    "query_file": query_file,
                    "ground_truth": ground_truth,
                    "commit_sha": commit["sha"],
                })

    if not query_cases:
        return {"repo": repo_name, "status": "NO_QUERIES"}

    result: dict = {
        "repo": repo_name,
        "repo_sha": repo_sha,
        "n_query_cases": len(query_cases),
        "half_life_sweep": {},
        "bulk_threshold_sweep": {},
        "history_window_sweep": {},
    }

    # ── Sweep 1: Recency Half-Life (fix bulk=20, full history) ────────────────
    for hl in HALF_LIFE_SWEEP:
        label = f"{int(hl)}d" if hl is not None else "none"
        cm = build_cochange_matrix(
            train_commits, max_files_per_commit=20, half_life_days=hl, ref_time=ref_time
        )
        metrics = _quick_eval(query_cases, cm, static_graph, known_files)
        result["half_life_sweep"][label] = {
            k: round(metrics.get(k, 0.0), 6) for k in REPORT_METRICS
        }

    # ── Sweep 2: Bulk Commit Threshold (fix hl=180d, full history) ────────────
    for cap in BULK_THRESHOLD_SWEEP:
        label = f"max{cap}" if cap is not None else "unlimited"
        cm = build_cochange_matrix(
            train_commits, max_files_per_commit=cap, half_life_days=180.0, ref_time=ref_time
        )
        metrics = _quick_eval(query_cases, cm, static_graph, known_files)
        result["bulk_threshold_sweep"][label] = {
            k: round(metrics.get(k, 0.0), 6) for k in REPORT_METRICS
        }

    # ── Sweep 3: History Window (fix hl=180d, bulk=20) ────────────────────────
    for window_days in HISTORY_WINDOW_DAYS_SWEEP:
        if window_days is not None:
            cutoff_ts = ref_time - window_days * 86400
            windowed_commits = [c for c in train_commits if c["time"] >= cutoff_ts]
            label = f"{window_days}d"
        else:
            windowed_commits = train_commits
            label = "full"

        cm = build_cochange_matrix(
            windowed_commits, max_files_per_commit=20, half_life_days=180.0, ref_time=ref_time
        )
        metrics = _quick_eval(query_cases, cm, static_graph, known_files)
        result["history_window_sweep"][label] = {
            k: round(metrics.get(k, 0.0), 6) for k in REPORT_METRICS
        }

    return result


def classify_stability(values: list[float], metric: str = "mrr") -> str:
    """Classify stability of a sensitivity sweep.

    Returns: 'STABLE' | 'MODERATE' | 'UNSTABLE' | 'INSUFFICIENT_DATA'
    """
    if len(values) < 2:
        return "INSUFFICIENT_DATA"
    mean = sum(values) / len(values)
    if mean == 0:
        return "INSUFFICIENT_DATA"
    cv = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5 / mean
    if cv < 0.05:
        return "STABLE"
    if cv < 0.20:
        return "MODERATE"
    return "UNSTABLE"


def run_robustness_analysis(
    per_query_dir: Path,
    output_dir: Path,
    corpus_repos: list[Path],
    train_test_data: dict,   # {repo_name: {train_commits, test_commits, known_files, static_graph, sha}}
) -> dict:
    """Run full robustness analysis across all corpus repos."""
    full_report: dict = {
        "sweep_configs": {
            "half_life_days": HALF_LIFE_SWEEP,
            "bulk_thresholds": BULK_THRESHOLD_SWEEP,
            "history_window_days": HISTORY_WINDOW_DAYS_SWEEP,
        },
        "repos": {},
        "aggregate": {
            "half_life_sweep": {},
            "bulk_threshold_sweep": {},
            "history_window_sweep": {},
        },
        "stability": {},
    }

    for repo_path in corpus_repos:
        repo_name = repo_path.name
        if repo_name not in train_test_data:
            continue
        data = train_test_data[repo_name]
        repo_result = run_robustness_on_repo(
            repo_path=repo_path,
            train_commits=data["train_commits"],
            test_commits=data["test_commits"],
            known_files=data["known_files"],
            static_graph=data["static_graph"],
            repo_sha=data["sha"],
        )
        full_report["repos"][repo_name] = repo_result

        # Classify stability per sweep type
        stab: dict = {}
        for sweep_type in ["half_life_sweep", "bulk_threshold_sweep", "history_window_sweep"]:
            sweep = repo_result.get(sweep_type, {})
            mrr_vals = [v.get(PRIMARY_METRIC, 0.0) for v in sweep.values()]
            stab[sweep_type] = classify_stability(mrr_vals, PRIMARY_METRIC)
        full_report["stability"][repo_name] = stab

    # Aggregate across repos
    for sweep_type in ["half_life_sweep", "bulk_threshold_sweep", "history_window_sweep"]:
        all_configs = set()
        for repo_result in full_report["repos"].values():
            all_configs.update(repo_result.get(sweep_type, {}).keys())

        for config_label in sorted(all_configs):
            vals = []
            for repo_result in full_report["repos"].values():
                sweep = repo_result.get(sweep_type, {})
                if config_label in sweep:
                    vals.append(sweep[config_label].get(PRIMARY_METRIC, 0.0))
            if vals:
                full_report["aggregate"][sweep_type][config_label] = {
                    "mean_mrr": round(sum(vals) / len(vals), 6),
                    "n_repos": len(vals),
                }

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "robustness_analysis.json"
    out_path.write_text(json.dumps(full_report, indent=2), encoding="utf-8")
    print(f"Robustness analysis written to: {out_path}")
    return full_report
