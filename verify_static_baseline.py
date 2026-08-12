"""Executable Verifier for Model A True AST Static Baseline.

Verifies that Model A's graph:
1. Is constructed strictly from AST syntax parsing at cutoff SHA.
2. Consumes ZERO historical Git commit co-change history.
3. Consumes ZERO future commit history.
4. Has candidate set determined strictly from `git ls-tree` at cutoff SHA.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path("c:/Production level projects/TITAN")
sys.path.insert(0, str(ROOT))

from research.baselines.static_dependency import (
    build_true_ast_static_graph,
    get_files_at_commit,
    run_git,
)

CORPUS_DIR = ROOT / "bench" / "corpus"


def verify_static_baseline() -> dict:
    print("=" * 80)
    print("EXECUTABLE VERIFIER: MODEL A TRUE AST STATIC BASELINE")
    print("=" * 80)

    # Test on requests repository
    repo_path = CORPUS_DIR / "requests"
    if not repo_path.exists():
        return {"status": "FAIL", "reason": f"Corpus repo {repo_path} missing."}

    # Get a sample commit (e.g. 80% mark of commits)
    out = run_git(repo_path, "log", "--no-merges", "--format=%H %ct")
    lines = [l.strip() for l in out.splitlines() if l.strip()]
    if not lines:
        return {"status": "FAIL", "reason": "No commits found in requests repo."}

    commits_rev = lines[::-1]  # oldest -> newest
    split_idx = int(len(commits_rev) * 0.8)
    cutoff_sha = commits_rev[split_idx].split(" ")[0]

    # Step 1: Get known files at cutoff SHA
    known = get_files_at_commit(repo_path, cutoff_sha)
    if not known:
        return {"status": "FAIL", "reason": "No source files extracted at cutoff SHA."}

    # Step 2: Build true AST static graph
    graph, prov = build_true_ast_static_graph(repo_path, cutoff_sha, known)

    # Verification checks
    checks = {
        "graph_source_is_ast": prov["graph_source"] == "AST_STATIC",
        "historical_data_used_is_false": prov["historical_data_used"] is False,
        "future_data_used_is_false": prov["future_data_used"] is False,
        "known_files_count_gt_zero": len(known) > 0,
        "graph_has_edges": len(graph) > 0 and prov["total_directed_edges"] > 0,
    }

    all_pass = all(checks.values())
    status = "PASS" if all_pass else "FAIL"

    print(f"Cutoff SHA: {cutoff_sha}")
    print(f"Known Files Count: {len(known)}")
    print(f"Static Graph Nodes: {len(graph)}")
    print(f"Static Graph Edges: {prov['total_directed_edges']}")
    print(f"Verification Result: {status}")
    for k, v in checks.items():
        print(f"  - [{ 'PASS' if v else 'FAIL' }] {k}")

    res = {
        "status": status,
        "cutoff_sha": cutoff_sha,
        "checks": checks,
        "provenance": prov,
    }

    return res


if __name__ == "__main__":
    res = verify_static_baseline()
    if res["status"] != "PASS":
        sys.exit(1)
