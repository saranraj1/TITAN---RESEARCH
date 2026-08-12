# 09 — MODEL TAXONOMY RECONCILIATION AUDIT

---

## Authoritative Model Definitions (`research/baselines/models.py`)

| Model | Static Graph | Co-Change History | Recency Decay | Bulk Commit Filter | Primary Ranking Rule |
|---|---|---|---|---|---|
| **Model A** | Yes | No | No | No | Shortest Path Distance |
| **Model B** | No | Yes (Raw) | No | No | Raw Co-occurrence Frequency |
| **Model C** | No | Yes (Raw) | Yes (180d) | No | Time-Decayed Frequency |
| **Model D** | No | Yes (Filtered) | No | Yes (max 20) | Bulk-Filtered Frequency |
| **Model E** | No | Yes (Filtered) | Yes (180d) | Yes (max 20) | Filtered & Decayed Frequency |
| **Model F** | No | Yes (Filtered) | Yes (180d) | Yes (max 20) | Same as E (Ablation Evaluator) |
| **Model G** | Yes | Yes (Filtered) | Yes (180d) | Yes (max 20) | Lexicographic Tuple Ranking |
