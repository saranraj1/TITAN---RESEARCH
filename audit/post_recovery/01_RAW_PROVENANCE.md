# PHASE 1 — RAW DATA PROVENANCE & CORPUS ACCOUNTING AUDIT

---

## 1. Corpus Repository Identity Reconciliation

- **Folders in `bench/corpus/`**: 13 repositories (django, eslint, express, fastapi, flask, nest, nestjs, prisma, pytest, requests, sqlalchemy, vite, vue)
- **Declared `LOCKED_REPOS`**: 12 repositories (requests, flask, django, nestjs, vite, fastapi, sqlalchemy, pytest, eslint, express, vue, prisma)

### Discrepancy Resolution:
1. `nest` vs `nestjs`: `nest` is an unused empty/alias directory. `nestjs` is the active evaluated repository.
2. `prisma`: Present in `LOCKED_REPOS` and `bench/corpus/`. However, under Protocol A (80/20 split), none of `prisma`'s test commits met the qualification criteria (2 to 25 files existing in candidate set at cutoff SHA). As a result, `prisma` contributed 0 evaluation instances under Protocol A.
3. **Active Evaluated Repositories under Protocol A**: 11 repositories contributed $n = 1,493$ evaluation instances.

### Verification of Non-Removal
Zero repositories were deleted, filtered, or cherry-picked after observing results. The 11-repository evaluation count under Protocol A is entirely data-derived due to qualifying test commit selection rules.

## 2. End-to-End Lineage Chain
`Git Commit History` → `Temporal Cutoff SHA` → `Known Candidate Set` → `AST Static Graph + Co-change Matrix` → `Model Ranking` → `Metrics (P@k, R@k, MRR, NDCG)` → `Paired Wilcoxon & Bootstrap CI`
