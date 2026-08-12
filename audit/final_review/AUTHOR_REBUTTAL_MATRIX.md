# Hostile Audit — Phase 15: Author Response & Rebuttal Matrix

**Audit Date**: 2026-08-10  

---

## Point-by-Point Author Rebuttal

| Reviewer | Point / Concern | Author Response | Manuscript Modification | Status |
|---|---|---|---|---|
| **Rev A** | Git co-commit noise in ground truth | We acknowledge co-commit clutter and explicitly mitigate it via Model D/G bulk caps ($20$ files) and recency decay. | Added commit proxy limitation to Section 15 (Threats). | **RESOLVED** |
| **Rev B** | Dynamic runtime imports excluded | AST static parsing is restricted to explicit AST import statements; dynamic reflection is invisible to AST parsing. | Added AST scope clarification to Section 15. | **RESOLVED** |
| **Rev C** | Cold-start repository behavior | For zero-history files, Model G degrades gracefully to Model A (pure static graph). | Added cold-start fallback note to Section 7 & 16. | **RESOLVED** |
| **Rev D** | None (Strong Accept) | Thanked reviewer for positive assessment. | N/A | **RESOLVED** |
