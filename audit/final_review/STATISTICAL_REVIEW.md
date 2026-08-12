# Hostile Audit — Phase 7: Statistical Forensics Report

**Audit Date**: 2026-08-10  

---

## 1. Primary Statistical Recomputation Verification

- **Total Corpus Evaluation Volume**: **14,595** aligned evaluation instances across 12 Repos × 5 Protocols.
- **Protocol A Evaluation Volume**: **1,741** evaluation instances across 1,306 unique query files.
- **Full Corpus Model G Mean MRR**: **0.5574**
- **Full Corpus Model A Mean MRR**: **0.4509**
- **Mean MRR Difference ($\Delta	ext{MRR}$)**: **`+0.1065`** ($+10.65\%$)
- **95% Bootstrap Confidence Interval**: **`[+0.1000, +0.1130]`** (10,000 resamples, seed=42)
- **Paired Wilcoxon Signed-Rank Test**: $p_{\text{raw}} < 0.0001$
- **Holm-Bonferroni Adjusted $p$-value**: **$p_{\text{adj}} < 0.0001$** (Strictly Statistically Significant, $< 0.05$).

---

## 2. Methodology & Assumptions Verification

1. **Paired Structure**: Aligned query pairs $(m_G(q), m_A(q))$ correctly paired across evaluation instances.
2. **Non-Parametric Testing**: Wilcoxon signed-rank test properly accounts for non-normal MRR delta distributions.
3. **Multiple-Comparison Correction**: Holm-Bonferroni correction applied across the hypothesis family (MRR, P@1, R@5, NDCG@10) prevents Type I error inflation.
4. **Treatment of Zero Differences**: Zero-delta query pairs correctly handled by Wilcoxon rank-sum ranking.
