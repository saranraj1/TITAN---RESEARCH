# TITAN Research — Temporal Evaluation Protocols

## Design Principles

All protocols share the following invariants:

1. `max(train_commit_timestamps) ≤ min(test_commit_timestamps)`
2. Train and test commit SHA sets are disjoint.
3. All training features (co-change matrix, recency weights) use only train-era commits.
4. Static graph is approximated from full train history (no future leakage).
5. The leakage verifier (`research/verify_no_leakage.py`) must pass ALL checks before results are used.

## Protocol Descriptions

---

### Protocol A — 80/20 Chronological Split (Primary)

**Type**: Single split

| Parameter | Value |
|---|---|
| Train fraction | 80% of qualifying commits (oldest first) |
| Test fraction | 20% of qualifying commits (newest) |
| Split point | `int(n_commits × 0.80)` |
| Min commits required | 10 |
| Splits per repository | 1 |

**Rationale**: Primary evaluation protocol. Standard temporal holdout used in change-impact research.
This protocol is used as the primary source of evidence for the main hypothesis test.

---

### Protocol B — 70/30 Chronological Split

**Type**: Single split

| Parameter | Value |
|---|---|
| Train fraction | 70% |
| Test fraction | 30% |
| Split point | `int(n_commits × 0.70)` |
| Min commits required | 10 |

**Rationale**: Tests sensitivity to train/test ratio. A larger test set increases statistical power
at the cost of a smaller training window.

---

### Protocol C — 90/10 Chronological Split

**Type**: Single split

| Parameter | Value |
|---|---|
| Train fraction | 90% |
| Test fraction | 10% |
| Split point | `int(n_commits × 0.90)` |
| Min commits required | 10 |

**Rationale**: Tests whether gains persist with a minimal test window. Also reflects a
deployment scenario where historical training data is abundant.

---

### Protocol D — Rolling-Window Evaluation

**Type**: Multiple splits (4 evaluation windows from 5 equal windows)

| Parameter | Value |
|---|---|
| N windows | 5 equal-duration windows (by commit count) |
| Window size | `n_commits // 5` commits each |
| Evaluation windows | Windows 1–4 (window 0 has no training data; skipped) |
| For window i | Train = all commits before window_i; Test = all commits in window_i |
| Min commits required | 25 (5 per window) |
| Splits per repository | Up to 4 |

**Rationale**: Rolling evaluation prevents results from being dominated by a single historical
period. Specifically tests whether historical intelligence provides consistent gains across
different time periods in the repository's history.

---

### Protocol E — Recent-2-Year Evaluation

**Type**: Single split based on calendar boundary

| Parameter | Value |
|---|---|
| Temporal boundary | `max(commit_timestamp) − 731 days` |
| Train | All commits with `timestamp < boundary` |
| Test | All commits with `timestamp ≥ boundary` |
| Min train commits | 5 |
| Min test commits | 5 |

**Rationale**: Tests prediction quality on the most recent 2 years of activity.
This is the most practically relevant scenario: the model trained on historical data
must predict current-era changes.

---

## Summary Table

| Protocol | Type | Train | Test | Splits | Min Commits |
|---|---|---|---|---|---|
| A | Single | 80% | 20% | 1 | 10 |
| B | Single | 70% | 30% | 1 | 10 |
| C | Single | 90% | 10% | 1 | 10 |
| D | Rolling | Cumulative | 1/5 window | 4 | 25 |
| E | Calendar | Pre-2yr | Last 731d | 1 | 10 |

## Leakage Verification Checklist

For each split, `verify_no_leakage.py` checks:

| Check | Description |
|---|---|
| 1. SHA Disjoint | Train and test commit SHA sets have zero overlap |
| 2. Temporal Monotone | `max(train_ts) ≤ min(test_ts)` |
| 3. No Future Timestamps | No training feature has a timestamp after test period starts |
| 4. No Future Co-Change Pairs | Test-only pairs do not appear in training matrix |
| 5. No Future Recency Info | `ref_time = max(train_ts)`, not any test timestamp |
| 6. No Future File Touch Counts | File counts computed from train commits only |
| 7. Static Graph Cutoff | Static graph extracted at train cutoff (asserted) |
| 8. Historical Matrix Train-Only | Co-change matrix built from train commits only |
| 9. No Future Candidate Population | Candidate files from train-era indexed ledger |

Any check failure → `LEAKAGE_DETECTED` → pipeline stops immediately.
