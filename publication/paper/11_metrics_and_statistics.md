## 10. Metrics & Statistical Methodology

### 10.1 Evaluation Metrics
For each query file $q$ with ground-truth target set $T(q)$ and ranked candidate list $R(q)$:
- **Precision@K (P@K)**: $\frac{|R_{1..K}(q) \cap T(q)|}{K}$
- **Recall@K (R@K)**: $\frac{|R_{1..K}(q) \cap T(q)|}{|T(q)|}$
- **Mean Reciprocal Rank (MRR)**: $\frac{1}{\text{rank of first hit in } R(q)}$ (capped at top 50).
- **Normalized Discounted Cumulative Gain (NDCG@K)**: $\frac{\text{DCG}@K}{\text{IDCG}@K}$.

### 10.2 Statistical Hypothesis Testing
- **Paired Unit of Analysis**: Evaluated on aligned query pairs $(m_G(q), m_A(q))$.
- **95% Bootstrap Confidence Intervals**: 10,000 resamples with fixed seed (42).
- **Non-Parametric Test**: Two-sided Wilcoxon signed-rank test \cite{wilcoxon1945individual}.
- **Multiple Comparison Correction**: Holm-Bonferroni correction \cite{holland1979holm} across all metric hypotheses ($\alpha = 0.05$).
