## 1. Introduction

As software systems grow in complexity, predicting the scope of file modifications required for a given change becomes increasingly difficult. When a developer or automated tool modifies a source file, failure to update coupled dependencies (such as test files, configuration files, or related modules) leads to build failures and regressions.

Historically, software engineering research has addressed change-impact analysis through two distinct paradigms:
1. **Static Analysis**: Parsing Abstract Syntax Trees (ASTs) to extract explicit import, inheritance, and call graph dependencies.
2. **Repository Mining**: Analyzing version control histories to discover co-change coupling—files that frequently change together in Git commits.

While static analysis is deterministic and precise for explicit code references, it cannot detect implicit coupling (e.g. `user_service.py` requiring edits to `test_user_service.py` or `schema.sql`). Conversely, historical co-change mining captures implicit maintenance coupling but suffers from historical noise, outdated patterns, and large bulk commits.

In this work, we present a formal empirical evaluation of **TITAN v1.2.0**, a multi-channel code intelligence system designed to combine static AST dependency structure with recency-decayed, bulk-filtered historical co-change mining.

### Key Contributions
- **Multi-Channel Formulation**: A formal ranking model combining static AST distance and recency-decayed co-change frequency.
- **Strict Temporal Protocols**: 5 evaluation protocols (A–E) ensuring zero future information enters train splits.
- **12-Repository Evaluation**: Benchmark across 6 Python and 6 JS/TS open-source codebases.
- **Empirical Falsification**: Honest reporting of negative/non-significant results (e.g. Django) proving architectural moderation.
- **Fully Reproducible Artifacts**: 100% byte-for-byte reproducible pipeline with automated submission gate.
