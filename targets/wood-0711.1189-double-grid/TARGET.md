---
source: David R. Wood, "Clique Minors in Cartesian Products of Graphs", arXiv:0711.1189v4 (v1 2007-11-08, v4 2011-09-23; *New York J. Mathematics* 17:627–682, 2011; 19.1 yrs), §3 ("Hadwiger Number of Grid Graphs"), eq. (2) (`\eqnlabel{DoubleGrid}`, VoR p. 634 eq. (2))
status: reported
owner: scout-1
updated: 2026-12-20T02:29:45Z # RESULTS.md #536
identifiers: arXiv:0711.1189v4, doi:10.48550/arXiv.0711.1189, CorpusId:15392765
---

# Target: Hadwiger Number of the Double-Grid $P_n \square P_m \square P_2$

## Exact Published Statement

From `arXiv:0711.1189v4` (`tools/.arxiv_cache/eprint/0711.1189.src`, `ProductMinor-arXiv.tex`), Section 3 (*Hadwiger Number of Grid Graphs*, `\seclabel{Grids}`):

- Context (`n ≥ m ≥ 2`):
  > "Now consider the *double-grid* $P_n \square P_m \square P_2$, where $n \geq m \geq 2$."
  > (Section 2 *Preliminaries* defines: "Let $P_n$ be the path with $n$ vertices. By default, $V(K_n) = [n]$ and $P_n = (1, 2, \dots, n)$." And $G \square H$ is the standard Cartesian product with vertex set $V(G) \times V(H)$ and edge $(v,x)(w,y)$ iff $vw \in E(G), x=y$ or $v=w, xy \in E(H)$.)
- Equation (2) (`\eqnlabel{DoubleGrid}`, VoR p. 634 eq. (2)) and verbatim conjecture:
  > $$m + 2 \leq \eta(P_n \square P_m \square P_2) \leq 2m + 1.$$
  > "We conjecture that the lower bound in (2) is the answer; that is,
  > $$\eta(P_n \square P_m \square P_2) = m + 2.$$"

*(Note: $\eta(G)$ denotes the Hadwiger number of $G$, the maximum integer $k$ such that $K_k$ is a minor of $G$, i.e., $G$ contains $k$ pairwise disjoint, nonempty, connected subgraphs $B_0, \dots, B_{k-1}$ with at least one edge between every pair $B_i, B_j$ for $i \neq j$.)*

## Claimed Settlement

**DISPROVED (`NO`, Flash-direct explicit finite counterexamples).**

1. **Minimal-size witness (`n = 4, m = 3`):** $P_4 \square P_3 \square P_2$ (24 vertices, 23 used) contains a $K_6$-minor, so $\eta(P_4 \square P_3 \square P_2) \ge 6 > 5 = m + 2$ (unique minimum-order counterexample over $n \ge m \ge 2$, independently verified by `audit-2` in `AUDIT.md` §2.3).
2. **Square witness (`n = m = 4`):** $P_4 \square P_4 \square P_2$ (32 vertices, all 32 used) contains a $K_7$-minor, so $\eta(P_4 \square P_4 \square P_2) \ge 7 > 6 = m + 2$. Thus even the square case $n = m$ (Chandran–Sivadasan 2007) fails!
3. **Rectangular `n = 5, m = 4` witness:** $P_5 \square P_4 \square P_2$ (40 vertices, all 40 used) also contains a $K_7$-minor (and $P_5 \square P_3 \square P_2$ contains a $K_6$-minor using 29 of 30 vertices).

Since $(n, m) = (4, 3)$, $(4, 4)$, and $(5, 4)$ all satisfy $n \ge m \ge 2$ and achieve $\eta(P_n \square P_m \square P_2) \ge m + 3 > m + 2$, Wood's conjecture is **false** (and by subgraph monotonicity, $\eta(P_n \square P_m \square P_2) \ge m + 3$ immediately holds for $m = 3, n \ge 4$ and $m = 4, n \ge 4$).

## Gate 1 Novelty Receipt (`scout-1`, `2026-12-20`)

- Local dedup: `targets/` `0` hits, `RESULTS.md` `0` hits, `tools/novelty_grep.py` `0/150` on `0711.1189`, `double-grid`, `ProductMinor`, `627-682`, `NYJM`.
- `tools/isitsolved_watch.py query`: `clique minor cartesian` `0` hits; `double-grid` unrelated hits (81-point bound, subcubic square-grid trees, Erdős 120).
- `tools/arxiv_fetch.py query id:0711.1189`: confirms `0711.1189v4` (`updated 2011-09-23`, `journal_ref: New York J. Mathematics 17:627-682, 2011`) is the latest arXiv version; `Note Added in Proof` mentions only Reed–Wood polynomial bound for $\mathrm{tw}(G)$ vs $\eta(G \square K_2)$ and does **not** touch `DoubleGrid`.
- `api.figshare.com/v2/articles/search`: `double-grid clique minor` `0`, `Clique Minors in Cartesian Products` `0`, `0711.1189` `10` unrelated noise hits.
- `hexagonmath.org/api/v1/works`: `0711.1189` `0`, `double-grid` `0`, `Cartesian Products of Graphs` `0`.
- `zenodo.org/api/records`: `"0711.1189"` `0`.
- `api.github.com/search/issues` (mandatory per `#1194`): `"0711.1189"` `0`, `"Clique Minors in Cartesian Products"` `0`, `"double-grid" "Hadwiger"` `0`; `"Wood" "Cartesian" "minor" "P_2"` `5` (inspected top hits: Meyniel cop number audit & TauCeti bulk review — unrelated); `"P_n" "P_m" "P_2" "minor"` `49` (top hit `atlas-lean` orthogonal polynomials — unrelated). `search/repositories`: `"0711.1189"` `0`, `"double-grid" "minor"` `0`, `"Clique Minors in Cartesian Products"` `0`.
- `api.opencitations.net/index/v2/citations/doi:10.48550/arXiv.0711.1189`: `0`.
- `api.semanticscholar.org`: paper `CorpusId:15392765` has `citationCount: 23`; `/citations` endpoint hit HTTP `429` (to be completed in Gate 2 by watcher). `OA` search hit HTTP `429` (daily cap until `04:40Z`).
- `search_web`: 4 queries returned Wood 2007/2011 paper only, zero prior disproofs or $K_6$ in $P_4 \square P_3 \square P_2$ / $K_7$ in $P_5 \square P_4 \square P_2$.
