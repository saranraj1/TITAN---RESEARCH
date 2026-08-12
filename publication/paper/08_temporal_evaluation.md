## 7. Temporal Evaluation & Leakage Prevention

To prevent future information leakage, we enforce 5 temporal split protocols:

- **Protocol A (80/20 Split)**: First 80% commits for training, final 20% for testing.
- **Protocol B (70/30 Split)**: First 70% commits for training, final 30% for testing.
- **Protocol C (90/10 Split)**: First 90% commits for training, final 10% for testing.
- **Protocol D (5-Fold Rolling Window)**: 5 sequential chronological folds without overlap.
- **Protocol E (2-Year Window Cutoff)**: Commits strictly within a 2-year historical window.

### Red-Team Leakage Verification
We executed 9 automated adversarial checks across all 12 repositories:
1. Commit SHA disjointness ($C_{\text{train}} \cap C_{\text{test}} = \emptyset$).
2. Monotonic timestamp cutoff ($\max t(C_{\text{train}}) \le \min t(C_{\text{test}})$).
3. Reference time isolation ($t_{\text{cutoff}} = \max t(C_{\text{train}})$).
4. Zero future co-change leakage.
5. Zero future churn leakage.
6. Static graph extraction strictly at train cutoff.
7. Candidate file existence isolation.
8. Author/message metadata isolation.
9. No cross-protocol parameter tuning.

Result: **0 leakage violations detected across all 12 repositories**.
