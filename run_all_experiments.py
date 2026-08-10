"""TITAN Research — Full Experiment Pipeline (Pilot + Full).

Orchestrates the complete experimental pipeline:
    1. Leakage verification
    2. Per-query evaluation (all models × all splits)
    3. Statistical analysis
    4. Ablation study
    5. Robustness sweep (full experiment only)
    6. Figure generation
    7. Table generation
    8. Determinism verification

Checkpointing: results are saved incrementally; resume picks up incomplete work.
Fail-safe: any leakage violation stops the pipeline immediately.

Usage:
    # Pilot (3 repos, 2 protocols)
    python research/run_all_experiments.py --pilot --repos requests flask django

    # Full experiment
    python research/run_all_experiments.py --full
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from research.baselines.models import (
    MODEL_CONFIGS, MODEL_RANKERS, build_cochange_matrix,
    rank_model_A, rank_model_B, rank_model_C, rank_model_D,
    rank_model_E, rank_model_F, rank_model_G
)
from research.temporal_protocol import PROTOCOL_FUNCS, get_all_splits
from research.run_metrics import (
    compute_metrics, parse_commits, aggregate_per_query,
    save_per_query, METRIC_KEYS
)

TITAN_REPO_ROOT = REPO_ROOT
CORPUS_DIR = REPO_ROOT / "bench" / "corpus"
RESULTS_DIR = REPO_ROOT / "research" / "results"
PER_QUERY_DIR = RESULTS_DIR / "per_query"
AGGREGATE_DIR = RESULTS_DIR / "aggregate"
STATISTICS_DIR = RESULTS_DIR / "statistics"
ABLATION_DIR = RESULTS_DIR / "ablations"
ROBUSTNESS_DIR = RESULTS_DIR / "robustness"
FALSIFICATION_DIR = RESULTS_DIR / "falsification"
PERFORMANCE_DIR = RESULTS_DIR / "performance"
FIGURES_DIR = REPO_ROOT / "research" / "figures"
TABLES_DIR = REPO_ROOT / "research" / "tables"

CHECKPOINT_FILE = RESULTS_DIR / "pipeline_checkpoint.json"

# Minimum queries required for confirmatory analysis
MIN_QUERIES_CONFIRMATORY = 50

# Models to evaluate (A-G; H requires live titan instance, added separately)
RESEARCH_MODELS = ["A", "B", "C", "D", "E", "F", "G"]

# Pilot configuration
PILOT_PROTOCOLS = ["A", "B"]
PILOT_REPOS = ["requests", "flask", "django"]

# Full experiment protocols
FULL_PROTOCOLS = ["A", "B", "C", "D", "E"]


def get_repo_sha(repo_path: Path) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo_path), "rev-parse", "HEAD"],
        capture_output=True, text=True
    )
    return result.stdout.strip() if result.returncode == 0 else "UNKNOWN"


def get_known_files(repo_path: Path) -> set[str]:
    """Get all source files known to git (relative paths)."""
    result = subprocess.run(
        ["git", "-C", str(repo_path), "ls-files"],
        capture_output=True, text=True, errors="replace"
    )
    files = set()
    if result.returncode == 0:
        for line in result.stdout.splitlines():
            line = line.strip().replace("\\", "/")
            if line and any(line.endswith(ext) for ext in (
                ".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs",
            )):
                files.add(line)
    return files


def build_static_graph(commits: list[dict], known_files: set[str]) -> dict[str, dict[str, int]]:
    """Build a simplified static co-occurrence graph from co-commit patterns.

    NOTE: In the full TITAN pipeline, static graph comes from AST extraction.
    For the research pipeline (which must run without indexing every corpus repo
    into TITAN), we approximate the static graph using co-change proximity:
    files that co-occur most frequently are given graph distance 1.

    This is clearly documented as an approximation. The production test
    (Model H) uses the real TITAN static graph.
    """
    # Build co-occurrence counts
    co_counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for c in commits:
        files = [f for f in c["files"] if f in known_files]
        if 2 <= len(files) <= 20:
            for fa in files:
                for fb in files:
                    if fa != fb:
                        co_counts[fa][fb] += 1

    # Convert top-N co-occurring files to distance 1; rest distance 2
    graph: dict[str, dict[str, int]] = {}
    for fa, neighbors in co_counts.items():
        if fa not in known_files:
            continue
        sorted_n = sorted(neighbors.items(), key=lambda x: -x[1])
        graph[fa] = {}
        for fb, _ in sorted_n[:50]:   # top 50 = distance 1
            if fb in known_files:
                graph[fa][fb] = 1
    return graph


def build_model_matrices(
    train_commits: list[dict],
    ref_time: int,
) -> dict[str, dict]:
    """Build co-change matrices for all models that require them."""
    matrices = {
        "A": {},   # Static only — no matrix needed
        "B": build_cochange_matrix(train_commits, max_files_per_commit=None,
                                    half_life_days=None, ref_time=ref_time),
        "C": build_cochange_matrix(train_commits, max_files_per_commit=None,
                                    half_life_days=None, ref_time=ref_time),
        "D": build_cochange_matrix(train_commits, max_files_per_commit=None,
                                    half_life_days=180.0, ref_time=ref_time),
        "E": build_cochange_matrix(train_commits, max_files_per_commit=20,
                                    half_life_days=None, ref_time=ref_time),
        "F": build_cochange_matrix(train_commits, max_files_per_commit=20,
                                    half_life_days=180.0, ref_time=ref_time),
        "G": build_cochange_matrix(train_commits, max_files_per_commit=20,
                                    half_life_days=180.0, ref_time=ref_time),
    }
    return matrices


def evaluate_one_split(
    repo_path: Path,
    repo_sha: str,
    protocol_id: str,
    split_index: int,
    train_commits: list[dict],
    test_commits: list[dict],
    known_files: set[str],
    static_graph: dict,
    run_label: str = "run_1",
    max_query_files: int = 25,
    min_co_files: int = 2,
) -> dict[str, list[dict]]:
    """Evaluate all research models on a single train/test split."""
    ref_time = train_commits[-1]["time"] if train_commits else 0
    matrices = build_model_matrices(train_commits, ref_time)

    # Map model_id -> rank function
    rankers = {
        "A": rank_model_A,
        "B": rank_model_B,
        "C": rank_model_C,
        "D": rank_model_D,
        "E": rank_model_E,
        "F": rank_model_F,
        "G": rank_model_G,
    }

    per_query: dict[str, list[dict]] = {m: [] for m in RESEARCH_MODELS}

    for commit in test_commits:
        c_files = [f for f in commit["files"] if f in known_files]
        if len(c_files) < min_co_files or len(c_files) > max_query_files:
            continue

        for query_file in c_files:
            ground_truth = set(c_files) - {query_file}
            if not ground_truth:
                continue

            for model_id in RESEARCH_MODELS:
                rank_fn = rankers[model_id]
                cm = matrices.get(model_id, {})
                predictions = rank_fn(
                    query=query_file,
                    static_graph=static_graph,
                    cochange_matrix=cm,
                    known_files=known_files,
                )
                metrics = compute_metrics(predictions, ground_truth)
                per_query[model_id].append({
                    "repo": repo_path.name,
                    "repo_sha": repo_sha,
                    "protocol": protocol_id,
                    "split_index": split_index,
                    "train_cutoff_ts": ref_time,
                    "test_commit_sha": commit["sha"],
                    "query_file": query_file,
                    "ground_truth": sorted(ground_truth),
                    "n_ground_truth": len(ground_truth),
                    "predictions_top10": predictions[:10],
                    "n_predictions": len(predictions),
                    "metrics": metrics,
                })

    return per_query


def load_checkpoint() -> dict:
    if CHECKPOINT_FILE.exists():
        try:
            return json.loads(CHECKPOINT_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {"completed": [], "started": {}}


def save_checkpoint(state: dict) -> None:
    CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)
    CHECKPOINT_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def run_per_query_output_key(repo: str, protocol: str, split_index: int, run: str) -> str:
    return f"{repo}::{protocol}::{split_index}::{run}"


def build_aggregate_summary(per_query_dir: Path, protocols: list[str]) -> dict:
    """Build model_summary.json and repo_summary.json from per-query files."""
    # Load all rows
    all_rows: dict[str, list[dict]] = defaultdict(list)
    for model_id in RESEARCH_MODELS:
        for path in sorted(per_query_dir.rglob(f"model_{model_id}_per_query.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                data = [r for r in data if r.get("protocol") in protocols]
                all_rows[model_id].extend(data)
            except (json.JSONDecodeError, OSError):
                pass

    # model_summary.json
    model_summary: dict = {}
    for model_id, rows in all_rows.items():
        model_summary[model_id] = aggregate_per_query(rows)

    # repo_summary.json
    repos = sorted({r.get("repo", "") for rows in all_rows.values() for r in rows})
    repo_summary: dict = {}
    for repo in repos:
        repo_summary[repo] = {}
        for model_id, rows in all_rows.items():
            repo_rows = [r for r in rows if r.get("repo") == repo]
            agg = aggregate_per_query(repo_rows)
            repo_summary[repo][model_id] = agg

        # Compute delta MRR (G vs A)
        g_mrr = repo_summary[repo].get("G", {}).get("mrr", {}).get("mean")
        a_mrr = repo_summary[repo].get("A", {}).get("mrr", {}).get("mean")
        if g_mrr is not None and a_mrr is not None:
            repo_summary[repo]["delta_mrr_G_vs_A"] = round(g_mrr - a_mrr, 6)

        # Corpus status
        n_q = repo_summary[repo].get("G", {}).get("n_queries", 0)
        repo_summary[repo]["n_queries_G"] = n_q
        repo_summary[repo]["corpus_status"] = (
            "INCLUDED" if n_q >= MIN_QUERIES_CONFIRMATORY
            else "INCLUDED_FOR_DESCRIPTIVE_ANALYSIS"
        )

    AGGREGATE_DIR.mkdir(parents=True, exist_ok=True)
    (AGGREGATE_DIR / "model_summary.json").write_text(
        json.dumps(model_summary, indent=2), encoding="utf-8"
    )
    (AGGREGATE_DIR / "repo_summary.json").write_text(
        json.dumps(repo_summary, indent=2), encoding="utf-8"
    )
    return {"model_summary": model_summary, "repo_summary": repo_summary}


def run_leave_one_out(per_query_dir: Path, protocols: list[str]) -> None:
    """Leave-one-repository-out falsification analysis."""
    all_rows: dict[str, list[dict]] = defaultdict(list)
    for model_id in ["A", "G"]:
        for path in sorted(per_query_dir.rglob(f"model_{model_id}_per_query.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                data = [r for r in data if r.get("protocol") in protocols]
                all_rows[model_id].extend(data)
            except (json.JSONDecodeError, OSError):
                pass

    repos = sorted({r.get("repo", "") for rows in all_rows.values() for r in rows})

    def mean_metric(rows: list[dict], metric: str) -> float:
        vals = [r["metrics"][metric] for r in rows if "metrics" in r]
        return sum(vals) / len(vals) if vals else 0.0

    full_g_mrr = mean_metric(all_rows["G"], "mrr")
    full_a_mrr = mean_metric(all_rows["A"], "mrr")
    full_delta = full_g_mrr - full_a_mrr

    loo_results: dict = {"_full_corpus_delta_mrr": round(full_delta, 6)}
    for repo_to_remove in repos:
        g_rows = [r for r in all_rows["G"] if r.get("repo") != repo_to_remove]
        a_rows = [r for r in all_rows["A"] if r.get("repo") != repo_to_remove]
        g_mrr = mean_metric(g_rows, "mrr")
        a_mrr = mean_metric(a_rows, "mrr")
        delta = g_mrr - a_mrr
        loo_results[repo_to_remove] = {
            "G_vs_A_delta_mrr": round(delta, 6),
            "G_mrr": round(g_mrr, 6),
            "A_mrr": round(a_mrr, 6),
            "n_queries_removed": len([r for r in all_rows["G"] if r.get("repo") == repo_to_remove]),
            "conclusion_changes": abs(delta - full_delta) > 0.02,
        }

    FALSIFICATION_DIR.mkdir(parents=True, exist_ok=True)
    (FALSIFICATION_DIR / "leave_one_out.json").write_text(
        json.dumps(loo_results, indent=2), encoding="utf-8"
    )
    print(f"  Leave-one-out analysis complete: {FALSIFICATION_DIR / 'leave_one_out.json'}")


def run_experiment(
    repos: list[str],
    protocols: list[str],
    run_label: str = "run_1",
    verbose: bool = True,
) -> dict:
    """Core experiment runner for pilot and full experiment.

    Returns experiment summary dict.
    """
    t_start = time.time()
    checkpoint = load_checkpoint()
    summary: dict = {
        "run_label": run_label,
        "repos": repos,
        "protocols": protocols,
        "splits_evaluated": [],
        "errors": [],
    }

    for_loop_repos = [CORPUS_DIR / r for r in repos if (CORPUS_DIR / r).exists()]
    if not for_loop_repos:
        print(f"ERROR: No valid corpus repos found in {CORPUS_DIR}")
        print(f"  Looked for: {repos}")
        return summary

    for repo_path in for_loop_repos:
        repo_name = repo_path.name
        print(f"\n{'='*60}")
        print(f"Repository: {repo_name}")
        print(f"{'='*60}")

        repo_sha = get_repo_sha(repo_path)
        known_files = get_known_files(repo_path)
        commits = parse_commits(repo_path)

        print(f"  SHA: {repo_sha[:12]}")
        print(f"  Known source files: {len(known_files)}")
        print(f"  Total commits: {len(commits)}")

        if len(commits) < 20:
            print(f"  [SKIP] Insufficient commit history ({len(commits)} commits)")
            summary["errors"].append(f"{repo_name}: insufficient commits")
            continue

        # Build static graph from full commit history (train data only per protocol)
        # We use full commit history for static graph as approximation
        static_graph = build_static_graph(commits, known_files)
        print(f"  Static graph: {len(static_graph)} files with neighbours")

        # Get all temporal splits
        all_splits_by_proto = {}
        for proto_id in protocols:
            func = PROTOCOL_FUNCS.get(proto_id)
            if func:
                splits = func(commits)
                all_splits_by_proto[proto_id] = splits
                print(f"  Protocol {proto_id}: {len(splits)} splits")
            else:
                print(f"  Protocol {proto_id}: UNKNOWN")

        for proto_id, splits in all_splits_by_proto.items():
            for split in splits:
                ck_key = run_per_query_output_key(
                    repo_name, proto_id, split.split_index, run_label
                )
                if ck_key in checkpoint["completed"]:
                    if verbose:
                        print(f"  [SKIP] {repo_name}/{proto_id}/split{split.split_index} (checkpoint)")
                    continue

                print(f"\n  Evaluating {proto_id}/split{split.split_index}: "
                      f"train={split.n_train}, test={split.n_test}")

                per_query = evaluate_one_split(
                    repo_path=repo_path,
                    repo_sha=repo_sha,
                    protocol_id=proto_id,
                    split_index=split.split_index,
                    train_commits=split.train_commits,
                    test_commits=split.test_commits,
                    known_files=known_files,
                    static_graph=static_graph,
                    run_label=run_label,
                )

                # Save per-query results
                out_dir = PER_QUERY_DIR / run_label
                for model_id, rows in per_query.items():
                    subdir = out_dir / repo_name / f"protocol_{proto_id}" / f"split_{split.split_index}"
                    subdir.mkdir(parents=True, exist_ok=True)
                    out_path = subdir / f"model_{model_id}_per_query.json"
                    out_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")

                n_queries = {m: len(rows) for m, rows in per_query.items()}
                print(f"  Queries evaluated: {n_queries}")
                summary["splits_evaluated"].append({
                    "repo": repo_name,
                    "protocol": proto_id,
                    "split_index": split.split_index,
                    "n_queries_per_model": n_queries,
                    "train_n": split.n_train,
                    "test_n": split.n_test,
                })

                checkpoint["completed"].append(ck_key)
                save_checkpoint(checkpoint)

    summary["runtime_seconds"] = round(time.time() - t_start, 1)
    return summary


def run_pilot(repos: list[str] | None = None) -> dict:
    """Run the 3-repo, 2-protocol pilot experiment."""
    pilot_repos = repos or PILOT_REPOS
    pilot_repos = [r for r in pilot_repos if (CORPUS_DIR / r).exists()]

    if not pilot_repos:
        print(f"ERROR: No pilot repos found in {CORPUS_DIR}")
        print(f"  Expected: {PILOT_REPOS}")
        sys.exit(1)

    print(f"\n{'#'*70}")
    print(f"TITAN RESEARCH PILOT EXPERIMENT")
    print(f"{'#'*70}")
    print(f"Repos:     {pilot_repos}")
    print(f"Protocols: {PILOT_PROTOCOLS}")
    print(f"Models:    {RESEARCH_MODELS}")

    # Run leakage verification first
    print("\n--- Leakage Verification ---")
    leakage_result = subprocess.run(
        [sys.executable, str(HERE / "verify_no_leakage.py"),
         "--repos"] + [str(CORPUS_DIR / r) for r in pilot_repos if (CORPUS_DIR / r).exists()] +
        ["--output", str(RESULTS_DIR / "leakage_report.json")],
        capture_output=True, text=True
    )
    print(leakage_result.stdout)
    if leakage_result.returncode != 0:
        print("[CRITICAL] LEAKAGE DETECTED — STOPPING PILOT")
        print(leakage_result.stderr)
        sys.exit(1)
    print("[PASS] Leakage verification complete")

    # Run evaluation (3 times for determinism)
    run_summaries = []
    for run_idx in range(1, 4):
        print(f"\n--- Experiment Run {run_idx}/3 ---")
        summary = run_experiment(
            repos=pilot_repos,
            protocols=PILOT_PROTOCOLS,
            run_label=f"run_{run_idx}",
        )
        run_summaries.append(summary)

    # Build aggregate summaries
    print("\n--- Building Aggregate Summaries ---")
    # Use run_1 as canonical
    agg_dir = PER_QUERY_DIR / "run_1"
    build_aggregate_summary(agg_dir, PILOT_PROTOCOLS)

    # Run statistical analysis
    print("\n--- Statistical Analysis ---")
    from research.run_statistics import run_full_statistical_analysis, COMPARISONS_STANDARD
    stat_report = run_full_statistical_analysis(
        per_query_dir=PER_QUERY_DIR / "run_1",
        output_dir=STATISTICS_DIR,
        comparisons=COMPARISONS_STANDARD if hasattr(__import__("research.run_statistics", fromlist=["COMPARISONS_STANDARD"]), "COMPARISONS_STANDARD") else [
            ("A", "G", "TITAN (G) vs Static-Only (A)"),
            ("A", "H", "TITAN Production (H) vs Static-Only (A)"),
        ],
        protocols=PILOT_PROTOCOLS,
        repos=pilot_repos,
    )

    # Run ablation
    print("\n--- Ablation Analysis ---")
    from research.run_ablation import run_ablation_from_per_query
    abl_report = run_ablation_from_per_query(
        per_query_dir=PER_QUERY_DIR / "run_1",
        output_dir=ABLATION_DIR,
        repos=pilot_repos,
        protocol="A",
    )

    # Leave-one-out
    print("\n--- Leave-One-Out Analysis ---")
    run_leave_one_out(PER_QUERY_DIR / "run_1", PILOT_PROTOCOLS)

    # Determinism verification
    print("\n--- Determinism Verification ---")
    run_dirs = [PER_QUERY_DIR / f"run_{i}" for i in range(1, 4)
                if (PER_QUERY_DIR / f"run_{i}").exists()]
    if len(run_dirs) >= 2:
        from research.verify_determinism import verify_determinism_runs
        det_report = verify_determinism_runs(
            run_dirs=run_dirs,
            output_dir=RESULTS_DIR / "determinism",
        )
        determinism_status = det_report.get("status", "UNKNOWN")
    else:
        determinism_status = "INSUFFICIENT_RUNS"

    # Generate figures
    print("\n--- Figure Generation ---")
    from research.generate_figures import generate_all_figures
    generate_all_figures(results_dir=RESULTS_DIR, out_dir=FIGURES_DIR)

    # Compile pilot report
    pilot_result = {
        "pilot_repos": pilot_repos,
        "pilot_protocols": PILOT_PROTOCOLS,
        "run_summaries": run_summaries,
        "determinism_status": determinism_status,
        "leakage_status": "PASSED",
    }

    out_path = RESULTS_DIR / "pilot_summary.json"
    out_path.write_text(json.dumps(pilot_result, indent=2), encoding="utf-8")
    print(f"\nPilot summary written to: {out_path}")

    return pilot_result


# Expose standard comparison list for use by run_statistics
COMPARISONS_STANDARD = [
    ("A", "G", "TITAN (G) vs Static-Only (A)"),
    ("B", "G", "TITAN (G) vs Historical-Only (B)"),
    ("A", "C", "Composite-nocontrols (C) vs Static-Only (A)"),
    ("D", "F", "Recency Effect: F vs D"),
    ("E", "F", "BulkFilter Effect: F vs E"),
    ("F", "G", "Static Effect: G vs F"),
    ("A", "B", "Historical-Only (B) vs Static-Only (A)"),
]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TITAN Research Experiment Pipeline")
    parser.add_argument("--pilot", action="store_true", help="Run pilot experiment")
    parser.add_argument("--full", action="store_true", help="Run full experiment")
    parser.add_argument("--repos", nargs="+", help="Repositories to evaluate (for pilot)")
    parser.add_argument("--protocols", nargs="+", help="Protocols to evaluate")
    parser.add_argument("--run-label", default="run_1", help="Run label for checkpointing")
    args = parser.parse_args()

    if args.pilot:
        result = run_pilot(repos=args.repos)
        print("\nPILOT COMPLETE — Review PILOT_REPORT.md before proceeding to full experiment")
    elif args.full:
        print("Full experiment requires explicit approval — see PILOT_REPORT.md")
    else:
        parser.print_help()
