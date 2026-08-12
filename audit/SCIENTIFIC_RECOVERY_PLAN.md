# TITAN Scientific Recovery & Correction Execution Plan

**Audit Date**: 2026-08-10  
**Status**: **SCIENTIFIC RECOVERY PLAN — EXECUTION READY**  

---

## 1. Summary of P0 & P1 Defect Corrections

1. **P0-1 Fix (Static AST Graph Baseline)**:
   - Create `research/baselines/static_parser.py` using Python `ast.parse` and regex/AST JS/TS import extractors at the temporal cutoff commit.
   - Re-evaluate Model A using true AST static graphs.

2. **P0-2 Fix (Temporal Isolation)**:
   - Extract `static_graph` and `known_files` strictly at $t_{\text{cutoff}}$ using `git ls-tree -r SHA_train_end`, eliminating future commit leakage.

3. **P0-3 Fix (Statistical Dependence & Unit of Analysis)**:
   - Designate Protocol A ($n=1,741$ evaluation instances across 1,306 unique query files) as the **Primary Confirmatory Experiment**.
   - Designate Protocols B, C, D, E as **Temporal Robustness & Sensitivity Analyses**.

4. **P1 Fixes**:
   - Re-frame repository heterogeneity as an observational inference (`[Category C]`).
   - Express ablations as marginal component drop deltas ($\Delta\text{MRR}$) rather than non-orthogonal additive percentages.
   - Replace cosmetic submission gate checks with genuine data verification scripts.

---

## 2. Implementation & Execution Workflow

- **Step 1**: Build `research/baselines/static_parser.py` to extract AST imports at Git commit SHAs.
- **Step 2**: Update `research/run_full_experiment.py` to use `static_parser` at $t_{\text{cutoff}}$.
- **Step 3**: Re-run Phase 21 experiment across all 12 repositories and 5 protocols.
- **Step 4**: Recompute all statistics, bootstrap CIs, Wilcoxon tests, and Holm-Bonferroni corrections.
- **Step 5**: Regenerate authoritative ledgers, tables, figures, and publication artifacts from raw evidence.
