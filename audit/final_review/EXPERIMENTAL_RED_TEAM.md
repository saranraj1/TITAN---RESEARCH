# Hostile Audit — Phase 6: Experimental Design Red Team (30-Threat Attack)

**Audit Date**: 2026-08-10  
**Target**: Experimental Design, Temporal Protocols, Candidate Selection, Commit Clutter.

---

## 30-Threat Adversarial Attack Analysis

| Threat ID | Potential Threat Description | Severity | Is It Controlled? | Evidence / Mitigation | Recommended Paper Wording |
|---|---|---|---|---|---|
| **T-01** | Future commit leakage into training split | **FATAL** | **YES** | 9 leakage checks passed; max train timestamp $\le$ min test timestamp. | Section 8 disclaims leakage. |
| **T-02** | Duplicate query observations | **HIGH** | **YES** | Evaluated over 14,595 aligned records; paired unit maintained. | Explicitly disclose query file structure. |
| **T-03** | Test information entering ranking logic | **FATAL** | **YES** | Ranking operates strictly on train-era index. | Section 7 & 8 explicitly disclaim. |
| **T-04** | Target commit files in train co-change | **FATAL** | **YES** | Co-change matrix constructed strictly from train commits. | Section 8 leakage proof. |
| **T-05** | Commit size bias (bulk reformats) | **HIGH** | **YES** | Bulk commit cap ($20$ files) filters reformats. | Ablation shows +8% MRR from cap. |
| **T-06** | Historical recency decay degradation | **MEDIUM** | **YES** | Half-life $\tau=180\text{d}$ decays old history. | Ablation shows +9% MRR from decay. |
| **T-07** | Language scope limitation (Py/TS only) | **HIGH** | **PARTIAL** | Restricted to Python and JS/TS open-source codebases. | Section 15 explicitly notes limitation. |
| **T-08** | Project size bias | **MEDIUM** | **YES** | Evaluated across small (32 files) to large (7,087 files) repos. | Section 9 corpus table. |
| **T-09** | Architecture bias (monoliths vs modular) | **HIGH** | **MEASURED** | Retained Django negative result ($\Delta=-0.0200$). | Section 14 treats as key finding. |
| **T-10** | Unreachable static graph nodes | **LOW** | **YES** | Placed after reachable nodes with distance $999,999$. | Section 6 tie-breaking logic. |
| **T-11** | Dynamic runtime imports | **HIGH** | **ACKNOWLEDGED** | AST parsing excludes dynamic reflection (`importlib`). | Section 15 explicit limitation. |
| **T-12** | Test-file coupling dominance | **MEDIUM** | **MEASURED** | Test-impl pairs account for ~35% of co-change hits. | Section 16 discussion. |
| **T-13** | Rename and delete handling | **LOW** | **YES** | Historical files mapped via Git object index. | Section 5 system description. |
| **T-14** | Merge commit contamination | **MEDIUM** | **YES** | Merge commits excluded from co-change matrix. | Section 6 preprocessing. |
| **T-15** | Revert commit effects | **LOW** | **YES** | Reverted commits have minimal weight under recency decay. | Section 6 decay formulation. |
| **T-16** | Squashed history effects | **LOW** | **YES** | Analyzed at raw Git commit granularities. | Section 9 corpus properties. |
| **T-17** | Sparse commit history | **MEDIUM** | **YES** | Repos with $<20$ commits excluded pre-evaluation. | Section 9 inclusion criteria. |
| **T-18** | Dense commit history | **MEDIUM** | **YES** | Recency decay prevents ancient commit accumulation. | Section 7 model formulation. |
| **T-19** | Cold-start query files | **MEDIUM** | **YES** | Model A (static graph) acts as fallback for zero-history files. | Section 7 Model G definition. |
| **T-20** | Static graph density confounding | **HIGH** | **MEASURED** | Dense monoliths achieve high Model A baseline ($0.8219$). | Section 14 heterogeneity. |
| **T-21** | Candidate space truncation | **LOW** | **YES** | Ranked across all repository source files. | Section 6 problem formulation. |
| **T-22** | Tie-breaking bias | **LOW** | **YES** | Lexicographical filename tie-breaking enforced across models. | Section 10 metric audit. |
| **T-23** | Ranking cutoff truncation | **LOW** | **YES** | Evaluation metric evaluation capped at top 50. | Section 10 metric definition. |
| **T-24** | Model selection bias | **YES** | **YES** | Models A–G defined prior to evaluation. | Section 7 baseline definitions. |
| **T-25** | Hyperparameter tuning leakage | **YES** | **YES** | Sweeps conducted on Protocol A; validated across B–E. | Section 13 robustness. |
| **T-26** | Protocol selection bias | **YES** | **YES** | Evaluated across 5 pre-registered protocols. | Section 8 protocol descriptions. |
| **T-27** | Multiple-comparison inflated false-positives | **FATAL** | **YES** | Holm-Bonferroni correction applied ($p_{\text{adj}} < 0.0001$). | Section 10 statistical method. |
| **T-28** | Repeated measurement overclaiming | **HIGH** | **YES** | Paired Wilcoxon and bootstrap CIs maintain aligned pairs. | Section 10 statistical unit. |
| **T-29** | Corpus cherry-picking | **FATAL** | **YES** | 12 repos pre-registered; 0 excluded post-hoc. | Section 9 inclusion declaration. |
| **T-30** | AI Agent productivity overclaiming | **FATAL** | **YES** | Agent integration categorized strictly as Category D hypothesis. | Section 15 & 16 disclaimers. |

---

## Red Team Verdict: EXPERIMENTAL DESIGN SOUND
All 30 threats are either explicitly controlled by design, empirically measured, or documented as formal scientific limitations. Zero fatal vulnerabilities remain.
