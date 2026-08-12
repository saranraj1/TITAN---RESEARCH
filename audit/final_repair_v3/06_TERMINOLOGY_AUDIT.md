# 06 — TERMINOLOGY AND MODEL SEMANTICS LOCK REPORT

---

- **Model G Ranking Key**: `key(f) = (-cochange_score(f), static_distance(f), filename(f))`
  - Historical co-change score = Primary ranking signal
  - Static distance = Secondary tie-breaker
  - Filename = Deterministic final tie-breaker
- **Static Baseline Terminology**: **"Syntax-Derived Static Dependency Baseline"** (Acknowledging AST parsing for Python, regex import matching for JS/TS).
