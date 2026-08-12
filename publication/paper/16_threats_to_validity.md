## 15. Threats to Validity

- **Internal Validity**: Mitigated by 9 automated leakage checks and 100% deterministic 3-run execution hashing.
- **Construct Validity**: Ground truth is derived from Git co-commits. While commit co-occurrence is a standard proxy in MSR literature \cite{zimmermann2005mining}, developers occasionally combine unrelated edits in a single commit.
- **External Validity**: Benchmark covers 12 repositories across Python and JS/TS. Generalization to compiled languages (C/C++, Java, Go, Rust) remains an open research question.
- **Practical Validity**: We measure change-impact ranking accuracy (P@K, R@K, MRR, NDCG). We do **NOT** measure AI coding agent productivity or developer time saved.
