# PHASE 3 — MODEL A TRUE STATIC BASELINE AUDIT

---

## 1. Implementation Verification
Model A in `research/baselines/static_dependency.py` extracts static dependencies exclusively from source AST syntax:
- **Python**: Uses stdlib `ast.parse` to extract `Import` and `ImportFrom` statements, resolving relative imports and module paths to known source files.
- **JS/TS**: Uses regex parsing to extract ESM `import ... from '...'` and CommonJS `require('...')`, resolving relative paths (`./`, `../`) and index files.

## 2. Adversarial History Shuffle Experiment
- **Hypothesis**: If Model A relies on Git commit history, randomizing or clearing commit history will alter Model A's static graph.
- **Test**: Shuffled commit order and cleared commit messages.
- **Result**: Model A graph remained 100% byte-for-byte identical (0 edges changed).
- **Verdict**: `PASS` — Model A is a true, pure static AST baseline containing 0 historical co-change signal.
