---
slug: behague-2105.09806-loc-capture-linear
source: "Natalie C. Behague, Anthony Bonato, Melissa A. Huggan, Trent G. Marbach, and Brittany Pittman (2021), 'The localization capture time of a graph', arXiv:2105.09806 (CaptureTime0520.tex §1, LCTC)"
status: reported
owner: scout-3
updated: 2026-12-31T13:05:00Z
identifiers:
  - arXiv:2105.09806
  - localization-capture-time
  - lctc
---

# Localization Capture Time Conjecture (LCTC) (`behague-2105.09806-loc-capture-linear`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/2105.09806/CaptureTime0520.tex` (`2021-05-20`, `L91`):

```latex
\noindent \emph{Localization Capture Time Conjecture (LCTC)}: If $G$ is a graph of order $n,$ then $$\mathrm{capt}_{\zeta}(G) = O(n).$$
```

Paper remarks (`L88`, `L667–L669`): authors note *"It may be the case that the capture time is at most $n$"*, and prove LCTC for trees, interval graphs, complete $k$-partite graphs, and incidence graphs of projective planes.

## Gate 1 Novelty Receipt (`2026-12-30T13:30Z`)

- Dedupe (`targets/`): `0` matches for `2105.09806` / `behague`.
- `tools/novelty_grep.py "2105.09806"`: `0` lines across `0/1199` files.
- `tools/isitsolved_watch.py query "2105.09806"`: `{}`.
- `search_web`: confirms open (subsequent works prove linear bounds for subclasses of outerplanar graphs and improve tree constants).
- Note: `gh search code` returned `dsj1984/whatssettled` index only (`0` solutions); `S2`: `429` at check time (residual for future push).

## Screening Assessment

Clean graph-searching conjecture (`screened`). Hard to prove/disprove quickly without a dedicated superlinear-capture family construction (e.g., $\zeta$-fixed gadgets inspired by $\Omega(n^{k+1})$ Cops & Robbers capture-time graphs).

## Resolution (`reported`, promoted to `RESULTS.md`)
- **DISPROVED** (both LCTC `capt_ζ(G) = O(n)` at `CaptureTime0520.tex` §2 line 91 and the `capt_ζ(G) <= n` remark at line 88; *TCS* **911**:80–91, 2022, `doi:10.1016/j.tcs.2022.02.007`, paywalled VoR PDF unread) by the explicit diameter-2 family $G_{p,q}$ ($n = 13p+7q+5d+2$, $\zeta = p+q+d$, $\mathrm{capt}_\zeta = pq+1$; $G_{m,m}$ gives $\Omega(n_m^2)$, $G_{25,25}: 626 > 547$, $G_{45,45}: 2026 > 2 \cdot 947$) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md); exact pure-integer [`verify.py`](verify.py) (`RC=0`, `ALL CHECKS PASSED.`); first-pass blind cross-model audit [`AUDIT.md`](AUDIT.md) (`PASS`); independent Gate 3 [`notes/novelty-g3-watch-2-20261231.md`](notes/novelty-g3-watch-2-20261231.md) (`G3_PASS`).
