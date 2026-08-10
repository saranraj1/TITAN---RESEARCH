"""Standalone Research Experiment Runner for Temporal Hold-Out Historical Intelligence."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESEARCH_ROOT = HERE.parent
REPO_ROOT = RESEARCH_ROOT.parent
sys.path.insert(0, str(REPO_ROOT / "src"))
sys.path.insert(0, str(RESEARCH_ROOT))

from titan.query.api import Titan
from baselines.static_only import rank_static_only
from baselines.historical_only import rank_historical_only
from baselines.composite import rank_composite
from bench.scripts.evaluate_historical_prediction import parse_commit_history, build_historical_model, compute_ranking_metrics

def run_experiment(config_path: Path) -> dict:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    print(f"Executing Research Experiment: {config['experiment_name']}...")
    
    corpora = config.get("target_corpora", ["requests", "flask", "django", "nestjs", "vite"])
    hp = config.get("hyperparameters", {})
    max_files = hp.get("max_files_per_commit", 20)
    decay_days = hp.get("decay_half_life_days", 180.0)
    
    results = {}
    for repo_name in corpora:
        repo_path = REPO_ROOT / f"bench/corpus/{repo_name}"
        if not repo_path.exists():
            continue
            
        print(f"\n--- Processing {repo_name} ---")
        commits = parse_commit_history(repo_path)
        split_idx = int(len(commits) * config["split_ratio"]["train"])
        train_commits = commits[:split_idx]
        test_commits = commits[split_idx:]
        
        hist_model = build_historical_model(train_commits, max_files_per_commit=max_files, half_life_days=decay_days)
        
        t = Titan(repo_path)
        t.index()
        known_files = {e[0] for e in t.ledger.current_entries() if not e[0].startswith("@")}
        
        # Collect test queries
        test_queries = []
        for c in test_commits:
            valid_files = [f for f in c["files"] if f in known_files]
            if len(valid_files) >= 2:
                for q_file in valid_files:
                    ground_truth = set(valid_files) - {q_file}
                    test_queries.append((q_file, ground_truth))
                    
        # Static distances map
        eng = t.engine()
        dep_rel = eng.rels.get("depends")
        rev_adj = {}
        fwd_adj = {}
        if dep_rel is not None:
            for row in dep_rel.rows:
                fwd_adj.setdefault(row[0], []).append(row[1])
                rev_adj.setdefault(row[1], []).append(row[0])
                
        def get_static_distances(fpath: str) -> dict[str, int]:
            fid = t._fid(fpath)
            if fid is None:
                return {}
            distances = {}
            seen = {fid}
            frontier = [fid]
            d = 0
            while frontier and d < 6:
                d += 1
                nxt = []
                for u in frontier:
                    for v in set(rev_adj.get(u, ())) | set(fwd_adj.get(u, ())):
                        if v not in seen:
                            seen.add(v)
                            nxt.append(v)
                            name = t._name(v)
                            if name:
                                distances[name] = d
                frontier = nxt
            return distances

        # Run models
        model_ranks = {"static_only": [], "historical_only": [], "composite": []}
        for q_file, gt in test_queries:
            static_d = get_static_distances(q_file)
            
            # Model A
            rank_a = rank_static_only(q_file, static_d, known_files)
            model_ranks["static_only"].append((rank_a, gt))
            
            # Model B
            rank_b = rank_historical_only(q_file, hist_model, known_files)
            model_ranks["historical_only"].append((rank_b, gt))
            
            # Model C
            rank_c = rank_composite(q_file, static_d, hist_model, known_files)
            model_ranks["composite"].append((rank_c, gt))
            
        repo_metrics = {}
        for mname, data in model_ranks.items():
            metrics = compute_ranking_metrics(data)
            repo_metrics[mname] = metrics
            print(f"  {mname:16s} | P@1={metrics['p1']:.3f} | P@5={metrics['p5']:.3f} | R@5={metrics['r5']:.3f} | MRR={metrics['mrr']:.3f} | NDCG@5={metrics['ndcg5']:.3f}")
            
        results[repo_name] = repo_metrics
        t.close()
        
    out_file = RESEARCH_ROOT / "results/evaluation_metrics.json"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved research results to {out_file}")
    return results

if __name__ == "__main__":
    cfg = RESEARCH_ROOT / "configs/default_eval.json"
    run_experiment(cfg)
