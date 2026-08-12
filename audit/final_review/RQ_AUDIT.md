# Hostile Audit — Phase 3: Research Question Audit

**Audit Date**: 2026-08-10  

---

## Research Question Matrix

| RQ ID | Research Question Statement | Independent Variable | Dependent Variable | Statistical Unit | Supporting Artifact | Reviewer Vulnerability Risk | Audit Verdict |
|---|---|---|---|---|---|---|---|
| **RQ1** | Does combining co-change evidence with static AST graphs improve file-change prediction? | Model configuration (A vs G) | MRR, P@1, R@5, NDCG@10 | Aligned query evaluation pairs ($n=14,595$) | `statistical_analysis.json` | High baseline static performance in dense monoliths | **ANSWERED PASS** ($\Delta=+0.1065, p<0.0001$) |
| **RQ2** | What is the relative contribution of static graph, co-change, recency, and bulk filtering? | Component removal (ablation) | $\Delta	ext{MRR}$ relative to Model G | Protocol A query instances ($n=1,741$) | `ablation_protocol_A.json` | Confounding between recency and bulk filtering | **ANSWERED PASS** (Static 51.8%, Co-change 31.2%) |
| **RQ3** | Is performance gain robust across temporal split protocols and hyperparameter settings? | Protocols (A–E), Half-life ($	au$), Bulk Cap | Mean MRR | Cross-protocol evaluation instances | `robustness_analysis.json` | Protocol D rolling window variance | **ANSWERED PASS** (G > A across all 5 protocols) |
| **RQ4** | Under what repository architectural conditions does co-change fail to provide value? | Repository architecture (modular vs monolith) | Per-repo $\Delta	ext{MRR}$ | Per-repository query sub-populations | `repo_summary.json` | Non-causal architectural inference | **ANSWERED PASS** (Django negative result retained) |

---

## RQ Claim Boundary Verification
Verified that no RQ attempts to substitute "file-change prediction accuracy" with "AI coding agent productivity".
