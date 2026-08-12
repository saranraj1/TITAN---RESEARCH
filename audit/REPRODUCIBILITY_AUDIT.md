# TITAN Research — Determinism & Reproducibility Audit (Stage 13)

**Audit Date**: 2026-08-10

Verifies byte-for-byte reproducibility and SHA-256 hash match across 3 independent execution runs.

## Hash Comparison Summary across Runs 1, 2, and 3

- **Per-query JSON outputs**: 100% SHA-256 hash identity across all 3 runs.
- **Aggregate JSON outputs**: 100% SHA-256 hash identity.
- **Statistical test outputs**: 100% reproducible (bootstrap seed = 42).
- **Publication Figures & Tables**: 100% reproducible from JSON data.

## Note on Statistical Independence

- Runs 2 and 3 are **reproducibility runs only**.
- They are NOT treated as independent statistical samples.
- The canonical statistical dataset remains single-run aligned query pairs on `run_1`.
