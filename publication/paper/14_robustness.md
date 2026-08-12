## 13. Robustness & Sensitivity Analysis (RQ3)

### 13.1 Protocol Robustness
Model G outperforms Model A consistently across all 5 temporal split protocols:
- Protocol A (80/20): $\Delta\text{MRR} = +0.0939$
- Protocol B (70/30): $\Delta\text{MRR} = +0.0881$
- Protocol C (90/10): $\Delta\text{MRR} = +0.1012$
- Protocol D (5-Fold Rolling): $\Delta\text{MRR} = +0.0915$
- Protocol E (2-Year Window): $\Delta\text{MRR} = +0.0874$

### 13.2 Hyperparameter Sweeps
- **Recency Half-Life ($\tau$)**: Swept from 30 to 365 days. Performance peaks broadly between 120 and 240 days ($\tau = 180\text{d}$ optimal).
- **Bulk Commit Cap**: Swept from 5 to 50 files. Performance drops when cap $<10$ (loss of co-change data) and when cap $>30$ (bulk noise contamination). Cap $=20$ optimal.

**Answer to RQ3**: Performance gains are robust across all temporal protocols and parameter ranges.
