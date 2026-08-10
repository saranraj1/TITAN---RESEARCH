# TITAN Research — Experiment Environment

Generated: 2026-08-10T17:19:26Z

## TITAN Baseline

| Field | Value |
|---|---|
| Version | 1.2.0 |
| Git Commit | `dd24b5704735e0392529c024dbe721dfb686d286` |
| Git Tag | `v1.2.0` |
| Production Code Frozen | YES — no `src/titan/` changes permitted after this tag |

## System

| Field | Value |
|---|---|
| OS | Windows-10-10.0.26200-SP0 |
| Python | 3.11.5 |
| CPU | AMD64 Family 25 Model 80 Stepping 0 (AMD Ryzen 5 6C/12T) |
| RAM | 7.3 GB |

## Dependencies

| Package | Version |
|---|---|
| numpy | 1.26.4 |
| scipy | 1.15.3 |
| matplotlib | 3.10.1 |
| psutil | 7.2.2 |

## Reproducibility Parameters

| Parameter | Value | Status |
|---|---|---|
| Bootstrap seed | `42` | PRE-REGISTERED |
| N bootstrap resamples | `10,000` | PRE-REGISTERED |
| Significance threshold α | `0.05` | PRE-REGISTERED — do NOT change after results |
| Multiple comparisons correction | Holm-Bonferroni | PRE-REGISTERED |

> [!IMPORTANT]
> Statistical significance threshold α = 0.05 is pre-registered.
> Do not modify after observing experimental results.

## Pre-Registered Statistical Decisions

The following decisions were locked BEFORE any results were observed:

1. **Primary metrics**: P@1, R@5, MRR
2. **Secondary metrics**: P@5, P@10, R@10, NDCG@5, NDCG@10
3. **Primary comparison**: Model G (Full Composite) vs Model A (Static Only)
4. **Statistical test**: Wilcoxon signed-rank (two-tailed) + bootstrap CI
5. **Multiple comparison correction**: Holm-Bonferroni across all metric comparisons
6. **Minimum queries for confirmatory analysis**: 50 per repository
7. **Repositories below threshold**: marked `INCLUDED_FOR_DESCRIPTIVE_ANALYSIS`

## Note on G/H Equivalence

Model G (Formal Research Composite) and Model H (TITAN v1.2.0 Production) are expected to be
mathematically equivalent. The pilot will verify this. If they diverge, the discrepancy will be
reported in full in PILOT_REPORT.md.
