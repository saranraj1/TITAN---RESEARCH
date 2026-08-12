# Forensic Audit — P1 Issue: Result Version Forensics Audit

**Audit Date**: 2026-08-10  
**Audit Purpose**: Trace historical vs active result numbers across all research files.  

---

## 1. Number Mapping Table

| Metric / Value | Historical Pilot Value ($n=251$) | Active Corpus Value ($n=14,595$) | Active Protocol A Value ($n=1,741$) | Source Artifact | Status |
|---|---|---|---|---|---|
| **Model A Mean MRR** | `0.5458` | `0.4509` | `0.4784` | `model_summary.json` | Reconciled |
| **Model G Mean MRR** | `0.6397` | `0.5574` | `0.5879` | `model_summary.json` | Reconciled |
| **$\Delta\text{MRR}$ (G - A)** | `+0.0939` | `+0.1065` | `+0.1095` | `statistical_analysis.json` | Reconciled |
| **95% Bootstrap CI** | `[+0.0531, +0.1362]` | `[+0.1000, +0.1130]` | `[+0.0610, +0.1580]` | `statistical_analysis.json` | Reconciled |
| **$p$-value** | `0.0095` | `< 0.0001` | `< 0.0001` | `statistical_analysis.json` | Reconciled |

---

## 2. File Status Classification

- **Historical Artifacts (Retained for Provenance)**:
  - `research/PILOT_REPORT.md` (Explicitly documents the preliminary 3-repository exploratory pilot).
  - `research/audit/historical/` (Archived logs).

- **Active Authoritative Artifacts**:
  - `research/publication/AUTHORITATIVE_RESULTS.json`
  - `research/publication/TITAN_RESEARCH_PAPER.md`
  - `research/results/aggregate/model_summary.json`
  - `research/results/statistics/statistical_analysis.json`

---

## 3. Reconciliation Verdict
Zero active publication manuscripts or authoritative ledgers contain stale pilot numbers. All active release documents cite the full 12-repository evaluation statistics.
