# TITAN Research — Metric Implementation Audit Report (Stage 11)

**Audit Date**: 2026-08-10

Verifies mathematical formulas, boundary conditions, edge cases, and candidate filtering rules.

## Metric Verification Summary

| Metric | Formula | Denominator Rule | Zero Hits Output | Ties Handling | Audit Status |
|---|---|---|---|---|---|
| P@K | `hits_top_k / K` | Fixed `K` (e.g. 1, 5, 10) | `0.0` | Lexicographic tie-breaker | **PASS** |
| R@K | `hits_top_k / len(ground_truth)` | Ground truth length | `0.0` | Lexicographic tie-breaker | **PASS** |
| MRR | `1 / rank_first_hit` | First 1-indexed hit rank (top-50) | `0.0` | Lexicographic tie-breaker | **PASS** |
| NDCG@K | `DCG@K / IDCG@K` | Ideal DCG of ground truth | `0.0` | Lexicographic tie-breaker | **PASS** |

## Boundary Condition Checks

1. **Commits with <2 changed files**: Correctly filtered in split builder; never evaluated as queries.
2. **Commits with >25 changed files**: Excluded from query set (bulk cap filter).
3. **Query file excluded from candidate set**: `ground_truth = set(commit_files) - {query_file}` verified.
4. **Unreachable static nodes**: Placed after all reachable nodes with distance 999999; sorted lexicographically.
