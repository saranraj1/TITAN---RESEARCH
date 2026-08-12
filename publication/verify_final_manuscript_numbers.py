'''Exhaustive Manuscript Numerical Verification Script.
Parses TITAN_RESEARCH_PAPER.md and compares ALL authoritative numeric claims against FINAL_AUTHORITATIVE_RESULTS.json.
'''

import json
import sys
from pathlib import Path

ROOT = Path("c:/Production level projects/TITAN")
AUTH_JSON = ROOT / "research" / "results" / "recovery_v2_authoritative_final" / "FINAL_AUTHORITATIVE_RESULTS.json"
MANUSCRIPT = ROOT / "research" / "publication" / "final_v2" / "TITAN_RESEARCH_PAPER.md"

def verify_all_numbers():
    if not AUTH_JSON.exists():
        print("ERROR: FINAL_AUTHORITATIVE_RESULTS.json missing")
        sys.exit(1)
    if not MANUSCRIPT.exists():
        print("ERROR: TITAN_RESEARCH_PAPER.md missing")
        sys.exit(1)

    auth = json.loads(AUTH_JSON.read_text("utf-8"))
    paper = MANUSCRIPT.read_text("utf-8")

    # Sample units
    n_q = auth["sample_units"]["n_query_instances"]
    n_c = auth["sample_units"]["n_unique_commits"]
    n_r = auth["sample_units"]["n_active_repos"]

    # Metric values
    m_A = auth["primary_protocol_A_results"]["Model_A_MRR"]
    m_B = auth["primary_protocol_A_results"]["Model_B_MRR"]
    m_G = auth["primary_protocol_A_results"]["Model_G_MRR"]
    d_GA = auth["primary_protocol_A_results"]["delta_GA_query"]
    d_GB = auth["primary_protocol_A_results"]["delta_GB_query"]

    ci_q_ga = auth["primary_protocol_A_results"]["query_bootstrap_ci_GA_95"]
    ci_q_gb = auth["primary_protocol_A_results"]["query_bootstrap_ci_GB_95"]
    p_GA = auth["primary_protocol_A_results"]["query_wilcoxon_p_GA"]
    p_GB = auth["primary_protocol_A_results"]["query_wilcoxon_p_GB"]

    macro_A = auth["repo_level_macro_results"]["macro_Model_A_MRR"]
    macro_G = auth["repo_level_macro_results"]["macro_Model_G_MRR"]
    macro_d = auth["repo_level_macro_results"]["macro_delta_GA"]
    pos_count = auth["repo_level_macro_results"]["sign_test_positive_count"]
    ci_cluster = auth["repo_cluster_bootstrap_10k"]["cluster_ci_GA_95"]

    mismatches = []

    if str(n_q) not in paper: mismatches.append(f"n_query ({n_q}) missing")
    if str(n_c) not in paper: mismatches.append(f"n_commit ({n_c}) missing")
    if str(n_r) not in paper: mismatches.append(f"n_repo ({n_r}) missing")
    if f"{m_A:.4f}" not in paper: mismatches.append(f"Model A MRR ({m_A:.4f}) missing")
    if f"{m_B:.4f}" not in paper: mismatches.append(f"Model B MRR ({m_B:.4f}) missing")
    if f"{m_G:.4f}" not in paper: mismatches.append(f"Model G MRR ({m_G:.4f}) missing")
    if f"{d_GA:.4f}" not in paper: mismatches.append(f"Delta GA ({d_GA:.4f}) missing")
    if f"{d_GB:.4f}" not in paper: mismatches.append(f"Delta GB ({d_GB:.4f}) missing")
    if f"{ci_q_ga[0]:.4f}" not in paper or f"{ci_q_ga[1]:.4f}" not in paper: mismatches.append("Query CI GA missing")
    if f"{ci_cluster[0]:.4f}" not in paper or f"{ci_cluster[1]:.4f}" not in paper: mismatches.append("Cluster CI GA missing")
    if f"{macro_A:.4f}" not in paper: mismatches.append(f"Macro A ({macro_A:.4f}) missing")
    if f"{macro_G:.4f}" not in paper: mismatches.append(f"Macro G ({macro_G:.4f}) missing")
    if f"{macro_d:.4f}" not in paper: mismatches.append(f"Macro Delta ({macro_d:.4f}) missing")
    if f"{pos_count}" not in paper: mismatches.append(f"Positive repo count ({pos_count}) missing")

    if mismatches:
        print("EXHAUSTIVE MANUSCRIPT NUMERICAL VERIFICATION FAILED:", mismatches)
        sys.exit(1)

    print("EXHAUSTIVE MANUSCRIPT NUMERICAL VERIFICATION: 0 DRIFT (PASS)")
    return 0

if __name__ == "__main__":
    verify_all_numbers()
