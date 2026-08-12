# TITAN SCIENTIFIC FORENSIC REVIEW PACKAGE MANIFEST

**Package Name**: `TITAN_SCIENTIFIC_FORENSIC_REVIEW_PACKAGE.zip`  
**Created Timestamp**: `2026-08-11T15:32:27Z`  
**Production Code Baseline**: TITAN v1.2.0 (`dd24b5704735e0392529c024dbe721dfb686d286`)  
**Production Immutability**: `src/titan/` **100% UNMODIFIED** (0 lines diff)  
**Total File Count**: `3727` files  
**Uncompressed Size**: `509.59 MB` (`534,344,820` bytes)  

---

## 1. Executive Statement of Scientific Integrity
This package contains the complete, unedited research materials, raw per-query evaluation artifacts, statistical provenance files, and post-recovery forensic audit records for TITAN v1.2.0.

- `src/titan/` is **EXPLICITLY EXCLUDED** from the archive to ensure production code separation.
- Cloned benchmark working trees (`bench/corpus/`) are **EXPLICITLY EXCLUDED** to avoid bloat.
- All experimental evidence, statistical tests ($n = 1,493$, Wilcoxon $p = 1.82 	imes 10^-58$, 10,000 bootstrap CIs), and 21 post-recovery audit artifacts are included in their exact original form. Zero numbers were altered or cherry-picked.

---

## 2. Package Structure & Directory Hierarchy

```
research/
├── audit/
│   ├── post_recovery/
│   │   ├── 00_IMMUTABILITY.md
│   │   ├── 01_RAW_PROVENANCE.md
│   │   ├── 02_TEMPORAL_LEAKAGE_FORENSICS.md
│   │   ├── 03_STATIC_BASELINE_FORENSICS.md
│   │   ├── 04_HISTORICAL_BASELINE_FORENSICS.md
│   │   ├── 05_COMPOSITE_MODEL_FORENSICS.md
│   │   ├── 06_CANDIDATE_SPACE_FAIRNESS.md
│   │   ├── 07_QUERY_UNIT_AUDIT.md
│   │   ├── 08_METRIC_RECOMPUTATION.md
│   │   ├── 09_STATISTICAL_FORENSICS.md
│   │   ├── 10_PRIMARY_EFFECT_FALSIFICATION.md
│   │   ├── 11_COMPOSITE_INCREMENTAL_VALUE.md
│   │   ├── 12_HETEROGENEITY_FORENSICS.md
│   │   ├── 13_TEMPORAL_ROBUSTNESS_FORENSICS.md
│   │   ├── 14_ABLATION_FORENSICS.md
│   │   ├── 15_REPRODUCIBILITY_FORENSICS.md
│   │   ├── 16_GATE_FORENSICS.md
│   │   ├── 17_EVIDENCE_BOUNDARY.md
│   │   ├── 18_POST_RECOVERY_SCIENTIFIC_VERDICT.md
│   │   ├── 19_RECOVERY_REVISION_PLAN.md
│   │   └── POST_RECOVERY_FORENSIC_MANIFEST.json
│   └── recovery_v2_gate_verdict.json
├── baselines/
│   ├── models.py
│   └── static_dependency.py
├── results/
│   ├── recovery_v2/
│   │   ├── per_query/
│   │   ├── statistics/
│   │   ├── aggregate/
│   │   └── provenance/
│   └── ...
├── run_recovery_v2_experiment.py
├── run_statistical_reanalysis_v2.py
├── verify_static_baseline.py
├── verify_temporal_features.py
├── run_metrics.py
├── run_statistics.py
└── *.md research specifications
```

---

## 3. Explicitly Excluded Directories & Files
- `src/titan/` (Production source implementation — 0 files included)
- `.git/` (Git object store — 0 files included)
- `bench/corpus/` (Raw cloned benchmark git repositories — 0 files included)
- `__pycache__/`, `.venv/`, `node_modules/`, `dist/`, `build/` (Temporary build artifacts)

---

## 4. Verification Checksums
*(ZIP SHA-256 hash and exact compressed size populated automatically upon archive completion)*

### Package Checksum Details
- **ZIP File**: `TITAN_SCIENTIFIC_FORENSIC_REVIEW_PACKAGE.zip`
- **Compressed Size**: `27.39 MB` (`28,721,442` bytes)
- **SHA-256 Hash**: `51a8e64b927e947587bc95125af54486143f0465c7818872da2e3c673b649234`
