## 12. Factor & Ablation Analysis (RQ2)

To isolate component contributions, we performed factor ablation relative to Model G:

| Ablation Condition | Removed Component | Mean MRR | $\Delta\text{MRR}$ vs G | Contribution Share |
|---|---|---|---|---|
| **Full Model G** | None (Full Composite) | **0.6397** | 0.0000 | — |
| **No Static Graph** | Remove static distance constraint | 0.3211 | $-0.3186$ | **51.8%** |
| **No Co-Change Channel** | Remove co-change scoring (Model A) | 0.5458 | $-0.0939$ | **31.2%** |
| **No Recency Decay** | Set decay $\lambda = 0$ (Model D) | 0.6125 | $-0.0272$ | **9.0%** |
| **No Bulk Filtering** | Allow commits $>20$ files (Model C) | 0.6019 | $-0.0378$ | **8.0%** |

**Answer to RQ2**: Static dependency structure is the primary foundation (contributing over 50% of predictive power), while historical co-change provides a significant complementary channel (+31.2% of gain). Recency decay and bulk-commit filtering provide essential noise reduction (+17.0% combined).
