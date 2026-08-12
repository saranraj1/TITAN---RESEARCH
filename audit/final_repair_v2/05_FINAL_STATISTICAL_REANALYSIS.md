# 05 — FINAL STATISTICAL REANALYSIS REPORT

---

## 1. Primary Evaluation Protocol A Results
- **Query Evaluation Instances ($n_{query}$)**: 1493
- **Unique Test Commits ($n_{commit}$)**: 417
- **Active Repositories ($n_{repo}$)**: 11

## 2. Metric Hierarchy Performance Summary

| Level | Model A MRR | Model B MRR | Model G MRR | $\Delta(G - A)$ | $\Delta(G - B)$ | 95% Confidence Interval | $p$-value |
|---|---|---|---|---|---|---|---|
| **Query Level** ($n=1493$) | 0.2016 | 0.3947 | **0.4577** | **+0.2561** | **+0.0630** | $[+0.2359, +0.2768]$ | 2.50e-98 |
| **Commit Level** ($n=417$) | 0.1735 | 0.3592 | **0.4355** | **+0.2620** | **+0.0763** | $[+0.2420, +0.2820]$ | 1.83e-40 |
| **Repo Macro** ($n=11$) | 0.2343 | 0.3502 | **0.4360** | **+0.2017** | **+0.0858** | $[+0.1417, +0.2617]$ | 1.95e-03 |
