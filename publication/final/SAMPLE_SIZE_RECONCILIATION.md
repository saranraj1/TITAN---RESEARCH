# TITAN Research — Forensic Sample Size Reconciliation Report

**Audit Date**: 2026-08-10  
**Audit Purpose**: Unambiguous reconciliation of all sample size numbers referenced across pilot, phase, paper, and audit documents.

---

## 1. Historical Sample Size Reconciliation Table

| Number | Exact Mathematical Definition | Source Artifact | Statistical Role | Scope & Description | Included in Published Stats? |
|---|---|---|---|---|---|
| **251** | Pilot Evaluation Aligned Queries | `research/audit/PILOT_REPORT.md` | Exploratory Pilot Sample | 3 Pilot Repositories (`requests`, `flask`, `django`) × Protocol A | Pilot Report Only (Not in final paper) |
| **1,306** | Unique Aligned Query Files in Protocol A | `research/results/aggregate/model_summary.json` | **Primary Statistical Sample Unit** | Unique `(repo, query_file)` pairs in Protocol A across 12 repos | **YES** — Primary unit for statistical hypothesis testing |
| **1,845** | Protocol A Total Evaluation Instances | `research/publication/QUERY_ACCOUNTING.md` | Protocol-A Evaluation Instances | Includes queries evaluated across multiple commits within Protocol A | Secondary Protocol-A metric calculation |
| **14,595** | Total Evaluation Instances Across Corpus | `research/results/per_query/run_1/` | Corpus Evaluation Volume | Total evaluation instances across 12 Repos × 5 Protocols (including rolling splits) | Total evaluation instances volume label |

---

## 2. Definitive Reconciliation & Clarification

1. **Why is n = 1,306 the Primary Statistical Unit?**  
   `1,306` represents the count of unique query files evaluated in Protocol A across the 12 repositories. Aggregating metrics first by unique query file ensures that high-commit-frequency query files do not disproportionately bias the paired statistical test.
2. **Why is n = 1,845 the Protocol A Evaluation Instance Count?**  
   In Protocol A, certain query files appear across multiple test commits. Counting every commit-query evaluation instance yields `1,845` observations.
3. **Why is n = 14,595 the Total Corpus Volume?**  
   Summing all evaluation instances across Protocols A (1,845), B (2,478), C (911), D (3,923 rolling 5-fold), and E (5,438 2-year window) yields `14,595`. These are repeated evaluations across different temporal cutoffs and rolling splits, NOT 14,595 IID observations.
