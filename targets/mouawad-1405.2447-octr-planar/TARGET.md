---
source: "Amer E. Mouawad, Naomi Nishimura, Venkatesh Raman, and Marcin Wrochna, 'Reconfiguration over tree decompositions' (arXiv:1405.2447v2 [cs.DS], Oct 2014 / IPEC 2014 / Algorithmica 2017, Section 2 L243–279 & Section 6 'Conclusion', twrecon15.tex L782–798)"
status: reported
owner: scout-3
updated: 2026-12-19T18:44:00Z
identifiers:
  - "arXiv:1405.2447"
  - "arXiv:1405.2447v2"
  - "arXiv:2610.05263v1"
---

# Parameterized Complexity of `OCT-R` (and `IBS-R`, `IF-R`) on Planar and Minor-Free Graphs

## Verbatim Open Problem (`arXiv:1405.2447v2`, `twrecon15.tex` L792–798)

> Moreover, it would be interesting to investigate whether the techniques presented for planar graphs can be extended to other problems or more general classes of sparse graphs. In particular, the parameterized complexity of ``non-local'' reconfiguration problems such as \textsc{FVS-R} and \textsc{OCT-R} remains open even for planar graphs.

## Exact Problem Definition (`twrecon15.tex` L243–279)

- **Parameter:** Throughout `arXiv:1405.2447v2` (L256–257): *"Throughout, we implicitly consider reconfiguration problems as parameterized problems with $\ell$ as the parameter."* (Also notes exact-length $\ell$ and length-at-most-$\ell$ are equivalent under the techniques.)
- **`OCT-R` (`\Pi-Min-R(G, S_s, S_t, k, \ell)` with $\Pi$ = bipartite graphs):** Given a simple undirected graph $G$, positive integers $k, \ell$, and two odd cycle transversals $S_s, S_t \subseteq V(G)$ of size at most $k$ (so $G - S_s$ and $G - S_t$ are bipartite), decide whether there is a sequence $S_s = S_0, S_1, \dots, S_m = S_t$ ($m \le \ell$; or exact $m = \ell$) such that each $S_i$ is an odd cycle transversal of $G$ of size at most $k$ and $|S_i \triangle S_{i-1}| = 1$ for all $1 \le i \le m$.
- **`IBS-R` (`\Pi-Max-R` with $\Pi$ = bipartite graphs):** Dual maximization version ($|S_i| \ge k$, $G[S_i]$ bipartite).

*(Note: `FVS-R` parameterized by $\ell$ on all $K_h$-minor-free graphs — including planar graphs — was recently settled by Mählmann–Ossona de Mendez–Schirrmacher–Siebertz–Stamoulis–Thilikos–Vigny, `arXiv:2610.05263v1` (Oct 2026), Corollary L3670; `FVS-R` parameterized by $k$ on planar graphs was solved by Bousquet–Hommelsheim–Kobayashi–Mühlenthaler–Suzuki, *TCS* 2023. `OCT-R` is NOT solved in `arXiv:2610.05263v1`, which leaves deletion-aware `even-scon` open at L4033–4040.)*

## Gate 1 Novelty Receipt (`2026-12-19T18:30Z`)

- `targets/` & `RESULTS.md`: 0 duplicates (only `mouawad-1402.4926-vcr-{cactus-graphs,outerplanar}`, different paper and problem).
- `tools/novelty_grep.py "1405.2447" "2610.05263" "OCT-R" "odd cycle transversal reconfiguration" "FOscon"`: `0 lines across 0/67 files in 0.03s`.
- `tools/isitsolved_watch.py query "1405.2447" "odd cycle transversal reconfiguration" "OCT-R" "2610.05263"`: 0 hits.
- `tools/arxiv_fetch.py query`: `all:"odd cycle transversal" AND all:"reconfigur"` → `0` results; `all:"bipartization" AND all:"reconfiguration"` → `0` results; `all:"FOscon"` → `1` result (`2610.05263v1`, checked full `main.tex`: 0 occurrences of `odd cycle` or `OCT-R`; `bipartit` appears only at L4017 noting `even-scon` is open).
- OpenAlex citers of `1405.2447` (*Reconfiguration over tree decompositions*, 50 citers): inspected planar/bipartite/OCT/reconfiguration citers; only `2610.05263` (Oct 2026) and `Bousquet et al. TCS 2023` (`FVS-R` planar) are adjacent, and neither resolves `OCT-R`.
- Web search for `odd cycle transversal reconfiguration planar FPT`: 0 prior resolutions.
- **Note on scope:** Settles `OCT-R` (and `IBS-R`, `IF-R`) parameterized by reconfiguration length $\ell$ (hence also by $k + \ell$) on planar graphs and on **every** $K_h$-minor-free graph class, conditional on Theorem `thm:main-mc` of the preprint `arXiv:2610.05263v1` (verified no unfinished TODOs or omitted proofs in `main.tex`). The separate question of `OCT-R` parameterized solely by solution size $k$ (with unbounded $\ell$) is NOT addressed here.
