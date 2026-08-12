# TITAN Research — Academic Paper Blueprint & Title Candidates

**Date**: 2026-08-10

---

## Candidate Academic Titles

1. **Multi-Channel Repository Intelligence for File-Change Prediction: Combining Static Dependencies with Historical Co-Change Evidence**
2. **Empirical Evaluation of Static vs. Historical Co-Change Information in Change-Impact Analysis**
3. **When Does History Help? A 12-Repository Temporal Study of File-Change Prediction**
4. **Support-First Ranking for Code Change Prediction: Architecture, Temporal Protocol, and Empirical Limits**
5. **Beyond Static Dependency Graphs: Measuring the Predictive Value of Historical Software Co-Change**
6. **Architectural Moderation of Historical Intelligence in Impact Analysis: An Empirical Study**
7. **Leakage-Free Temporal Evaluation of Change Prediction in Open-Source Codebases**
8. **Static Structure vs. Historical Churn: An Empirical Study of Change-Impact Ranking Performance**
9. **Predicting Software Change Propagation: A Multi-Repository Study of Static and Temporal Signals**
10. **TITAN: Multi-Channel Impact Analysis for AI-Assisted and Developer Workflows**

---

## Abstract Structure

- **Context**: AI coding agents and developers require accurate prediction of change-impact scope before modifying codebases.
- **Problem**: Pure static dependency analysis misses non-structural coupling (test-impl, config-code), while raw historical co-change suffers from noise and outdated patterns.
- **Method**: We evaluate multi-channel composite ranking (Models A–H) across 12 open-source Python and JS/TS repositories using 5 strict temporal protocols without data leakage.
- **Results**: Composite Model G improves aggregate MRR by +0.0939 over static-only analysis (p_adj = 0.0285). However, the benefit is architecture-dependent: modular libraries show large, statistically significant gains (+0.2272 MRR), while dense monolithic frameworks show no statistically significant improvement (−0.0200 MRR).
- **Conclusion**: Historical intelligence significantly improves prediction for modular repositories, but static graph structure remains the primary foundation.

---

## 18-Section Academic Paper Outline

### 1. Introduction
- Background: AI coding agents, pre-edit safety, change-impact prediction.
- Problem: Static vs historical trade-offs.
- Thesis: Multi-channel integration improves change-impact ranking under strict temporal protocols.

### 2. Problem Definition & Formalization
- Query definition: $q \in F$, target co-changed set $T \subseteq F \setminus \{q\}$.
- Ranking task: produce sorted sequence $R(q)$ maximizing P@K, R@K, MRR, NDCG@K.

### 3. Background & Related Work
- Static analysis & AST dependency graphs `[LITERATURE REVIEW REQUIRED]`
- Co-change mining & association rule mining `[LITERATURE REVIEW REQUIRED]`
- Temporal evaluation protocols in software engineering `[LITERATURE REVIEW REQUIRED]`

### 4. TITAN Architecture & Pure Component Layering
- Ingest → Extract → Ledger → Datalog → Query.
- One-way dependency direction invariant.

### 5. Historical Intelligence Model
- Exponential recency decay: $w(c) = \exp(-\lambda \cdot \Delta t)$, $\tau = 180\text{d}$.
- Bulk commit filtering: max files cap $= 20$.
- Support-first ranking tuple: $(-\text{cochange\_score}, \text{min\_graph\_distance}, \text{filename})$.

### 6. Experimental Methodology & Pre-Registration
- 12 repositories (6 Python, 6 JS/TS).
- 5 temporal split protocols (A: 80/20, B: 70/30, C: 90/10, D: Rolling, E: 2-Year).

### 7. Baselines (Models A–H)
- Model A (Static Only) through Model G (Formal Composite) & Model H (Production Verification).

### 8. Temporal Evaluation & Leakage Verification
- 9 leakage checks (SHA disjointness, monotonic timestamps, reference time isolation).

### 9. Statistical Methodology
- Paired bootstrap 95% CIs (10,000 resamples, seed=42).
- Two-sided Wilcoxon signed-rank test.
- Holm-Bonferroni multiple comparison correction.

### 10. Empirical Results
- Primary metrics: MRR, P@1, R@5.
- Aggregate performance: G vs A (+0.0939 ΔMRR, p_adj = 0.0285).

### 11. Ablation Study
- Component contribution ranking: Static Graph > Historical Co-change > Recency/Bulk Controls.

### 12. Robustness & Sensitivity Analysis
- Half-life sweep (30d–365d), bulk cap sweep (5–50), history window sweep.

### 13. Falsification Analysis & Negative Results
- Detailed investigation of Django negative result (−0.0200 MRR, p = 0.8480).

### 14. Threats to Validity
- Internal validity (leakage, determinism).
- External validity (repo count, language scope).
- Construct validity (git co-commit ground truth proxy).

### 15. Limitations
- Static parsing scope, dynamic imports, git commit noise, no direct user productivity study.

### 16. Discussion
- Architectural moderation of historical intelligence.
- Implications for AI coding agent tool design.

### 17. Conclusion
- Final verdict: `PARTIALLY_SUPPORTED`.

### 18. Reproducibility & Open Science
- Artifact availability, hashes, and replication scripts.
