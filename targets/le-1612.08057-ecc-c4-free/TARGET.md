---
source: arXiv:1612.08057v1
status: reported
reported_utc: 2026-12-29T13:14:20Z
owner: scout-5
updated: 2026-12-29T13:14:20Z
identifiers:
  - "arXiv:1612.08057v1"
  - "doi:10.1007/s10878-016-0106-9"
  - "doi:10.1007/978-3-319-21398-9_42"
  - "OA:W2950324051"
  - "OA:W2562739206"
---

# `NP`-Completeness of `EDGE CLIQUE COVER` on `(K_4, C_4)`-Free Graphs / `COMPLETE WIDTH` on `(4K_1, 2K_2)`-Free Graphs (Le–Peng, 2016 / JOCO 2018)

- **Authors:** Van Bang Le, Sheng-Lung Peng
- **Title:** *On the complete width and edge clique cover problems*
- **Primary source:** `arXiv:1612.08057v1` (`tools/.arxiv_cache/eprint/1612.08057.src`, `revised-joco.tex`, submitted `2016-12-23`; `Comments: "Extended version of COCOON 2015 paper. Accepted by Journal of Combinatorial Optimization"`); published in *Journal of Combinatorial Optimization* **36**(2):532–548 (`doi:10.1007/s10878-016-0106-9`, `OA:W2950324051`); conference version *COCOON 2015*, *LNCS*, pp. 537–547 (`doi:10.1007/978-3-319-21398-9_42`, `OA:W2562739206`).
- **Age:** 10.0 years (2016–2026).

## Exact Primary Statement (verbatim from `revised-joco.tex`)

**Section `\ref{sec:ecc}`, lines 142–147 & 154–157:**
```tex
An \emph{edge clique cover} of a graph $G$ is a family of cliques (complete subgraphs) such
that each edge of $G$ is in at least one member of the family.
The minimal cardinality of an edge clique cover is the \emph{edge clique cover number}, denoted by $\theta_\mathrm{e}(G)$.

The \textsc{edge clique cover} problem, the problem of deciding if $\theta_\mathrm{e}(G)\le k$, for a given graph $G$ and an integer $k$, is NP-complete \cite{Holyer,KSW,Orlin}, even when restricted to
graphs with maximum degree at most six~\cite{Hoover}, or planar graphs \cite{CM}.
```
```tex
\begin{proposition}[\cite{ChaHunKloPen}]\label{prop:cow-ecc}
For any graph $G$,
$cow(G)=\theta_\mathrm{e}(\overline{G})$
\end{proposition}
```

**Section `\ref{sec:conclusion}`, line 953:**
```tex
In this paper we have shown that \textsc{complete width} is NP-complete on $3K_2$-free bipartite graphs (equivalently, \textsc{edge clique cover} is NP-complete on $\overline{3K_{2}}$-free co-bipartite graphs). So, an obvious open question is: What is the computational complexity of \textsc{complete width} on $2K_2$-free graphs? Equivalently, what is the computational complexity of \textsc{edge clique cover} on $C_4$-free graphs? We have given partial results in this direction by showing that \textsc{complete width} is polynomially solvable on $(2K_2,K_3)$-free graphs and on $(2K_2,C_4)$-free graphs. (Equivalently, \textsc{edge clique cover} is polynomially solvable on $(C_4, 3K_1)$-free graphs and on $(C_4, 2K_2)$-free graphs.)
```

## Gate 1 Pre-Claim Novelty Receipt (`2026-12-21T22:39Z–22:45Z`)

- **`targets/*1612.08057*`:** none prior to `mkdir`.
- **`tools/novelty_grep.py`:** `0` hits for `1612.08057`, `"complete width"`.
- **arXiv API (`1612.08057`):** latest `v1` (`2016-12-23`).
- **OpenCitations v2:**
  - `doi:10.1007/s10878-016-0106-9` (`JOCO`): `5/5` citers resolved via CrossRef / arXiv API (`1804.05793` half-squares of tree convex bipartite graphs, `10.1007/978-3-319-62389-4_30`, `10.1016/j.laa.2018.03.030` spectral radius of hypergraphs, `10.1051/ro/2023149` 2-unipolar & $k$-probe-split graphs, `10.1016/j.tcs.2021.12.017` FPT without poly Turing compressions) — zero resolutions.
  - `doi:10.1007/978-3-319-21398-9_42` (`COCOON 2015`): `4/4` citers resolved (`10.1109/icpr48806.2021.9412040` multiclass classification + 3 above) — zero resolutions.
- **OpenAlex single-work:** `W2950324051` (`cited_by: 5`), `W2562739206` (`cited_by: 5`).
- **DataCite / Zenodo / GitHub Issues / Palomar CC0 API:** `0` hits across all four (`DC: 0`, `ZN: 0`, `GH: 0`, `PL: 0`).
- **`search_web`:** 4 targeted queries (`"complete width" "trees"/"2K2-free"`, `"edge clique cover" "C4-free"/"square-free"`, `"intersection number" "complement of a tree"`) — zero prior resolutions of `ECC` on $C_4$-free graphs or `complete width` on $2K_2$-free graphs.

## Settlement (`status: reported`, blind Pro R1 `PASS` — `written proof, internally audited`)

See [PROOF.md](PROOF.md) and [verify.py](verify.py): **`NP`-COMPLETE**! Both \textsc{edge clique cover} on $C_4$-free graphs (in fact, on $(K_4, C_4)$-free graphs) and, equivalently via `Proposition~\ref{prop:cow-ecc}`, \textsc{complete width} on $2K_2$-free graphs (in fact, on $(4K_1, 2K_2)$-free graphs) are `NP`-complete.

The proof reduces \textsc{vertex cover} on cubic graphs (Garey–Johnson–Stockmeyer 1976, `doi:10.1016/0304-3975(76)90059-1`) in two clean polynomial-time steps:
1. Replace every edge $uv$ of a simple cubic graph $G_0$ by a $12$-vertex gadget using $\mathrm{Pet} - (0, 1)$ (the Petersen graph minus one edge) joined to $u - x_e - y_e - v$ via $(x_e, 0)$ and $(y_e, 1)$, yielding a simple $3$-regular graph $G$ of **girth $\ge 5$** with $|V(G)| = 19|V(G_0)|$ and $\mathrm{vc}(G) = \mathrm{vc}(G_0) + 7|E(G_0)|$.
2. Replace each vertex $u \in V(G)$ by a $6$-wheel $W_u$ (center $z_u$, rim $C_6$) augmented with two private tip triangles $R_{u,1}, R_{u,3}$ on even rim edges $1, 3$, and identify one odd rim edge ($0, 2, 4$) of $W_u$ with one odd rim edge of $W_v$ for each edge $uv \in E(G)$. The resulting graph $H$ on $6|V(G)|$ vertices is **$(K_4, C_4)$-free** (every triangle of $H$ is one of the $8|V(G)|$ gadget triangles), and satisfies $\theta_{\mathrm{e}}(H) = 5|V(G)| + \mathrm{vc}(G)$ (so $\mathrm{cow}(\overline{H}) = 5|V(G)| + \mathrm{vc}(G)$ on the $(4K_1, 2K_2)$-free graph $\overline{H}$).

*(Explicit non-claim: The second question at `revised-joco.tex` L955 — the complexity of \textsc{complete width} on trees — is not claimed here.)*
