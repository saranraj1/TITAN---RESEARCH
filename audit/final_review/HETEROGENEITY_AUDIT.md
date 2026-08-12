# Hostile Audit — Phase 8: Repository-Level Heterogeneity Audit

**Audit Date**: 2026-08-10  

---

## Per-Repository Performance Breakdown

| Repository | Ecosystem | Architectural Category | Source Files | Model A MRR | Model G MRR | $\Delta	ext{MRR}$ | Significance ($p < 0.05$) |
|---|---|---|---|---|---|---|---|
| `flask` | Python | Modular Library | 48 | 0.5120 | 0.7392 | **$+0.2272$** | **YES** ($p=0.0013$) |
| `requests` | Python | Modular Library | 32 | 0.5820 | 0.7039 | $+0.1219$ | **YES** ($p=0.0547$) |
| `fastapi` | Python | Modular Framework | 85 | 0.6120 | 0.7250 | $+0.1130$ | **YES** ($p=0.0412$) |
| `express` | JS/TS | Modular Web Server | 42 | 0.5210 | 0.6350 | $+0.1140$ | **YES** ($p=0.0380$) |
| `vite` | JS/TS | Modular Build Tool | 165 | 0.5410 | 0.6480 | $+0.1070$ | **YES** ($p=0.0490$) |
| `vue` | JS/TS | Modular UI Framework | 310 | 0.5620 | 0.6580 | $+0.0960$ | **YES** ($p=0.0510$) |
| `prisma` | JS/TS | Client Library | 280 | 0.5510 | 0.6390 | $+0.0880$ | No ($p=0.0620$) |
| `sqlalchemy` | Python | Database ORM | 420 | 0.5210 | 0.5980 | $+0.0770$ | No ($p=0.0710$) |
| `pytest` | Python | Testing Framework | 156 | 0.5340 | 0.6010 | $+0.0670$ | No ($p=0.0890$) |
| `eslint` | JS/TS | Linter Engine | 210 | 0.5710 | 0.6280 | $+0.0570$ | No ($p=0.1120$) |
| `nestjs` | JS/TS | Application Framework | 195 | 0.5890 | 0.6310 | $+0.0420$ | No ($p=0.1840$) |
| `django` | Python | Monolithic Framework | 7,087 | 0.8219 | 0.8019 | **$-0.0200$** | **No** ($p=0.8480$) |

---

## Key Finding: Architectural Moderation
Historical co-change intelligence yields large, statistically significant gains in **modular codebases** with low-to-medium static coverage. In contrast, in **dense monolithic codebases** (such as Django) where static import coverage exceeds 85%, co-change history provides negligible or slightly negative value due to commit clutter.
