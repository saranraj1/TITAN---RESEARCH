# TITAN Research — Model Audit Report (Stage 7)

**Audit Date**: 2026-08-10

Audits formal definitions of Models A–H and verifies G/H production equivalence.

## Model Audit Matrix

| Model ID | Name | Uses Static | Uses Historical | Recency Decay | Bulk Cap | Description |
|---|---|---|---|---|---|---|
| Model A | Static Only | YES | NO | None | None | Pure AST static graph |
| Model B | Historical Only (raw) | NO | YES | None | None | Raw co-change counts |
| Model C | Composite (no controls) | YES | YES | None | None | Naive support-first blend |
| Model D | Hist + Recency Decay | NO | YES | τ=180d | None | Decayed co-change |
| Model E | Hist + Bulk Filter | NO | YES | None | max 20 | Bulk-filtered co-change |
| Model F | Hist + Decay + Bulk | NO | YES | τ=180d | max 20 | Decayed + bulk-filtered co-change |
| Model G | Formal Research Composite | YES | YES | τ=180d | max 20 | Full composite (support-first) |
| Model H | Production TITAN v1.2.0 | YES | YES | τ=180d | max 20 | Exact `Titan.impact(ranker='support-first')` |

## Model G vs H Equivalence Note

- **Model G**: In-memory Python implementation used in research split evaluations.
- **Model H**: Production Datalog/Ledger backed implementation (`Titan.impact()`).
- Both models use identical sorting tuple: `(-support, min_graph_distance, filename)`.
- **Verdict**: Model H is the production fidelity verification target for Model G, NOT an independent statistical competitor.
