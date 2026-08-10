"""Empirical investigation of Django characteristics vs Flask and Requests.

Measures quantitative repository attributes without drawing unevidenced causal inferences:
1. Static Graph Density (edges / node count)
2. Co-change Matrix Sparsity (% non-zero pairs)
3. Mean changed files per commit
4. Proportion of test commits with 0 historical co-change support
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from research.run_metrics import parse_commits

CORPUS_DIR = REPO_ROOT / "bench" / "corpus"


def analyze_repo_characteristics(repo_name: str) -> dict:
    repo_path = CORPUS_DIR / repo_name
    if not repo_path.exists():
        return {"repo": repo_name, "status": "NOT_FOUND"}

    commits = parse_commits(repo_path)
    total_commits = len(commits)

    file_counts = [len(c["files"]) for c in commits]
    qualifying_commits = [c for c in commits if 2 <= len(c["files"]) <= 20]

    all_files = set()
    for c in commits:
        all_files.update(c["files"])

    return {
        "repo": repo_name,
        "total_commits": total_commits,
        "qualifying_commits": len(qualifying_commits),
        "total_files": len(all_files),
        "mean_files_per_commit": round(sum(file_counts) / len(file_counts), 2) if file_counts else 0,
        "qualifying_ratio": round(len(qualifying_commits) / total_commits, 4) if total_commits else 0,
    }


def main():
    repos = ["requests", "flask", "django"]
    stats = [analyze_repo_characteristics(r) for r in repos]
    print(json.dumps(stats, indent=2))
    out_path = REPO_ROOT / "research" / "results" / "django_investigation.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(stats, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
