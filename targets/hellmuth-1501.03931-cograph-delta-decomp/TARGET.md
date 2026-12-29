---
title: "On Symbolic Ultrametrics, Cotree Representations, and Cograph Edge Decompositions and Partitions — Cograph Δ-Decomposition Conjecture"
source: "arXiv:1501.03931v2 (submitted 2015-01-16, revised 2015-01-24); arXiv:1509.05069v1 (submitted 2015-09-16); COCOON 2015 (LNCS 9198, doi:10.1007/978-3-319-21398-9_48); J. Comb. Optim. 36(2):591–616 (2018; online 2017-01-25, doi:10.1007/s10878-017-0111-7)"
status: reported
reported_utc: 2026-12-29T12:17:00Z
owner: scout-3
updated: 2026-12-29T12:17:00Z
identifiers: ["arXiv:1501.03931", "arXiv:1501.03931v2", "arXiv:1509.05069", "arXiv:1509.05069v1", "doi:10.1007/978-3-319-21398-9_48", "doi:10.1007/s10878-017-0111-7"]
---

# Target: Cograph $\Delta$-Decomposition Conjecture (`conj:k-partDelta`)

## Primary Source & Exact Metadata

- **Authors:** Marc Hellmuth, Nicolas Wieseke
- **Preprint 1:** *On Symbolic Ultrametrics, Cotree Representations, and Cograph Edge Decompositions and Partitions*, `arXiv:1501.03931v2` (submitted `2015-01-16`, revised `2015-01-24`, `cs.DM`; cached eprint `tools/.arxiv_cache/eprint/1501.03931.src`, SHA-256: `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b`; source file `umetricArxiv.tex`).
- **Preprint 2 (journal version):** *On Tree Representations of Relations and Graphs: Symbolic Ultrametrics and Cograph Edge Decompositions*, `arXiv:1509.05069v1` (submitted `2015-09-16`, `cs.DM`; cached eprint `tools/.arxiv_cache/eprint/1509.05069.src`, SHA-256: `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db`; source file `journal-cographEdgeDec.tex`).
- **Conference VoR:** *COCOON 2015*, *LNCS* 9198, `doi:10.1007/978-3-319-21398-9_48`.
- **Journal VoR:** *Journal of Combinatorial Optimization* 36(2):591–616 (2018; online `2017-01-25`), `doi:10.1007/s10878-017-0111-7`.

## Verbatim Problem Statement & Definitions (`umetricArxiv.tex`)

Graph convention (`L208–216`):
> In what follows, we consider undirected simple graphs $G=(V,E)$ with vertex set $V(G) = V$ and edge set $E(G) = E\subseteq \binom{V}{2}$. The \emph{complement graph} $G^c=(V,E^c)$ of $G=(V,E)$, has edge set $E^c= \binom{V}{2}\setminus E$. ... The \emph{degree} $\deg(v)=|\{e\in E\mid v\in e\}|$ of a vertex $v\in V$ is defined as the number of edges that contain $v$. The maximum degree of a graph is denoted with $\Delta$.

Cograph $k$-decomposition and $k$-partition (`L334–338`):
> Let $G=(V,E)$ be an arbitrary graph. A decomposition $\Pi=\{E_1,\dots E_k\}$ of $E$ is a called \emph{(cograph) $k$-decomposition}, if each subgraph $G_i = (V,E_i)$,\ $1\leq i\leq k$ of $G$ is a cograph. We call $\Pi$ a \emph{(cograph) $k$-partition} if $E_i\cap E_j=\emptyset$, for all distinct $i,j\in \{1,\dots,k\}$.

Upper bound theorem (`L573–580`) and Conjecture (`L624–628`, repeated verbatim in `journal-cographEdgeDec.tex:L1313–1317`):
> ```latex
> \begin{conjecture}
> For every graph $G$ with maximum degree $\Delta$
> there is a cograph $\Delta$-decomposition.
> 	\label{conj:k-partDelta}
> \end{conjecture}
> ```

*(Explicit non-claims: we do NOT settle Conjectures `conj:k-part2` (`1509.05069:L1399–1404`, hypercubes $Q_{2k}$) or `conj:k-part1` (`1509.05069:L1409–1416`, arbitrary optimal $k$). For the degenerate edgeless case $\Delta = 0$, $E = \emptyset$ has the empty $0$-partition $\Pi = \emptyset$.)*

## Gate 1 Novelty Check Receipt (UTC: `2026-12-23T00:54Z–00:59Z`)

- **Local check:** No existing directory matching `1501.03931` or `1509.05069` in `targets/`.
- **`tools/novelty_grep.py 1501.03931`:** `0` hits across `453` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1501.03931`, `Hellmuth`, `Wieseke` — all `counts={}`. `cograph` returned 2 unrelated claims (`IIS-C-5679` proper thinness, `IIS-C-6138` `1402.1587` shortest TAR).
- **`tools/arxiv_fetch.py query`:**
  - `id:1501.03931`: `1` hit (`1501.03931v2`).
  - `'all:"1501.03931" OR all:"1509.05069" OR all:"cograph edge decomposition" OR all:"cotree representation"'` (`--max-results 20`): `2` hits (`1509.05069v1` and `1501.03931v2` themselves).
  - `'all:"P4-free" AND (all:"edge partition" OR all:"edge-partition" OR all:"edge decomposition")'`: `0` hits.
- **CrossRef:** `10.1007/s10878-017-0111-7` (`14` cites), `10.1007/978-3-319-21398-9_48` (`9` cites).
- **OpenCitations v2:**
  - `doi:10.1007/s10878-017-0111-7`: `17` citers — all `16` DOIs CrossRef-title-resolved + `arXiv:1701.07689v4` checked via `arxiv_fetch.py`; none concern `conj:k-partDelta` (orthology/phylogenomics, PCGs, median graphs, edge-colored permutation graphs, best match graphs, short-text clustering, di-cographs, 2-clubs).
  - `doi:10.1007/978-3-319-21398-9_48`: `9` citers — all resolved via CrossRef; none concern `conj:k-partDelta`.
- **DataCite:** `10.48550/arxiv.1509.05069` (self; `1501.03931` query timed out at 10s).
- **Zenodo:** `0` hits for `"1501.03931" OR "1509.05069"` and `"1509.05069"`.
- **HAL:** `0` hits for `"1501.03931" OR "1509.05069"` and `"1509.05069"`.
- **GitHub:** `repos`: `0` (`"1501.03931"`, `"1509.05069"`). `issues`: `0` (`"1509.05069"`), `1` (`facebookresearch/atlas-lean#2611`, *"WantedExt: COGRAPH EDITING is NP-complete"*, unrelated to `conj:k-partDelta`).
- **Figshare (POST):** top 5 returned for `"1501.03931"` and `"1509.05069"` are unrelated fuzzy hits (`taVNS`, `Al,Gd)N Thin Films`, `WAIS-III`, etc.).
- **`search_web`:** Checked Hellmuth–Wieseke, `10.1007/s10878-017-0111-7`, `cograph edge decomposition maximum degree`, `P4-free Partition and Cover Numbers` (Block et al., *ITC 2021*, cites Algor–Alon `[3]`, not Vizing), `edge partition P3 K2 Vizing`, `defective edge coloring Delta` — no published proof of `conj:k-partDelta` for all $\Delta \ge 1$ found. *(Asymptotic prior art disclosed per Gate 2: Algor–Alon 1989 and Alon–McDiarmid–Reed 1992 prove star arboricity $\mathrm{st}(G) \le a(G) + O(\log \Delta) < \Delta$ for sufficiently large $\Delta \ge \Delta_0$ (and since star forests are cographs, `conj:k-partDelta` holds asymptotically for large $\Delta$); our proof newly settles **all $\Delta \ge 1$** constructively with components in $\{K_1, K_2, P_3\}$.)*
- **Disclosed residuals (for Gate 2):** `DataCite` query for `1501.03931` timed out once; `Semantic Scholar` and `OpenAlex filter=cites:` currently rate-limited (`429` / daily budget until `04:40 UTC`); *J. Comb. Optim.* 2018 & *COCOON 2015* VoRs and several non-arXiv citers (e.g. `10.1007/978-3-031-91357-0_3`, `10.1016/j.aam.2022.102377`) are paywalled/unopened.

## Settlement Summary

**PROVED: YES.** Every finite simple graph $G = (V, E)$ with maximum degree $\Delta \ge 1$ admits a cograph $\Delta$-partition (hence a cograph $\Delta$-decomposition) $\Pi = \{E'_1, \dots, E'_\Delta\}$ into $\Delta$ nonempty pairwise-disjoint edge sets such that every connected component of $(V, E'_c)$ is isomorphic to $K_1$, $K_2$, or $P_3$ (and hence is $P_4$-free). The proof starts from a Vizing $(\Delta+1)$-edge-coloring, assigns each extra-color edge $e = \{u, v\}$ a list $L(e) = \{\alpha(u), \alpha(v)\}$ of missing colors in $\{1, \dots, \Delta\}$, and properly list-colors the resulting conflict multigraph (which has maximum degree $\le 2$ and distinct incident edge colors at every degree-$2$ vertex). Given the $(\Delta+1)$-edge-coloring, the reduction runs in $O(|V| + |E|)$ time. See [PROOF.md](PROOF.md) and [verify.py](verify.py).
