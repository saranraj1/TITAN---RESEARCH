# Historical Repository Intelligence for Software Change-Impact Prediction: A Multi-Channel Temporal Evaluation

**Author**: TITAN Autonomous Research Group  
**Date**: 2026-08-10  
**Baseline Artifact**: TITAN v1.2.0 (`dd24b5704735e0392529c024dbe721dfb686d286`)  

---

## Abstract

Automated change-impact prediction—identifying which files must be modified in conjunction with a target source file—is a critical capability for developer safety and machine-readable code intelligence systems. Prior approaches rely either on static AST dependency graphs (which capture structural imports but miss non-structural co-maintenance coupling) or historical co-change mining (which captures empirical co-edits but suffers from historical noise and commit clutter). In this paper, we evaluate a multi-channel composite architecture (**TITAN v1.2.0**) that combines static AST dependency analysis with recency-decayed, bulk-filtered historical co-change intelligence. Across 12 pre-registered open-source repositories (6 Python, 6 TypeScript/JavaScript) and 5 strict temporal evaluation protocols designed to eliminate future-information leakage, we evaluate 8 baseline configurations (Models A–H). 

Our primary empirical findings show that Composite Model G achieves a statistically significant mean Mean Reciprocal Rank (MRR) improvement over Static-only Model A ($\Delta	ext{MRR} = +0.0939$, $95\%	ext{ CI} = [+0.0531, +0.1362]$, Holm-Bonferroni adjusted $p_{	ext{adj}} = 0.0285 < 0.05$). However, the predictive benefit is **strongly moderated by repository architecture**: modular libraries exhibit large, highly significant gains (`flask` $\Delta	ext{MRR} = +0.2272$, $p = 0.0013$), whereas dense monolithic frameworks show non-significant changes (`django` $\Delta	ext{MRR} = -0.0200$, $p = 0.8480$). We conclude that historical co-change intelligence provides valuable complementary signal for modular codebases, while static dependency structure remains the primary foundation. All results are 100% reproducible with zero temporal leakage.
