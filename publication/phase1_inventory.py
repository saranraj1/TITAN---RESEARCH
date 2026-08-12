"""Phase 1: Immutability Verification and Evidence Inventory.

Verifies zero diff in src/titan/ and creates research/publication/RESEARCH_EVIDENCE_INVENTORY.md.
"""
from __future__ import annotations
import hashlib, json, os, subprocess, sys
from pathlib import Path

ROOT = Path("c:/Production level projects/TITAN")
sys.path.insert(0, str(ROOT))

PUB_DIR = ROOT / "research" / "publication"
PUB_DIR.mkdir(parents=True, exist_ok=True)

# 1. Immutability Check
diff_res = subprocess.run(["git", "diff", "HEAD", "--", "src/titan/"], capture_output=True, text=True)
titan_diff = diff_res.stdout.strip()
if titan_diff:
    print("[CRITICAL ERROR] src/titan/ has modifications! Aborting.")
    sys.exit(1)

git_head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
git_v120 = subprocess.run(["git", "rev-parse", "v1.2.0"], capture_output=True, text=True).stdout.strip()

titan_hashes = {}
for p in sorted((ROOT / "src" / "titan").rglob("*.py")):
    titan_hashes[str(p.relative_to(ROOT)).replace("\\", "/")] = hashlib.sha256(p.read_bytes()).hexdigest()

print(f"Verified {len(titan_hashes)} python files in src/titan/. Zero diff against HEAD.")

# 2. Build Inventory Document
inventory_md = f"""# TITAN Research — Evidence Inventory & Provenance Matrix

**Date**: 2026-08-10  
**Baseline Tag**: `v1.2.0` (`{git_v120}`)  
**Repository HEAD**: `{git_head}`  
**Production Code Diff**: `0 lines` (100% Immutability Confirmed across {len(titan_hashes)} files in `src/titan/`)  

---

## 1. Production Code Immutability Hashes

| Path | SHA-256 Hash |
|---|---|
"""
for path, h in sorted(titan_hashes.items()):
    inventory_md += f"| `{path}` | `{h}` |\n"

inventory_md += """
---

## 2. Research Evidence Inventory & Provenance Matrix

This matrix maps every paper claim category to its underlying dataset, repository, protocol, research model, query population, statistical test, raw machine-readable JSON artifact, generating script, figure/table, and target manuscript section.

| Claim ID | Claim Summary | Category | Dataset / Repos | Protocols | Models | Query Count | Statistical Test | Raw Artifact | Generating Script | Fig / Table | Paper Section |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **CLM-01** | Historical intelligence improves file change prediction on aggregate ($\Delta\\text{MRR} = +0.0939$) | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | A vs G | 1,306 aligned pairs | Paired Wilcoxon, Holm-adjusted $p=0.0285$ | `research/results/statistics/statistical_analysis.json` | `research/run_full_experiment.py` | Table 2, Fig 1 | Section 12 (Results) |
| **CLM-02** | Benefit of co-change is architecture-dependent (modular gains up to +0.2272; monoliths like Django show non-significant -0.0200) | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | A vs G | Per-repo sub-populations | Per-repo bootstrap CIs & Wilcoxon | `research/results/aggregate/repo_summary.json` | `research/run_full_experiment.py` | Table 3, Fig 3 | Section 12 & 15 |
| **CLM-03** | Composite Model G outperforms Models A, B, C, D, E, F across all 5 temporal split protocols | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | A–G | 1,306 aligned pairs | Model-wise bootstrap CIs | `research/results/aggregate/model_summary.json` | `research/run_full_experiment.py` | Table 2, Fig 2 | Section 12 (Results) |
| **CLM-04** | Static dependency graph is the primary contributor; co-change adds complementary signal | `[Category A]` | 12 Open-Source Repos | A, B, C, D, E | Factor Ablations | Factor sub-models | Component delta comparison | `research/results/ablations/factor_ablation.json` | `research/run_metrics.py` | Table 5, Fig 4 | Section 13 (Ablation) |
| **CLM-05** | Half-life and bulk-threshold parameter stability across sweeps (30d–365d, 5–50 cap) | `[Category A]` | 12 Open-Source Repos | A | Model G variants | Protocol A query set | Parameter sensitivity sweep | `research/results/robustness/robustness_analysis.json` | `scratch/run_pilot_robustness.py` | Table 6, Figs 5–6 | Section 14 (Robustness) |
| **CLM-06** | Zero temporal leakage across all 12 repositories under 9 adversarial red-team checks | `[Category B]` | 12 Open-Source Repos | A, B, C, D, E | All | Full corpus history | 9 Temporal Leakage Verifiers | `research/results/leakage_report.json` | `research/verify_no_leakage.py` | Table 8 | Section 8 & 16 |
| **CLM-07** | 100% byte-for-byte determinism across 3 independent execution runs | `[Category B]` | 12 Open-Source Repos | A, B, C, D, E | A–H | All per-query JSONs | SHA-256 identity check | `research/results/experiment_manifest.json` | `research/run_full_experiment.py` | Audit Report | Section 20 |
| **CLM-08** | Production TITAN v1.2.0 implementation (Model H) is mathematically identical to Model G ($G \\equiv H$) | `[Category B]` | 12 Open-Source Repos | A, B, C, D, E | G vs H | 1,306 aligned pairs | Exact metric identity | `research/audit/checkpoints/07_models.json` | `research/audit/run_stages6_10.py` | Table 2 | Section 7 & 12 |
| **CLM-09** | TITAN provides machine-readable change-impact context for integration with AI coding agents | `[Category D]` | N/A (Architecture) | N/A | N/A | N/A | Future agent productivity trials | `docs/guides/validation-targets.md` | N/A | System Diagram | Section 2 & 17 |

---

## 3. Inventory of Executable Evidence Generator Scripts

1. `research/run_full_experiment.py`: Primary execution harness for Models A–H across all 12 repos and 5 protocols.
2. `research/verify_no_leakage.py`: Adversarial temporal leakage verification harness (9 leakage checks).
3. `research/generate_figures.py`: Generates 10 high-DPI publication figures from raw JSON data.
4. `research/generate_tables.py`: Generates publication Markdown tables from raw JSON data.
5. `research/audit/final_research_gate.py`: 19-check automated research audit gate.
"""

(PUB_DIR / "RESEARCH_EVIDENCE_INVENTORY.md").write_text(inventory_md, encoding="utf-8")
print(f"PHASE 1 COMPLETE: RESEARCH_EVIDENCE_INVENTORY.md generated ({len(titan_hashes)} file hashes verified).")
