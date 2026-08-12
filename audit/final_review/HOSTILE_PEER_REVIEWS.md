# Hostile Audit — Phase 14: Simulated Hostile Peer Reviews (4 Reviewers)

**Audit Date**: 2026-08-10  

---

## Reviewer A: Empirical Software Engineering (Score: 7/10 — Weak Accept)
- **Summary**: Thorough empirical evaluation across 12 repos and 5 temporal protocols. Good retention of negative findings.
- **Major Concern**: Ground truth relies on Git co-commits, which can be noisy if developers group unrelated edits.
- **Required Revision**: Disclose commit co-occurrence proxy limitation explicitly in Threats to Validity.

---

## Reviewer B: Program Analysis / Static Analysis (Score: 6/10 — Weak Accept)
- **Summary**: Solid multi-channel formalization combining AST graph distance and historical co-change.
- **Major Concern**: AST static analysis does not capture dynamic imports (`importlib` in Python).
- **Required Revision**: Clarify AST static extraction scope in Section 15.

---

## Reviewer C: Software Evolution / MSR (Score: 8/10 — Accept)
- **Summary**: Excellent leakage-free temporal evaluation suite. Model D/G bulk commit cap is a great design choice.
- **Major Concern**: Is historical co-change useful for cold-start repositories?
- **Required Revision**: Note cold-start behavior in Discussion.

---

## Reviewer D: Statistics & Experimental Methodology (Score: 9/10 — Strong Accept)
- **Summary**: Outstanding statistical rigor: 95% bootstrap CIs, paired Wilcoxon tests, and Holm-Bonferroni correction.
- **Major Concern**: None. The paper sets a high standard for MSR statistical reporting.
