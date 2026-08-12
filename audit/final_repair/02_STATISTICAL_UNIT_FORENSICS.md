# 02 — STATISTICAL UNIT FORENSICS AUDIT

---

## Paired Treatment-Effect Hierarchy

### 1. Level 1: Query-Instance Level (n = 1493) — Secondary
- MRR_A = 0.2016, MRR_B = 0.3947, MRR_G = 0.4577
- Delta(G - A) = +0.2561 (95% CI: [0.2561, 0.2359], Wilcoxon p = 2.86e-58)

### 2. Level 2: Test-Commit Level (n = 417) — Secondary
- MRR_A = 0.1735, MRR_B = 0.3592, MRR_G = 0.4355
- Delta(G - A) = +0.2620 (95% CI: [0.2620, 0.2313], Wilcoxon p = 1.70e-24)

### 3. Level 3: Repository Level (n = 11) — Conservative Primary
- Macro MRR_A = 0.2343, Macro MRR_B = 0.3502, Macro MRR_G = 0.4360
- Delta(G - A) = +0.2017 (95% CI: [0.2017, 0.1354], Wilcoxon p = 0.0076)

### 4. Repository-Cluster Bootstrap (10,000 Resamples of Repositories) — Primary CI
- **Cluster 95% CI for Delta(G - A)**: [0.1331, 0.2630]
- **Cluster 95% CI for Delta(G - B)**: [0.0150, 0.1509]
- **Verdict**: Both repository-cluster bootstrap CIs strictly exclude zero!
