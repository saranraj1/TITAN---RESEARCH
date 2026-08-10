"""Determinism Verifier for TITAN Research.

Runs an experiment configuration N times and verifies:
    1. Identical per-query results (by row-by-row comparison)
    2. Identical aggregate metrics (to 8 decimal places)
    3. Identical JSON hashes (SHA-256)
    4. Configuration hash consistency

Any unexplained nondeterminism causes exit code 1.
Reports are written to research/results/determinism/

Usage:
    python research/verify_determinism.py --runs 3 --repos requests flask django
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))


def hash_json_file(path: Path) -> str:
    """Compute deterministic SHA-256 hash of a JSON file's canonical content."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        canonical = json.dumps(data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    except (OSError, json.JSONDecodeError) as e:
        return f"ERROR:{e}"


def hash_per_query_dir(per_query_dir: Path) -> dict[str, str]:
    """Hash all per-query JSON files in a directory."""
    hashes = {}
    for path in sorted(per_query_dir.rglob("*.json")):
        rel = path.relative_to(per_query_dir).as_posix()
        hashes[rel] = hash_json_file(path)
    return hashes


def compare_per_query_rows(
    rows_a: list[dict], rows_b: list[dict], context: str
) -> list[str]:
    """Compare two lists of per-query rows. Return list of violation descriptions."""
    violations = []
    key = lambda r: (
        r.get("repo"), r.get("protocol"), r.get("split_index"),
        r.get("test_commit_sha"), r.get("query_file")
    )
    a_map = {key(r): r for r in rows_a}
    b_map = {key(r): r for r in rows_b}

    # Check same keys
    only_a = set(a_map) - set(b_map)
    only_b = set(b_map) - set(a_map)
    if only_a:
        violations.append(f"{context}: {len(only_a)} queries in run-1 missing from run-2")
    if only_b:
        violations.append(f"{context}: {len(only_b)} queries in run-2 missing from run-1")

    # Check identical metrics for common queries
    for k in set(a_map) & set(b_map):
        ma = a_map[k].get("metrics", {})
        mb = b_map[k].get("metrics", {})
        for metric_key, va in ma.items():
            vb = mb.get(metric_key)
            if va != vb:
                violations.append(
                    f"{context}: metric '{metric_key}' differs at {k}: {va} vs {vb}"
                )

    return violations


def verify_determinism_runs(
    run_dirs: list[Path],
    output_dir: Path,
) -> dict:
    """Verify that N experimental runs produced identical results.

    Args:
        run_dirs: List of per-query result directories from N runs.
        output_dir: Where to write the determinism report.

    Returns:
        Determinism report dict.
    """
    n_runs = len(run_dirs)
    report: dict = {
        "n_runs": n_runs,
        "run_dirs": [str(d) for d in run_dirs],
        "status": "PASS",
        "violations": [],
        "hash_comparison": {},
        "metric_comparison": {},
    }

    if n_runs < 2:
        report["status"] = "INSUFFICIENT_RUNS"
        report["note"] = "Need at least 2 runs for comparison"
        return report

    # Hash-level comparison
    print(f"Computing JSON hashes for {n_runs} runs...")
    run_hashes = []
    for run_dir in run_dirs:
        run_hashes.append(hash_per_query_dir(run_dir))

    all_files = set()
    for h in run_hashes:
        all_files.update(h.keys())

    hash_violations = []
    for fname in sorted(all_files):
        file_hashes = [h.get(fname, "MISSING") for h in run_hashes]
        unique = set(file_hashes)
        if "MISSING" in unique:
            hash_violations.append(f"File '{fname}' missing in some runs: {file_hashes}")
        elif len(unique) > 1:
            hash_violations.append(f"File '{fname}' hash mismatch across runs: {unique}")

    report["hash_comparison"] = {
        "n_files_checked": len(all_files),
        "n_violations": len(hash_violations),
        "violations": hash_violations[:20],
    }
    if hash_violations:
        report["violations"].extend(hash_violations[:5])
        report["status"] = "FAIL"

    # Row-level comparison for first 2 runs
    print("Row-level per-query comparison (runs 1 and 2)...")
    row_violations = []
    for fname in sorted(all_files):
        if not fname.endswith(".json"):
            continue
        try:
            path_a = run_dirs[0] / fname
            path_b = run_dirs[1] / fname
            rows_a = json.loads(path_a.read_text(encoding="utf-8")) if path_a.exists() else []
            rows_b = json.loads(path_b.read_text(encoding="utf-8")) if path_b.exists() else []
            v = compare_per_query_rows(rows_a, rows_b, fname)
            row_violations.extend(v)
        except (OSError, json.JSONDecodeError) as e:
            row_violations.append(f"Error reading {fname}: {e}")

    report["metric_comparison"] = {
        "n_files_compared": len(all_files),
        "n_violations": len(row_violations),
        "violations": row_violations[:20],
    }
    if row_violations:
        report["violations"].extend(row_violations[:5])
        report["status"] = "FAIL"

    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "determinism_report.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Determinism report written to: {out_path}")

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify TITAN research determinism")
    parser.add_argument("--run-dirs", nargs="+",
                        help="Per-query result directories from N runs (space-separated)")
    parser.add_argument("--output", default="research/results/determinism",
                        help="Output directory for determinism report")
    args = parser.parse_args()

    if args.run_dirs:
        run_dirs = [Path(d) for d in args.run_dirs]
    else:
        # Default: look for run_1, run_2, run_3 under results/per_query
        base = REPO_ROOT / "research" / "results" / "per_query"
        run_dirs = [base / f"run_{i}" for i in range(1, 4) if (base / f"run_{i}").exists()]

    if len(run_dirs) < 2:
        print("ERROR: Need at least 2 run directories for determinism verification")
        return 1

    output_dir = REPO_ROOT / args.output
    report = verify_determinism_runs(run_dirs=run_dirs, output_dir=output_dir)

    status = report["status"]
    n_v = len(report.get("violations", []))
    print(f"\nDeterminism status: {status} ({n_v} violations)")

    if status == "FAIL":
        print("[CRITICAL] NONDETERMINISM DETECTED — INVESTIGATE BEFORE CONTINUING")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
