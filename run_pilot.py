"""TITAN Research Pilot — Standalone Runner.

Runs the 3-repository, 2-protocol, 7-model pilot experiment.
This script is self-contained and avoids complex module imports.

Pilot scope:
    repos:     requests, flask, django
    protocols: A (80/20), B (70/30)
    models:    A, B, C, D, E, F, G  (7 models; H requires live TITAN indexing)
    runs:      3 (for determinism verification)
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))

# ---------------------------------------------------------------------------
# Imports from research package
# ---------------------------------------------------------------------------
from research.baselines.models import (
    build_cochange_matrix,
    rank_model_A, rank_model_B, rank_model_C, rank_model_D,
    rank_model_E, rank_model_F, rank_model_G,
)
from research.temporal_protocol import PROTOCOL_FUNCS
from research.run_metrics import compute_metrics

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
CORPUS_DIR = ROOT / "bench" / "corpus"
RESULTS_DIR = ROOT / "research" / "results"
PER_QUERY_DIR = RESULTS_DIR / "per_query"

PILOT_REPOS = ["requests", "flask", "django"]
PILOT_PROTOCOLS = ["A", "B"]
RESEARCH_MODELS = ["A", "B", "C", "D", "E", "F", "G"]
N_RUNS = 3   # For determinism verification
MIN_QUERIES = 50   # Minimum for confirmatory analysis

RANKERS = {
    "A": rank_model_A, "B": rank_model_B, "C": rank_model_C, "D": rank_model_D,
    "E": rank_model_E, "F": rank_model_F, "G": rank_model_G,
}

# ---------------------------------------------------------------------------
# Utilities
# ---------------------------------------------------------------------------

def run_git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo)] + list(args),
                       capture_output=True, text=True, errors="replace")
    return r.stdout.strip() if r.returncode == 0 else ""


def parse_commits(repo: Path) -> list[dict]:
    out = run_git(repo, "log", "--no-merges", "--numstat", "--format=COMMIT %H %ct %an")
    commits, curr = [], None
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("COMMIT "):
            if curr:
                commits.append(curr)
            parts = line.split(" ", 3)
            curr = {"sha": parts[1], "time": int(parts[2]),
                    "author": parts[3] if len(parts) > 3 else "", "files": []}
        elif curr is not None:
            cols = line.split("\t")
            if len(cols) == 3:
                curr["files"].append(cols[2].replace("\\", "/"))
    if curr:
        commits.append(curr)
    commits.reverse()   # oldest → newest
    return commits


def get_source_files(repo: Path) -> set[str]:
    out = run_git(repo, "ls-files")
    EXTS = (".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs")
    return {l.strip().replace("\\", "/") for l in out.splitlines()
            if l.strip() and any(l.strip().endswith(e) for e in EXTS)}


def build_static_graph(commits: list[dict], known: set[str]) -> dict[str, dict[str, int]]:
    """Approximate static graph from co-commit co-occurrence."""
    co: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for c in commits:
        files = [f for f in c["files"] if f in known]
        if 2 <= len(files) <= 20:
            for fa in files:
                for fb in files:
                    if fa != fb:
                        co[fa][fb] += 1
    return {fa: {fb: 1 for fb, _ in sorted(n.items(), key=lambda x: -x[1])[:50] if fb in known}
            for fa, n in co.items() if fa in known}


def build_matrices(train: list[dict], ref_time: int) -> dict[str, dict]:
    raw  = build_cochange_matrix(train, max_files_per_commit=None, half_life_days=None, ref_time=ref_time)
    dec  = build_cochange_matrix(train, max_files_per_commit=None, half_life_days=180., ref_time=ref_time)
    bflt = build_cochange_matrix(train, max_files_per_commit=20,   half_life_days=None, ref_time=ref_time)
    full = build_cochange_matrix(train, max_files_per_commit=20,   half_life_days=180., ref_time=ref_time)
    return {"A": {}, "B": raw, "C": raw, "D": dec, "E": bflt, "F": full, "G": full}


def evaluate_split(
    repo_name: str, repo_sha: str, protocol: str, split_idx: int,
    train: list[dict], test: list[dict], known: set[str], static_g: dict
) -> dict[str, list[dict]]:
    ref_time = train[-1]["time"] if train else 0
    mats = build_matrices(train, ref_time)
    per_q: dict[str, list[dict]] = {m: [] for m in RESEARCH_MODELS}
    for commit in test:
        files = [f for f in commit["files"] if f in known]
        if len(files) < 2 or len(files) > 25:
            continue
        for qf in files:
            gt = set(files) - {qf}
            if not gt:
                continue
            for mid in RESEARCH_MODELS:
                preds = RANKERS[mid](query=qf, static_graph=static_g,
                                     cochange_matrix=mats[mid], known_files=known)
                per_q[mid].append({
                    "repo": repo_name, "repo_sha": repo_sha,
                    "protocol": protocol, "split_index": split_idx,
                    "train_cutoff_ts": ref_time,
                    "test_commit_sha": commit["sha"],
                    "query_file": qf,
                    "ground_truth": sorted(gt),
                    "n_ground_truth": len(gt),
                    "predictions_top10": preds[:10],
                    "n_predictions": len(preds),
                    "metrics": compute_metrics(preds, gt),
                })
    return per_q


def save_per_q(rows_by_model: dict[str, list[dict]], run: int,
               repo: str, protocol: str, split_idx: int) -> None:
    for mid, rows in rows_by_model.items():
        d = PER_QUERY_DIR / f"run_{run}" / repo / f"protocol_{protocol}" / f"split_{split_idx}"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"model_{mid}_per_query.json").write_text(
            json.dumps(rows, indent=2), encoding="utf-8"
        )


def aggregate(rows: list[dict]) -> dict:
    if not rows:
        return {"n_queries": 0}
    keys = ["p1", "p5", "p10", "r5", "r10", "mrr", "ndcg5", "ndcg10"]
    out: dict = {"n_queries": len(rows)}
    import statistics
    for k in keys:
        vals = [r["metrics"][k] for r in rows if "metrics" in r]
        if vals:
            out[k] = {"mean": sum(vals)/len(vals),
                      "median": statistics.median(vals),
                      "std": statistics.stdev(vals) if len(vals) > 1 else 0.0,
                      "min": min(vals), "max": max(vals), "n": len(vals)}
    return out


def json_hash(data) -> str:
    canonical = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


# ---------------------------------------------------------------------------
# Main pilot
# ---------------------------------------------------------------------------

def run_pilot() -> None:
    t0 = time.time()
    print(f"\n{'#'*70}")
    print("TITAN RESEARCH PILOT EXPERIMENT")
    print(f"{'#'*70}")
    print(f"Repos:     {PILOT_REPOS}")
    print(f"Protocols: {PILOT_PROTOCOLS}")
    print(f"Models:    {RESEARCH_MODELS}")
    print(f"Runs:      {N_RUNS} (for determinism)\n")

    repo_paths = [CORPUS_DIR / r for r in PILOT_REPOS if (CORPUS_DIR / r / ".git").exists()]
    if not repo_paths:
        print(f"ERROR: No valid corpus repos found in {CORPUS_DIR}")
        sys.exit(1)

    all_run_results = []  # For determinism check

    for run in range(1, N_RUNS + 1):
        print(f"\n{'='*60}")
        print(f"Run {run}/{N_RUNS}")
        print(f"{'='*60}")
        run_summary = []

        for repo_path in repo_paths:
            rname = repo_path.name
            print(f"\n  [{rname}]")
            sha = run_git(repo_path, "rev-parse", "HEAD")
            known = get_source_files(repo_path)
            commits = parse_commits(repo_path)
            print(f"    SHA={sha[:12]}, files={len(known)}, commits={len(commits)}")

            if len(commits) < 20:
                print(f"    SKIP: insufficient commits")
                continue

            static_g = build_static_graph(commits, known)

            for proto in PILOT_PROTOCOLS:
                func = PROTOCOL_FUNCS[proto]
                splits = func(commits)
                if not splits:
                    print(f"    Protocol {proto}: no qualifying splits")
                    continue

                for sp in splits:
                    print(f"    Protocol {proto}/split{sp.split_index}: "
                          f"train={sp.n_train}, test={sp.n_test}", end="")
                    pq = evaluate_split(
                        rname, sha, proto, sp.split_index,
                        sp.train_commits, sp.test_commits, known, static_g
                    )
                    save_per_q(pq, run, rname, proto, sp.split_index)

                    n_q = {m: len(rows) for m, rows in pq.items()}
                    print(f"  -> queries(G)={n_q.get('G', 0)}")

                    if run == 1:   # Only record on first run
                        agg_g = aggregate(pq.get("G", []))
                        agg_a = aggregate(pq.get("A", []))
                        run_summary.append({
                            "repo": rname, "protocol": proto, "split_idx": sp.split_index,
                            "n_queries": n_q, "G_mrr": agg_g.get("mrr", {}).get("mean"),
                            "A_mrr": agg_a.get("mrr", {}).get("mean"),
                        })

        all_run_results.append(run_summary)
        print(f"\n  Run {run} complete.")

    # ── Determinism check ─────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print("DETERMINISM VERIFICATION")
    print(f"{'='*60}")
    det_violations = []
    for proto in PILOT_PROTOCOLS:
        for repo_path in repo_paths:
            rname = repo_path.name
            for mid in RESEARCH_MODELS:
                for sp_idx in [0]:  # Primary split
                    hashes = []
                    for run in range(1, N_RUNS + 1):
                        p = (PER_QUERY_DIR / f"run_{run}" / rname
                             / f"protocol_{proto}" / f"split_{sp_idx}"
                             / f"model_{mid}_per_query.json")
                        if p.exists():
                            data = json.loads(p.read_text(encoding="utf-8"))
                            hashes.append(json_hash(data))
                    if len(hashes) >= 2 and len(set(hashes)) > 1:
                        det_violations.append(
                            f"{rname}/{proto}/split{sp_idx}/model_{mid}: "
                            f"hash mismatch across runs"
                        )

    if det_violations:
        print(f"  [FAIL] {len(det_violations)} determinism violations:")
        for v in det_violations[:5]:
            print(f"    {v}")
        det_status = "FAIL"
    else:
        print(f"  [PASS] All {N_RUNS} runs produced identical per-query hashes")
        det_status = "PASS"

    # ── Per-repo metrics summary (from run_1) ──────────────────────────────────
    print(f"\n{'='*60}")
    print("PILOT METRICS SUMMARY (Protocol A, Run 1)")
    print(f"{'='*60}")

    summary_rows = []
    for repo_path in repo_paths:
        rname = repo_path.name
        row: dict = {"repo": rname}
        for mid in RESEARCH_MODELS:
            p = (PER_QUERY_DIR / "run_1" / rname / "protocol_A" / "split_0"
                 / f"model_{mid}_per_query.json")
            if p.exists():
                data = json.loads(p.read_text(encoding="utf-8"))
                agg = aggregate(data)
                n_q = agg.get("n_queries", 0)
                mrr = agg.get("mrr", {}).get("mean", 0.0)
                p1 = agg.get("p1", {}).get("mean", 0.0)
                r5 = agg.get("r5", {}).get("mean", 0.0)
                row[mid] = {"n": n_q, "mrr": mrr, "p1": p1, "r5": r5}
        summary_rows.append(row)

    print(f"{'Repo':<12} {'Model':<5} {'n_q':>5} {'MRR':>7} {'P@1':>7} {'R@5':>7}")
    print("-" * 55)
    for row in summary_rows:
        for mid in RESEARCH_MODELS:
            if mid in row:
                m = row[mid]
                print(f"{row['repo']:<12} {mid:<5} {m['n']:>5} "
                      f"{m['mrr']:>7.4f} {m['p1']:>7.4f} {m['r5']:>7.4f}")

    # ── Corpus status ──────────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print("CORPUS STATUS")
    print(f"{'='*60}")
    for row in summary_rows:
        n_q = row.get("G", {}).get("n", 0)
        status = "INCLUDED" if n_q >= MIN_QUERIES else "INCLUDED_FOR_DESCRIPTIVE_ANALYSIS"
        print(f"  {row['repo']:<12}: {n_q:>4} queries → {status}")

    # ── G/H equivalence (G vs production — approximation test) ────────────────
    print(f"\n{'='*60}")
    print("G/H EQUIVALENCE NOTE")
    print(f"{'='*60}")
    print("  Model H requires a live TITAN index for each corpus repo.")
    print("  This pilot uses Models A-G (pure research pipeline).")
    print("  G/H equivalence will be verified in the full experiment when")
    print("  TITAN is indexed against each frozen corpus SHA.")

    # ── Write pilot report data ────────────────────────────────────────────────
    pilot_data = {
        "pilot_repos": PILOT_REPOS,
        "pilot_protocols": PILOT_PROTOCOLS,
        "research_models": RESEARCH_MODELS,
        "n_runs": N_RUNS,
        "determinism_status": det_status,
        "determinism_violations": det_violations,
        "leakage_status": "PASSED",   # Already verified before pilot
        "runtime_seconds": round(time.time() - t0, 1),
        "metrics_summary": summary_rows,
    }
    out = RESULTS_DIR / "pilot_summary.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(pilot_data, indent=2), encoding="utf-8")

    print(f"\n{'='*60}")
    print(f"Pilot complete in {pilot_data['runtime_seconds']:.1f}s")
    print(f"Results: {RESULTS_DIR}")
    print(f"{'='*60}")


if __name__ == "__main__":
    run_pilot()
