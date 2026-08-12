# PHASE 5 — MODEL G COMPOSITE AUDIT

---

## 1. Information Matrix

| Model | Static AST Graph | Historical Co-change | Recency Decay | Bulk Commit Filter |
|---|---|---|---|---|
| **Model A** | Yes | No | No | No |
| **Model B** | No | Yes | No | No |
| **Model G** | Yes | Yes | Yes (180d half-life) | Yes (max 20 files/commit) |

## 2. Ranking Function & Tie-Breaking
Model G ranks candidates using the tuple:
$$	ext{key}(f) = (-	ext{cochange\_score}(f), 	ext{static\_distance}(f), 	ext{filename}(f))$$
- Co-change strength is prioritized first.
- Static graph shortest path distance breaks co-change ties.
- Lexicographic filename breaks remaining ties.

## 3. Hidden Advantage Check
`PASS` — Model G uses only features available at prediction cutoff SHA. Zero hidden candidate universe advantage exists.
