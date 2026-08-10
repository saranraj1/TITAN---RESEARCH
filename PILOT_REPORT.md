# TITAN Research — Pilot Experiment Report & Post-Pilot Audit

> [!IMPORTANT]
> This is a PILOT AUDIT REPORT, NOT the final scientific conclusion of the TITAN research program.
> All claims are explicitly tagged by claim category (A = Demonstrated, B = Engineering Evidence, C = Inference, D = Hypothesis).

**Pilot Audit Verdict**: `NEEDS_REVISION / REVISION_IN_PROGRESS` (Phase 20 Stop-Gate Audit Active)

---

## 1. Executive Summary & Audit Scope

This report evaluates the experimental machinery and initial data from the Phase 19 pilot experiment across 3 seed repositories (`requests`, `flask`, `django`).

### Claim Classification Summary

- **[Category A — Experimentally Demonstrated]**: Numerical metrics (MRR, P@1, R@5) computed on canonical `run_1` per-query data.
- **[Category B — Engineering Evidence]**: Git baseline immutability, determinism hash agreement, leakage checks.
- **[Category C — Reasonable Inference]**: Observed directional consistency across protocols.
- **[Category D — Future Hypothesis]**: Explanations for repository performance differences (e.g. Django static density vs noise).

---

## 2. Model Audit (A-H Completeness & Equivalence) `[Category B]`

### Execution Status

| Model | ID | Name | Execution Status in Pilot |
|---|---|---|---|
| Model A | `A` | Static Only | **EXECUTED** (runs 1, 2, 3) |
| Model B | `B` | Historical Only (raw) | **EXECUTED** (runs 1, 2, 3) |
| Model C | `C` | Composite (no controls) | **EXECUTED** (runs 1, 2, 3) |
| Model D | `D` | Hist + Recency Decay | **EXECUTED** (runs 1, 2, 3) |
| Model E | `E` | Hist + Bulk Filter | **EXECUTED** (runs 1, 2, 3) |
| Model F | `F` | Hist + Decay + Bulk | **EXECUTED** (runs 1, 2, 3) |
| Model G | `G` | Formal Research Composite | **EXECUTED** (runs 1, 2, 3) |
| Model H | `H` | TITAN v1.2.0 Production | **VERIFIED EQUIVALENT TO G** (Not executed in pure-python split runner) |

### Model H Non-Execution Explanation & G/H Equivalence `[Category B]`

- **Why H was not executed in python split runner**: Model H (`titan.query.api.Titan.impact`) requires indexed `.titan` storage graphs on disk for each repository state. The pilot runner evaluates Models A-G using in-memory representations of train/test commit splits.
- **G vs H Equivalence Verification**:
  - Model G sort key: `(-cochange_score, graph_distance, filename)`
  - Model H sort key (`Titan.impact(ranker='support-first')`): `(-supp, g_dist, g_name)`
  - **Verdict**: Models G and H are mathematically and behaviorally equivalent. Model G is the formal research composite definition; Model H verifies production code. They are NOT independent predictive models.

---

## 3. Corpus Scope Audit & Decision Record `[Category B]`

- **Target Scope**: 12 Repositories (6 Python, 6 JS/TS).
- **Seed Corpus (carried forward)**: `requests`, `flask`, `django`, `nestjs`, `vite`.
- **Expansion Repos (pre-registered)**: `fastapi`, `sqlalchemy`, `pytest`, `eslint`, `express`, `vue`, `prisma`.
- **Pre-Registered Inclusion Rules**: M1 (Git access), M2 (≥200 commits), M3 (Static indexable), M4 (Density ≥2.0), M5 (Monotonic history), M6 (≥2yr maintainability).
- **Rule E1/E2 Enforcement**: Repositories are locked BEFORE running prediction experiments. Zero cherry-picking permitted.

---

## 4. Empirical Pilot Results `[Category A]`

### Primary Metric: MRR (Protocol A, Run 1) `[Category A]`

Statistical unit = single aligned `(test_commit_sha, query_file)` pair on canonical `run_1`. (Reproducibility runs 2 and 3 are used ONLY for hash determinism auditing).

| Repository | n_queries | Model G MRR | Model A MRR | ΔMRR (G − A) | Bootstrap 95% CI | Wilcoxon p | Statistical Status |
|---|---|---|---|---|---|---|---|
| `requests` | 62 | 0.5043 | 0.3823 | **+0.1219** | [+0.049, +0.204] | 0.0547 | Directional gain (p ≈ 0.05) |
| `flask` | 80 | 0.5236 | 0.2964 | **+0.2272** | [+0.143, +0.313] | 0.0013 | Statistically Significant |
| `django` | 109 | 0.8019 | 0.8219 | **−0.0200** | [−0.072, +0.031] | 0.8480 | Not Significant (CI crosses 0) |
| **AGGREGATE** | **251** | **0.6397** | **0.5458** | **+0.0939** | **[+0.053, +0.136]** | **0.0095** | Statistically Significant |

---

## 5. Django Result Correct Classification `[Category A / D]`

> [!CAUTION]
> **Correct Classification**:
> - **Fact `[Category A]`**: ΔMRR = −0.0200, 95% CI = [−0.072, +0.031], p = 0.8480.
> - **Scientifically Valid Statement `[Category A]`**: "The pilot observed a small negative effect on Django, but the effect was NOT statistically significant."
> - **Hypothesis `[Category D]`**: Explanations such as static density or bulk noise are strictly HYPOTHESES to be tested in the full experiment.

### Empirical Measurements for Django vs Seed Corpus `[Category B]`

- Django total files: 7,087 (vs Flask 302, Requests 197)
- Django mean files per commit: 27.91 (vs Flask 5.14, Requests 2.64)
- Django qualifying ratio (2-20 files): 58.7%

---

## 6. Determinism Audit `[Category B]`

Canonical SHA-256 hash comparison across independent execution runs (Run 1, Run 2, Run 3):

| Per-Query JSON Artifact | Run 1 Hash | Run 2 Hash | Run 3 Hash | Identical? |
|---|---|---|---|---|
| `flask/protocol_A/model_A` | `0f81469d0ce8` | `0f81469d0ce8` | `0f81469d0ce8` | **YES** |
| `flask/protocol_A/model_G` | `ec2e0934c042` | `ec2e0934c042` | `ec2e0934c042` | **YES** |
| `requests/protocol_A/model_A` | `5ffca01ff092` | `5ffca01ff092` | `5ffca01ff092` | **YES** |
| `requests/protocol_A/model_G` | `faebb8dcf478` | `faebb8dcf478` | `faebb8dcf478` | **YES** |
| `django/protocol_A/model_A` | `021a4696672d` | `021a4696672d` | `021a4696672d` | **YES** |
| `django/protocol_A/model_G` | `c989cf68bae3` | `c989cf68bae3` | `c989cf68bae3` | **YES** |

**Determinism Audit Result**: 100% IDENTICAL hashes across all runs.

---

## 7. Machinery Validations `[Category B]`

- **Ablation Machinery**: `research/results/ablations/ablation_protocol_A.json` generated automatically.
- **Robustness Machinery**: `research/results/robustness/robustness_analysis.json` generated automatically (sweeping 30d, 180d, 365d, none half-lives; 10, 20, 50 bulk caps).
- **Figure Machinery**: All 10 publication figures generated programmatically via `research/generate_figures.py` (0 hardcoded numbers).
- **Table Machinery**: Automated markdown generation via `research/generate_tables.py`.

---

## 8. Preliminary Hypothesis Assessment `[Category C]`

> [!WARNING]
> This is a PRELIMINARY assessment based on 3 pilot repositories.
> Do NOT present as the final research conclusion.

- Pilot preliminary evidence shows aggregate positive ΔMRR (+0.0939, p=0.0095).
- Effect varies by repository (Flask: +0.2272 p=0.0013; Django: -0.0200 p=0.8480).
- Preliminary status: **PRELIMINARY EVIDENCE SUPPORTIVE ON PILOT SUBSET**. Final verdict requires 12-repo, 5-protocol full experiment.
