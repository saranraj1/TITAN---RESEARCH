## 3. Background & Related Work

### 3.1 Static Impact Analysis
Static change-impact analysis extracts call graphs, type references, and import hierarchies to compute impact sets \cite{lehnert2011taxonomy, robillard2004topology}. While static analysis provides complete precision for explicit AST imports, it is inherently incapable of discovering non-code dependencies, dynamic runtime imports, or test file relationships.

### 3.2 Historical Co-Change Mining
Zimmermann et al. \cite{zimmermann2005mining} and Gall et al. \cite{gall1998detection} pioneered mining version control repositories to discover association rules ($A \implies B$). However, early mining approaches suffered from two major flaws: (1) evaluating models without strict temporal split cutoffs (causing future information leakage), and (2) failing to filter large bulk refactoring commits that contaminate co-change counts.

### 3.3 Multi-Channel Integration
TITAN bridges these paradigms by embedding static AST graph distance as a hard structural constraint and layer-weighting recency-decayed co-change frequency as a complementary channel.
