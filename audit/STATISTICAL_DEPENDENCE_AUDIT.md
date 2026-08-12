# Forensic Audit — P0 Issue 3: Statistical Dependence & Unit of Analysis Audit

**Audit Date**: 2026-08-10  
**Audit Purpose**: Examination of observation independence, protocol overlap, and statistical units.  
**Audit Finding**: **POOLED EVALUATION INSTANCE DEPENDENCE DISCOVERED**  

---

## 1. Breakdown of the 14,595 Evaluation Population

- **Total Pooled Evaluation Records**: 14,595
- **Protocol Distribution**:
  - Protocol A (80/20 split): 1,741 evaluation instances
  - Protocol B (70/30 split): 2,612 evaluation instances
  - Protocol C (90/10 split): 870 evaluation instances
  - Protocol D (Rolling 5-fold windows): 7,624 evaluation instances across 4 splits
  - Protocol E (Recent 2 years): 1,748 evaluation instances

---

## 2. Statistical Dependence & Repeated Observations

1. **Protocol Overlap**: Protocol C test commits (newest 10%) are a strict subset of Protocol A test commits (newest 20%), Protocol B test commits (newest 30%), and Protocol D window 4.
2. **Repeated Evaluation Events**: A single query file in a single test commit appears up to **5 times** across Protocols A–E in the pooled 14,595 dataset.
3. **Clustering**: Observations are clustered by repository (12 repos) and commit (commits contain multiple query files).

---

## 3. Methodological Verdict on Statistical Tests

- **Flaw**: Treating the pooled 14,595 dataset as 14,595 independent observations overestimates statistical power and understates $p$-values. Paired samples eliminate paired query variance but DO NOT eliminate repeated-measures dependence across overlapping temporal protocols.
- **Defensible Primary Statistical Unit**:
  - **Protocol A ($n=1,741$ evaluation instances across 1,306 unique query files)** MUST be designated as the **Primary Confirmatory Experiment**.
  - Protocols B, C, D, E MUST be treated as **Temporal Robustness Sensitivity Analyses**, not pooled into a single $N=14,595$ pseudo-population.
  - Hierarchical / Cluster-Aware Bootstrap (resampling by repository or commit) should be used for robust interval estimation.
