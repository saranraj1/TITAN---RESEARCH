# Forensic Audit — P0 Issue 2: Temporal Feature Leakage Audit

**Audit Date**: 2026-08-10  
**Audit Purpose**: Complete forensic audit of temporal feature leakage across features, models, and protocols.  
**Audit Finding**: **TEMPORAL LEAKAGE DISCOVERED IN STATIC GRAPH & KNOWN FILE POPULATION**  

---

## 1. Feature Provenance & Leakage Matrix

For each feature used across Protocols A, B, C, D, and E:

| Feature / Structure | Source Data | Time Range Used | Cutoff Enforcement | Future Information Present? | Safe / Leaked |
|---|---|---|---|---|---|
| **`cochange_matrix` (Models B–G)** | `train_commits` | $t \le t_{\text{cutoff}}$ | `train[-1]['time']` | **NO**. Co-change matrix uses `train_commits` only. | **SAFE** |
| **Recency Decay Weights** | `train_commits` | $t \le t_{\text{cutoff}}$ | $\Delta t = t_{\text{ref}} - t_c$ | **NO**. Ref time is max train timestamp. | **SAFE** |
| **Bulk Commit Filtering** | `train_commits` | $t \le t_{\text{cutoff}}$ | Filtered on `train_commits` | **NO**. Filtered strictly on training commits. | **SAFE** |
| **`static_g` (Model A & G)** | `build_static_graph(commits)` | **All Repository Commits** | **NONE** | **YES**. Built from `commits` (all commits including test set). | **LEAKED** |
| **`known_files` (Candidate Space)** | `git ls-files` on HEAD | **Current Working Tree HEAD** | **NONE** | **YES**. Contains files created in future test commits. | **LEAKED** |

---

## 2. Distinguishing Matrix Isolation vs Model Isolation

- **Matrix Isolation**: "No future edges in historical co-change matrix" — **VERIFIED PASS**. The co-change matrix builder `build_cochange_matrix` operates strictly on `train_commits`.
- **Model Isolation**: "No future information anywhere in the model pipeline" — **FAILED**. `build_static_graph` in `run_full_experiment.py` passed `commits` (full history) instead of `train_commits` or AST analysis at $t_{\text{cutoff}}$, leaking future commit relationships into `static_g` and candidate sets.

---

## 3. Required Recovery Action

To guarantee 100% temporal isolation:
1. `static_graph` MUST be extracted from actual AST source parsing at the temporal cutoff commit (`git checkout` or `git show` at $t_{\text{cutoff}}$).
2. `known_files` MUST be determined from `git ls-tree -r SHA` at the temporal cutoff commit $t_{\text{cutoff}}$, rather than HEAD `git ls-files`.
