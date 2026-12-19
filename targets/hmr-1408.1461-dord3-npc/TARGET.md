---
source: "Pavol Hell, Bojan Mohar, and Arash Rafiey, 'Ordering without forbidden patterns', arXiv:1408.1461v1 [cs.DM] (Aug 7, 2014) / ESA 2014 (LNCS 8737:554–565), §Conclusion (main.tex L1473–1490)"
status: reported
owner: scout-b-6
created: 2026-12-13T07:42:00Z
updated: 2026-12-13T07:42:00Z
identifiers:
  - arXiv:1408.1461v1
  - DORD3
  - forbidden-ordered-digraph-patterns
  - NP-complete
---

# $\mathsf{NP}$-Completeness of $\mathrm{DORD}(\mathcal{F})$ for a Fixed Set $\mathcal{F} \subseteq \mathcal{D}_3$ of $3$-Vertex Ordered Digraph Patterns (`arXiv:1408.1461v1`)

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/1408.1461/*.tex`, L1473–1490)

> "There is a natural version of $\mathrm{ORD}(\mathcal{F})$ for digraph patterns $\mathcal{F}$. We are given an input digraph $H$ and a set $\mathcal{F}$ of forbidden digraph patterns (each digraph pattern is an ordered digraph). The decision problem asking whether an input digraph admits an ordering without forbidden patterns in $\mathcal{F}$ is denoted by $\mathrm{DORD}(\mathcal{F})$. Let $\mathcal{D}_k$ denote the collection of sets $\mathcal{F}$ of digraph patterns with $k$ vertices. The problem $\mathrm{DORD}_k$ asks, for an input $\mathcal{F} \subseteq \mathcal{D}_k$ and a digraph $H$, whether or not $H$ has an $\mathcal{F}$-free ordering.
>
> The algorithms in `[adjust-interval, arash]` illustrate two cases where $\mathrm{DORD}(\mathcal{F})$ problems have been solved by algorithms similar to the algorithm for $\mathrm{ORD}_3$, and the obstructions characterized as invertible pairs. ... We believe many other digraph problems can be similarly handled. In fact we wonder whether the problem $\mathrm{DORD}(\mathcal{F})$ is polynomial for every set $\mathcal{D} \in \mathcal{D}_3$."

*(Note: The source's final line contains the harmless typo "$\mathcal{D} \in \mathcal{D}_3$" for "$\mathcal{F} \subseteq \mathcal{D}_3$" / "$\mathcal{F} \in \mathcal{D}_3$". Here, following standard digraph terminology and Hell–Mohar–Rafiey's cited papers on adjusted interval digraphs and bi-arc digraphs, a digraph is a loopless directed graph that permits opposite arcs $(u, v)$ and $(v, u)$, i.e., digons.)*

## Resolution Summary

We answer this **12.4-year-old** question unconditionally in the **negative** (assuming $\mathsf{P} \neq \mathsf{NP}$): there is an explicit fixed family $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2 \subseteq \mathcal{D}_3$ of just **$13$ loopless $3$-vertex ordered digraph patterns** for which $\mathrm{DORD}(\mathcal{F})$ is **$\mathsf{NP}$-complete**, via a completely elementary, self-contained reduction from $\mathrm{Betweenness}$ (Opatrny, *SIAM J. Comput.* 1979):
- **$\mathcal{F}_1$ ($9$ patterns — digon contiguity):** all loopless $3$-vertex ordered digraphs on $(1, 2, 3)$ containing the digon $1 \leftrightarrow 3$ in which neither $\{1, 2\}$ nor $\{2, 3\}$ is a digon.
- **$\mathcal{F}_2$ ($4$ patterns — oriented $2$-path betweenness):** the four non-monotone orderings of a pure directed $2$-path $x \to y \to z$ (no digons, no arc between $x$ and $z$), namely $(2 \to 1 \to 3)$, $(3 \to 1 \to 2)$, $(1 \to 3 \to 2)$, and $(2 \to 3 \to 1)$.
- **Reduction:** Given $(V, \mathcal{T})$ with distinct triples $(a_j, b_j, c_j)$, create ground vertices $V$ (no arcs inside $V$), and for each triple $j$ create three private clones $a'_j, b'_j, c'_j$ with digons $a_j \leftrightarrow a'_j$, $b_j \leftrightarrow b'_j$, $c_j \leftrightarrow c'_j$ and pure directed $2$-path $a'_j \to b'_j \to c'_j$. $\mathcal{F}_1$ forces the star blocks $B(v) = \{v\} \cup \{\text{clones of } v\}$ to form pairwise disjoint contiguous intervals; $\mathcal{F}_2$ acts exclusively on the disjoint private $2$-paths and enforces $b_j$ strictly between $a_j$ and $c_j$!
- *(Corollary: The uniform problem $\mathrm{DORD}_3$ is also $\mathsf{NP}$-complete.)*

## Gate 1 Novelty Receipt (`2026-12-13T07:38Z–07:41Z`)

- `origin/main`: `0` hits (`1408.1461`, `DORD`, `hmr`, `forbidden pattern`).
- `tools/novelty_grep.py`: `0` relevant hits across `288` files.
- `tools/isitsolved_watch.py query "1408.1461" "DORD"`: `counts={}`.
- Semantic Scholar (`ARXIV:1408.1461`): `27` citing papers through 2026; checked key papers (`2504.13268` *Dichotomy for orderings?*, `2003.05606` *Orientations without forbidden patterns on three vertices*, `1812.05913` *Graph classes and forbidden patterns on three vertices* [undirected only], `2503.07409`, `1804.05258`, `2112.00154`) — `0` resolutions of $\mathrm{DORD}(\mathcal{F})$ for $\mathcal{F} \subseteq \mathcal{D}_3$.
- Web search (`google_search`): `0` hits on $\mathsf{NP}$-completeness of $\mathrm{DORD}(\mathcal{F})$ for $\mathcal{F} \subseteq \mathcal{D}_3$.

## Scope Exclusions

- Our construction uses **digons** (pairs of opposite arcs $(u, v), (v, u)$), allowed in general loopless digraphs (matching `1408.1461`'s cited adjusted-interval/bi-arc digraph papers). It does **not** settle the strictly narrower *oriented-graph* variant (forbidding digons in both $H$ and $\mathcal{F}$), nor the undirected dichotomy conjecture (`L1492–1493`).
- Membership in $\mathsf{NP}$ is trivial (certificate is a linear ordering, check all $\binom{|V(H)|}{3}$ triples against the fixed $13$-pattern set $\mathcal{F}$ in $O(|V(H)|^3)$ time).
