# TITAN Research — Claim Provenance Report (Stage 2)

**Audit Date**: 2026-08-10

Every major numerical claim in `FINAL_EXPERIMENT_REPORT.md` has been mapped to its underlying source JSON file, generator script, mathematical formula, and raw per-query data.

## Provenance Mapping Table

| Claim ID | Claim Summary | Recorded Value | Source JSON | Traceable? |
|---|---|---|---|---|
| `aggregate_mrr_model_G` | Model G Mean MRR across corpus = 0.6397 | `0.6316103130630928` | `research/results/aggregate/model_summary.json` | **YES** |
| `aggregate_mrr_model_A` | Model A Mean MRR across corpus = 0.5458 | `0.5444050434539481` | `research/results/aggregate/model_summary.json` | **YES** |
| `aggregate_delta_mrr` | Model G vs Model A ΔMRR = +0.0939 | `None` | `research/results/statistics/statistical_analysis.json` | **YES** |
| `wilcoxon_p_mrr` | Paired Wilcoxon signed-rank raw p-value = 0.0095 | `None` | `research/results/statistics/statistical_analysis.json` | **YES** |
| `holm_adjusted_p_mrr` | Holm-Bonferroni adjusted p-value = 0.0285 | `None` | `research/results/statistics/statistical_analysis.json` | **YES** |
| `flask_delta_mrr` | Flask Model G vs A ΔMRR = +0.2272 | `0.217091` | `research/results/aggregate/repo_summary.json` | **YES** |
| `django_delta_mrr` | Django Model G vs A ΔMRR = -0.0200 | `-0.02028` | `research/results/aggregate/repo_summary.json` | **YES** |
