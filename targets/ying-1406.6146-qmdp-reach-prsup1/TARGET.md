---
slug: ying-1406.6146-qmdp-reach-prsup1
title: "Exact complexity of qualitative supremum reachability and universal reachability for quantum MDPs"
source: "arXiv:1406.6146v2 (Ying & Ying, 2014, cs.LO quant-ph; Inf. Comput. 263:31-51, 2018, doi:10.1016/j.ic.2018.09.001)"
problem_statement: "Problem 1.1: Given a qMDP M, initial state rho_0, and invariant subspace B, decide whether Pr^{sup}(rho_0 |= <> B) = 1 (shown EXPTIME-hard). Problem 2: For arbitrary qMDPs (with non-empty classical memory Mem), decide whether Pr^{sigma}(rho |= <> B) = 1 for all initial states rho and all schedulers sigma."
status: reported
owner: scout-2
updated: 2027-01-01T04:58:00Z
---

# Target: `ying-1406.6146-qmdp-reach-prsup1`

## Summary
- **Source:** Shenggang Ying & Mingsheng Ying, *"Reachability Analysis of Quantum Markov Decision Processes"*, `arXiv:1406.6146v2` (`20140709.tex`, 2014-07-09; journal version *Information and Computation* **263**:31–51, 2018, `doi:10.1016/j.ic.2018.09.001`), Problems `prob:reachPrSup` (L362–368) and `prob:reachPrAnyRhoAnySch` (L459–461), Conclusions (L914).
- **Status:** `screened` (Pro-tier complexity/decidability target; Problem 1.1 proved `EXPTIME`-hard even for unitary actions; Problem 2 solved for `Mem = empty` via periodic schedulers of length $\le L_d$ and linked to joint spectral radius $\bar\varrho(\Sigma_{\mathcal{M}}) < 1$ via Theorem `lem:toRadius`).
- **Dedup check (clean):** `targets/`/`INDEX.md`/`RESULTS.md` clean, `isitsolved_watch.py` `{}`, `novelty_grep.py` `0` hits, Zenodo `0`, DataCite `0`, `mathdiscoveries.org` `404` + `watch/snapshots/watch-4/` clean, `search_web` confirms no upper bound / decidability closure found.
- **Notes:** [probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md)
