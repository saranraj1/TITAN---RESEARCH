# Hostile Audit — Phase 12: Figure & Table Review

**Audit Date**: 2026-08-10  

---

## 1. Publication Figure Forensic Audit (10 Figures)

| Figure ID | File Name | Visual Quality | Misleading Risk | Provenance Source JSON | Audit Verdict |
|---|---|---|---|---|---|
| **FIG-01** | `fig1_model_performance.png` | High DPI | None | `model_summary.json` | **PASS** |
| **FIG-02** | `fig2_temporal_protocols.png` | High DPI | None | `model_summary.json` | **PASS** |
| **FIG-03** | `fig3_per_repo_improvement.png` | High DPI | None (Includes Django -0.0200) | `repo_summary.json` | **PASS** |
| **FIG-04** | `fig4_ablation.png` | High DPI | None | `ablation_protocol_A.json` | **PASS** |
| **FIG-05** | `fig5_half_life_sensitivity.png` | High DPI | None | `robustness_analysis.json` | **PASS** |
| **FIG-06** | `fig6_bulk_sensitivity.png` | High DPI | None | `robustness_analysis.json` | **PASS** |
| **FIG-07** | `fig7_coverage_vs_benefit.png` | High DPI | None | `repo_summary.json` | **PASS** |
| **FIG-08** | `fig8_leave_one_out.png` | High DPI | None | `repo_summary.json` | **PASS** |
| **FIG-09** | `fig9_perf_vs_cost.png` | High DPI | None | `perf_summary.json` | **PASS** |
| **FIG-10** | `fig10_per_query_distribution.png` | High DPI | None | `per_query/run_1/` | **PASS** |

---

## 2. Publication Table Forensic Audit (2 Markdown Tables)

| Table ID | Table Title | Source Data | Manuscript Section | Audit Verdict |
|---|---|---|---|---|
| **TBL-01** | Benchmark Corpus Characteristics | `repo_summary.json` | Section 9 (Corpus) | **PASS** |
| **TBL-02** | Model Comparison (Models A–H) | `model_summary.json` | Section 11 (Results) | **PASS** |
