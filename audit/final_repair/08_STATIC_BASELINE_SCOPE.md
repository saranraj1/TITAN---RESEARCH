# 08 — STATIC BASELINE SCOPE AUDIT

---

## 1. Implementation Reality Check
- **Python**: Parses syntax tree via stdlib `ast.parse` to extract `Import` and `ImportFrom` statements.
- **JS/TS**: Uses regex-based import extraction for ESM (`import ... from '...'`) and CommonJS (`require('...')`).

## 2. Scientifically Precise Terminology
To ensure technical accuracy, Model A is formally defined as:
> **"Syntax-Derived Static Dependency Baseline"**

Dynamic imports, complex re-exports, and custom tsconfig path aliases represent documented out-of-scope boundaries.
