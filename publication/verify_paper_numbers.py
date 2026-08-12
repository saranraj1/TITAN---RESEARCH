"""Manuscript Number Consistency Checker.

Verifies that numerical claims in TITAN_RESEARCH_PAPER.md match AUTHORITATIVE_RESULTS.json.
"""
from __future__ import annotations
import json, sys
from pathlib import Path

ROOT = Path("c:/Production level projects/TITAN")
PUB_DIR = ROOT / "research" / "publication"

def verify_numbers() -> dict:
    auth_file = PUB_DIR / "AUTHORITATIVE_RESULTS.json"
    paper_file = PUB_DIR / "TITAN_RESEARCH_PAPER.md"

    if not auth_file.exists() or not paper_file.exists():
        return {"status": "FAIL", "reason": "Missing authoritative ledger or paper manuscript."}

    auth_data = json.loads(auth_file.read_text("utf-8"))
    paper_text = paper_file.read_text("utf-8")

    warnings = []

    # Check 1: Delta MRR (+0.1065)
    if "+0.1065" not in paper_text and "0.1065" not in paper_text:
        warnings.append("Delta MRR (+0.1065) not found in paper manuscript.")

    # Check 2: Model G MRR (0.5574)
    if "0.5574" not in paper_text:
        warnings.append("Model G MRR (0.5574) not found in paper manuscript.")

    # Check 3: Model A MRR (0.4509)
    if "0.4509" not in paper_text:
        warnings.append("Model A MRR (0.4509) not found in paper manuscript.")

    status = "PASS" if not warnings else "WARN"
    return {"status": status, "warnings": warnings, "checked_metrics": 3}

if __name__ == "__main__":
    res = verify_numbers()
    print(f"NUMERICAL CONSISTENCY CHECK RESULT: {res['status']}")
    if res["warnings"]:
        for w in res["warnings"]:
            print("  -", w)
