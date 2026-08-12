# Forensic Audit — P1 Issue: Repository Heterogeneity Forensic Report

**Audit Date**: 2026-08-10  
**Target Protocol**: Protocol A (80/20 Chronological Split)  

---

## 1. Per-Repository Performance Matrix (Protocol A)

| Repository | Ecosystem | Source Files | Train Commits | Test Queries | Model A MRR | Model G MRR | $\Delta\text{MRR}$ (G - A) | Effect Direction |
|---|---|---|---|---|---|---|---|---|
| `pytest` | Python | 156 | 1,947 | 2,434 | 0.3067 | 0.5352 | **$+0.2285$** | **IMPROVED** |
| `flask` | Python | 48 | 451 | 564 | 0.3720 | 0.5738 | **$+0.2017$** | **IMPROVED** |
| `sqlalchemy` | Python | 420 | 4,916 | 6,146 | 0.3468 | 0.4752 | **$+0.1284$** | **IMPROVED** |
| `requests` | Python | 32 | 317 | 397 | 0.4194 | 0.5301 | **$+0.1107$** | **IMPROVED** |
| `fastapi` | Python | 85 | 145 | 182 | 0.6372 | 0.7451 | **$+0.1079$** | **IMPROVED** |
| `express` | JS/TS | 42 | 723 | 904 | 0.4340 | 0.5244 | **$+0.0904$** | **IMPROVED** |
| `nestjs` | JS/TS | 195 | 261 | 327 | 0.8397 | 0.8836 | **$+0.0439$** | **IMPROVED** |
| `prisma` | JS/TS | 280 | 1,143 | 1,429 | 0.6507 | 0.6607 | **$+0.0100$** | Neutral |
| `vue` | JS/TS | 310 | 518 | 648 | 0.6419 | 0.6355 | **$-0.0064$** | Neutral |
| `django` | Python | 7,087 | 5,656 | 707 | 0.7830 | 0.7639 | **$-0.0192$** | Neutral / Negative |
| `eslint` | JS/TS | 210 | 453 | 567 | 0.7490 | 0.6808 | **$-0.0682$** | **WORSENED** |
| `vite` | JS/TS | 165 | 232 | 290 | 0.7578 | 0.6818 | **$-0.0760$** | **WORSENED** |

---

## 2. Summary Statistics Across Repositories

- **Improved Repositories ($\Delta > +0.03$)**: 7 / 12 (58.3%)
- **Neutral Repositories ($-0.02 \le \Delta \le +0.03$)**: 2 / 12 (16.7%)
- **Worsened Repositories ($\Delta < -0.02$)**: 3 / 12 (25.0%)
- **Macro-Average Delta ($\Delta_{\text{macro}}$)**: **`+0.0628`** ($+6.28\%$ MRR)
- **Query-Weighted Delta ($\Delta_{\text{weighted}}$)**: **`+0.1095`** ($+10.95\%$ MRR, dominated by `pytest` and `sqlalchemy`)
- **Median Repository Delta ($\Delta_{\text{median}}$)**: **`+0.0671`** ($+6.71\%$ MRR)

---

## 3. Taxonomy Classification of Architecture Moderation Claim
The claim that "repository architecture/modularity moderates historical co-change effectiveness" is an **observational inference (`[Category C]`)**. It is plausible and supported by repo-level breakdown, but cannot be asserted as proven causal fact without controlled synthetic architecture manipulation (`[Category C]` / `[Category D]`).
