# TITAN Research — Statistical Analysis Design

## Pre-Registered Parameters

> [!IMPORTANT]
> All parameters below are PRE-REGISTERED and locked before any results were observed.
> They must NOT be changed after results become available.

| Parameter | Value | Rationale |
|---|---|---|
| Significance threshold α | `0.05` | Standard in empirical software engineering |
| Bootstrap resamples | `10,000` | Sufficient for stable 95% CI estimation |
| Bootstrap seed | `42` | Ensures reproducibility |
| Primary test | Wilcoxon signed-rank (two-tailed) | Non-parametric; appropriate for per-query paired data |
| Secondary test | Paired bootstrap CI | Provides effect size and direction |
| Multiple comparisons | Holm-Bonferroni correction | Controls FWER across all metric comparisons |
| Effect size | Cohen's d (paired) | Standardized for comparability |
| Min queries (confirmatory) | 50 per repository | Below threshold = INCLUDED_FOR_DESCRIPTIVE_ANALYSIS |

## Primary Metrics

| Metric | Description | Threshold |
|---|---|---|
| P@1 | Precision at rank 1 | Primary |
| R@5 | Recall at rank 5 | Primary |
| MRR | Mean Reciprocal Rank (top-50) | Primary |

## Secondary Metrics

| Metric | Description |
|---|---|
| P@5 | Precision at rank 5 |
| P@10 | Precision at rank 10 |
| R@10 | Recall at rank 10 |
| NDCG@5 | Normalized DCG at 5 |
| NDCG@10 | Normalized DCG at 10 |

## Primary Comparison (Confirmatory)

**TITAN Full Composite (G) vs Static Only (A)**

This is the primary hypothesis test. All other comparisons are secondary (exploratory or ablation).

## Secondary Comparisons

| Comparison | Purpose |
|---|---|
| G vs A | Primary hypothesis (confirmatory) |
| H vs A | Production verification |
| G vs B | Combined vs historical only |
| C vs A | Naive composite vs static |
| D vs B | Recency decay effect |
| E vs B | Bulk filtering effect |
| F vs D | Bulk filter added to decayed |
| G vs F | Static signal contribution |

## Metric Definitions

### Precision at K (P@K)

```
P@K(query) = |{top-K predictions} ∩ {ground truth}| / K
```

### Recall at K (R@K)

```
R@K(query) = |{top-K predictions} ∩ {ground truth}| / |ground truth|
```

### Mean Reciprocal Rank (MRR)

```
RR(query) = 1/rank_of_first_correct_prediction   (if within top-50, else 0)
MRR = mean(RR) over all queries
```

### NDCG@K

```
DCG@K = Σ_{i=1}^{K} rel_i / log_2(i+1)       rel_i ∈ {0,1}
IDCG@K = DCG of perfect ranking
NDCG@K = DCG@K / IDCG@K
```

## Statistical Report Format

For every comparison × metric, report:

| Field | Description |
|---|---|
| n | Number of aligned query pairs |
| mean_A | Mean metric value for baseline model |
| mean_B | Mean metric value for treatment model |
| mean_diff | mean_B - mean_A |
| ci_95_lower | 95% bootstrap CI lower bound |
| ci_95_upper | 95% bootstrap CI upper bound |
| p_raw | Wilcoxon signed-rank p-value (two-tailed) |
| p_adjusted | Holm-corrected p-value |
| effect_size_cohens_d | Cohen's d for paired differences |
| statistically_significant | True if p_adjusted < α AND mean_diff > 0 |

## Corpus Eligibility Rules

| Rule | Description |
|---|---|
| INCLUDED | ≥50 qualifying queries; participates in confirmatory analysis |
| INCLUDED_FOR_DESCRIPTIVE_ANALYSIS | <50 queries; contributes to exploratory analysis only |
| EXCLUDED | Fails mandatory inclusion criteria M1-M6 |

Eligibility is determined by query count BEFORE results are observed.
It cannot be changed retroactively.
