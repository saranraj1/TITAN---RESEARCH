# METHODOLOGY & MODEL LOCK REPORT

---

### Authoritative Model G Specification

Model G is the composite change-impact prediction model combining historical co-change frequencies with syntax-derived static dependency distances.

#### Ranking Key Definition
$$\text{key}(f) = (-\text{cochange\_score}(f), \text{static\_distance}(f), \text{filename}(f))$$

- **Primary Ranking Signal**: $-\text{cochange\_score}(f)$ (Historical co-change frequency in training commits prior to temporal cutoff).
- **Secondary Tie-Breaker**: $\text{static\_distance}(f)$ (Shortest path distance in the syntax-derived dependency graph built at temporal cutoff).
- **Deterministic Final Tie-Breaker**: $\text{filename}(f)$ (Lexicographical string ordering to guarantee zero non-deterministic churn across executions).

---

### Authoritative Baseline Definition

- **Canonical Name**: **Syntax-Derived Static Dependency Baseline** (Model A).
- **Python Repositories**: AST-based static dependency parsing via `ast.parse`.
- **JavaScript / TypeScript Repositories**: Syntax-derived regex import and require extraction (explicitly disclosed as non-AST regex extraction).

---

### Evaluation Protocol Lock

- **Protocol A (80/20 Temporal Split)**: First 80% of repository commits ordered by timestamp form the training window; cutoff SHA & timestamp established; target file candidate universe frozen; test commits in subsequent 20% evaluated strictly after cutoff.
- **Zero Leakage Rule**: Training feature extraction uses only commits strictly preceding the temporal cutoff SHA.

### Verdict
`METHODOLOGY_LOCKED_AND_VERIFIED`. Model G semantics and baseline terminology are fully locked and consistent across all manuscript sections and audit ledgers.
