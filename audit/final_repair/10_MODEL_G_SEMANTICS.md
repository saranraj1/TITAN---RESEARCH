# 10 — MODEL G RANKING SEMANTICS AUDIT

---

## Ranking Function Implementation
Model G ranks candidate files using a strict lexicographic tuple:
key(f) = (-cochange_score(f), static_distance(f), filename(f))

### Semantic Interpretation:
1. **Primary Ranking Signal**: Historical co-change score ($M_{\text{full}}(q, f)$).
2. **Secondary Ranking / Tie-Breaker**: Static dependency shortest path distance ($dist_G(q, f)$).
3. **Tertiary Tie-Breaker**: Alphabetical filename sorting.

Model G is a **lexicographic hybrid model**, NOT an additive weighted score composite.
