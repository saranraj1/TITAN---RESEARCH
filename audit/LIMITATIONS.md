# TITAN Research — Brutally Honest Limitations Analysis (Stage 17)

**Audit Date**: 2026-08-10

A comprehensive, unvarnished account of system and experimental limitations.

## 1. Ground Truth Definition Limitations
- Ground truth is constructed from Git commit co-change patterns.
- **Threat**: Developers sometimes group unrelated changes in a single commit (bulk reformats, translation updates), introducing spurious co-change targets into ground truth.

## 2. Monolithic Codebase Limitations
- For dense monolithic codebases (e.g. Django), static import graphs already achieve high prediction quality (MRR = 0.8219), limiting the marginal value of co-change history.

## 3. Dynamic Import & Runtime Resolution
- TITAN's static analysis extracts AST-level static imports and declarations. Dynamic runtime imports (`importlib.import_module()`, eval, string reflection) are invisible to static extraction.

## 4. Language Scope
- Experimental evaluation is restricted to Python and TypeScript/JavaScript. C/C++, Java, Go, and Rust are not evaluated in this benchmark package.

## 5. Causal Claims & Agent Productivity
- This study measures **file-change prediction accuracy** (P@K, R@K, MRR, NDCG).
- It does **NOT** measure AI coding agent productivity (e.g. SWE-bench resolution rate, wall-clock time saved).
- No causal claim is made regarding developer efficiency.
