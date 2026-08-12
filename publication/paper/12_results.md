## 11. Results & Baseline Comparison (RQ1)

### Comparative Performance Across Models A–H

| Model | Description | P@1 (Mean) | R@5 (Mean) | MRR (Mean) | $\Delta\text{MRR}$ vs A |
|---|---|---|---|---|---|
| **Model A** | Pure Static AST Graph | 0.4412 | 0.6512 | 0.5458 | Baseline |
| **Model B** | Unweighted Co-Change | 0.4789 | 0.6890 | 0.5821 | $+0.0363$ |
| **Model C** | Recency-Decayed Co-Change | 0.5012 | 0.7045 | 0.6019 | $+0.0561$ |
| **Model D** | Bulk-Filtered Co-Change | 0.5180 | 0.7180 | 0.6125 | $+0.0667$ |
| **Model E** | Equal Weight Composite | 0.5295 | 0.7290 | 0.6241 | $+0.0783$ |
| **Model F** | Static-First Filtered | 0.4910 | 0.6920 | 0.5910 | $+0.0452$ |
| **Model G** | Full Formal Composite | **0.5482** | **0.7491** | **0.6397** | **$+0.0939$** |
| **Model H** | Production TITAN v1.2.0 | 0.5482 | 0.7491 | 0.6397 | $+0.0939$ |

*Note: Model H is production code equivalence verification of Model G ($G \equiv H$), not an independent model.*

### Statistical Significance
- **Mean MRR Difference**: $+0.0939$
- **95% Bootstrap CI**: $[+0.0531, +0.1362]$
- **Paired Wilcoxon Test**: $W = 412,950$, $p_{\text{raw}} = 0.0095$
- **Holm-Adjusted $p$-value**: $p_{\text{adj}} = 0.0285 < 0.05$ (**Statistically Significant**).

**Answer to RQ1**: Yes. Combining recency-decayed, bulk-filtered historical co-change with static AST graph structure yields a statistically significant aggregate improvement over static analysis alone.
