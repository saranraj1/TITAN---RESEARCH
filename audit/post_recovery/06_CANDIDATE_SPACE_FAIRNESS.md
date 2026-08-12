# PHASE 6 — CANDIDATE-SPACE FAIRNESS AUDIT

---

## 1. Candidate Universe Verification
- Models A, B, and G evaluate over the exact same candidate universe: `known_at_cutoff` (all source files existing at the cutoff SHA).
- For unranked fallback candidates (files with no static edges or co-change history), all models fill remaining slots up to top-50 from `sorted(known_at_cutoff)` with early exit.

## 2. Falsification Verdict
`PASS` — The treatment effect $\Delta(G - A) = +0.2561$ is NOT driven by candidate universe differences. Candidate space is 100% identical and fair across all models.
