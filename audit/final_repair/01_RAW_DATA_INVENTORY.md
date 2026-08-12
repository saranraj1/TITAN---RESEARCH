# 01 — RAW DATA INVENTORY AUDIT

---

## Corpus & Sample Unit Accounting
- **Total Repositories in Corpus Directory**: 13 folders (`bench/corpus/`)
- **Active Evaluated Repositories under Protocol A**: 11 repositories (django, eslint, express, fastapi, flask, nestjs, pytest, requests, sqlalchemy, vite, vue)
- **Qualifying Evaluation Instances**: 1493
- **Unique Qualifying Test Commits**: 417
- **Unique (Repo, Commit) Pairs**: 417

## Discrepancy Reconciliation
1. `prisma`: Present in corpus (300 commits). Under Protocol A 80/20 split, 0 test commits satisfied qualification criteria ($2 \le |F| \le 25$). Retained in accounting with 0 eligible observations. Zero cherry-picking occurred.
2. `nest` vs `nestjs`: `nest` is an empty/duplicate directory. `nestjs` is the evaluated repository.
