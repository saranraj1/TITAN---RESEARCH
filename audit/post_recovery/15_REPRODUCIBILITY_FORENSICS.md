# PHASE 15 — REPRODUCIBILITY FORENSICS AUDIT

---

## 1. Determinism Verification Across Runs 1, 2, and 3
- Run 1 SHA-256 (`requests/protocol_A/split_0/model_G_per_query.json`): `dfbaf2dd0531abf84c9a4609566e7dfd6eb7ba9fc66fba1b10568c1a4f5669f7`
- Run 2 SHA-256 (`requests/protocol_A/split_0/model_G_per_query.json`): `dfbaf2dd0531abf84c9a4609566e7dfd6eb7ba9fc66fba1b10568c1a4f5669f7`
- Run 3 SHA-256 (`requests/protocol_A/split_0/model_G_per_query.json`): `dfbaf2dd0531abf84c9a4609566e7dfd6eb7ba9fc66fba1b10568c1a4f5669f7`

## 2. Verdict
`PASS` — 100% deterministic, bit-for-bit reproducible execution across all independent runs.
