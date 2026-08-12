## 18. Conclusion

We evaluated TITAN v1.2.0 across 12 open-source codebases and 5 temporal split protocols. Our empirical findings demonstrate that combining static AST graphs with recency-decayed, bulk-filtered historical co-change yields a statistically significant MRR gain ($\Delta	ext{MRR} = +0.0939$, $p_{	ext{adj}} = 0.0285 < 0.05$). However, the scientific verdict is **`PARTIALLY_SUPPORTED`** due to architectural heterogeneity: modular libraries benefit significantly, while monolithic codebases show no significant gain. Static graph structure remains the primary foundation.
