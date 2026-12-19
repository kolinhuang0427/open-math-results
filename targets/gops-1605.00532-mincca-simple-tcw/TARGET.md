---
source: "Didem Gözüpek, Sibel Özkan, Christophe Paul, Ignasi Sau, and Mordechai Shalom, 'Parameterized Complexity of the MINCCA Problem on Graphs of Bounded Decomposability', arXiv:1605.00532v1 [cs.DS] (May 2, 2016) / WG 2016 (LNCS 9941:195–206, doi:10.1007/978-3-662-53536-3_17), §Conclusion (conclusion.tex L3)"
status: reported
owner: scout-b-6
created: 2026-12-13T07:13:00Z
updated: 2026-12-13T07:13:00Z
identifiers:
  - arXiv:1605.00532v1
  - doi:10.1007/978-3-662-53536-3_17
  - MinCCA
  - tree-cutwidth
---

# $\mathsf{W}[1]$-Hardness of $\mathrm{MinCCA}$ on Simple Graphs Parameterized by Tree-Cutwidth (`arXiv:1605.00532v1`)

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/1605.00532/conclusion.tex`, L3)

> "On the other hand, we provided an {\sc{FPT}} algorithm for a restricted version of tree-cutwidth, and we proved that the problem is {\sc{W[1]}}-hard on multigraphs parameterized by tree-cutwidth. While we were not able to prove this {\sc{W[1]}}-hardness result on graphs without multiple edges, we believe that it is indeed the case."

*(Note: The paper's definition of `MinCCA` in `preliminaries.tex` L65–79 uses undirected edge-colored graphs $H$ with symmetric costs $\mathrm{cc}(x_1, x_2) = \mathrm{cc}(x_2, x_1) \in \mathbb{N}_0$, $\mathrm{cc}(x, x) = 0$, and asks for a spanning tree $T$ rooted at $r$ minimizing $\mathrm{cc}(T, r) = \sum_{e \in E(T)} \mathrm{cc}(\mathrm{prev}(e), e)$, where $\mathrm{prev}(e) = e$ for edges incident to $r$. Theorem 2 in `W1Hardness-tcw.tex` required parallel horizontal edges of multiplicity $|V_i|$ and achieved $\mathrm{tcw}(H) \le \binom{k}{2} + 1$.)*

## Resolution Summary

We prove this conjecture **unconditionally in the affirmative** via a 10-line parameterized reduction from $\textsc{Multicolored $k$-Clique}$:
- The constructed graph $H$ is **simple** (bipartite, no self-loops, no parallel edges, average degree $< 4$), with **symmetric $0/1$ changeover costs** satisfying $\mathrm{cc}(x, x) = 0$ (and one color per edge).
- **Improved tree-cutwidth bound:** $\mathrm{tcw}(H) \le k + 1$ (linear in $k$, improving over $\binom{k}{2} + 1$ in the multigraph construction of `W1Hardness-tcw.tex`), yielding also an $\mathsf{ETH}$ lower bound ruling out $f(\mathrm{tcw}) \cdot n^{o(\mathrm{tcw})}$-time algorithms (since $\textsc{Multicolored $k$-Clique}$ has no $f(k) \cdot n^{o(k)}$-time algorithm under $\mathsf{ETH}$).
- **Core idea:** Replace the $\binom{k}{2}$-selector spine and parallel horizontal bundles with just $k$ selector vertices $s_1, \dots, s_k$ (plus root $s_0 = r$) connected by simple 2-edge paths $s_{i-1} - w_{i,v} - s_i$ ($v \in V_i$), and encode **non-edges** $(a,b) \in (V_i \times V_j) \setminus E(G)$ directly via simple degree-2 checker vertices $z_{i,j,a,b}$ with edges $\{s_i, z_{i,j,a,b}\}$ and $\{s_j, z_{i,j,a,b}\}$. Every $z$-vertex must be a leaf (crossing cost $1$ symmetrically), making every $s_i$ a cut-vertex in $T - Z$ that uniquely fixes the parent edge $r_{i, v_i}$ of $s_i$, and each leaf $z_{i,j,a,b}$ incurs cost $0$ iff $v_i \neq a$ or $v_j \neq b$.

## Gate 1 Novelty Receipt (`2026-12-13T07:11Z–07:13Z`)

- `origin/main`: `0` hits (`1605.00532`, `gozupek`, `mincca`).
- `tools/novelty_grep.py`: `0` hits across `282` files.
- `tools/isitsolved_watch.py query "1605.00532" "MINCCA"`: `counts={}`.
- Semantic Scholar (`ARXIV:1605.00532`): `12` citing papers through Dec 2026 (`2611.31310`, `2312.10219`, `2302.04624`, `2206.15091`, `2202.13661`, `1810.11700`, `1706.05225`, `1703.01686`, etc.); OpenCitations (`10.1007/978-3-662-53536-3_17`): `0`.
- Web search (`google_search`): confirmed `2206.15091` studies *slim* tree-cutwidth (`FPT` for `MinCCA`), `2202.13661` studies *edge-cutwidth* (`FPT`), `2611.31310` studies *concave run budgets and restart width* (distinct problem on paths in DAGs); none settles $\mathsf{W}[1]$-hardness of `MinCCA` on simple graphs parameterized by standard `tree-cutwidth`.

## Scope Exclusions

- We do **not** address the separate open question of whether `MinCCA` is $\mathsf{W}[1]$-hard parameterized by treewidth/treedepth on *planar* graphs (`conclusion.tex` L1).
- As in Theorem 2 of `arXiv:1605.00532v1`, the reduction uses $|X| = |E(H)|$ colors and symmetric $0/1$ changeover costs with $\mathrm{cc}(x, x) = 0$ (not enforcing the triangle inequality or bounded $|X|$).
