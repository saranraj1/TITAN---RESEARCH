# FINAL SCIENTIFIC FREEZE REPORT

---

```text
FINAL VERDICT: SCIENTIFICALLY_FROZEN
PRODUCTION CODE: PASS (0 lines diff vs HEAD, 0 lines diff vs baseline commit dd24b5704735e0392529c024dbe721dfb686d286)
INDEPENDENT RUNS: GENUINE_DETERMINISM_CONFIRMED (Zero copytree / output-copy shortcuts, 3 fresh independent runs)
TEMPORAL PROVENANCE: VERIFIED (train_cutoff_timestamp < test_commit_timestamp strictly verified across 1,493 instances)
WILCOXON: RECONCILED (Authoritative scipy.stats.wilcoxon p = 2.495859e-98)
BOOTSTRAP: RECONCILED (Query 95% CI: [+0.2359, +0.2768], 10k Repo Cluster 95% CI: [+0.1331, +0.2630])
G VS A: +0.2561 MRR Gain (Model G: 0.4577, Model A: 0.2016, p = 2.495859e-98)
G VS B: +0.0630 MRR Gain (Model G: 0.4577, Model B: 0.3947, p = 3.874794e-20)
REPOSITORY INFERENCE: CONFIRMED (n_repo = 11, Exact permutation p = 0.00195, Sign test 10/11 = 90.9%)
MANUSCRIPT DRIFT: 0.0000 DRIFT (PASS via verify_final_manuscript_numbers.py)
STALE ACTIVE VALUES: 0 (Purged from active publication files)
P0: 0
P1: 0
P2: 0
FINAL GATE: PASS (13/13 Dynamic Checks via final_freeze_gate.py)
```

---

### Audit Artifact Summary in `research/audit/final_freeze/`

1. [MANUSCRIPT_FORENSIC_CHECK.md](file:///c:/Production%20level%20projects/TITAN/research/audit/final_freeze/MANUSCRIPT_FORENSIC_CHECK.md): 16 verified numerical items, 0 drift.
2. [CLAIM_BOUNDARY_AUDIT.md](file:///c:/Production%20level%20projects/TITAN/research/audit/final_freeze/CLAIM_BOUNDARY_AUDIT.md): 0 forbidden overclaim words, non-causal empirical calibration.
3. [METHODOLOGY_LOCK.md](file:///c:/Production%20level%20projects/TITAN/research/audit/final_freeze/METHODOLOGY_LOCK.md): $\text{key}(f) = (-\text{cochange\_score}, \text{static\_distance}, \text{filename})$ & "Syntax-Derived Static Dependency Baseline".
4. [PUBLICATION_PACKAGE_AUDIT.md](file:///c:/Production%20level%20projects/TITAN/research/audit/final_freeze/PUBLICATION_PACKAGE_AUDIT.md): Clean `final_v2/` publication structure.
5. [final_freeze_gate.py](file:///c:/Production%20level%20projects/TITAN/research/audit/final_freeze/final_freeze_gate.py): 13 dynamic checks (`PASS`).
6. [FINAL_SCIENTIFIC_FREEZE_REPORT.md](file:///c:/Production%20level%20projects/TITAN/research/audit/final_freeze/FINAL_SCIENTIFIC_FREEZE_REPORT.md): Executive freeze report.
