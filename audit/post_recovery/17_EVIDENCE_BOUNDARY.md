# PHASE 17 — EVIDENCE BOUNDARY AUDIT

---

## 1. Directly Demonstrated (Scientifically Defensible Claims)
1. Historical co-change features provide statistically significant predictive utility over true AST static baselines ($\Delta(G - A) = +0.2561$, $p = 1.82 	imes 10^{-58}$).
2. Combining static AST graphs with filtered co-change history provides statistically significant gains over co-change history alone ($\Delta(G - B) = +0.0630$, $p = 1.10 	imes 10^{-14}$).
3. Bulk commit filtering (>20 files) is essential to remove maintenance noise ($\Delta = +0.0651$).

## 2. Limitations & Boundary Conditions
1. Evaluated on Python and JS/TS repositories only.
2. In 1 repository (`eslint`), Model A static structure outperformed co-change history due to refactoring patterns.
