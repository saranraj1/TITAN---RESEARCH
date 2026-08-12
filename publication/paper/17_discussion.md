## 16. Discussion

Our findings demonstrate that co-change history and static AST graphs are complementary signals. Rather than replacing static analysis, historical intelligence acts as an enhancement layer that excels in modular codebases where implicit relationships (such as test-implementation coupling) dominate.

### Design Guidelines for Code Intelligence Tooling
1. **Never drop static graphs**: Static dependency analysis remains the single most important predictor.
2. **Apply strict commit filtering**: Unfiltered historical co-change introduces severe noise.
3. **Decay old history**: Historical patterns degrade in predictive value after 6–12 months.
