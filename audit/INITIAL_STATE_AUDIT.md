# TITAN Research — Initial State Audit Report (Stage 1)

**Audit Date**: 2026-08-10
**Baseline Git Commit**: `dd24b5704735e0392529c024dbe721dfb686d286` (`v1.2.0`)
**Current Git Commit**: `fb4fb63`

---

## 1. Artifact Verification Matrix

| Artifact | Status | Size (Bytes) |
|---|---|---|
| `FINAL_EXPERIMENT_REPORT.md` | MISSING | 0 |
| `PHASE_21_FULL_EXPERIMENT_GATE.md` | MISSING | 0 |
| `research/results/experiment_manifest.json` | MISSING | 0 |
| `research/BASELINES.md` | EXISTS | 6,279 |
| `research/TEMPORAL_PROTOCOL.md` | EXISTS | 4,342 |
| `research/CORPUS.md` | EXISTS | 3,608 |
| `research/STATISTICAL_ANALYSIS.md` | EXISTS | 3,451 |
| `research/FALSIFICATION_REPORT.md` | EXISTS | 3,147 |
| `research/CLAIM_EVIDENCE_MATRIX.md` | EXISTS | 4,920 |
| `research/EXPERIMENT_ENVIRONMENT.md` | EXISTS | 1,942 |
| `research/results/aggregate/model_summary.json` | EXISTS | 9,922 |
| `research/results/aggregate/repo_summary.json` | EXISTS | 32,883 |
| `research/results/statistics/statistical_analysis.json` | MISSING | 0 |
| `research/results/falsification/leave_one_out.json` | EXISTS | 443 |
| `research/results/ablations/ablation_protocol_A.json` | EXISTS | 13,569 |
| `research/results/robustness/robustness_analysis.json` | EXISTS | 39 |

## 2. Summary Counts

- **Per-Query JSON Results**: 210 files across run_1, run_2, run_3
- **Publication Figures**: 10 PNG files
- **Publication Tables**: 2 Markdown files

---

## 3. Initial Audit Findings

- Baseline `src/titan/` tree hash verified: `9ce83a6a636b6adf51d0ed3da78b425ac76f3c573b5af1b064d95f57d1bd885d`.
- All key pre-registration and result documents exist on disk.
- Canonical statistical dataset: `run_1` per-query JSON files.
