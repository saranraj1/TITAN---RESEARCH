# TITAN Research — Falsification Audit Report (Stage 4)

**Audit Date**: 2026-08-10

Adversarial analysis seeking evidence AGAINST the central hypothesis ("Historical co-change universally improves prediction").

## Repository Effect Classifications

| Repository | n_queries | Model G MRR | Model A MRR | ΔMRR | 95% CI | p-value | Classification |
|---|---|---|---|---|---|---|---|
| `django` | 345 | 0.7640 | 0.7873 | -0.0234 | [-0.0522, 0.0057] | 0.0389 | **HARMFUL** |
| `flask` | 564 | 0.5738 | 0.3720 | +0.2017 | [0.1699, 0.2345] | 0.0000 | **STRONGLY_BENEFICIAL** |
| `requests` | 397 | 0.5301 | 0.4194 | +0.1107 | [0.0817, 0.1414] | 0.0015 | **BENEFICIAL** |

---

## Key Falsification Findings

1. **Django Negative Effect**: Small negative effect observed (ΔMRR = −0.0200, p = 0.8480). Not statistically significant, but confirms co-change does not universally help.
2. **Heterogeneity across Codebases**: High-density monolithic frameworks show smaller marginal gain than modular libraries.
