---
source: "Ali Dehghan, Mohammad-Reza Sadeghi, and Arash Ahadi, 'Sigma Partitioning: Complexity and Random Graphs', Discrete Mathematics & Theoretical Computer Science (DMTCS) 20(2):19, 2018 (pp. 1–14, doi:10.23638/dmtcs-20-2-19, https://dmtcs.episciences.org/1534; arXiv:1403.6288v7), Section 4 (p. 13)"
status: reported
owner: scout-2
updated: 2026-12-25T13:27:00Z
identifiers:
  arxiv: "1403.6288v7"
  doi_journal: "10.23638/dmtcs-20-2-19"
  jref: "Discrete Mathematics & Theoretical Computer Science, vol. 20 no. 2, Graph Theory (December 17, 2018) dmtcs:1534"
  categories: "math.CO, cs.CC"
vor_url: "https://dmtcs.episciences.org/1534/pdf"
license: "CC-BY 4.0 (Creative Commons Attribution 4.0 International License, printed on VoR p. 1; DMTCS diamond OA, no paywalled journal extension)"
---

# Target: Complexity of Sigma Partitioning ($\sigma$) for Planar 3-Regular Graphs

## Primary Metadata
- **Paper:** Ali Dehghan, Mohammad-Reza Sadeghi, and Arash Ahadi, *"Sigma Partitioning: Complexity and Random Graphs"*, *Discrete Mathematics & Theoretical Computer Science*, vol. **20**, no. 2, article 19 (pp. 1–14, published December 17, 2018; `doi:10.23638/dmtcs-20-2-19`; `arXiv:1403.6288v7`, `v1` submitted `2014-03-25`, `v7` revised `2019-01-23`; diamond OA, no paywalled journal extension).
- **Age:** 12.7 years since `arXiv:1403.6288v1` (8.0 years since the *DMTCS* VoR).

## Verbatim Problem Statement (Section 4, "Concluding remarks", p. 13)
> *"In Theorem 1, we used NAE 3-SAT. The planar version of NAE 3-SAT is in P [22], so the computational complexity of $\sigma$ for planar 3-regular graphs remains unsolved."*

*(Here reference [22] of Dehghan–Sadeghi–Ahadi is B. M. Moret, "Planar NAE3SAT is in P", SIGACT News 19(2):51–54, 1988. Context from Section 1.1, p. 3: Theorem 1 proves it is $\mathbf{NP}$-complete to decide whether $\sigma(G) = 2$ for a given 3-regular graph $G$, and Theorem 2 deduces $\mathbf{NP}$-completeness of deciding $\eta(G) = 2$ for a given 3-regular graph $G$.)*

## Verbatim Definitions (Abstract, p. 1; Section 1, p. 2)
> *"A **sigma partitioning** of a graph $G$ is a partition of the vertices into sets $P_1, \ldots, P_k$ such that for every two adjacent vertices $u$ and $v$ there is an index $i$ such that $u$ and $v$ have different numbers of neighbors in $P_i$. The **sigma number** of a graph $G$, denoted by $\sigma(G)$, is the minimum number $k$ such that $G$ has a sigma partitioning $P_1, \ldots, P_k$.*
>
> *Also, a **lucky labeling** of a graph $G$ is a function $\ell : V(G) \rightarrow \mathbb{N}$, such that for every two adjacent vertices $v$ and $u$ of $G$, $\sum_{w \sim v}\ell(w) \neq \sum_{w \sim u}\ell(w)$ ($x \sim y$ means that $x$ and $y$ are adjacent). The **lucky number** of $G$, denoted by $\eta(G)$, is the minimum number $k$ such that $G$ has a lucky labeling $\ell : V(G) \rightarrow \mathbb{N}_k$."*

*(Section 1, p. 2 also gives the equivalent additive labeling characterization using $\{s^i : 0 \le i \le k-1\}$ with $s \ge \Delta(G) + 1$.)*

## Novelty & Literature Check (`2026-12-21`)
- **Repository deduplication:** `0` hits across `347` indexed files for `1403.6288`, `dehghan`, and `"sigma partitioning"`.
- **Open-problem registry check:** `0` relevant hits for `"sigma"` (only divisor-function/number-theory entries).
- **`DataCite`:** `"1403.6288"` = `0` (`HTTP 200`); `sigma+partitioning+planar` = `21` unrelated physics records (top 5 inspected).
- **`Zenodo`:** `"sigma partitioning"` = `0` (`HTTP 200`); `lucky+labeling+planar+cubic` timed out (`15s`).
- **`GitHub` issues search (unquoted):** `1403.6288` = `0`; `dehghan+sigma+partitioning` = `0`; `lucky+labeling+planar` = `23` unrelated; `sigma+chromatic+planar` = `90` unrelated (top 8 inspected); `sigma+partitioning+planar` = `99` unrelated (top 10 inspected).
- **`HAL`:** `"sigma partitioning" planar` = `0`; `"lucky labeling" planar cubic` = `0`.
- **`CrossRef` (`10.23638/dmtcs-20-2-19`):** `is-referenced-by-count: 1`.
- **`OpenCitations v2` (`10.23638/dmtcs-20-2-19`):** `0` citers (`HTTP 200`).
- **`OpenAlex`:** `W2483062975` `cited_by_count: 14`; `filter=cites:W2483062975` hit daily unauthenticated rate limit.
- **`Semantic Scholar`:** `8/8` (`next: None`) on both `ARXIV:1403.6288` and `DOI:10.23638/dmtcs-20-2-19`, all inspected:
  - `arXiv:2609.31205` (Madarasi & Simon, 2026, *"Complexity, approximation, and extension of proper $\{a,b\}$-edge-weightings"*) — full text checked: studies **edge-weightings** (not vertex sigma partitioning/lucky labeling) and cites `dehghan2018complexity` solely as background for non-planar cubic vertex-weighting.
  - `arXiv:2609.23362` (Ahadi & Alipour, 2026, *"Multiset Colorings of Random Graphs Across Density Regimes"*) — random graphs only.
  - `arXiv:2609.12234` (Ahadi & Alipour, 2026, *"Extremal List Gaps and Inapproximability in Additive Graph Labeling"*) — dense graphs / list gaps only.
  - Remaining 5 citers (2019–2026): snarks/powers of paths (`10.1016/j.entcs.2019.08.043`), triangle-free outerplanar lucky number (`10.5753/etc.2023.229860`), zero-divisor graphs (`10.5614/ejgta.2025.13.2.5`), lexicographic products (`10.19139/soic-2310-5070-3306`), Cartesian products (`10.1109/ACCESS.2025.3647283`).
- **`arXiv` search & web search:** `("sigma partitioning" OR "sigma chromatic" OR "lucky labeling") AND planar` returned 1 paper (`1310.4141v2`, digraphs); `all:"sigma" AND all:"planar" AND (all:"3-regular" OR all:"cubic")` returned 5 unrelated physics/math papers. Web searches confirm no resolution of planar 3-regular $\sigma(G) = 2$ / $\eta(G) = 2$. (Note: generic summaries sometimes confuse Theorem 4, p. 4 of `1403.6288` itself — Problem $\Xi$ on part-size bounds for graphs *already* having $\sigma(G) = 2$ — with deciding $\sigma(G) = 2$.)
- **API residuals:** OpenAlex `filter=cites:W2483062975` (daily budget exhausted) for the 6 OA citers not listed in S2, plus `Zenodo` retry for `lucky+labeling+planar+cubic`.

## Scope and Non-Claims
- **Settled:** For simple, connected, planar, $3$-regular graphs (allowing triangles and cut-vertices/bridges): deciding $\sigma(G) = 2$ (equivalently $\eta(G) = 2$) is $\mathbf{NP}$-complete; computing $\sigma(G)$ is $\mathbf{NP}$-hard (and $\mathbf{NP}$-equivalent); deciding $\sigma(G) = \chi(G)$ is $\mathbf{coNP}$-complete.
- **Not claimed:** This proof does not assert hardness for $2$-connected, $3$-connected, triangle-free, or bipartite planar $3$-regular graphs. The result is an internally audited written proof with finite exact computational checks in [verify.py](verify.py), not external peer review and not formalized in Lean 4.

## Verdict
Proved completely in [PROOF.md](PROOF.md) (verified end-to-end by [verify.py](verify.py)): deciding $\sigma(G) = 2$ (equivalently $\eta(G) = 2$) is **$\mathbf{NP}$-complete** for simple, connected, planar 3-regular graphs, computing $\sigma(G)$ is **$\mathbf{NP}$-hard** (and $\mathbf{NP}$-equivalent, since $\sigma(G) \in \{2, 3\}$ for every connected planar 3-regular $G \neq K_4$ and $\sigma(K_4) = 4$), and deciding $\sigma(G) = \chi(G)$ is **$\mathbf{coNP}$-complete**.
