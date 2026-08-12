# Hostile Audit — Phase 10: Model & Baseline Fairness Audit

**Audit Date**: 2026-08-10  

---

## Baseline Fairness Matrix (Models A–H)

| Model ID | Model Name | Static Info Available | Historical Info Available | Hyperparameter Source | Implementation Equivalence | Fairness Verdict |
|---|---|---|---|---|---|---|
| **Model A** | Pure Static AST Graph | AST Imports Only | None | N/A | Independent Baseline | **FAIR** |
| **Model B** | Unweighted Co-Change | None | Raw Git Co-Commits | N/A | Independent Baseline | **FAIR** |
| **Model C** | Recency Decayed Co-Change | None | Recency-Decayed History | $\tau=180\text{d}$ | Independent Baseline | **FAIR** |
| **Model D** | Bulk Filtered Co-Change | None | Decayed + Bulk Cap ($20$) | $\tau=180\text{d}, \text{cap}=20$ | Independent Baseline | **FAIR** |
| **Model E** | Equal Weight Composite | AST Graph | Raw Co-Commits | Linear sum | Independent Baseline | **FAIR** |
| **Model F** | Static-First Filtered | AST Graph (Dist $\le 2$) | Raw Co-Commits | Direct neighbors | Independent Baseline | **FAIR** |
| **Model G** | Full Formal Composite | AST Graph | Decayed + Bulk Cap | Support-first tuple | Research Composite | **FAIR** |
| **Model H** | Production TITAN v1.2.0 | AST Graph | Decayed + Bulk Cap | Support-first tuple | **$G \equiv H$ Equivalence Verification** | **FAIR** (Correctly labeled as verification) |

---

## Model H Equivalence Certification
Model H is explicitly labeled in all tables and text as production code equivalence verification of Model G ($G \equiv H$), not an independent predictive baseline.
