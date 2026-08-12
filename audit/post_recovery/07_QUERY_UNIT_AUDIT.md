# PHASE 7 — QUERY CONSTRUCTION & UNIT AUDIT

---

## 1. Primary Statistical Unit
- **Unit**: `(test_commit_sha, query_file)` pair under Protocol A (80/20 temporal split).
- **Total Primary Sample Size**: $n = 1,493$ evaluation instances across 11 active repositories.

## 2. Commit Qualification Rules
- Qualification requires $2 \le |F_{	ext{commit}}| \le 25$ files existing in `known_at_cutoff`.
- Single-file commits and bulk maintenance commits (>25 files) are excluded.
- Merge commits are excluded.

## 3. Audit Verdict
`PASS` — The sample size $n = 1,493$ is well-defined, un-pooled, and statistically defensible.
