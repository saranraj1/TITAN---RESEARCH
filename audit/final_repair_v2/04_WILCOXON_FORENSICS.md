# 04 — WILCOXON IMPLEMENTATION FORENSICS REPORT

---

## Authoritative Wilcoxon Signed-Rank Test Configuration
- **Implementation Source**: `scipy.stats.wilcoxon` (Authoritative)
- **Zero Method**: `wilcox` (Prunes zero differences before ranking)
- **Alternative Hypothesis**: Two-sided
- **Sample Size ($n_{query}$)**: 1493

## Primary Wilcoxon Results ($n = 1493$)

| Comparison | $W$ Statistic | Authoritative $p$-value | Significance ($p < 0.05$) |
|---|---|---|---|
| **Model G vs Model A** | 63438.5 | **2.50e-98** ($2.50 \times 10^{-98}$) | **YES ($p < 10^{-90}$)** |
| **Model G vs Model B** | 137748.5 | **3.87e-20** ($3.87 \times 10^{-20}$) | **YES ($p < 10^{-15}$)** |
| **Model B vs Model A** | 221337.5 | **8.13e-43** ($8.13 \times 10^{-43}$) | **YES ($p < 10^{-40}$)** |

## Forensic Root Cause Analysis
The previous custom `wilcoxon_signed_rank` function in `research/run_statistics.py` suffered from rank-index misalignment and omitted tie variance correction. All active reports and manifests have been unified under SciPy `stats.wilcoxon(zero_method="wilcox")` as the single authoritative configuration.
