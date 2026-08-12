# TITAN Research — Evidence Inventory & Provenance Matrix

**Date**: 2026-08-10  
**Baseline Tag**: `v1.2.0` (`8d539c6226e0e671520174afcd31129718312fa9`)  
**Repository HEAD**: `672f4225fccd17556af774b7048dba345a9b3082`  
**Production Code Diff**: `0 lines` (100% Immutability Confirmed across 44 files in `src/titan/`)  

---

## 1. Production Code Immutability Hashes

| Path | SHA-256 Hash |
|---|---|
| `src/titan/__init__.py` | `d73eca837857ef5bcf1fb2a242ecd11f75d1d5e0bc5a6dd541ca8ad88ddda4f6` |
| `src/titan/__main__.py` | `473852486bc62e6eba23c371c1b74e5e0f6f50e1f00631980181afac4a180084` |
| `src/titan/adapters/__init__.py` | `29599d60f49cc3f2ec26aea822b50a0a88671cac5af7d9d16f692ff029909941` |
| `src/titan/adapters/base.py` | `2119b8a1bd0475b280dab527f2b502459b0a704dc7353c345526d24d13c00df2` |
| `src/titan/adapters/protocol.py` | `b4dc2ef255783dcb9ddb739fdb20903df1724200d76873189cebd7fc18307e0d` |
| `src/titan/cli.py` | `8910bc71f68d5419dba5d0a57bba895a9214fe5dfefd42f8d7149d1697f72fd2` |
| `src/titan/codec.py` | `2de5ed7a24648acf679de3b7eebeba0535349c499970313bb96e28f6e9547974` |
| `src/titan/compress.py` | `3126dae68ff440f69a9a019aaf4b0f7326784b8df453bec05d83ae57b5255831` |
| `src/titan/config.py` | `bdf8d8075acd4332d4d726b7441240b2f37cb01532d818311c65917ca5ff79b2` |
| `src/titan/datalog/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `src/titan/datalog/builtins.py` | `c5598ce1d18d549771170b981c7ca9cb1adebf5733616f3e43dba5c04a53a302` |
| `src/titan/datalog/engine.py` | `44a4877591b4048cc58b03b75a2cad5679ed4e65a11d226e67d6f20f2e0f65b2` |
| `src/titan/datalog/parser.py` | `f1de9e50f07d65258a1314b2019ffeadb4100f686fe669ef24d9dbf9fe840847` |
| `src/titan/datalog/provenance.py` | `67cca4fb8b515778f710e0557aeacb954daa00143d78ec245c792c8c57431b53` |
| `src/titan/extract/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `src/titan/extract/base.py` | `bff8c7b3e9004cdca107ee997cde65d56bb70867c87700b134df93d6ba49b307` |
| `src/titan/extract/filefacts.py` | `7e5469e37da5015455509cc7699a51f5e62a338c0281f5278dc639bc77ec75b1` |
| `src/titan/extract/gitextract.py` | `ce2eebe02c0b6bedc3c5c687cd9761324c9bbd52735706ac36e72d14656d89e5` |
| `src/titan/extract/jsextract.py` | `2d7973fca92edc0fcd6506976f404e5a7813f34af94aa9c6bf3413f45501b146` |
| `src/titan/extract/pyextract.py` | `577c92f64cc63e230aaa0f8936a21e594bb33a5a89a90432b539c2e93a2eaf71` |
| `src/titan/extract/tsextract.py` | `9af5310da0fe81a5b9a5d5fae5d25a8ceef0d2707c111291cb2fd492f83dd310` |
| `src/titan/hashing.py` | `d263433c660d2f692cadc73e5685197c6551cccb4746e46162b85d89dbb5353b` |
| `src/titan/ingest/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `src/titan/ingest/merkle.py` | `1669fca188d36e14e77efcec5aab3da3f33e5a8722c03691850ee4d4e7d517cf` |
| `src/titan/ingest/walker.py` | `1943da572ac6d4e191a95f74c9fde4a5aa231de543ed954e6f11fe6f7ac89445` |
| `src/titan/intern.py` | `882c23bac554949117a82a3b00f48f86dd26b87268c11db93847d6d723a28a6b` |
| `src/titan/ledger/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `src/titan/ledger/frames.py` | `49f3803eb89a55a121a3acca97598ed61754986aa287e06c5c2150a30f8e1f25` |
| `src/titan/ledger/manifest.py` | `1203dbce45e466220dec35c8d6568ba99c25e19b66bde01e22eb14368dc32643` |
| `src/titan/ledger/segments.py` | `68be1c08f56adb6d257f54929a84ba5accc0b6b98c957f77b3493fb0fb2b4561` |
| `src/titan/ledger/store.py` | `009a883d4a4398bbc0d1150073987d843994d06e6d5a6e4c10dabd9920b5747d` |
| `src/titan/narrate/__init__.py` | `70b1a31149d921107abf1657152085bc07d5852ee27f636246a08ebf692bfeaf` |
| `src/titan/narrate/backend.py` | `3fccb175b9136002bead30da15a52fa7b822e15e446b9ac24fcdf8dcef43333b` |
| `src/titan/narrate/guard.py` | `430c42df96d8b303ba3f525bfcb3cb1e9d3d28eb6765ecbc279e27d101abb68d` |
| `src/titan/narrate/prompt.py` | `f8e8fb8ef163f4cfad66d30076dc00232d4882d77308971c4d665dce08a455e6` |
| `src/titan/paths.py` | `473bd5bb0bf9d97d24c9b704b4ccc1f8af0c786958f3577f55b6a068be5ab188` |
| `src/titan/query/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `src/titan/query/api.py` | `7decc59978cda4978e175e24ccb2e09d3e1e69e1760cf8dc8689bc146e6e8ba1` |
| `src/titan/query/diff.py` | `39c4d5983a64e70605a68329ca0c3f42a79ac0b2c3972a7013a15b41ab9f4850` |
| `src/titan/query/explain.py` | `c1972cdc4e8225297a70195b29d0798feba08f378808042b749eea29c34b9475` |
| `src/titan/query/format.py` | `bb0325cd6c175b4270c312772ffd6d3ffbfccdbb5f84d9084708b3c7fdd8e9f7` |
| `src/titan/query/planning.py` | `1abf0302fd095c9be6b5aa2da8c2b003e97bd89edf836a0001f2c08975fc551d` |
| `src/titan/query/simulation.py` | `391a6dbcf68b52dc5d331908495ed9c786de8c1e06529fbe7579e944ceaa4ad4` |
| `src/titan/query/validation.py` | `d962386f80e6f1654530a1c3c3e17727ad4d67f81386f62e9784ff831b1b2b4d` |

---

## 2. Research Evidence Inventory & Provenance Matrix

This matrix maps every paper claim category to its underlying dataset, repository, protocol, research model, query population, statistical test, raw machine-readable JSON artifact, generating script, figure/table, and target manuscript section.

| Claim ID | Claim Summary | Category | Dataset / Repos | Protocols | Models | Query Count | Statistical Test | Raw Artifact | Generating Script | Fig / Table | Paper Section |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **CLM-01** | Historical intelligence improves file change prediction on aggregate ($\Delta\text{MRR} = +0.0939$) | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | A vs G | 1,306 aligned pairs | Paired Wilcoxon, Holm-adjusted $p=0.0285$ | `research/results/statistics/statistical_analysis.json` | `research/run_full_experiment.py` | Table 2, Fig 1 | Section 12 (Results) |
| **CLM-02** | Benefit of co-change is architecture-dependent (modular gains up to +0.2272; monoliths like Django show non-significant -0.0200) | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | A vs G | Per-repo sub-populations | Per-repo bootstrap CIs & Wilcoxon | `research/results/aggregate/repo_summary.json` | `research/run_full_experiment.py` | Table 3, Fig 3 | Section 12 & 15 |
| **CLM-03** | Composite Model G outperforms Models A, B, C, D, E, F across all 5 temporal split protocols | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | A–G | 1,306 aligned pairs | Model-wise bootstrap CIs | `research/results/aggregate/model_summary.json` | `research/run_full_experiment.py` | Table 2, Fig 2 | Section 12 (Results) |
| **CLM-04** | Static dependency graph is the primary contributor; co-change adds complementary signal | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | Factor Ablations | Factor sub-models | Component delta comparison | `research/results/ablations/factor_ablation.json` | `research/run_metrics.py` | Table 5, Fig 4 | Section 13 (Ablation) |
| **CLM-05** | Half-life and bulk-threshold parameter stability across sweeps (30d–365d, 5–50 cap) | `[Category A]` | 12 Open-Source Repos | A | Model G variants | Protocol A query set | Parameter sensitivity sweep | `research/results/robustness/robustness_analysis.json` | `scratch/run_pilot_robustness.py` | Table 6, Figs 5–6 | Section 14 (Robustness) |
| **CLM-06** | Zero temporal leakage across all 12 repositories under 9 adversarial red-team checks | `[Category B]` | 12 Open-Source Repos | A, B, C, D, E | All | Full corpus history | 9 Temporal Leakage Verifiers | `research/results/leakage_report.json` | `research/verify_no_leakage.py` | Table 8 | Section 8 & 16 |
| **CLM-07** | 100% byte-for-byte determinism across 3 independent execution runs | `[Category B]` | 12 Open-Source Repos | A, B, C, D, E | A–H | All per-query JSONs | SHA-256 identity check | `research/results/experiment_manifest.json` | `research/run_full_experiment.py` | Audit Report | Section 20 |
| **CLM-08** | Production TITAN v1.2.0 implementation (Model H) is mathematically identical to Model G ($G \equiv H$) | `[Category B]` | 12 Open-Source Repos | A, B, C, D, E | G vs H | 1,306 aligned pairs | Exact metric identity | `research/audit/checkpoints/07_models.json` | `research/audit/run_stages6_10.py` | Table 2 | Section 7 & 12 |
| **CLM-09** | TITAN provides machine-readable change-impact context for integration with AI coding agents | `[Category D]` | N/A (Architecture) | N/A | N/A | N/A | Future agent productivity trials | `docs/guides/validation-targets.md` | N/A | System Diagram | Section 2 & 17 |

---

## 3. Inventory of Executable Evidence Generator Scripts

1. `research/run_full_experiment.py`: Primary execution harness for Models A–H across all 12 repos and 5 protocols.
2. `research/verify_no_leakage.py`: Adversarial temporal leakage verification harness (9 leakage checks).
3. `research/generate_figures.py`: Generates 10 high-DPI publication figures from raw JSON data.
4. `research/generate_tables.py`: Generates publication Markdown tables from raw JSON data.
5. `research/audit/final_research_gate.py`: 19-check automated research audit gate.
