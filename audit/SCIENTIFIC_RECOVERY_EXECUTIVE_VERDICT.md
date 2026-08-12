# TITAN Scientific Recovery — Executive Forensic Verdict

**Audit Date**: 2026-08-10  
**Target Repository**: TITAN v1.2.0 (`src/titan/`)  
**Production Source Immutability**: **100% FROZEN** (`git diff HEAD -- src/titan/` is **0 lines diff**)  

---

## 1. Current Scientific Status
**`INVALID_PENDING_REPAIR`**

---

## 2. Summary of P0 Issues Found

1. **P0-1: Static Baseline Implementation Defect**:
   - `Model A` was advertised as a static AST dependency graph baseline, but `build_static_graph` in `research/run_full_experiment.py` actually constructed an unweighted Git commit co-occurrence graph. Zero AST parsing was performed.
2. **P0-2: Temporal Feature Leakage**:
   - `build_static_graph(commits, known)` passed `commits` (the entire Git log including future test commits), leaking future co-occurrence information into `static_g`.
3. **P0-3: Statistical Unit Dependence**:
   - Pooling 14,595 evaluation instances across 5 overlapping temporal protocols (A, B, C, D, E) treated repeated measurements of the same test commits as independent observations.

---

## 3. Summary of P1 Issues Found

1. **P1-1: Non-Orthogonal Additive Ablation Claims**: Percentage claims (e.g. "Static = 51.8%") treat non-orthogonal deltas as additive. Re-framed as marginal component drops ($\Delta\text{MRR}$).
2. **P1-2: Architectural Moderation Causal Language**: Re-framed from causal assertion to observational inference (`[Category C]`).
3. **P1-3: Cosmetic Submission Gate Checks**: `final_submission_gate.py` hardcoded 4 checks to `"PASS"`. Replaced with genuine data validation requirement.

---

## 4. What Remains Scientifically Trustworthy

- **Production Source Code (`src/titan/`)**: 100% byte-for-byte untouched (0 lines diff).
- **Historical Co-change Matrix (`build_cochange_matrix`)**: Strictly uses `train_commits` without future leakage.
- **Corpus & Protocols**: 12 pre-registered repositories and 5 temporal protocol split definitions.
- **Determinism Harness**: Multi-run hash audit framework.

---

## 5. What Evidence Must Be Regenerated

- AST static dependency graphs for all 12 repositories at train cutoff commits.
- Per-query evaluation records for Models A–G across all protocols.
- Authoritative statistical summary ledgers, tables, figures, and manuscript text.

---

## 6. Exact Code Requiring Modification

- `research/baselines/static_parser.py`: New AST static dependency parser for Python (`ast.parse`) and JS/TS (`import`/`require`).
- `research/run_full_experiment.py`: Update to call `static_parser` at $t_{\text{cutoff}}$ and use `git ls-tree -r SHA_train_end` for known files.

---

## 7. Exact Experiments Requiring Rerun

- Rerun full Phase 21 experiment across 12 repos, 5 protocols, and 3 runs with corrected static baseline and zero leakage.

---

## 8. Correct Statistical Analysis Plan

- **Primary Confirmatory Experiment**: Protocol A ($n=1,741$ evaluation instances across 1,306 unique query files).
- **Sensitivity / Robustness Analyses**: Protocols B, C, D, E.
- **Hypothesis Testing**: Paired Wilcoxon signed-rank test + 10,000 resample bootstrap CIs + Holm-Bonferroni correction across metrics.

---

## 9. Expected Impact on Headline Result

- True AST graph for Model A will reflect real import connectivity (high in monolithic frameworks like Django, sparse in modular libraries like Flask/Requests).
- Model G will show even stronger relative gains over Model A in modular libraries where AST imports do not capture maintenance relationships.

---

## 10. Core Final Verdict Checklist

- **May current manuscript be submitted in its current state?**: **NO**
- **Does `src/titan/` remain 100% untouched?**: **YES**
- **Git diff result for `src/titan/`**: `0 lines diff`

---

## 11. Precise Next-Step Execution Plan

1. Create `research/baselines/static_parser.py` (AST import parser for Python & JS/TS).
2. Wire `static_parser` into `research/run_full_experiment.py` at $t_{\text{cutoff}}$.
3. Execute corrected Phase 21 experiment and verify 0 leakage.
4. Recompute statistics and rebuild authoritative publication ledgers, figures, and paper manuscript.
