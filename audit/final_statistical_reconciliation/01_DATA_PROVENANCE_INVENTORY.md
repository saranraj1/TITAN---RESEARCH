# 01 — DATA PROVENANCE INVENTORY REPORT

---

## 1. Primary Protocol A Sample Unit Inventory
- **Query Evaluation Instances ($n_{query}$)**: 1493
- **Unique Test Commits ($n_{commit}$)**: 417
- **Active Repositories ($n_{repo}$)**: 11 (django, eslint, express, fastapi, flask, nestjs, pytest, requests, sqlalchemy, vite, vue)

## 2. Discrepancy Reconciliation
- `prisma`: Present in corpus (300 commits). Retained with 0 qualifying Protocol A test commits ($2 \le |F| \le 25$).
- `nest` vs `nestjs`: `nest` is an empty/duplicate directory. `nestjs` is the evaluated repository.
