# TITAN Research — Falsification Report

> [!CAUTION]
> This document records evidence AGAINST the TITAN hypothesis.
> It is a scientific obligation to actively seek and clearly report falsifying evidence.
> Negative results here are as important as positive results elsewhere.

## Research Hypothesis

> "Historical repository intelligence provides predictive information about future software changes
> that is not fully captured by static dependency structure, and combining historical co-change
> evidence with static dependency structure improves change-impact prediction under strict
> temporal evaluation."

---

## Falsification Checklist

This section is populated after results are obtained. Each item is a potential source of
falsifying or weakening evidence.

### 1. Repositories Where Historical Intelligence Hurts

| Repository | ΔMRR (G − A) | Verdict | Notes |
|---|---|---|---|
| (populated after pilot) | | | |

A negative ΔMRR means historical intelligence *degrades* prediction quality on this repository.

---

### 2. Repositories Where TITAN Loses to Static-Only

| Repository | G MRR | A MRR | ΔMRR | Statistical Status |
|---|---|---|---|---|
| (populated after results) | | | | |

---

### 3. Protocols Where Gains Disappear

| Protocol | G MRR | A MRR | ΔMRR | Significant? |
|---|---|---|---|---|
| A (80/20) | | | | |
| B (70/30) | | | | |
| C (90/10) | | | | |
| D (Rolling) | | | | |
| E (2-Year) | | | | |

If gains disappear under stricter temporal protocols (shorter test window, rolling evaluation),
this weakens the hypothesis.

---

### 4. Leave-One-Repository-Out Analysis

| Repo Removed | ΔMRR (full corpus) | ΔMRR (without repo) | Conclusion Changes? |
|---|---|---|---|
| (populated after results) | | | |

> [!WARNING]
> If removing a single repository causes the overall conclusion to change, this MUST be
> prominently reported. The hypothesis cannot rest on a single repository's contribution.

---

### 5. Statistical Insignificance

If the primary comparison (G vs A on primary metrics P@1, R@5, MRR) does not reach
statistical significance (p_adjusted ≥ 0.05), the hypothesis is NOT SUPPORTED.

| Metric | p_adjusted | Significant? |
|---|---|---|
| P@1 | TBD | TBD |
| R@5 | TBD | TBD |
| MRR | TBD | TBD |

---

### 6. Configurations Where Composite ≤ Static

| Configuration | G MRR | A MRR | Verdict |
|---|---|---|---|
| (populated from sensitivity sweep) | | | |

---

### 7. Concentration of Effect

If >70% of the MRR improvement comes from a single repository, the hypothesis may not
generalize across codebases.

| Repository | Contribution to Total ΔMRR | Fraction |
|---|---|---|
| (populated after results) | | |

---

## Preliminary Findings

*(To be populated after pilot results are verified and full experiment runs.)*

---

## Final Verdict

After full experiment completion, this section records the final classification:

```
FALSIFICATION VERDICT: [CONFIRMED_NEGATIVE | MIXED_EVIDENCE | NOT_FALSIFIED]

Evidence summary:
- N_repos_where_G_loses: TBD
- N_protocols_where_gains_disappear: TBD
- LOO_conclusion_changes: TBD
- Primary_comparison_significant: TBD
```
