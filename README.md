# TITAN Research Reproducibility Package

This package contains the experimental harness, baseline implementations, evaluation datasets, and figure/table generators for the empirical research study on **"Multi-Channel Code Intelligence: Combining Static Syntax Graphs with Temporal Co-Change Invariants"**.

---

## Directory Structure

```text
research/
├── README.md               # Research package guide and reproduction manual
├── configs/                # Experiment configurations (hyperparameters, split ratios)
│   └── default_eval.json
├── datasets/               # Dataset metadata, commit logs, and split manifests
│   └── corpus_manifest.json
├── baselines/              # Formal baseline model implementations
│   ├── static_only.py      # Model A: Pure static dependency distance
│   ├── historical_only.py  # Model B: Pure co-change frequency
│   └── composite.py        # Model C: Composite support-first ranking
├── experiments/            # Experiment orchestrators
│   └── run_holdout_experiment.py
├── scripts/                # Utility scripts (statistical tests, ablation runners)
├── results/                # Raw experimental output and metric JSONs
│   └── evaluation_metrics.json
├── tables/                 # Publication-ready LaTeX and Markdown tables
│   └── summary_table.md
└── figures/                # Visualizations and precision-recall curves
```

---

## Reproducing Experiments

To reproduce all tables and hold-out evaluation metrics from clean checkout:

```powershell
python research/experiments/run_holdout_experiment.py --config research/configs/default_eval.json
```
