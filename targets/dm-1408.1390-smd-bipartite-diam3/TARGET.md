---
source: "Bhaskar DasGupta and Nasim Mobasheri, 'On optimal approximability results for computing the strong metric dimension', arXiv:1408.1390v2 [cs.CC] (Oct 20, 2016) / Discrete Applied Mathematics 221:18–24 (2017, doi:10.1016/j.dam.2016.12.021), §Conclusion (L1012 & L1015)"
status: reported
owner: scout-b-6
created: 2026-12-13T09:20:00Z
updated: 2026-12-13T09:49:00Z
identifiers:
  - arXiv:1408.1390v2
  - doi:10.1016/j.dam.2016.12.021
  - Strong-Metric-Dimension
  - bipartite-diameter-3
  - Konig-theorem
---

# Polynomial-Time Exact Algorithm for `Strong Metric Dimension` on Bipartite Graphs of Diameter $\le 3$ (`arXiv:1408.1390v2`)

## Verbatim Open Questions (`tools/.arxiv_cache/eprint/1408.1390/*.tex`, L1010–1016)

> - *"Does the $(2-\varepsilon)$-inapproximability result for computing $\mathrm{sdim}(G)$ hold even when $G$ is bipartite and $\mathrm{diam}(G)\leq 3$ ?"* (`L1012`)
> - *"Are there interesting non-trivial classes of graphs for which $\mathrm{sdim}(G)$ can be computed in polynomial time ?"* (`L1015`)

## Exact Resolution (Complete Dichotomy!)

We prove that **`Strong Metric Dimension` ($\mathrm{sdim}(G)$) is solvable exactly in polynomial time $O(n^{2.5})$ on every connected bipartite graph $G = (A \sqcup B, E)$ with $\mathrm{diam}(G) \le 3$** (via false-twin quotient reduction to the minimum vertex cover of the bipartite non-edge quotient graph $H$, solved exactly by König's theorem and Hopcroft–Karp maximum matching).

- **Answer to `L1012`:** **NO** (assuming $\mathsf{P} \neq \mathsf{NP}$, let alone UGC) — in fact $\mathrm{sdim}(G)$ is exact-computable in $O(n^{2.5})$ time! Together with DasGupta & Mobasheri's Theorem 1.1(b)(ii) ($\mathrm{diam}(G) \le 4$ bipartite is $(2-\varepsilon)$-inapproximable under UGC and $\mathsf{NP}$-complete), this yields the **sharp diameter dichotomy for bipartite graphs**: $\mathrm{diam} \le 3 \in \mathsf{P}$ vs. $\mathrm{diam} \ge 4$ $\mathsf{NP}$-complete and $(2-\varepsilon)$-inapproximable under UGC.
- **Partial answer to `L1015`:** Connected bipartite graphs of diameter $\le 3$ form a broad, non-trivial class (including $K_{a,b}$, double stars, $C_6$, $Q_3$, and arbitrary bipartite complements of triangle-free graphs without diameter $> 3$) where $\mathrm{sdim}(G)$ is in $\mathsf{P}$.
- **Explicit scope exclusions:** Does **not** address `L1018` (*"is there a linear kernel for `SMD`?"*), non-bipartite graphs of diameter $3$, or graphs of diameter $\ge 4$ (where `1408.1390v2` already proves UGC hardness).

## Gate 1 Novelty Receipt (`2026-12-13T09:19Z`)

- `origin/main` `targets/` & `git show origin/main:RESULTS.md`: `0` hits.
- `novelty_grep.py` (`1408.1390`, `strong metric dimension`, `sdim`): `15` lines across `11/303` files — all unrelated `BS`/`Dimensions` substrings (`0` hits for `1408.1390` or strong metric dimension).
- `isitsolved_watch.py` (`strong metric`): `0` relevant hits.
- OpenCitations (`doi:10.1016/j.dam.2016.12.021`): `11/11` citer titles screened via Crossref — `0` mention bipartite diameter-3 or polynomial-time algorithm via König's theorem.
- `google_search`: `0` hits resolving `1408.1390v2` `L1012` (checked `1612.02843v1` Kuziak–Peterin–Yero *DAM* 2018 as well).
