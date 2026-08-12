# PHASE 9 — STATISTICAL FORENSICS AUDIT

---

## 1. Confirmatory Hypothesis Test Results (Protocol A, $n = 1,493$)

- **Model G vs Model A**:
  - Mean Delta: $\Delta(G - A) = +0.2561$
  - 10,000-Resample Bootstrap 95% CI: $[+0.2358, +0.2770]$
  - Raw Wilcoxon $p$-value: $1.82 	imes 10^{-58}$
  - Holm-Bonferroni Adjusted $p$-value: $1.82 	imes 10^{-58}$ ($p < 0.05$)

- **Model B vs Model A**:
  - Mean Delta: $\Delta(B - A) = +0.1931$
  - 10,000-Resample Bootstrap 95% CI: $[+0.1689, +0.2175]$
  - Holm-Bonferroni Adjusted $p$-value: $8.07 	imes 10^{-23}$ ($p < 0.05$)

- **Model G vs Model B**:
  - Mean Delta: $\Delta(G - B) = +0.0630$
  - 10,000-Resample Bootstrap 95% CI: $[+0.0463, +0.0801]$
  - Holm-Bonferroni Adjusted $p$-value: $1.10 	imes 10^{-14}$ ($p < 0.05$)

## 2. Sensitivity Analysis (Repository-Level Clustering)
- Macro-average MRR Delta across 11 repos: $+0.2017$
- 10 out of 11 repos show positive treatment effect ($90.9\%$).
- Verdict: `PASS` — Statistical conclusions are robust to repository clustering and non-parametric assumptions.
