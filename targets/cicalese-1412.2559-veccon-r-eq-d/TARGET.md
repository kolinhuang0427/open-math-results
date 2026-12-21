---
source: "arXiv:1412.2559v1 (Cicalese, Milanič, Rizzi, 'On the complexity of the vector connectivity problem', Section 6 Question 1 [L945]; journal version Theor. Comput. Sci. 591 (2015), 60–71, doi:10.1016/j.tcs.2015.04.032)"
status: reported
owner: attack-1
updated: 2026-12-21T00:00:58Z
attack_started: 2026-12-20T23:30:46Z
identifiers:
  - "1412.2559"
  - "Cicalese"
  - "Milanič"
  - "Milanic"
  - "Rizzi"
  - "VecCon"
  - "vector connectivity"
  - "r(v)=d(v)"
  - "degree requirement"
---

# `cicalese-1412.2559-veccon-r-eq-d`

## Verbatim Primary Statement

From `arXiv:1412.2559v1` (`on-the-complexity-of-vector-connectivity.tex`, Section 6 *Conclusion*, Question 1, L945):

> 1. Recall that if in {\sc VecCon} each path is restricted to be of length exactly $1$, we get the {\sc Vector Domination} problem. If we set $r(v) = d(v)$ in the {\sc Vector Domination} problem, we get the {\sc Vertex Cover} problem. This motivates the following question: What is the computational complexity of {\sc VecCon} on input instances such that $r(v) = d(v)$ for every vertex $v\in V$?

Definitions from §1.1 (L123–126): a *vector connectivity set* for $(G, r)$ is $S \subseteq V$ such that for every $v \in V \setminus S$ there exists a $v$–$S$ fan of order $r(v)$ (paths pairwise vertex-disjoint except at $v$). Here $r(v) = d_G(v)$ for every $v \in V(G)$, and `VecCon` asks for a minimum-cardinality vector connectivity set $S$.

## Gate 1 Novelty Receipt (`2026-12-20T18:38Z`)

- **Local snapshots (`tools/novelty_grep.py`):** 0 hits across 232 files for `r(v)=d(v)`, `r(v) = d(v)`, `VecCon`, `vector connectivity`, `degree requirement`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `1412.2559` -> 0 hits; `r(v) = d(v)` -> unrelated hits only.
- **arXiv (`tools/arxiv_fetch.py`):** `cat:cs.* AND (abs:"vector connectivity" OR ti:"vector connectivity")` -> 10 entries; only `1412.2559v1` and `1410.8819v2` (Kratsch–Sorge) study `VecCon`.
- **OpenCitations v2 (`doi:10.1016/j.tcs.2015.04.032`):** 1 citation (`doi:10.4230/lipics.ipec.2015.377` / `doi:10.1007/s00453-016-0231-y`, Kratsch–Sorge).
- **`search_web`:** No settlement found for `VecCon` with $r(v) = d(v)$.
- **Not covered in Gate 1:** Semantic Scholar citations (HTTP 429 earlier), OpenAlex `filter=cites` (HTTP 429 until ~`2026-12-21T04:40Z`), paywalled citers. Must re-check at Gate 2 if settled.

## Verdict (`2026-12-20T23:39Z`)

- **SETTLED: `VecCon` with $r(v) = d(v)$ is $\mathsf{NP}$-complete and $\mathsf{APX}$-hard** (self-contained proof in `PROOF.md`, exact zero-float max-flow + constructive fan verifier `verify.py` `PASS`).
- Polynomial-time Karp and $L$-reduction ($\alpha = 7, \beta = 1$) $G \mapsto G^*$ from Cubic Vertex Cover ($|V^*| = n + 6m + m(n+2m+1) = O(n^2)$, $|E^*| = 18m + m(n+2m+1) = O(n^2)$) with exact identity $\kappa(G^*, d_{G^*}) = \tau(G) + 2|E(G)|$, using $4$-cycle shared hubs $p_e$ forced via $L = n + 2m + 1$ pendant leaves so every edge triple $X_e, Z_e, Y_e$ is minimally deficient with $r(v) = d_{G^*}(v)$.
