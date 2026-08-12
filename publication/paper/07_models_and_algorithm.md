## 6. Model Definitions & Baseline Hierarchy

We define 8 controlled model configurations (Models A–H):

- **Model A (Static AST Graph Only)**: Candidates ranked strictly by shortest path distance $d_{\text{static}}(q, f)$ in the static dependency graph.
- **Model B (Unweighted Co-Change)**: Candidates ranked by raw historical commit co-occurrence count $C(q, f) = |\{c \in C_{\text{train}} \mid q, f \in \text{files}(c)\}|$.
- **Model C (Recency-Decayed Co-Change)**: Candidates ranked by exponential recency decay $W(q, f) = \sum_{c \in C_{\text{train}}} \exp(-\lambda (t_{\text{cutoff}} - t(c)))$ with half-life $\tau = 180\text{ days}$.
- **Model D (Bulk-Filtered Co-Change)**: Recency-decayed co-change restricted to commits with $|\text{files}(c)| \le 20$.
- **Model E (Equal Weight Composite)**: Unweighted linear combination of static distance and raw co-change.
- **Model F (Static-First Filtered)**: Restricts candidates to direct static neighbors ($d_{\text{static}} \le 2$) and ranks by co-change.
- **Model G (Full Formal Composite)**: Support-first composite tuple:
  $$S(q, f) = \left( -W_{\text{filtered}}(q, f), \; d_{\text{static}}(q, f), \; \text{filename}(f) \right)$$
- **Model H (Production TITAN v1.2.0)**: Production code implementation of Model G. Verified mathematically identical ($G \equiv H$).
