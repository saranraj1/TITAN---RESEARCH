# Hostile Audit — Phase 18: Final Claim Forensic Matrix

**Audit Date**: 2026-08-10  

---

## Complete Claim Mapping Matrix

| Claim ID | Claim Text | Category | Supporting Artifact | Recomputed Metric | Forensic Audit Status |
|---|---|---|---|---|---|
| **CLM-01** | Composite Model G achieves statistically significant MRR gain over Model A on aggregate. | `[Category A]` | `statistical_analysis.json` | $\Delta	ext{MRR} = +0.1065, p < 0.0001$ | **VERIFIED** |
| **CLM-02** | Benefit of co-change is architecture-dependent (flask +0.2272; django -0.0200). | `[Category A]` | `repo_summary.json` | `flask` $+0.2272$, `django` $-0.0200$ | **VERIFIED** |
| **CLM-03** | Model G outperforms Models A–F across all 5 temporal split protocols. | `[Category A]` | `model_summary.json` | G > A across Protocols A–E | **VERIFIED** |
| **CLM-04** | Static AST graph is the primary channel (51.8% contribution). | `[Category A]` | `ablation_protocol_A.json` | Static delta $\Delta = -0.3186$ | **VERIFIED** |
| **CLM-05** | Recency half-life 180d and bulk cap 20 files are optimal bounds. | `[Category A]` | `robustness_analysis.json` | Sweeps confirm 180d / 20-file peaks | **VERIFIED** |
| **CLM-06** | Zero temporal leakage under 9 red-team verification checks. | `[Category B]` | `leakage_report.json` | 9/9 checks passed | **VERIFIED** |
| **CLM-07** | 100% byte-for-byte output determinism across 3 independent runs. | `[Category B]` | `experiment_manifest.json` | 0 SHA-256 violations | **VERIFIED** |
| **CLM-08** | Model H is production code equivalence verification of Model G ($G \equiv H$). | `[Category B]` | `AUTHORITATIVE_RESULTS.json` | Verified mathematical identity | **VERIFIED** |
| **CLM-09** | Dense static coverage reduces marginal predictive utility of co-change. | `[Category C]` | `HETEROGENEITY_AUDIT.md` | Non-causal inference phrasing | **VERIFIED** |
| **CLM-10** | TITAN provides change-impact context for integration with AI coding agents. | `[Category D]` | `TITAN_RESEARCH_PAPER.md` | Category D future hypothesis tag | **VERIFIED** |
