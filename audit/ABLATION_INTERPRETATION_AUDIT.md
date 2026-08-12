# Forensic Audit — P1 Issue: Ablation Interpretation Audit

**Audit Date**: 2026-08-10  
**Audit Purpose**: Examination of component contribution percentages and ablation claims.  

---

## 1. Audit of Contribution Percentage Claims

- **Original Claim**: "Static AST Graph = 51.8% of predictive power, Co-change = 31.2%, Recency/bulk = 17.0%".
- **Methodological Evaluation**:
  - In non-linear composite ranking models, component contribution percentages derived by dividing component MRR deltas by total MRR are non-orthogonal and vary based on baseline order.
  - Expressing non-orthogonal ablation deltas as exact percentage allocations (e.g. "51.8%") creates a false impression of additive Shapley-like feature attribution.

---

## 2. Re-framed Scientific Ablation Wording

Instead of claiming additive percentages, ablations MUST be stated in terms of marginal performance drops when a component is removed:

- **Removing Static Graph (Model B vs G)**: MRR drops by **`-0.3186`** (from $0.5879$ to $0.2693$), demonstrating that static connectivity provides essential candidate grounding.
- **Removing Co-change History (Model A vs G)**: MRR drops by **`-0.1095`** (from $0.5879$ to $0.4784$), demonstrating that historical maintenance patterns provide a $+10.95\%$ boost.
- **Removing Recency Decay (Model E vs G)**: MRR drops by **`-0.0540`**, demonstrating that decaying old co-change patterns improves precision.
- **Removing Bulk Commit Filter (Model D vs G)**: MRR drops by **`-0.0480`**, demonstrating that filtering bulk reformats ($>20$ files) prevents co-change clutter.

---

## 3. Required Action
Replace additive percentage claims in manuscripts and summary reports with marginal component drop values ($\Delta\text{MRR}$).
