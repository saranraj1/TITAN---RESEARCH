# FINAL FIGURE AUDIT REPORT

---

- **Authoritative Source JSON**: `research/results/recovery_v2_authoritative_final/FINAL_AUTHORITATIVE_RESULTS.json`
- **Source SHA-256**: `a00fc9baad96d2432e36bb9356edac3ac7753e19864273df1a1a5fc58c7e6c4e`
- **Verification Engine**: `research/figures/final/verify_figures.py`
- **Audit Verdict**: **PASS (0.0000 Numerical Drift)**

---

### Figure Set Inventory

| Figure ID | Filename | Description | Provenance Status | Visual QC Status |
| :--- | :--- | :--- | :--- | :--- |
| **Figure 1** | `F01_titan_architecture.png` / `.pdf` | TITAN Repository Intelligence Pipeline | **PASS** | **PASS** |
| **Figure 2** | `F02_temporal_evaluation.png` / `.pdf` | Protocol A: Temporal Evaluation and Feature Isolation | **PASS** | **PASS** |
| **Figure 3** | `F03_model_comparison_mrr.png` / `.pdf` | Primary Model Comparison — Protocol A | **PASS** | **PASS** |
| **Figure 4** | `F04_repository_effects_forest.png` / `.pdf` | Repository-Level Treatment Effects (Two Panels) | **PASS** | **PASS** |
| **Figure 5** | `F05_effect_summary.png` / `.pdf` | Effect Estimates and Confidence Intervals | **PASS** | **PASS** |
| **Figure 6** | *OMITTED* | Ablation Channels | **OMITTED — INSUFFICIENT DATA** | **PASS** |

---

### Figure 5 Point Estimates & Inferential Levels

1. **$\Delta(G - A)$ Query Level ($n=1,493$)**: Point Estimate = $+0.2561$, 95% CI = $[+0.2359, +0.2768]$
2. **$\Delta(G - A)$ Repository Cluster ($n=11$)**: Point Estimate = $+0.2017$, 95% CI = $[+0.1331, +0.2630]$
3. **$\Delta(G - B)$ Query Level ($n=1,493$)**: Point Estimate = $+0.0630$, 95% CI = $[+0.0464, +0.0799]$
4. **$\Delta(G - B)$ Repository Cluster ($n=11$)**: Point Estimate = $+0.0858$, 95% CI = $[+0.0150, +0.1509]$

---

### Audit Status Checklist

- **Generated Figures**: 5 / 5
- **Omitted Figures**: F06 (Omitted due to insufficient authoritative data)
- **Resolution Status**: $\ge 300$ DPI PNG + Vector PDF exports for all 5 figures
- **Numerical Validation Status**: **PASS (0.0000 drift)**
- **Visual QC Status**: **PASS (Clean academic aesthetic, zero text collision)**
- **Manuscript Integration Status**: **PASS (Referenced in `TITAN_RESEARCH_PAPER.md`)**
- **Production Immutability Status**: **PASS (`git diff HEAD -- src/titan/` = 0 lines)**
