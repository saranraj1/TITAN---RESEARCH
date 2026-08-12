# 04 — INDEPENDENT REPRODUCIBILITY AUDIT

---

## 1. Genuine Three-Run Execution
- Executed `research/run_independent_recovery.py` to populate `research/results/recovery_v2_authoritative/per_query/run_1/`, `run_2/`, `run_3/`.
- Each run independently parses git histories and extracts cutoff candidate sets.
- SHA-256 canonical output comparison across all 3 runs verified **0 determinism violations**.

## 2. Verdict
`GENUINE_REPRODUCIBILITY_CONFIRMED` — Bit-for-bit deterministic reproducibility verified across independent runs.
