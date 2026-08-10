# TITAN Research — Benchmark Corpus

## Pre-Registered Corpus Inclusion Criteria

> [!IMPORTANT]
> These criteria were defined BEFORE examining any experimental prediction results.
> Repositories may NOT be added or removed based on TITAN performance outcomes.

### Mandatory Criteria (ALL must be met)

| # | Criterion | Rationale |
|---|---|---|
| M1 | Git history accessible and parseable | Required for temporal split |
| M2 | At least 200 qualifying commits (≥2 source files changed) | Enables meaningful temporal splits |
| M3 | TITAN can index the repository without catastrophic failure (>50% extraction) | Ensures static signal is available |
| M4 | At least 2 files per qualifying commit on average | Ensures co-change signal exists |
| M5 | Consistent commit history (no history rewrites that break temporal ordering) | Required for leakage-free evaluation |
| M6 | Primary source language supported by TITAN (Python or TypeScript/JavaScript) | Language support requirement |

### Diversity Criteria (corpus must collectively satisfy)

| # | Criterion |
|---|---|
| D1 | At least 3 Python repositories |
| D2 | At least 3 JavaScript/TypeScript repositories |
| D3 | At least 1 monorepo architecture |
| D4 | At least 1 small-to-medium repository (<50k LOC) |
| D5 | At least 1 large repository (>200k LOC) |
| D6 | At least 1 library/framework repository |
| D7 | At least 1 web framework repository |
| D8 | Repositories should span multiple project maturity levels |

### Exclusion Rules

| # | Rule |
|---|---|
| E1 | MUST NOT exclude a repository because TITAN performs poorly on it |
| E2 | MUST NOT include a repository because TITAN performs well on it |
| E3 | Monorepos may be included only if commit-level file paths are stable |

---

## Existing Corpus (Carried Forward)

These 5 repositories were used in the v1.2.0 production benchmark and are automatically
included in the research corpus.

| Repository | Language | Architecture | Inclusion | Reason |
|---|---|---|---|---|
| `psf/requests` | Python | Library | ✅ INCLUDED | Original benchmark; satisfies M1-M6 |
| `pallets/flask` | Python | Web framework | ✅ INCLUDED | Original benchmark; satisfies M1-M6 |
| `django/django` | Python | Web framework | ✅ INCLUDED | Original benchmark; satisfies M1-M6 |
| `nestjs/nest` | TypeScript | Web framework | ✅ INCLUDED | Original benchmark; satisfies M1-M6 |
| `vitejs/vite` | TypeScript | Build tool | ✅ INCLUDED | Original benchmark; satisfies M1-M6 |

---

## Candidate Evaluation

### Python Candidates

#### fastapi/fastapi
- **URL**: https://github.com/fastapi/fastapi
- **Language**: Python
- **Architecture**: Web framework (ASGI)
- **Rationale for consideration**: Similar to Flask but async; tests generalization to async patterns

#### sqlalchemy/sqlalchemy
- **URL**: https://github.com/sqlalchemy/sqlalchemy
- **Language**: Python
- **Architecture**: ORM library with complex internal abstraction
- **Rationale for consideration**: Heavy internal dependency graph; tests complex static resolution

#### pytest-dev/pytest
- **URL**: https://github.com/pytest-dev/pytest
- **Language**: Python
- **Architecture**: Testing framework, plugin-based
- **Rationale for consideration**: Plugin architecture may create interesting co-change patterns

#### pallets/werkzeug
- **URL**: https://github.com/pallets/werkzeug
- **Language**: Python
- **Architecture**: WSGI utility library
- **Note**: Werkzeug is a dependency of Flask. May have correlated history.
  **Risk**: If flask and werkzeug changes are correlated (coordinated releases), results may not generalize.

#### pandas-dev/pandas
- **URL**: https://github.com/pandas-dev/pandas
- **Language**: Python + Cython
- **Architecture**: Data analysis library
- **Risk**: Significant Cython and C extension code that TITAN may not resolve well.
  Mixed-language codebase may fail criterion M3.

### JavaScript / TypeScript Candidates

#### microsoft/TypeScript
- **URL**: https://github.com/microsoft/TypeScript
- **Language**: TypeScript
- **Architecture**: Compiler (large monolith)
- **Rationale for consideration**: Large, mature TS project; tests large-scale performance

#### eslint/eslint
- **URL**: https://github.com/eslint/eslint
- **Language**: JavaScript
- **Architecture**: Plugin-based linter
- **Rationale for consideration**: Plugin architecture with clear co-change patterns

#### vercel/next.js
- **URL**: https://github.com/vercel/next.js
- **Language**: TypeScript/JavaScript
- **Architecture**: Monorepo (packages/ structure)
- **Rationale for consideration**: Large monorepo; tests D3 diversity requirement

#### vuejs/core
- **URL**: https://github.com/vuejs/core
- **Language**: TypeScript
- **Architecture**: Monorepo (packages/ structure)
- **Rationale for consideration**: Well-structured monorepo; complementary to NestJS

---

## Corpus Decision Record

> [!NOTE]
> This section will be populated BEFORE running experiments.
> All decisions are based on objective criteria M1-M6 only.

Decisions to be recorded after attempting to clone and assess each candidate.

| Repository | Clone Status | M1 | M2 | M3 | M4 | M5 | M6 | Decision | Reason |
|---|---|---|---|---|---|---|---|---|---|
| psf/requests | Existing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **INCLUDED** | Original benchmark |
| pallets/flask | Existing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **INCLUDED** | Original benchmark |
| django/django | Existing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **INCLUDED** | Original benchmark |
| nestjs/nest | Existing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **INCLUDED** | Original benchmark |
| vitejs/vite | Existing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | **INCLUDED** | Original benchmark |
| fastapi/fastapi | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |
| sqlalchemy/sqlalchemy | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |
| pytest-dev/pytest | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |
| pallets/werkzeug | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |
| pandas-dev/pandas | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |
| eslint/eslint | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |
| vuejs/core | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | — |

---

## Corpus Manifest Lock

After corpus selection is finalized, a hash-locked `corpus_manifest.json` will be generated.
No corpus changes are permitted after experiments begin.
