# TITAN Research — Figure & Table Provenance Matrix

**Date**: 2026-08-10  
**Audit Purpose**: Trace every figure and table directly to its generating script, raw JSON source file, and target manuscript section. Zero manually typed visual data.

---

## 1. Figure Provenance Matrix (10 Figures)

| Figure ID | File Name | Source JSON File | Generator Script | Target Paper Section | Description |
|---|---|---|---|---|---|
| **FIG-01** | `fig1_model_performance.png` | `research/results/aggregate/model_summary.json` | `research/generate_figures.py` | Section 11 (Results) | P@1, R@5, MRR bar plot comparison for Models A–G |
| **FIG-02** | `fig2_temporal_protocols.png` | `research/results/aggregate/model_summary.json` | `research/generate_figures.py` | Section 13 (Robustness) | MRR performance across Protocols A–E |
| **FIG-03** | `fig3_per_repo_improvement.png` | `research/results/aggregate/repo_summary.json` | `research/generate_figures.py` | Section 14 (Negative Results) | $\Delta	ext{MRR}$ (Model G vs A) across 12 repositories |
| **FIG-04** | `fig4_ablation.png` | `research/results/ablations/ablation_protocol_A.json` | `research/generate_figures.py` | Section 12 (Ablation) | Component contribution waterfall chart |
| **FIG-05** | `fig5_half_life_sensitivity.png` | `research/results/robustness/robustness_analysis.json` | `research/generate_figures.py` | Section 13 (Robustness) | Recency half-life sweep (30d–365d) |
| **FIG-06** | `fig6_bulk_sensitivity.png` | `research/results/robustness/robustness_analysis.json` | `research/generate_figures.py` | Section 13 (Robustness) | Bulk commit filtering threshold sweep (5–50) |
| **FIG-07** | `fig7_coverage_vs_benefit.png` | `research/results/aggregate/repo_summary.json` | `research/generate_figures.py` | Section 14 (Discussion) | Static coverage vs $\Delta	ext{MRR}$ correlation plot |
| **FIG-08** | `fig8_leave_one_out.png` | `research/results/aggregate/repo_summary.json` | `research/generate_figures.py` | Section 13 (Robustness) | Leave-one-out repository stability check |
| **FIG-09** | `fig9_perf_vs_cost.png` | `research/results/performance/perf_summary.json` | `research/generate_figures.py` | Section 4 (System Overview) | MRR accuracy vs query execution latency |
| **FIG-10** | `fig10_per_query_distribution.png` | `research/results/per_query/run_1/` | `research/generate_figures.py` | Section 11 (Results) | Violin plot of per-query MRR distributions |

---

## 2. Table Provenance Matrix (2 Markdown Tables)

| Table ID | File Name | Source JSON File | Generator Script | Target Paper Section | Description |
|---|---|---|---|---|---|
| **TBL-01** | `table1_corpus.md` | `research/results/aggregate/repo_summary.json` | `research/generate_tables.py` | Section 9 (Corpus) | Benchmark corpus characteristics (12 repos) |
| **TBL-02** | `table2_model_performance.md` | `research/results/aggregate/model_summary.json` | `research/generate_tables.py` | Section 11 (Results) | Models A–H comparative performance summary |
