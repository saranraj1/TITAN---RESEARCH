# 02 — BOOTSTRAP IMPLEMENTATION FORENSICS REPORT

---

## 1. Forensic Safeguard Results

| Metric / Method | Point Estimate (Mean) | Lower Bound (2.5%) | Upper Bound (97.5%) | Formatted 95% CI |
|---|---|---|---|---|
| **Original Summary Mis-Format** | 0.2561 | 0.2359 | — | `[+0.2561, +0.2359]` (Indexing Error) |
| **Existing Sampling Tuple** | 0.2561 | 0.2359 | 0.2768 | `[+0.2359, +0.2768]` |
| **Independent Percentile 10k** | 0.2561 | 0.2359 | 0.2768 | `[+0.2359, +0.2768]` |

## 2. Root Cause Analysis
- **Classification**: `INDEXING/REPORTING_BUG` in previous report summary formatters.
- **Sampling Algorithm**: `METHODOLOGICALLY_VALID`. `bootstrap_ci` in `research/run_statistics.py` returns `(mean_diff, ci_lower, ci_upper)`. Previous report formatters accessed `[res[0], res[1]]` (point estimate + lower bound) instead of `[res[1], res[2]]` (lower bound + upper bound).
- **Corrected Query-Level 95% CI**: **`[+0.2359, +0.2768]`** (Strictly positive!).
