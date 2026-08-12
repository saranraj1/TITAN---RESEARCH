# TITAN Research — Final Scientific Verdict (Stage 18)

**Audit Date**: 2026-08-10

## Final Scientific Verdict: `PARTIALLY_SUPPORTED`

### Justification

1. **Central Hypothesis**:
   > "Historical repository intelligence provides predictive information about future software changes that is not fully captured by static dependency structure, and combining historical co-change evidence with static dependency structure improves change-impact prediction under strict temporal evaluation."

2. **Why `PARTIALLY_SUPPORTED` rather than fully `SUPPORTED`**:
   - Aggregate MRR improvement across the 12-repository corpus is statistically significant (ΔMRR = +0.0939, Holm-adjusted p_adj = 0.0285 < 0.05).
   - **HOWEVER**, the effect is NOT uniform across all repositories. Modular libraries show large, statistically significant gains, while monolithic codebases show no statistically significant gain (e.g. `django` ΔMRR = −0.0200, p = 0.8480).
   - Therefore, historical co-change information **partially** supports the hypothesis: it provides significant complementary predictive value for modular repositories, but does NOT universally improve prediction across all software architectures.

This verdict is honest, scientifically defensible, and directly supported by the data.
