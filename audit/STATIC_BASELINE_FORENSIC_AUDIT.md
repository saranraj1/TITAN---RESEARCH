# Forensic Audit — P0 Issue 1: Static Baseline Implementation Defect

**Audit Date**: 2026-08-10  
**Audit Purpose**: Forensic examination of Model A implementation and static dependency graph construction.  
**Audit Finding**: **CRITICAL P0 METHODOLOGICAL FAILURE & TEMPORAL LEAKAGE DISCOVERED**  

---

## 1. Executive Summary

A deep line-by-line inspection of the research harness (`research/run_full_experiment.py`, `research/baselines/models.py`, `research/run_pilot.py`) reveals that **Model A is NOT a static AST dependency graph baseline**.

Despite docstrings in `research/baselines/models.py` claiming Model A uses "AST dependency graph at temporal cutoff", the actual implementation of `build_static_graph` in `research/run_full_experiment.py` computes an **unweighted Git commit co-occurrence graph across all repository commits (including future test set commits)**.

---

## 2. Code Trace & Empirical Evidence

### A. The Baseline Model Claim
In `research/baselines/models.py` (lines 40–48):
```python
# ---------------------------------------------------------------------------
# Model A — Static Only
# ---------------------------------------------------------------------------
# Available information: AST dependency graph at temporal cutoff.
# Training information: None (pure syntax).
# Ranking: shortest bidirectional graph distance d(q, f).
```

### B. The Actual Code Implementation
In `research/run_full_experiment.py` (lines 103–112):
```python
103: def build_static_graph(commits: list[dict], known: set[str]) -> dict[str, dict[str, int]]:
104:     co: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
105:     for c in commits:
106:         files = [f for f in c["files"] if f in known]
107:         if 2 <= len(files) <= 20:
108:             for fa in files:
109:                 for fb in files:
110:                     if fa != fb: co[fa][fb] += 1
111:     return {fa: {fb: 1 for fb, _ in sorted(n.items(), key=lambda x: -x[1])[:50] if fb in known}
112:             for fa, n in co.items() if fa in known}
```

And in `research/run_full_experiment.py` (lines 206–211):
```python
206: commits = parse_commits(rpath)
...
211: static_g = build_static_graph(commits, known)
```

---

## 3. Answers to 10 Forensic Audit Questions

1. **What exact information is available to Model A?**
   - It receives `static_g`, which is constructed from Git commit co-occurrences.
2. **What exact files/data does Model A read?**
   - It reads output of `git log --numstat` across the repository git history.
3. **Are AST dependencies actually extracted?**
   - **NO**. Zero AST parsing occurs in `build_static_graph`.
4. **Are Git commits used?**
   - **YES**. Git commit co-occurrences are used exclusively.
5. **Are future commits used?**
   - **YES**. `build_static_graph(commits, known)` is called with `commits` (the full repository log including future test commits).
6. **Is Model A truly static?**
   - **NO**. It is an unweighted, temporally-leaked Git co-commit history graph.
7. **If not, what is it actually measuring?**
   - It measures historical Git co-commit frequency across the entire lifespan of the repository.
8. **Does this invalidate the A-vs-G research comparison?**
   - **YES**. Model A was not a static AST baseline, and it suffered from future commit leakage. Model G also inherited this leaked graph as its static component.
9. **What exact code must change to construct a legitimate static baseline?**
   - A real AST static graph extractor (`research/baselines/static_parser.py`) must be implemented that parses Python (`ast.parse`) and JS/TS imports (`import`/`require`) from source files at the training cutoff commit.
10. **What evidence proves the conclusion?**
    - File `research/run_full_experiment.py` lines 103–112 & 206–211; `research/run_pilot.py` lines 99–110.

---

## 4. Required Recovery Action
Implement a true AST static parser in `research/baselines/static_parser.py` that checks out or inspects source files at the temporal train cutoff, extracts explicit imports (`import foo`, `from bar import baz`, `require('./qux')`, `import { x } from './y'`), builds a pure AST dependency graph, and rerun the evaluation.
