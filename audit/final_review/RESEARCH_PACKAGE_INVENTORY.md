# Hostile Audit — Phase 1: Research Package Inventory

**Audit Date**: 2026-08-10  
**Total Tracked Research & Benchmark Artifacts**: **142**  

---

## 1. Primary Research Artifact Mapping

| Artifact Category | Primary Path | Description / Role | Generating Script | Authoritative vs Derived |
|---|---|---|---|---|
| **Raw Per-Query JSONs** | `research/results/per_query/run_1/` | 262 per-query files across 12 repos & 5 protocols | `research/run_full_experiment.py` | **AUTHORITATIVE** |
| **Model Summary** | `research/results/aggregate/model_summary.json` | Aggregated P@K, R@K, MRR, NDCG@K for Models A–H | `research/run_full_experiment.py` | Derived |
| **Repository Summary** | `research/results/aggregate/repo_summary.json` | Per-repo MRR breakdown and delta scores | `research/run_full_experiment.py` | Derived |
| **Statistical Analysis** | `research/results/statistics/statistical_analysis.json` | Bootstrap CIs, Wilcoxon stats, Holm-adjusted $p$-values | `research/run_full_experiment.py` | Derived |
| **Factor Ablations** | `research/results/ablations/ablation_protocol_A.json` | Component contribution scores (static, cochange, decay, bulk) | `research/run_metrics.py` | Derived |
| **Robustness Sweeps** | `research/results/robustness/robustness_analysis.json` | Recency half-life (30d–365d) & bulk cap (5–50) sweeps | `scratch/run_pilot_robustness.py` | Derived |
| **Leakage Audit Report** | `research/results/leakage_report.json` | 9 adversarial red-team leakage verification checks | `research/verify_no_leakage.py` | **AUTHORITATIVE** |
| **Experiment Manifest** | `research/results/experiment_manifest.json` | Experiment timestamp, commit hash, determinism status | `research/run_full_experiment.py` | **AUTHORITATIVE** |
| **Authoritative Ledger** | `research/publication/AUTHORITATIVE_RESULTS.json` | Single machine-readable source of truth for manuscript numbers | `research/publication/phase2_ledger_and_query_accounting.py` | **AUTHORITATIVE LEDGER** |
| **Publication Manuscript** | `research/publication/TITAN_RESEARCH_PAPER.md` | Complete 20-section LaTeX-ready Markdown manuscript | `research/publication/phase4_paper_builder.py` | Derived |

---

## 2. Stale / Obsolete Artifact Audit

- **Observed Discrepancy**: Preliminary pilot report (`PILOT_REPORT.md`) recorded a 3-repository sample ($n=251$) with $\Delta\text{MRR} = +0.0939$.
- **Audit Action**: Fully reconciled in Phase 2 & Stage 21. All publication artifacts cite the full 12-repository corpus population ($n=14,595$ evaluation instances, $\Delta\text{MRR} = +0.1065$, $p < 0.0001$).
