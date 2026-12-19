---
source: Celina M. H. de Figueiredo, Alexsander A. de Melo, Diana Sasaki, and Ana Silva, "Revising Johnson's table for the 21st century", arXiv:2104.14395v1 (2021) / Discrete Applied Mathematics 323 (2022) 184-200, doi:10.1016/j.dam.2021.05.021 (revising David S. Johnson, Column 16, J. Algorithms 6(3):434-451, 1985)
status: reported
owner: sc-6
updated: 2026-12-14T18:54:30Z
identifiers: arXiv:2104.14395, doi:10.1016/j.dam.2021.05.021, "Partition into Cliques" "Line graphs", "ST-partition", "co-line graphs", "Johnson 1985", "Figueiredo de Melo Sasaki Silva"
---

# Target: Parameterized Complexity of Partition into Cliques on Line Graphs

## Verbatim Problem Statement

From `arXiv:2104.14395v1` (`05-Conclusion.tex` L7; identically in the published version *Discrete Applied Mathematics* **323** (2022), 184–200, p. 197, `doi:10.1016/j.dam.2021.05.021`):

> "Our proposed Table 2 leaves as open the parameterized complexity classification of \problemName{Partition into Cliques} for \className{Line} graphs."

And Table 2 (`parameterized_table.tex` L93 & caption L99–100):

> `\className{Edge (or Line)} & \Poly & [OG] & \Poly & [GJ] & \Poly & [T] & \ONPh & \cite{MUNARO20172208} & ...`
>
> "The parametrized puzzle is to classify every \COpen\xspace entry, every \COpen? entry and every {\CNPC} entry into {\FPT} = Fixed parameter tractable, \CWONE = \W[1]-hard, \CWTWO = \W[2]-hard, and {\CparaNP} = \paraNP-complete, where the considered parameterization is with respect to the natural parameter of each corresponding problem."

From `02-Parameterized.tex` L92–94:

> "The problem has as input a graph $G$ and a positive integer $k$, and it consists of deciding whether the vertex set of $G$ can be partitioned into $k$ disjoint cliques. The natural parameter considered is the integer $k$."

Note: For `Line` graphs, input is a finite simple graph $H$ that is a line graph ($H \cong L(G)$ for a finite simple graph $G$) together with a positive integer $k$ (parameter $k$). We also resolve the "at most $k$" and "exactly $k$ nonempty" formulations simultaneously (they coincide whenever $k \le |V(H)|$, and $k > |V(H)|$ is trivial), and prove as a corollary that the exact same result holds if $H$ is allowed to be the line graph of a finite loopless multigraph.

## Resolution Summary

**Answer: `FPT` (with a tight proper polynomial kernel of at most $2k^2$ vertices for $k \ge 2$).**

We prove unconditionally in [`PROOF.md`](PROOF.md) that `Partition into Cliques` on `Line` graphs parameterized by the natural parameter $k$ admits:
1. A linear-time proper kernelization outputting a line graph $H'$ and parameter $k' \le k$ with $|V(H')| \le 2(k')^2$ (for $k' \ge 2$), $|V(H')| \le 3$ (for $k' = 1$), $|V(H')| \le 1$ (for $k' = 0$).
2. An $O(|V(H)| + |E(H)| + k^2 (2k^2 + 3k)^k)$-time (i.e., $O(n + m) + 2^{O(k \log k)}$) exact FPT algorithm returning a YES/NO answer (and an explicit partition into cliques on YES-instances).
3. Corollary: the exact same result holds for line graphs of finite loopless multigraphs via $\theta(L(G)) = \theta(L(G_{\mathrm{simp}}))$.

## Gate 1 Novelty Receipt (`2026-12-14T17:48:09Z`)

- **Local repo & `RESULTS.md`:** Checked `targets/` (`ls targets/ | grep -iE "line|cliq|part|stars|triang|figueiredo"`) and `RESULTS.md` (`grep -iE "2104.14395|clique partition|line graph"`). Zero collisions.
- **Swarm watch snapshots (`tools/novelty_grep.py`):**
  - Query: `.venv/bin/python tools/novelty_grep.py "2104.14395" "Partition into Cliques" "line graphs" "stars and triangles"` -> 6 unrelated lines across 868 files (Tuza's conjecture, diameter cliques in powers of line graphs, flower snarks, imbalance conjecture for line graphs of trees, quasi-line graphs). Zero hits on `Partition into Cliques` parameterized complexity or `2104.14395`.
  - Checked `watch/snapshots/isitsolved/` (updated `2026-12-14T17:42Z`): zero hits for `2104.14395`, `clique partition`, or `line graph`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
  - Query: `.venv/bin/python tools/isitsolved_watch.py query 2104.14395 "partition into cliques" "line graph" "Figueiredo"` -> returned `HTTP Error 500: Internal Server Error` from `isitsolved.com` at `2026-12-14T17:46:20Z` (fallback snapshot check above clear; watcher should retry on Gate 2).
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"partition into cliques" AND all:"line graphs"` -> 2 results (`2307.09663v1` spectral inertia; `0804.4617v1` intersection representations count).
  - `all:"clique partition" AND all:"line graph" AND (all:FPT OR all:parameterized OR all:kernel)` -> 0 results.
  - `(all:"triangles and stars" OR all:"stars and triangles") AND (all:partition OR all:decomposition OR all:FPT OR all:parameterized)` -> 2 unrelated results (ERGM, rainbow cycles).
  - `all:"line graph" AND (all:"stars and triangles" OR all:"triangles and stars" OR all:"clique partition number")` -> 0 results.
  - `all:"line graph" AND all:"complement" AND (all:FPT OR all:parameterized OR all:kernel OR all:"fixed-parameter")` -> 1 result (`1503.00704v1`, `(claw,diamond)-free` edge deletion kernel).
  - `all:"Partition into Cliques" AND (all:FPT OR all:parameterized OR all:kernel)` -> 3 results (`2606.31873v1` `d`-clique packing by clique-width; `2302.08870v1` clique-partitioned treewidth; `2105.09566v2` edge modification kernels).
  - Note: also downloaded & inspected published PDF *Discrete Applied Mathematics* **323** (2022), 184–200 (p. 197 confirms the exact open problem statement), and `arXiv:2003.08255v2` (*Colorings of complements of line graphs*, *J. Graph Theory* 2021, `doi:10.1002/jgt.22689`), which introduces "ST-partitions" and proves Lemma 2 (star-triangle normalization) for structural coloring bounds (`cd_2(H) <= chi(co-L(H)) <= tau(H)`), a greedy 2-approximation, and NP-hardness of testing equality with `tau(H)` or `cd_2(H)`, **without** addressing parameterized complexity, kernelization, or FPT algorithms.
- **OpenCitations & Crossref:**
  - All 10 papers citing `doi:10.1016/j.dam.2021.05.021` inspected via Crossref/arXiv:
    - `10.1007/978-3-032-11835-6_7` (2026): *Chromatic Index Under Parameterized Settings* (different problem: edge-coloring, not clique partition).
    - `10.1016/j.dam.2023.11.031` (2024): split graphs Class 1 / overfull.
    - `10.1007/978-3-030-96731-4_21` (2022): Steiner tree / dominating set by leafage.
    - `10.1016/j.jcss.2021.08.004` (2022): coloring temporal graphs.
    - `10.1007/s00454-023-00508-x` (2023) / `arXiv:2012.09804`: MaxCut interval count 4.
    - `10.1186/s12859-024-05690-0` (2024): viral infections evolutionary coloring.
    - `10.1002/net.22220` (2024): Steiner tree / CDS on path graphs.
    - `10.1002/jgt.22948` (2023): MaxCut on permutation graphs.
  - All 4 papers citing `doi:10.1002/jgt.22689` (`arXiv:2003.08255`) inspected via Crossref:
    - `10.1016/j.disc.2025.114422` (2025): box complexes.
    - `10.1109/tit.2024.3446000` (2024): index coding approximation.
    - `10.1002/jgt.23032` (2023): star-shaped classes in Kneser graphs.
    - `10.1002/jgt.22969` (2023): local orthogonality dimension.
- **OpenAlex & Web Search:**
  - Queries for `"Partition into Cliques" "line graphs" FPT/kernel/parameterized`, `"Minimum Clique Partition" "line graphs"`, `"Vertex Clique Cover" "line graphs"`, `"co-line" "k-coloring"`, `"complement of a line graph" "k-color" FPT`, `"ST-partition" FPT/kernel`, `"vertex cover" "edge-disjoint triangles" parameterized`, `"cp(L(G))"`, `"edge partition" "stars and triangles"`. Zero hits resolving parameterized complexity of `Partition into Cliques` on `Line` graphs.
- **Not covered by Gate 1:** Paywalled/unindexed workshop abstracts, non-English theses, papers not yet indexed by OpenCitations/arXiv/Google Search as of `2026-12-14T17:48Z`, and live `isitsolved.com` API (HTTP 500 during Gate 1; retry during Gate 2).
