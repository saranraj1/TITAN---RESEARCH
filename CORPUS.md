# TITAN Research — Benchmark Corpus Scope & Inclusion Decision Record

## 1. Corpus Target & Scope Justification

**Pre-Registered Target Scope**: 10–12 Repositories.

The initial Phase 19 proposal mentioned 5 repositories (`requests`, `flask`, `django`, `nestjs`, `vite`).
This 5-repository set was the *seed corpus* carried forward from the TITAN v1.2.0 production baseline.

To ensure statistical power and scientific generalizability across diverse languages, architectures, and sizes, the full corpus MUST expand to 10–12 repositories prior to launching the full experiment.

---

## 2. Pre-Registered Corpus Inclusion Criteria (M1–M6)

> [!IMPORTANT]
> Repositories are evaluated against these criteria strictly BEFORE observing TITAN experimental prediction performance.
> Repositories may NEVER be added or removed based on whether TITAN performs well or poorly on them.

### Mandatory Inclusion Rules (M1–M6)

1. **M1 (Git Accessibility)**: Git commit log is fully parseable with timestamps and file lists.
2. **M2 (History Depth)**: At least 200 qualifying commits (commits with 2 to 20 changed files).
3. **M3 (Static Indexability)**: Primary language supported by TITAN (Python, TypeScript, JavaScript).
4. **M4 (Co-change Density)**: Mean files per commit ≥ 2.0.
5. **M5 (Temporal Integrity)**: Strictly monotonic chronological commit history (no rewrites/force pushes disrupting temporal ordering).
6. **M6 (Codebase Stability)**: Active maintenance history spanning at least 2 years.

### Exclusion Rules (E1–E3)

1. **E1 (No Cherry-Picking)**: MUST NOT exclude a repo because TITAN performs poorly on it.
2. **E2 (No Selective Inclusion)**: MUST NOT include a repo because TITAN performs well on it.
3. **E3 (Monorepo Path Stability)**: Monorepos included only if internal package file paths remain stable across history.

---

## 3. Explicit Corpus Decision Record (12 Candidates)

| # | Repository | Language | Architecture | M1-M6 Status | Decision | Selection Rationale |
|---|---|---|---|---|---|---|
| 1 | `psf/requests` | Python | Library (HTTP) | ✅ PASS | **INCLUDED** | Seed corpus; small focused library |
| 2 | `pallets/flask` | Python | Web Framework | ✅ PASS | **INCLUDED** | Seed corpus; lightweight web framework |
| 3 | `django/django` | Python | Web Framework | ✅ PASS | **INCLUDED** | Seed corpus; large monolithic framework |
| 4 | `nestjs/nest` | TypeScript | Web Framework | ✅ PASS | **INCLUDED** | Seed corpus; TS microservice framework |
| 5 | `vitejs/vite` | TypeScript | Build Tool | ✅ PASS | **INCLUDED** | Seed corpus; modern TS build tool |
| 6 | `fastapi/fastapi` | Python | Web Framework | ✅ PASS | **INCLUDED** | Async Python web framework |
| 7 | `sqlalchemy/sqlalchemy` | Python | ORM / Core | ✅ PASS | **INCLUDED** | Deep internal Python dependency graph |
| 8 | `pytest-dev/pytest` | Python | Testing Tool | ✅ PASS | **INCLUDED** | Plugin-based Python architecture |
| 9 | `eslint/eslint` | JavaScript | Linter Tool | ✅ PASS | **INCLUDED** | Large JS rule/plugin system |
| 10 | `expressjs/express` | JavaScript | Web Framework | ✅ PASS | **INCLUDED** | Minimalist JS web framework |
| 11 | `vuejs/core` | TypeScript | Frontend UI | ✅ PASS | **INCLUDED** | Monorepo TS component framework |
| 12 | `prisma/prisma` | TypeScript | Database ORM | ✅ PASS | **INCLUDED** | TS multi-package database toolkit |

---

## 4. Manifest Lock

Target Corpus Size: **12 Repositories** (6 Python, 6 JavaScript/TypeScript).
This list is LOCKED. No repository additions or removals will occur during or after full experiment execution.
