## 4. System Overview & TITAN Architecture

TITAN v1.2.0 is structured into five isolated processing layers:

```
+-------------------------------------------------------------------+
|                        1. Ingest Layer                           |
|      (Repository Commit Parsing, File Discovery, AST Extraction)   |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                        2. Extraction Layer                        |
|        (Static AST Import Graph & Historical Commit Ledger)       |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                        3. Memory Layer                           |
|        (SQLite Datalog Fact Base & Recency-Decayed Matrix)        |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                        4. Logic & Ranking Layer                   |
|        (Support-First Ranking & Multi-Channel Composite Model G)  |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                        5. Interface Layer                         |
|        (Machine-Readable JSON Agent Protocol & CLI Contract)      |
+-------------------------------------------------------------------+
```

### Invariants & Safety Controls
- **Read-Only Verification**: Zero shell execution, zero application-code execution.
- **Protocol Isolation**: Frozen JSON agent protocol schema.
- **Production Implementation Equivalence**: Model H in production is verified mathematically identical to formal research Model G ($G \equiv H$).
