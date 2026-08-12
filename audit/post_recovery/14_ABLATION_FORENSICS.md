# PHASE 14 — ABLATION FORENSICS AUDIT

---

## Component Ablation Results (Protocol A)

| Model Configuration | MRR | Drop Impact ($\Delta$) | Key Finding |
|---|---|---|---|
| **Model G (Full Composite)** | **0.4577** | Baseline | Full composite performance |
| **Model F (Drop Static Graph)** | 0.3959 | **-0.0618** | AST static structure adds +0.0618 MRR |
| **Model D (Drop Bulk Filter)** | 0.3926 | **-0.0651** | Filtering bulk commits (>20 files) adds +0.0651 MRR |
| **Model C (Drop Recency Decay)** | 0.4534 | **-0.0044** | Exponential recency decay adds +0.0044 MRR |
| **Model A (Drop Co-change)** | 0.2016 | **-0.2561** | Co-change history adds +0.2561 MRR |
