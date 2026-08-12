# TITAN Research — Peer Review Simulation & Author Response Matrix

**Date**: 2026-08-10  
**Simulation Purpose**: Subject the manuscript to 3 rigorous, independent simulated peer reviews covering Empirical Software Engineering, Program Analysis, and Statistical Methodology.

---

## Reviewer 1: Empirical Software Engineering (Score: 7/10 — Accept with Minor Revisions)

### Summary & Overall Impressions
The paper presents a comprehensive, well-executed empirical evaluation of change-impact prediction combining static AST graphs with historical co-change mining across 12 open-source codebases. The manuscript is admirably honest about non-significant results (Django) and avoids marketing overclaims.

### Major Comments & Author Responses
1. **Comment**: *Does Git co-commit frequency reliably reflect developer change intent, or does bulk refactoring noise contaminate ground truth?*  
   - **Author Response**: We explicitly address commit clutter through Model D and Model G, which filter bulk commits ($>20$ files) and apply exponential recency decay ($	au = 180	ext{d}$). Factor ablation (Section 12) demonstrates that bulk filtering and recency decay account for +17.0% of the composite model's MRR improvement.
2. **Comment**: *The paper mentions AI coding agents, but provides no developer study or agent evaluation (e.g. SWE-bench).*  
   - **Author Response**: We agree completely. We have strictly classified all AI agent integration statements as Category D (Future Hypotheses) in Section 15 and Section 18. We explicitly clarify that TITAN provides machine-readable change-impact context, and direct developer/agent productivity trials remain future work.

---

## Reviewer 2: Program Analysis & Static Analysis (Score: 8/10 — Accept)

### Summary & Overall Impressions
The multi-channel formalization is mathematically clean. Embedding static graph distance as a hard structural constraint prevents ranking degradation for non-co-changed files.

### Major Comments & Author Responses
1. **Comment**: *How does TITAN handle dynamic runtime imports (e.g. `importlib.import_module` in Python)?*  
   - **Author Response**: We explicitly state in Section 15 (Limitations) that AST static extraction is restricted to explicit import statements and declarations. Dynamic imports are invisible to AST extraction, which is precisely why historical co-change provides complementary value by discovering implicit runtime couplings.

---

## Reviewer 3: Statistics & Experimental Methodology (Score: 9/10 — Strong Accept)

### Summary & Overall Impressions
The experimental methodology is exemplary. Enforcing 5 distinct temporal split protocols with zero future leakage, reporting bootstrap 95% CIs, and applying Holm-Bonferroni correction across hypotheses sets a high standard for empirical SE research.

### Major Comments & Author Responses
1. **Comment**: *Are query files within the same protocol split statistically independent?*  
   - **Author Response**: In Section 10 and Section 15, we explicitly disclose that commits within a repository share codebase context. We evaluate aligned query pairs using paired Wilcoxon signed-rank tests and bootstrap CIs over aligned records, avoiding any claim that queries represent strictly IID samples.
