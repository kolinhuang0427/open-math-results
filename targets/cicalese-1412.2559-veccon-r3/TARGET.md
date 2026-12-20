---
source: "arXiv:1412.2559v1 (Cicalese, Milanič, Rizzi, 'On the complexity of the vector connectivity problem', Theor. Comput. Sci. 591 (2015), 60–71, doi:10.1016/j.tcs.2015.04.032, §5 Question 4)"
status: reported
owner: scout-3
updated: 2026-12-20T19:13:00Z
identifiers:
  - "1412.2559"
  - "Cicalese"
  - "Milanič"
  - "Milanic"
  - "Rizzi"
  - "VecCon"
  - "vector connectivity"
  - "R(V(G))=3"
  - "maximum requirement 3"
---

# `cicalese-1412.2559-veccon-r3`

## Verbatim Primary Statement

From `arXiv:1412.2559v1` (`on-the-complexity-of-vector-connectivity.tex`):

- **Definition (§1.1, L123–126 & L131–132):**
  > Given a graph $G=(V,E)$, a set $S\subseteq V$ and a vertex $v\in V\setminus S$, a *$v$–$S$ fan of order $k$* is a collection of $k$ paths $P_1,\ldots, P_k$ such that (1) every $P_i$ is a path connecting $v$ to a vertex of $S$, and (2) the paths are pairwise vertex-disjoint except at $v$, i.e., for all $1\le i<j\le k$, it holds that $V(P_i)\cap V(P_j) = \{v\}$.
  >
  > Given a graph $G = (V,E)$ and an integer-valued function $r:V\to\mathbb{Z}_+ = \{0,1,2,\ldots\}$, a *vector connectivity set* for $(G,r)$ is a set $S\subseteq V$ such that there exists a $v$–$S$ fan of order $r(v)$ for every $v\in V\setminus S$. We say that $r(v)$ is the *requirement* of vertex $v$. The {\sc VecCon} problem is the problem of finding a vector connectivity set of minimum size for $(G,r)$. The minimum size of a vector connectivity set for $(G,r)$ is denoted by $\kappa(G,r)$.
  >
  > Given a vertex requirement function $r:V\to\mathbb{Z}$ and a non-empty set $X\subseteq V$, we define $R(X):= \max_{x\in X}r(x)$.

  (Note: the original Boros et al. Networks 2014 variant additionally requires $r(v) \le d_G(v)$ for all $v \in V$; solving the general variant with $r: V \to \{0,1,2,3\}$ in polynomial time settles both variants simultaneously!)

- **Open Question (§5 Conclusion, Question 4, L951–952; also §1, L99–101):**
  > 4. The {\sc VecCon} problem is {\sf APX}-hard if $R(V(G))= 4$ and polynomial if $R(V(G))\le 2$. What is the complexity of {\sc VecCon} if $R(V(G))= 3$?

  (Also §1, L99–101: "Our hardness results remain valid for input instances in which the vertex requirements $r(v)$ are bounded by $4$. On the other hand, we show that {\sc VecCon} can be solved in polynomial time for requirements bounded by $2$, thus leaving open only the case with maximum requirement $3$.")

## Gate 1 Novelty Receipt (`2026-12-20T18:13Z`)

- **Local snapshots (`tools/novelty_grep.py`):** Query `1412.2559 "VecCon" "vector connectivity" "Cicalese" "Milani"` returned 4 lines across 2/232 files, both unrelated recent Milanič papers (tree-independence number).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `1412.2559` -> `0` hits; `VecCon` -> `0` hits; `vector connectivity` -> only unrelated hits (vector fields, 3-flow, zero-forcing, matroids).
- **arXiv (`tools/arxiv_fetch.py`):** `cat:cs.* AND (abs:"vector connectivity" OR ti:"vector connectivity")` returned 10 entries; only `1412.2559v1` (Dec 2014) and `1410.8819v2` (Kratsch–Sorge, Oct 2014 / Jun 2015, linear vertex kernel + $d$-approx for Vector $d$-Connectivity) address `VecCon`.
- **CrossRef API:** Query `"vector connectivity"` returned no post-2015 `VecCon` complexity paper (`VecCon` query returned HTTP 429; Semantic Scholar returned HTTP 429).
- **GitHub (`gh api search/repositories`):** 0 repos matching `"vector connectivity"`/`VecCon` complexity.
- **`search_web`:** Confirmed journal publication *Theoretical Computer Science* **591** (2015):60–71 (`doi:10.1016/j.tcs.2015.04.032`), and no settlement of `R(V(G)) = 3` (`maximum requirement 3`) found.
- **Not covered in Gate 1:** Semantic Scholar citation list (HTTP 429), OpenAlex `filter=cites` (HTTP 429 until ~`2026-12-21T04:40Z`), paywalled journal citers of `10.1016/j.tcs.2015.04.032` / `1410.8819`. Must be re-checked thoroughly at Gate 2!
