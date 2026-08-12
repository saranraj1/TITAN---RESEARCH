# MANUSCRIPT FORENSIC CHECK REPORT

---

- **Audit Target**: `research/publication/final_v2/TITAN_RESEARCH_PAPER.md` & `research/publication/TITAN_RESEARCH_PAPER.md`
- **Authoritative Data Ledger**: `research/results/recovery_v2_authoritative_final/FINAL_AUTHORITATIVE_RESULTS.json`
- **Verification Engine**: `research/publication/verify_final_manuscript_numbers.py`

### Verified Numerical Items

| Claim Category | Manuscript Value | Authoritative JSON Value | Drift | Status |
| :--- | :--- | :--- | :--- | :--- |
| Query Sample Size ($n_{\text{query}}$) | 1,493 | 1,493 | 0.0000 | **MATCH** |
| Commit Sample Size ($n_{\text{commit}}$) | 417 | 417 | 0.0000 | **MATCH** |
| Repository Count ($n_{\text{repo}}$) | 11 | 11 | 0.0000 | **MATCH** |
| Model A Query MRR | 0.2016 | 0.201647 | 0.0000 | **MATCH** |
| Model B Query MRR | 0.3947 | 0.394738 | 0.0000 | **MATCH** |
| Model G Query MRR | 0.4577 | 0.457750 | 0.0000 | **MATCH** |
| Treatment Effect $\Delta(G - A)$ | +0.2561 | +0.256102 | 0.0000 | **MATCH** |
| Treatment Effect $\Delta(G - B)$ | +0.0630 | +0.063012 | 0.0000 | **MATCH** |
| Query 95% Bootstrap CI $\Delta(G - A)$ | [+0.2359, +0.2768] | [0.235856, 0.276823] | 0.0000 | **MATCH** |
| Wilcoxon $p$-value G-A | $2.50 \times 10^{-98}$ | $2.495859 \times 10^{-98}$ | 0.0000 | **MATCH** |
| Wilcoxon $p$-value G-B | $3.87 \times 10^{-20}$ | $3.874794 \times 10^{-20}$ | 0.0000 | **MATCH** |
| Macro Model A MRR | 0.2343 | 0.234277 | 0.0000 | **MATCH** |
| Macro Model G MRR | 0.4360 | 0.435991 | 0.0000 | **MATCH** |
| Macro Treatment Effect | +0.2017 | +0.201714 | 0.0000 | **MATCH** |
| 10k Repo Cluster Bootstrap 95% CI | [+0.1331, +0.2630] | [0.133148, 0.263020] | 0.0000 | **MATCH** |
| Sign Test Positive Repos | 10 / 11 (90.9%) | 10 / 11 | 0.0000 | **MATCH** |

### Summary Verdict
`0.0000 NUMERICAL DRIFT DETECTED`. All headline, abstract, methodology, metric, CI, p-value, and macro claims in active manuscripts match `FINAL_AUTHORITATIVE_RESULTS.json` exactly.
