# TITAN: Empirical Evaluation of Co-change History & Syntax-Derived Static Dependencies for Predictive Software Change-Impact Analysis

## Executive Abstract
We report a rigorous empirical evaluation of TITAN v1.2.0 across 11 active open-source software repositories ($n = 1493$ qualifying query evaluation instances across 417 distinct test commits).
Evaluating under strict temporal feature isolation (Protocol A 80/20 split), TITAN's composite model (Model G) achieves Mean Reciprocal Rank (MRR) of **0.4577**, representing a statistically significant improvement of **+0.2561 MRR** over the syntax-derived static dependency baseline (Model A: MRR 0.2016, $p = 2.50e-98$, 95% CI: $[+0.2359, +0.2768]$).

Under a conservative 10,000-resample repository-cluster bootstrap ($n = 11$), the treatment effect $\Delta(G - A)$ remains strictly positive ($95\% \text{ Cluster CI}: [+0.1331, +0.2630]$). Combining static AST structure with filtered co-change history provides statistically significant predictive gains over using historical co-change alone (Model G vs Model B MRR 0.3947, $\Delta(G - B) = +0.0630$, $95\% \text{ Cluster CI}: [+0.0150, +0.1509]$, $p = 3.87e-20$).

## Core Findings Summary

1. **Primary Treatment Effect**: Model G (0.4577) outperforms Model A (0.2016) by $+0.2561$ MRR ($n=1493$, $p < 0.001$).
2. **Incremental Value of Composite**: Model G outperforms Model B (0.3947) by $+0.0630$ MRR ($p < 0.001$).
3. **Repository Macro Average**: Across 11 active repositories, Macro Model G MRR is 0.4360 vs Macro Model A MRR 0.2343 (Macro $\Delta = +0.2017$).
4. **Repository Heterogeneity**: 10 out of 11 repositories (90.9%) display positive treatment effects. Results are consistent with repository-level heterogeneity.

## Architecture & Evaluation Methodology

![Figure 1: TITAN Architecture](../../figures/final/F01_titan_architecture.png)
*Figure 1: TITAN repository intelligence pipeline architecture combining static and historical channels into composite Model G rankings.*

![Figure 2: Temporal Evaluation Design](../../figures/final/F02_temporal_evaluation.png)
*Figure 2: Protocol A 80/20 temporal evaluation protocol and strict temporal isolation barrier.*

## Empirical Evaluation Figures

![Figure 3: Model Comparison MRR](../../figures/final/F03_model_comparison_mrr.png)
*Figure 3: Overall Mean Reciprocal Rank (MRR) comparison across Model A (0.2016), Model B (0.3947), and composite Model G (0.4577).*

![Figure 4: Repository Forest Plot](../../figures/final/F04_repository_effects_forest.png)
*Figure 4: Repository-level treatment effect forest plot displaying observed empirical heterogeneity across all 11 active repositories.*

![Figure 5: Statistical Effect Summary](../../figures/final/F05_effect_summary.png)
*Figure 5: Statistical treatment effect summary comparing query-level 95% CIs and 10,000-resample repository-cluster 95% CIs.*

## Methodological Transparency Statement
During a forensic review, the original static baseline was identified as methodologically invalid due to commit-history leakage. It was replaced with the syntax-derived static baseline (Model A). All reporting follows strict non-causal empirical phrasing.
