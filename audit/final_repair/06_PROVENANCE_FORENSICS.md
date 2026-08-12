# 06 — PROVENANCE FORENSICS AUDIT

---

## 1. Provenance Attribute Verification
Every query observation in `recovery_v2_authoritative` records:
- `repo`
- `protocol`
- `split_index`
- `train_cutoff_sha`
- `train_cutoff_timestamp`
- `test_commit_sha`
- `test_commit_timestamp`
- `known_file_count`
- `candidate_universe_size`
- `query_file`
- `model`
- `metrics`

Zero repository `HEAD` substitutions used. Zero hardcoded candidate counts.

## 2. Verdict
`PASS` — Dynamic provenance is 100% verified.
