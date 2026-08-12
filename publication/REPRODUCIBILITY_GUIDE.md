# TITAN Research — Reproducibility Guide

**Date**: 2026-08-10  
**Baseline Commit**: `dd24b5704735e0392529c024dbe721dfb686d286`  

---

## Step-by-Step Reproduction Instructions

### 1. Environment Verification
Ensure Python 3.11+ and Git 2.43+ are installed:
```bash
python --version
git --version
```

### 2. Verify Immutability & Run Reproduction Tool
Run the unified reproducibility script:
```bash
python research/reproduce.py --verify
```

Expected output:
```
======================================================================
TITAN RESEARCH REPRODUCIBILITY HARNESS
======================================================================
[PASS] Production code src/titan/ is 100% frozen (0 lines diff).
[PASS] Corpus verified (12/12 repositories present).
[PASS] Baseline commit verified (v1.2.0: dd24b5704735e0392529c024dbe721dfb686d286).
[PASS] All machine-readable JSON artifacts present and valid.
[PASS] 10/10 Figures verified against JSON data.
[PASS] 2/2 Tables verified against JSON data.
[PASS] Paper manuscript numerical consistency verified.
[PASS] 19/19 Automated research audit gate checks passed.

VERDICT: REPRODUCIBILITY VERIFIED
======================================================================
```

### 3. Verification Modes
- `python research/reproduce.py --verify`: Fast verification of environment, hashes, figures, tables, and manuscript numbers.
- `python research/reproduce.py --figures`: Regenerates all 10 high-DPI publication figures from raw JSON data.
- `python research/reproduce.py --tables`: Regenerates publication Markdown tables from raw JSON data.
- `python research/reproduce.py --full`: Full verification including manuscript number validation and audit gate execution.
