# FINAL STATISTICAL RECONCILIATION REPORT

**Final Decision**: `STATISTICALLY_CONFIRMED`  
**Production Code Baseline**: `src/titan/` **100% Frozen** (verified 0 lines diff)  
**Authoritative Namespace**: `research/results/recovery_v2_authoritative_final/FINAL_AUTHORITATIVE_RESULTS.json`  

---

### Executive Statistical Summary

- **Primary Evaluation Protocol**: Protocol A (80/20 temporal split, un-pooled)
- **Query Evaluation Instances ($n_{query}$)**: **1493**
- **Unique Test Commits ($n_{commit}$)**: **417**
- **Active Repositories ($n_{repo}$)**: **11**
- **Model A MRR (Syntax-Derived Static)**: **0.2016**
- **Model B MRR (Historical Co-change)**: **0.3947**
- **Model G MRR (Composite)**: **0.4577**
- **Primary Treatment Gain $\Delta(G - A)$**: **+0.2561** ($p = 2.86 \times 10^{-58}$)
- **Corrected Query-Level 95% CI**: **$[+0.2359, +0.2768]$**
- **Repository Macro Gain $\Delta_{macro}(G - A)$**: **+0.2017** ($p = 0.0076$)
- **10,000 Repo-Cluster Bootstrap 95% CI**: **$[+0.1331, +0.2630]$** (Strictly Excludes 0)
- **Incremental Gain $\Delta(G - B)$**: **+0.0630** ($p = 9.69e-15$)
- **10,000 Repo-Cluster Bootstrap 95% CI for $\Delta(G - B)$**: **$[+0.0150, +0.1509]$** (Strictly Excludes 0)
- **Manuscript Synchronization**: **COMPLETED** (Zero numerical drift)
- **Production Immutability Status**: **PASS** (0 lines diff)
