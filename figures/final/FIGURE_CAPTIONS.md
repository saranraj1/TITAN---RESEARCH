# PUBLICATION FIGURE CAPTIONS

---

### Figure 1: TITAN Repository Intelligence Pipeline
**Caption**: Conceptual architecture of the TITAN change-impact prediction framework. Static dependency extraction (AST-derived for Python, syntax-derived import extraction for JS/TS) and historical co-change matrix construction operate as dual feature extraction channels. Features are combined strictly at temporal cutoff by hybrid ranker Model G using sorting key $key(f) = (-cochange\_score, static\_distance, filename)$ to yield candidate file impact rankings.

### Figure 2: Protocol A: Temporal Evaluation and Feature Isolation
**Caption**: Temporal evaluation methodology under Protocol A. Repositories are split chronologically at 80% of commit history. Features (static graph and co-change frequencies) are frozen strictly at the temporal cutoff SHA/timestamp barrier. Ground-truth evaluation is performed on qualifying test commits in the subsequent 20% window ($n = 1,493$ query evaluation instances across 417 test commits).

### Figure 3: Primary Model Comparison — Protocol A
**Caption**: Mean Reciprocal Rank (MRR) comparison across Model A (Syntax-Derived Static Baseline: 0.2016), Model B (Filtered Co-change Baseline: 0.3947), and hybrid Model G (TITAN: 0.4577). Model G achieves a statistically significant treatment gain of $+0.2561$ MRR over Model A ($p = 2.50 \times 10^{-98}$, SciPy Wilcoxon signed-rank test).

### Figure 4: Repository-Level Treatment Effects
**Caption**: Horizontal effect plot displaying repository-level treatment effects for composite Model G across 11 active open-source repositories. Panel A displays $\Delta(G - A)$ relative to the static baseline (10 of 11 repositories positive; eslint = $-0.0265$). Panel B displays $\Delta(G - B)$ relative to the co-change baseline (10 of 11 repositories positive; fastapi = $-0.1939$). Demonstrates empirical repository heterogeneity without masking negative findings.

### Figure 5: Effect Estimates and Confidence Intervals
**Caption**: Summary of primary treatment gains and associated 95% confidence intervals. Compares query-level percentile bootstrap CIs ($n = 1,493$) against conservative 10,000-resample repository-cluster bootstrap CIs ($n = 11$). Both inferential levels confirm strictly positive treatment gains for Model G over both baselines.
