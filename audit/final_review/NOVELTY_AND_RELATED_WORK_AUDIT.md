# Hostile Audit — Phase 4: Novelty & Prior-Work Forensics

**Audit Date**: 2026-08-10  
**Literature Research Area**: Mining Software Repositories (MSR), Static Impact Analysis, Evolutionary Coupling, Program Analysis.

---

## 1. Prior-Work Comparison Matrix

| Prior Work | Core Technique | Dataset & Evaluation | How TITAN Differs | Potential Novelty Overlap Risk | Narrow Defensible Novelty Claim |
|---|---|---|---|---|---|
| **Zimmermann et al. (TSE 2005)** \cite{zimmermann2005mining} | Association rule mining on Git co-commits ($A \implies B$) | Single repository (Eclipse); static snapshots | TITAN integrates static AST graph distance as a hard constraint and applies strict temporal split protocols | **MODERATE**: Mining co-change is established | TITAN is novel in its *multi-channel composite tuple ranking* and *leakage-free temporal protocol evaluation* |
| **Gall et al. (ICSM 1998)** \cite{gall1998detection} | Logical coupling detection from release history | System release history | TITAN operates at fine-grained commit level with exponential recency decay ($	au=180	ext{d}$) and bulk filtering | **LOW**: Gall evaluated release-level coupling | TITAN evaluates fine-grained commit-level temporal change impact |
| **Robillard & Murphy (ICSE 2004)** \cite{robillard2004topology} | Topology-based concern location using static call graphs | Static program analysis | TITAN combines static AST graphs with historical co-change rules to capture non-structural test-impl coupling | **LOW**: Robillard focused exclusively on static analysis | TITAN bridges static graph boundaries via historical maintenance evidence |
| **Lehnert (2011)** \cite{lehnert2011taxonomy} | Survey and taxonomy of change-impact analysis | Literature taxonomy | TITAN provides a concrete multi-channel implementation and empirical benchmark | **NONE**: Survey paper | TITAN provides empirical multi-channel benchmark |

---

## 2. Brutal Novelty Assessment: Is TITAN Novel?

- **Raw Co-Change Mining**: **NOT NOVEL** (Established by Zimmermann 2005).
- **Static AST Graph Extraction**: **NOT NOVEL** (Established by Robillard 2004).
- **Support-First Multi-Channel Tuple Ranking**: **NOVEL** (Formally combines static graph distance with recency-decayed, bulk-filtered co-change frequency).
- **Leakage-Free 5-Protocol Benchmark Package**: **NOVEL** (First benchmark evaluating co-change prediction under 5 strict temporal protocols without data leakage across 12 repos).

### Narrowest Defensible Novelty Statement
> *"TITAN's scientific contribution is a multi-channel composite ranking formulation that combines static AST dependency graph distance with recency-decayed, bulk-filtered historical co-change evidence, validated under strict leakage-free temporal protocols across 12 open-source repositories."*
