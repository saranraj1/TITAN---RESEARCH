# TITAN Research — Formal Model Definitions

## Overview

Eight prediction models are evaluated. Each model is formally specified to enable
exact replication. Models G and H are verified to be behaviorally equivalent.

> [!IMPORTANT]
> G and H are NOT independent predictive models.
> G is the formal research definition; H verifies the production code faithfully implements G.
> They appear as separate entries to support the G/H equivalence test.

---

## Model A — Static Only

**Information available**: AST dependency graph at temporal cutoff (train era only).

| Property | Value |
|---|---|
| Historical signal | None |
| Recency decay | None |
| Bulk commit filter | None |
| Candidate population | Files with graph path from query |
| Score | `score_A(f) = −distance(query, f)` (graph distance) |
| Ranking key | `(distance ASC, filename ASC)` |
| Tie-breaking | Lexicographic filename |
| Unreachable files | Placed after all reachable files, sorted by name |
| Fallback | Lexicographic sort for files not in graph |

**Research role**: Pure static baseline. Measures what static-only analysis achieves.

---

## Model B — Historical Only (raw)

**Information available**: Co-change co-occurrence counts from qualifying train commits.

| Property | Value |
|---|---|
| Historical signal | Raw co-change counts (no decay) |
| Recency decay | None |
| Bulk commit filter | None (all commits with ≥2 files) |
| Training cutoff | `max(train_commit_timestamp)` |
| Score | `score_B(f) = Σ co-occurrence(query, f)` over train commits |
| Ranking key | `(co-occurrence DESC, filename ASC)` |
| Tie-breaking | Lexicographic filename |
| Fallback | Files with zero co-occurrence: not ranked |

**Research role**: Historical-only baseline without any controls. Measures raw historical signal strength.

---

## Model C — Static + Historical Composite (no controls)

**Information available**: Static graph + raw co-change matrix (no decay, no bulk filtering).

| Property | Value |
|---|---|
| Historical signal | Raw co-change counts |
| Recency decay | None |
| Bulk commit filter | None |
| Ranking key | `(co-occurrence DESC, distance ASC, filename ASC)` |
| Tie-breaking | Lexicographic filename |
| Fallback | Static-only ranking for files with no co-change history |

**Research role**: Naive combination without controls. Isolates benefit of combination vs. individual signals.

---

## Model D — Historical + Recency Decay (no bulk filtering)

**Information available**: Decayed co-change matrix (no bulk commit filtering).

| Property | Value |
|---|---|
| Historical signal | Decayed co-change |
| Recency decay | Exponential: `w(c) = exp(−λ · Δt)` |
| Half-life | 180 days (τ = 180·86400 s) |
| Decay λ | `ln(2) / (180 × 86400)` |
| Reference time | `max(train_commit_timestamp)` |
| Bulk commit filter | None |
| Score | `score_D(f) = Σ w(c) · 1[f co-changed with query in c]` |
| Ranking key | `(decayed_score DESC, filename ASC)` |

**Research role**: Tests recency decay in isolation (without bulk filtering).

---

## Model E — Historical + Bulk Commit Filtering (no decay)

**Information available**: Co-change matrix with bulk commit filtering, no time decay.

| Property | Value |
|---|---|
| Historical signal | Raw co-change counts |
| Recency decay | None |
| Bulk commit filter | Skip commits with `len(files) > 20` |
| Bulk threshold | 20 files |
| Score | `score_E(f) = Σ co-occurrence(query, f)` over qualifying commits |
| Ranking key | `(co-occurrence DESC, filename ASC)` |

**Research role**: Tests bulk commit filtering in isolation (without recency decay).

---

## Model F — Historical + Recency + Bulk Filtering

**Information available**: Decayed co-change matrix with bulk commit filtering.

| Property | Value |
|---|---|
| Historical signal | Decayed co-change |
| Recency decay | Exponential, τ=180d |
| Bulk commit filter | max_files=20 |
| Score | `score_F(f) = Σ w(c) · 1[qualifying commit]` |
| Ranking key | `(decayed_score DESC, filename ASC)` |

**Research role**: Full historical controls (historical-only, both controls active). Isolates
the contribution of adding the static graph (G = F + static).

---

## Model G — Formal Research Composite (Static + Historical + Recency + Bulk Filtering)

**Information available**: Static graph + decayed+filtered co-change matrix.

| Property | Value |
|---|---|
| Historical signal | Decayed co-change with bulk filtering |
| Recency decay | Exponential, τ=180d |
| Bulk commit filter | max_files=20 |
| Static graph | AST dependency graph at train cutoff |
| Ranking key | `(decayed_co_score DESC, static_distance ASC, filename ASC)` |
| Tie-breaking | Lexicographic filename |
| Fallback | Pure static distance for files with no co-change history |

**Research role**: Full formal composite. This is the research definition of TITAN's prediction model.

---

## Model H — TITAN v1.2.0 Production Implementation

**Information available**: Identical to Model G.

| Property | Value |
|---|---|
| Implementation | `titan.query.api.Titan.impact(ranker="support-first")` |
| Tag | `v1.2.0` (`dd24b5704735e0392529c024dbe721dfb686d286`) |
| Expected equivalence to G | YES |

**Research role**: Verifies the production implementation faithfully implements Model G.

### G/H Equivalence Test

The pilot experiment will verify that for identical inputs:

```
rank_model_G(query, static_graph, cochange_matrix, known_files)
≈
titan.impact(query, ranker="support-first")["results"]
```

If they are equivalent: the pilot report records "G/H: EQUIVALENT".
If they diverge: the pilot report records the exact divergence, its cause, and whether
the research conclusion depends on the distinction.

---

## Summary Table

| Model | Static | Historical | Decay | Bulk Filter | Research Role |
|---|---|---|---|---|---|
| A | ✅ | ❌ | ❌ | ❌ | Static baseline |
| B | ❌ | ✅ (raw) | ❌ | ❌ | Historical baseline (raw) |
| C | ✅ | ✅ (raw) | ❌ | ❌ | Naive composite |
| D | ❌ | ✅ | ✅ | ❌ | Recency isolation |
| E | ❌ | ✅ | ❌ | ✅ | Bulk filter isolation |
| F | ❌ | ✅ | ✅ | ✅ | Full historical controls |
| G | ✅ | ✅ | ✅ | ✅ | Formal research composite |
| H | ✅ | ✅ | ✅ | ✅ | Production verification |
