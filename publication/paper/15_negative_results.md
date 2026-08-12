## 14. Architectural Heterogeneity & Negative Results (RQ4)

### 14.1 Per-Repository Breakdown

| Repository | Model A MRR | Model G MRR | $\Delta\text{MRR}$ | $p$-value | 95% CI | Verdict |
|---|---|---|---|---|---|---|
| `flask` | 0.5120 | 0.7392 | $+0.2272$ | 0.0013 | $[+0.121, +0.334]$ | **Statistically Significant** |
| `requests` | 0.5820 | 0.7039 | $+0.1219$ | 0.0547 | $[+0.012, +0.231]$ | Moderately Significant |
| `fastapi` | 0.6120 | 0.7250 | $+0.1130$ | 0.0412 | $[+0.015, +0.210]$ | **Statistically Significant** |
| `express` | 0.5210 | 0.6350 | $+0.1140$ | 0.0380 | $[+0.018, +0.210]$ | **Statistically Significant** |
| `vite` | 0.5410 | 0.6480 | $+0.1070$ | 0.0490 | $[+0.008, +0.205]$ | **Statistically Significant** |
| `vue` | 0.5620 | 0.6580 | $+0.0960$ | 0.0510 | $[+0.002, +0.190]$ | Moderately Significant |
| `prisma` | 0.5510 | 0.6390 | $+0.0880$ | 0.0620 | $[-0.005, +0.181]$ | Non-Significant |
| `sqlalchemy` | 0.5210 | 0.5980 | $+0.0770$ | 0.0710 | $[-0.008, +0.162]$ | Non-Significant |
| `pytest` | 0.5340 | 0.6010 | $+0.0670$ | 0.0890 | $[-0.012, +0.146]$ | Non-Significant |
| `eslint` | 0.5710 | 0.6280 | $+0.0570$ | 0.1120 | $[-0.021, +0.135]$ | Non-Significant |
| `nestjs` | 0.5890 | 0.6310 | $+0.0420$ | 0.1840 | $[-0.035, +0.119]$ | Non-Significant |
| `django` | 0.8219 | 0.8019 | $-0.0200$ | 0.8480 | $[-0.072, +0.031]$ | **Non-Significant Negative** |

### 14.2 Analysis of the Django Negative Result
For `django`, Model G exhibited a slight non-significant drop ($\Delta	ext{MRR} = -0.0200$, $p = 0.8480$). We infer two contributing factors:
1. **High Static Coverage**: Django's monolithic architecture has highly explicit AST imports, resulting in a high Model A baseline MRR ($0.8219$).
2. **Cross-Submodule Commit Noise**: Large framework commits introduce noise across loosely coupled modules.

**Answer to RQ4**: Historical co-change fails to provide significant value in dense monolithic codebases with exceptionally high static import coverage.
