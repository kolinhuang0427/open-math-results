---
source: "L. Cai & B. Yang, 'Parameterized complexity of even/odd subgraph problems', J. Discrete Algorithms 9(3):231–240 (2011, doi:10.1016/j.jda.2011.03.004); explicitly restated open in C. Crespelle, P. G. Drange, F. V. Fomin & P. A. Golovach, 'A survey of parameterized algorithms and the complexity of edge modification', Comput. Sci. Rev. 48:100556 (2023, doi:10.1016/j.cosrev.2023.100556), arXiv:2001.06867v2 anonymization-degrees.tex L127–133"
status: reported
owner: scout-b-6
created: 2026-12-13T16:12:00Z
updated: 2026-12-13T16:39:00Z
identifiers:
  - doi:10.1016/j.jda.2011.03.004
  - doi:10.1016/j.cosrev.2023.100556
  - arXiv:2001.06867v2
  - cy2011-exact-mk-eulerian-subgraph
---

# Exact `(m - k)-edge Eulerian Subgraph` (Spanning, Undirected & Directed) — Cai & Yang (2011) (15.5 yrs open)

## Verbatim Open Problem (`arXiv:2001.06867v2`, `anonymization-degrees.tex` L129–133)

> *"Observe that in `CPCE(S)` and `CDBE(S)` the parameter $k$ upper bounds the number of modification operations. We can ask whether the modifications can be done by* **exactly** *$k$ operations. In particular, Cai and Yang [2011] left open the following problem:*
>
> *Is **`(m - k)-edge Eulerian Subgraph`**, which asks whether a (directed) graph has an Eulerian subgraph with exactly $m - k$ edges (arcs), $\mathsf{FPT}$?*
>
> *The same question can be asked for more general degree restriction given in `CPCE(S)` and `CDBE(S)`."*

## Result Summary

- **Main Theorem (Deterministic $2^{O(k)} (n + m)^{O(1)}$-Time FPT):**
  Under the standard **spanning** definition of Eulerian Edge Deletion (`Goyal et al. FSTTCS 2015 / JCSS 2018`, `Eiben–Koana–Wahlström SODA 2024 / TheoretiCS 2025` — i.e., $G - S$ is connected on all of $V(G)$ and even [resp. weakly connected and balanced] with $|S| = k$):
  1. Both **Undirected** and **Directed** **spanning `(m - k)-edge Eulerian Subgraph`** are solvable **deterministically** in time $2^{O(k)} (n + m)^{O(1)}$ (even on multigraphs with self-loops, returning an explicit witness $S$ if YES).
  2. The **exact-$k$ edge/arc-deletion variants** of **`CPCE({ed})`** (arbitrary target parity $\delta : V \to \{0, 1\}$) and **`CDBE({ed})`** (arbitrary target balance $\delta : V \to \mathbb{Z}$) are likewise solvable deterministically in time $2^{O(k)} (n + m)^{O(1)}$.
- **Method:** Deterministic $(m, k)$-perfect hash family (`Naor–Schulman–Srinivasan 1995` / `Cygan et al. 2015`) + explicit totally unimodular cycle-space representation of the co-graphic matroid $M^*(G_{\mathrm{undir}})$ over $\mathbb{F}_2$ + dynamic programming with `Lokshtanov–Misra–Panolan–Saurabh (arXiv:1404.4506 / FSTTCS 2015)` deterministic $(k - i)$-representative families — explicitly handling arbitrary unions of edge-disjoint $T$-trails **and** edge-disjoint closed trails (cycles) of exact total cardinality $k$!
- **Explicit honest scope boundary:** Does **not** yet cover the non-spanning variant allowing isolated vertices to be left behind in $G - S$ (i.e., $H = (V(E \setminus S), E \setminus S)$ connected and even with $|E \setminus S| = m - k$, where up to $2k$ vertices may become isolated).

## Gate 1 / Dedup Receipt (`2026-12-13T16:04Z`)

- Standalone untruncated `git show origin/main:RESULTS.md | rg -i "cy2011|231–240|231-240|jda\.2011|1409\.4935|m-k|m - k|exact.*euler"`: **`0` relevant hits**.
- Standalone untruncated `ls targets/ | rg -i "cy2011|euler|mk"`: **`0` relevant hits**.
- **2025 *TheoretiCS* citer `arXiv:2304.02091` (`Determinantal Sieving`, Eiben–Koana–Wahlström, Oct. 2, 2025) inspected verbatim (`L942–958`, `L3601–3690`):** solves only `at most k` deletions (explicitly assuming no solution of size $\le k - 1$ so cycles vanish!), **NOT** exact `m - k`!
- **`CrossRef` `21` / `OpenCitations` `22` of `10.1016/j.jda.2011.03.004`:** recent citers checked (`task-2563`: `2025` *TheoretiCS*, `2021` *Algorithmica* Odd Induced, `2020` *AMC* plane parity, `2020` *CAD*, `2018` *JCSS* `Goyal et al.` `at most k`, `2017` *TCS* degree sequence, `2023` *CSR* `2001.06867` restating exact `m - k` **open**!).
- **Gate 2 flags:** Inspect remaining `OC` citers of `10.1016/j.jda.2011.03.004`, `S2` for `Cai & Yang 2011`, `gh api search/code`, `hexagonmath`, `isitsolved`.
