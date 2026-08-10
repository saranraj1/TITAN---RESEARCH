# TITAN Research — Claim Evidence Matrix

## Claim Classification Rules

| Category | Description | Required Evidence |
|---|---|---|
| **A** | Directly experimentally demonstrated | Exact dataset, split, metric, script citation |
| **B** | Strong engineering evidence | Verification script and output citation |
| **C** | Reasonable inference | Must say "We infer that..." or "Architectural properties suggest..." |
| **D** | Future hypothesis | Must never be presented as an established result |

---

## Category A Claims — Directly Demonstrated

These claims are supported by specific, machine-generated experimental results.

*(To be populated after full experiment completion.)*

Example format:
> **Claim A-1**: "Composite Model G achieves higher MRR than Static-Only Model A on Protocol A
> across the 10-repository corpus."
> - Dataset: `bench/corpus/{repo}` at frozen SHA
> - Split: Protocol A (80/20 chronological)
> - Metric: MRR (primary)
> - Script: `research/run_pilot.py`, `research/run_statistics.py`
> - Result file: `research/results/statistics/statistical_analysis.json`
> - Holm-adjusted p: TBD
> - Effect size: TBD

---

## Category B Claims — Engineering Evidence

### B-1: TITAN v1.2.0 Production Code is Frozen

- **Claim**: The production source code in `src/titan/` is unchanged from git tag `v1.2.0`.
- **Evidence**: `git rev-parse v1.2.0` = `dd24b5704735e0392529c024dbe721dfb686d286`
- **Verification**: `git diff v1.2.0 HEAD -- src/titan/` (empty diff)
- **Status**: Verified

### B-2: Temporal Leakage is Absent

- **Claim**: The research evaluation pipeline contains no temporal leakage.
- **Evidence**: `research/results/leakage_report.json` — ALL PASS (9 checks × 3 repos)
- **Verification**: `research/verify_no_leakage.py`
- **Status**: Verified (pilot)

### B-3: Results are Deterministic

- **Claim**: Identical experiment configurations produce identical per-query results.
- **Evidence**: `research/results/determinism/determinism_report.json`
- **Verification**: `research/verify_determinism.py` (3-run hash comparison)
- **Status**: TBD (pending pilot completion)

### B-4: Static Resolution Rate Meets Baseline

- **Claim**: TITAN achieves ≥97.1% weighted resolution rate across the benchmark corpus.
- **Evidence**: `bench/` benchmark results, `docs/METRICS_PROVENANCE.md`
- **Status**: Established in v1.2.0 production audit

---

## Category C Claims — Reasonable Inference

### C-1: Historical Co-Change Captures Test-Implementation Coupling

> "We infer that historical co-change patterns reflect real coupling relationships such as
> test-implementation pairs, configuration-code pairs, and API-caller pairs, based on
> the observation that co-changed file pairs in training data predict future co-changes
> at higher rates than static graph alone."

**Status**: To be analyzed post-experiment via `research/analyze_signal_categories.py`

### C-2: Recency Decay Reduces Noise from Outdated Refactors

> "Architectural properties suggest that older co-change patterns may reflect
> historical refactors or deleted modules that no longer predict current co-changes.
> Exponential decay with τ=180d down-weights these older signals."

**Status**: To be validated via ablation (D vs G comparison)

### C-3: Bulk Commit Filtering Improves Signal Quality

> "We infer that commits touching many files simultaneously (e.g., bulk reformats,
> dependency updates) introduce spurious co-change signals. Filtering commits with
> >20 files removes these noise sources."

**Status**: To be validated via ablation (E vs G comparison)

---

## Category D Claims — Future Hypotheses

### D-1: Historical Intelligence Will Generalize to New Languages

> "Future work might demonstrate that co-change patterns provide predictive signals
> for languages not currently supported by TITAN (e.g., Java, Go, Rust)."

**Status**: Future hypothesis — NOT to be presented as current evidence.

### D-2: Causal Mechanism of Historical Benefit

> "Future work might investigate whether the observed predictive benefit of
> historical co-change reflects genuine causal software coupling or is an
> artifact of development workflow patterns."

**Status**: Future hypothesis — correlation ≠ causation; this requires separate study.

---

## Matrix Index

| ID | Claim | Category | Status |
|---|---|---|---|
| A-1..An | Experimental results | A | TBD (post-experiment) |
| B-1 | Production code frozen | B | Verified |
| B-2 | No temporal leakage | B | Verified (pilot) |
| B-3 | Determinism verified | B | TBD (post-pilot) |
| B-4 | Static resolution ≥97.1% | B | Verified |
| C-1 | Co-change reflects coupling | C | TBD (post-analysis) |
| C-2 | Recency decay reduces noise | C | TBD (post-ablation) |
| C-3 | Bulk filtering removes noise | C | TBD (post-ablation) |
| D-1 | Language generalization | D | Future hypothesis |
| D-2 | Causal mechanism | D | Future hypothesis |
