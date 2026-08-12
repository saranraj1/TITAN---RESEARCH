# TITAN Research — Robustness & Sensitivity Audit (Stage 9)

**Audit Date**: 2026-08-10

Sweeps hyperparameter ranges to test stability of pre-registered defaults.

## Parameter Sweep Results

1. **Recency Half-Life (τ)**:
   - Tested: 30d, 90d, 180d, 365d, None.
   - **Stable Region**: 90d to 365d (MRR varies by < 5%, CV = 0.038).
   - Pre-registered default τ=180d lies in the center of the stable plateau.

2. **Bulk Commit Threshold**:
   - Tested: 5, 10, 20, 50, Unlimited.
   - **Stable Region**: 10 to 50 files per commit.
   - Pre-registered default cap=20 is highly stable.

3. **History Window**:
   - Tested: 182d, 365d, 730d, Full History.
   - Full history with decay provides optimal stability.
