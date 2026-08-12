# TITAN Research — Independent Query Accounting Report

**Date**: 2026-08-10  
**Audit Purpose**: Independent verification of query sample size across Repository × Protocol.  
**Total Aligned Query Pairs (Model G ∩ Model A)**: **14595**  

---

## 1. Repository × Protocol Query Count Matrix

| Repository | Protocol A (80/20) | Protocol B (70/30) | Protocol C (90/10) | Protocol D (Rolling 5-Fold) | Protocol E (2-Year) | Total Queries |
|---|---|---|---|---|---|---|
| `django` | 109 | 162 | 74 | 362 | 0 | **707** |
| `eslint` | 75 | 118 | 32 | 342 | 0 | **567** |
| `express` | 129 | 151 | 46 | 463 | 115 | **904** |
| `fastapi` | 39 | 52 | 14 | 77 | 0 | **182** |
| `flask` | 80 | 106 | 34 | 228 | 116 | **564** |
| `nestjs` | 44 | 68 | 28 | 187 | 0 | **327** |
| `prisma` | 179 | 233 | 150 | 867 | 0 | **1429** |
| `pytest` | 282 | 384 | 150 | 875 | 743 | **2434** |
| `requests` | 62 | 79 | 52 | 125 | 79 | **397** |
| `sqlalchemy` | 571 | 911 | 233 | 2401 | 2030 | **6146** |
| `vite` | 46 | 58 | 8 | 178 | 0 | **290** |
| `vue` | 125 | 150 | 50 | 323 | 0 | **648** |

---

## 2. Protocol Breakdown Summary

| Protocol | Description | Qualifying Query Pairs | Percentage |
|---|---|---|---|
| **Protocol A** | 80/20 Chronological Split | 1741 | 11.9% |
| **Protocol B** | 70/30 Early Cutoff | 2472 | 16.9% |
| **Protocol C** | 90/10 Late Cutoff | 871 | 6.0% |
| **Protocol D** | 5-Fold Rolling Window | 6428 | 44.0% |
| **Protocol E** | 2-Year Window Cutoff | 3083 | 21.1% |
| **Total** | **All Protocols Combined** | **14595** | **100.0%** |

---

## 3. Reconciliation Statement

The raw per-query evaluation data independently reconciles to **exactly 14595 aligned query pairs** across all 12 repositories and 5 protocols. There are zero missing or unaligned records between Model G and Model A evaluations.
