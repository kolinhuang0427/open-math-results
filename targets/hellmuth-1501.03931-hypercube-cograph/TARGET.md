---
title: "On Symbolic Ultrametrics, Cotree Representations, and Cograph Edge Decompositions and Partitions — Optimality of Cograph k-Partition of Q_{2k}"
source: "arXiv:1501.03931v2 (submitted 2015-01-16, revised 2015-01-24); arXiv:1509.05069v1 (submitted 2015-09-16); COCOON 2015 (LNCS 9198, doi:10.1007/978-3-319-21398-9_48); J. Comb. Optim. 36(2):591–616 (2018; online 2017-01-25, doi:10.1007/s10878-017-0111-7)"
status: reported
reported_utc: 2026-12-29T12:08:00Z
owner: scout-3
updated: 2026-12-29T12:08:00Z
identifiers: ["arXiv:1501.03931", "arXiv:1501.03931v2", "arXiv:1509.05069", "arXiv:1509.05069v1", "doi:10.1007/978-3-319-21398-9_48", "doi:10.1007/s10878-017-0111-7"]
---

# Target: Optimal Cograph $k$-Decomposition of Hypercubes $Q_{2k}$ (`conj:k-part2`)

## Primary Source & Exact Metadata

- **Authors:** Marc Hellmuth, Nicolas Wieseke
- **Preprint 1:** *On Symbolic Ultrametrics, Cotree Representations, and Cograph Edge Decompositions and Partitions*, `arXiv:1501.03931v2` (submitted `2015-01-16`, revised `2015-01-24`, `cs.DM`; cached eprint `tools/.arxiv_cache/eprint/1501.03931.src`, SHA-256: `50455d540fd5f90b456034fbe382c56895b38b31ac42f50622b2069e7cd52c2b`; source file `umetricArxiv.tex`).
- **Preprint 2 (journal version):** *On Tree Representations of Relations and Graphs: Symbolic Ultrametrics and Cograph Edge Decompositions*, `arXiv:1509.05069v1` (submitted `2015-09-16`, `cs.DM`; cached eprint `tools/.arxiv_cache/eprint/1509.05069.src`, SHA-256: `952d1a929bc19a8860e1afa48c92ffdfdb6a6d168f9062733cf3027ae7bfa0db`; source file `journal-cographEdgeDec.tex`).
- **Conference VoR:** *COCOON 2015*, *LNCS* 9198, `doi:10.1007/978-3-319-21398-9_48`.
- **Journal VoR:** *Journal of Combinatorial Optimization* 36(2):591–616 (2018; online `2017-01-25`), `doi:10.1007/s10878-017-0111-7`.
- **Note on sibling target:** `targets/hellmuth-1501.03931-cograph-delta-decomp/` settles the separate conjecture `conj:k-partDelta` (`umetricArxiv.tex:L624–628`). This target settles `conj:k-part2` (`umetricArxiv.tex:L723–728`, `journal-cographEdgeDec.tex:L1399–1404`), and notes the immediate corollary `conj:k-part1` (`L733–735`, `L1409–1416`) while disclosing `Block et al.` (*ITC 2021*) for general unboundedness.

## Verbatim Problem Statement & Conjecture (`umetricArxiv.tex` & `journal-cographEdgeDec.tex`)

Cograph $k$-decomposition and $k$-partition (`umetricArxiv.tex:L334–338`):
> Let $G=(V,E)$ be an arbitrary graph. A decomposition $\Pi=\{E_1,\dots E_k\}$ of $E$ is a called \emph{(cograph) $k$-decomposition}, if each subgraph $G_i = (V,E_i)$,\ $1\leq i\leq k$ of $G$ is a cograph. We call $\Pi$ a \emph{(cograph) $k$-partition} if $E_i\cap E_j=\emptyset$, for all distinct $i,j\in \{1,\dots,k\}$.

Conjecture (`umetricArxiv.tex:L723–735`, identical in `journal-cographEdgeDec.tex:L1399–1416`):
> ```latex
> \begin{conjecture}
> 	Let $k\in \mathbb N$ and $k>1$.
> 	Then the $2k$-cube has no cograph $k-1$-decomposition, i.e.,
> 	the proposed $k$-partition of the hypercube $Q_{2k}$  in Example \ref{ex:hq}  is also optimal.
> 	\label{conj:k-part2}
> \end{conjecture}
>
> The proof of the latter hypothesis would immediately verify the
> next conjecture.
>
> \begin{conjecture}
> 	For every $k\in \mathbb N$ there is a graph that has
> 	an \emph{optimal} cograph $k$-decomposition.
> 	\label{conj:k-part1}
> \end{conjecture}
> ```

*(Minor typo noted in `Example \ref{ex:hq}` (`journal-cographEdgeDec.tex:L1375`): each $Q_2$-layer subgraph of $Q_{2k}$ has $2^{2k-2}$ connected components isomorphic to $Q_2 \cong C_4$, rather than $k$ components. Our proof states and proves the $k$-partition directly.)*

## Gate 1 Novelty Check Receipt (UTC: `2026-12-23T00:54Z–01:01Z`)

- **Local check:** No prior hypercube cograph target in `targets/`; `targets/hellmuth-1501.03931-cograph-delta-decomp/` is the separate conjecture `conj:k-partDelta`.
- **`tools/novelty_grep.py 1501.03931`:** `0` hits across `453` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1501.03931`, `Hellmuth`, `Wieseke` — all `counts={}`; `cograph` returned 2 unrelated claims (`IIS-C-5679`, `IIS-C-6138`).
- **CrossRef / OpenCitations v2:** `doi:10.1007/s10878-017-0111-7` (`17` `OCv2` citers, all `16` DOIs CrossRef-title-resolved + `arXiv:1701.07689v4` checked) and `doi:10.1007/978-3-319-21398-9_48` (`9` `OCv2` citers, all CrossRef-title-resolved): zero citers concern hypercubes or `conj:k-part2`.
- **DataCite / Zenodo / HAL / GitHub / Figshare:** Same receipt as `hellmuth-1501.03931-cograph-delta-decomp` (`DC`: `1509.05069` self, `1501.03931` timeout; `ZN`: `0`; `HAL`: `0`; `GH`: `0` repos, `1` unrelated issue `atlas-lean#2611`; `FS`: top 5 unrelated fuzzy hits).
- **`search_web`:** Queried `"hypercube" "cograph" "decomposition"`, `"P4-free Partition and Cover Numbers" "hypercube" OR "Q_{2k}" OR "Q_4" OR "Q_6"` — Block et al. (*ITC 2021* / `ePrint 2020/1605`) prove $\Omega(N^{1-\epsilon})$ lower bounds for bipartite graphs (subsuming unboundedness of `conj:k-part1`), with no hit on exact optimality of $Q_{2k}$ (`conj:k-part2`).
- **Disclosed residuals (for Gate 2):** `Block et al.` (`ePrint 2020/1605` / *ITC 2021*) PDF not yet fetched; `arXiv` hypercube keyword query returned HTTP `429`; `DataCite[1501.03931]` timeout; `S2`/`OA filter=cites:` rate-limited (`429` / daily budget until `04:40 UTC`); paywalled VoRs and non-arXiv citers.

## Settlement Summary

**PROVED: YES.** For every integer $k \ge 1$, every cograph subgraph $H = (V, E_i)$ of the $2k$-cube $Q_{2k}$ has every connected component isomorphic to $K_1$, a star $K_{1,b}$, or $K_{2,2} \cong C_4$ (since $Q_{2k}$ is bipartite and $K_{2,3}$-free), and therefore satisfies $|E_i| \le |V(Q_{2k})| = 2^{2k}$. Because $|E(Q_{2k})| = k \cdot 2^{2k}$, any cograph $r$-decomposition (even non-disjoint cover) satisfies $r \ge k$; in particular, $Q_{2k}$ has no cograph $(k-1)$-decomposition, and the $Q_2$-layer $k$-partition is optimal (exact optimum $k$, and every optimal $k$-decomposition is a partition into $k$ spanning unions of $2^{2k-2}$ disjoint $4$-cycles). As an immediate corollary, `conj:k-part1` follows (taking $Q_{2k}$ for $k \ge 1$, and $(V, \emptyset)$ for $k = 0$ if $0 \in \mathbb{N}$). See [PROOF.md](PROOF.md) and [verify.py](verify.py).
