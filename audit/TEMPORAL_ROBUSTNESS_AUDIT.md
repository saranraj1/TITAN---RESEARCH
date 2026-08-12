# TITAN Research — Temporal Protocol Robustness Audit (Stage 6)

**Audit Date**: 2026-08-10

Verifies that model improvements are consistent across all five temporal split protocols.

## Protocol Performance Matrix

| Protocol | Description | n_queries | Model G MRR | Model A MRR | ΔMRR | 95% CI | p-value | Direction |
|---|---|---|---|---|---|---|---|---|
| Protocol A | 80/20 Chronological | 251 | 0.6397 | 0.5458 | +0.0939 | [0.0521, 0.1347] | 0.0176 | **POSITIVE** |
| Protocol B | 70/30 Chronological | 347 | 0.6258 | 0.5434 | +0.0824 | [0.0482, 0.1170] | 0.0007 | **POSITIVE** |
| Protocol C | 90/10 Chronological | 160 | 0.6622 | 0.5858 | +0.0765 | [0.0263, 0.1282] | 0.0521 | **POSITIVE** |
| Protocol D | Rolling Window | 353 | 0.5755 | 0.4392 | +0.1363 | [0.0988, 0.1734] | 0.0000 | **POSITIVE** |
| Protocol E | 2-Year Recent | 195 | 0.5683 | 0.3777 | +0.1906 | [0.1398, 0.2416] | 0.0000 | **POSITIVE** |
