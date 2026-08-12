# 12 — MODEL G SEMANTIC RECONCILIATION AUDIT

---

Model G ranks candidate files using a strict lexicographic tuple:
key(f) = (-cochange_score(f), static_distance(f), filename(f))

- Primary Ranking Signal: Historical co-change frequency score.
- Secondary Ranking / Tie-Breaker: Static dependency shortest path distance.
- Model G is a **lexicographic hybrid model**, NOT an additive weighted composite.
