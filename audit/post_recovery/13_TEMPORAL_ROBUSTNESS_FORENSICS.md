# PHASE 13 — TEMPORAL ROBUSTNESS FORENSICS AUDIT

---

## Un-pooled Evaluation Across 5 Temporal Protocols

| Protocol | Description | $n$ | Model A | Model B | Model G | $\Delta(G - A)$ | $\Delta(B - A)$ |
|---|---|---|---|---|---|---|---|
| **Protocol A** | Primary 80/20 Split | 1,493 | 0.2016 | 0.3947 | **0.4577** | **+0.2561** | **+0.1931** |
| **Protocol B** | Early 70/30 Split | 1,980 | 0.2086 | 0.4094 | **0.4672** | **+0.2586** | **+0.2008** |
| **Protocol C** | Late 90/10 Split | 635 | 0.2003 | 0.4446 | **0.5067** | **+0.3064** | **+0.2443** |
| **Protocol D** | Rolling 5-Fold Windows | 5,176 | 0.2087 | 0.3676 | **0.4139** | **+0.2052** | **+0.1589** |
| **Protocol E** | Recent 2-Year Window | 2,928 | 0.1974 | 0.3798 | **0.4229** | **+0.2255** | **+0.1823** |

## Audit Verdict
`PASS` — The positive treatment effect is consistent and robust across all 5 temporal evaluation protocols.
