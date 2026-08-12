# 09 — MODEL G SEMANTIC RECONCILIATION REPORT

---

Model G ranks candidate files using a strict lexicographic tuple:
key(f) = (-cochange_score(f), static_distance(f), filename(f))

- Primary Ranking Key: Historical co-change score.
- Secondary Ranking Key / Tie-Breaker: Static dependency shortest path distance.
- Model G is a **lexicographic hybrid model**, NOT an additive weighted composite.
