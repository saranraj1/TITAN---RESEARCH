# 16 — TEMPORAL ROBUSTNESS AUDIT

---

## Sensitivity Across Protocols A–E (Un-pooled)

| Protocol | Evaluation Instances (n) | Model A MRR | Model G MRR | Delta(G - A) |
|---|---|---|---|---|
| **Protocol A (Primary 80/20)** | 1,493 | 0.2016 | **0.4577** | **+0.2561** |
| **Protocol B (Early 70/30)** | 1,980 | 0.2086 | **0.4672** | **+0.2586** |
| **Protocol C (Late 90/10)** | 635 | 0.2003 | **0.5067** | **+0.3064** |
| **Protocol D (Rolling 5-Fold)** | 5,176 | 0.2087 | **0.4139** | **+0.2052** |
| **Protocol E (Recent 2-Year)** | 2,928 | 0.1974 | **0.4229** | **+0.2255** |

Verdict: `PASS` — Treatment effect is positive across all sensitivity protocols.
