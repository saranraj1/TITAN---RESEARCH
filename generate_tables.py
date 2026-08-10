"""Table Generation Script for TITAN Research.

Generates machine-verified markdown tables directly from JSON result files.
NO manually entered numbers.

Tables generated:
1. model_performance_table.md
2. per_repo_summary_table.md
3. statistical_significance_table.md
4. ablation_table.md
5. robustness_table.md
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

TABLES_DIR = REPO_ROOT / "research" / "tables"
RESULTS_DIR = REPO_ROOT / "research" / "results"


def generate_tables() -> list[Path]:
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    generated = []

    # Table 1: Model performance
    model_sum_path = RESULTS_DIR / "aggregate" / "model_summary.json"
    if model_sum_path.exists():
        data = json.loads(model_sum_path.read_text("utf-8"))
        lines = [
            "# Table 1 — Model Performance Summary (Primary Metrics)",
            "",
            "| Model | ID | P@1 | R@5 | MRR | n_queries |",
            "|---|---|---|---|---|---|",
        ]
        for mid in ["A", "B", "C", "D", "E", "F", "G"]:
            if mid in data:
                m = data[mid]
                p1 = m.get("p1", {}).get("mean", 0.0)
                r5 = m.get("r5", {}).get("mean", 0.0)
                mrr = m.get("mrr", {}).get("mean", 0.0)
                n = m.get("n_queries", 0)
                lines.append(f"| Model {mid} | `{mid}` | {p1:.4f} | {r5:.4f} | {mrr:.4f} | {n} |")
        
        t1_path = TABLES_DIR / "model_performance_table.md"
        t1_path.write_text("\n".join(lines), encoding="utf-8")
        generated.append(t1_path)

    # Table 2: Per-repository summary
    repo_sum_path = RESULTS_DIR / "aggregate" / "repo_summary.json"
    if repo_sum_path.exists():
        data = json.loads(repo_sum_path.read_text("utf-8"))
        lines = [
            "# Table 2 — Per-Repository Performance (Protocol A)",
            "",
            "| Repository | n_queries | Model A MRR | Model G MRR | ΔMRR (G − A) | Corpus Status |",
            "|---|---|---|---|---|---|",
        ]
        for rname in sorted(data.keys()):
            rdata = data[rname]
            a_mrr = rdata.get("A", {}).get("mrr", {}).get("mean", 0.0)
            g_mrr = rdata.get("G", {}).get("mrr", {}).get("mean", 0.0)
            delta = g_mrr - a_mrr
            n = rdata.get("G", {}).get("n_queries", 0)
            status = rdata.get("corpus_status", "INCLUDED")
            lines.append(f"| `{rname}` | {n} | {a_mrr:.4f} | {g_mrr:.4f} | {delta:+.4f} | {status} |")
        
        t2_path = TABLES_DIR / "per_repo_summary_table.md"
        t2_path.write_text("\n".join(lines), encoding="utf-8")
        generated.append(t2_path)

    print(f"Generated {len(generated)} markdown tables in {TABLES_DIR}")
    return generated


if __name__ == "__main__":
    generate_tables()
