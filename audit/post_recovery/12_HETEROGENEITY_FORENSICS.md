# PHASE 12 — REPOSITORY HETEROGENEITY FORENSICS AUDIT

---

## Per-Repository Performance Breakdown (Protocol A)

| Repository | Queries ($n$) | Model A MRR | Model B MRR | Model G MRR | $\Delta(G - A)$ | $\Delta(B - A)$ |
|---|---|---|---|---|---|---|
| `django` | 108 | 0.2026 | 0.1845 | 0.3442 | +0.1416 | -0.0181 |
| `eslint` | 72 | 0.3441 | 0.0735 | 0.3176 | -0.0265 | -0.2707 |
| `express` | 129 | 0.2054 | 0.5119 | 0.5529 | +0.3475 | +0.3066 |
| `fastapi` | 32 | 0.1110 | 0.5592 | 0.3653 | +0.2543 | +0.4482 |
| `flask` | 80 | 0.2548 | 0.4758 | 0.4928 | +0.2381 | +0.2210 |
| `nestjs` | 40 | 0.2550 | 0.3042 | 0.4391 | +0.1840 | +0.0491 |
| `pytest` | 253 | 0.2401 | 0.5203 | 0.5733 | +0.3332 | +0.2802 |
| `requests` | 53 | 0.4709 | 0.3964 | 0.6231 | +0.1522 | -0.0745 |
| `sqlalchemy` | 557 | 0.1357 | 0.4229 | 0.4306 | +0.2949 | +0.2872 |
| `vite` | 46 | 0.1493 | 0.1018 | 0.1994 | +0.0502 | -0.0474 |
| `vue` | 123 | 0.2083 | 0.3016 | 0.4577 | +0.2494 | +0.0933 |
| **Macro Average** | **11 Repos** | **0.2343** | **0.3502** | **0.4360** | **+0.2017** | **+0.1159** |

## Summary
- 10 out of 11 repositories (90.9%) display positive treatment effect $\Delta(G - A) > 0$.
- 1 repository (`eslint`) displays a minor negative treatment effect ($\Delta = -0.0265$).
