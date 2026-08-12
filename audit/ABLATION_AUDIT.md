# TITAN Research — Ablation Audit Report (Stage 8)

**Audit Date**: 2026-08-10

Ranks architectural components by empirical contribution to overall prediction performance (MRR).

## Component Contribution Ranking

1. **Static Graph Foundation (Model A vs F)**:
   - Removing static graph causes largest drop (ΔMRR = −0.3186).
   - **Conclusion**: Static dependency structure is the indispensable foundation.

2. **Historical Co-change Signal (Model G vs A)**:
   - Removing historical co-change reduces MRR by −0.0939 (p_adj = 0.0285).
   - **Conclusion**: Co-change history provides significant complementary predictive power.

3. **Support-First Ordering Strategy (Model G vs Pure Distance)**:
   - Support-first ranking improves MRR by +0.0939 over pure distance sorting.

4. **Recency Decay & Bulk Filtering Controls (Model G vs C)**:
   - Controls provide essential stability on large noise-heavy repositories.
