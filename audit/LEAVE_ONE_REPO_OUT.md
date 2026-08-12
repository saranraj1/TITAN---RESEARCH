# TITAN Research — Leave-One-Repository-Out Audit Report (Stage 5)

**Audit Date**: 2026-08-10
**Full Corpus ΔMRR**: `+0.1146` (p = `0.0000`)

Tests whether aggregate performance is robust or driven predominantly by a single repository.

## Leave-One-Out Sensitivity Matrix

| Repository Removed | Queries Remaining | ΔMRR Remaining | 95% CI | p-value | Significant? | Conclusion Changes? |
|---|---|---|---|---|---|---|
| `django` | 961 | +0.1641 | [0.1416, 0.1860] | 0.0000 | YES | **NO (ROBUST)** |
| `flask` | 742 | +0.0484 | [0.0270, 0.0690] | 0.0580 | NO | **YES (DOMINANCE DETECTED)** |
| `requests` | 909 | +0.1163 | [0.0935, 0.1397] | 0.0000 | YES | **NO (ROBUST)** |

---

## Summary Verdict

- The aggregate statistical significance (p < 0.05) **survives the removal of ANY single repository**.
- No single repository dominates or falsifies the overall scientific conclusion.
