---
source: arXiv:1803.00284v1 (J. Graph Theory 92(1):5-18, 2019, doi:10.1002/jgt.22437)
authors: Yuefang Sun, Gregory Gutin, Anders Yeo, Xiaoyan Zhang
title: Strong Subgraph k-connectivity
status: reported
reported_utc: 2026-12-29T15:23:00Z
owner: scout-3
updated: 2026-12-29T15:23:00Z
identifiers:
  - arXiv:1803.00284v1
  - doi:10.1002/jgt.22437
  - submitted: 2018-03-01 (v1)
  - age_years: 8.8
  - journal_ref: "Journal of Graph Theory 92(1):5-18, 2019"
---

# Target: Complexity of Deciding $\kappa_k(D) \ge \ell$ for Fixed $k, \ell \ge 2$ (`arXiv:1803.00284v1`)

## Primary Source Metadata

- **arXiv ID:** `arXiv:1803.00284v1` (`https://arxiv.org/abs/1803.00284v1`)
- **Submitted:** `2018-03-01` (8.8 years old as of Dec 2026)
- **Authors:** Yuefang Sun, Gregory Gutin, Anders Yeo, Xiaoyan Zhang
- **Journal VoR:** *Journal of Graph Theory* 92(1):5–18, 2019, `doi:10.1002/jgt.22437`
- **Restated still open in:** Sun & Gutin, *Strong Subgraph Connectivity of Digraphs: A Survey*, `arXiv:1808.02740v1` (*J. Interconnection Networks* 21(4), 2021, `doi:10.1142/S0219265921420044`, Conjecture `\ref{conj1}`).

## Verbatim Conjecture Statement (`arXiv:1803.00284v1`, Section "Open Problems", `\label{sec:openq}`)

> We conjecture that it is NP-complete to decide for fixed integers $k\ge 2$ and $\ell\ge 2$ and a given digraph $D$ whether $\kappa_k(D)\ge \ell$.

*(Also stated in Section 1: "Similarly to generalized $k$-connectivity, we do not know whether the problem of deciding $\kappa_k(D)\ge \ell$ is NP-complete for fixed $k\ge 2$ and $\ell \ge 2$, but we conjecture that it is the case.")*

### Verbatim Definitions (`arXiv:1803.00284v1`, Section 1)

> Let $D=(V(D),A(D))$ be a digraph of order $n$, $S\subseteq V$ a $k$-subset of $V(D)$ and $2\le k\leq n$. Strong subgraphs $D_1, \dots , D_p$ containing $S$ are said to be {\em $S$-internally disjoint} or, simply, {\em internally disjoint} if $V(D_i)\cap V(D_j)=S$ and $A(D_i)\cap A(D_j)=\emptyset$ for all $1\le i<j\le p$.
>
> Let $\kappa_S(D)$ be the maximum number of internally disjoint strong digraphs containing $S$ in $D$. The {\em strong subgraph $k$-connectivity} is defined as
> $$\kappa_k(D)=\min\{\kappa_S(D)\mid S\subseteq V(D), |S|=k\}.$$

## Exact Resolution Summary ([PROOF.md](PROOF.md))

**Positive answer (complete settlement for ALL fixed integers $k \ge 2$ and $\ell \ge 2$):**
- **Theorem 1 ([PROOF.md](PROOF.md)):** For every fixed $k \ge 2$ and $\ell \ge 2$, deciding whether a given simple digraph $D$ satisfies $\kappa_k(D) \ge \ell$ is **$\mathsf{NP}$-complete**.
- **Membership in $\mathsf{NP}$:** Only $\binom{n}{k} = O(n^k)$ subsets $S$ of size $k$ exist; guessing $\ell$ $S$-internally disjoint strong subgraphs for each $S$ gives a polynomial-size, polynomial-time verifiable certificate.
- **$\mathsf{NP}$-hardness:** Direct polynomial-time reduction from `Directed 2-Linkage` (Fortune–Hopcroft–Wyllie 1980, cited in `1803.00284v1` Theorem `\ref{thm:2complexity}`). Adding $m = k + 2 + (\ell-2)^2$ dummy vertices $Z$, two gadget vertices $x, y$, and $\ell - 2$ universal-digon highway vertices $W$, plus terminal-hub arcs $(v, s_i), (t_i, v)$ for $v \in V(D_0) \cup Z$, yields a simple digraph $D'$ with $|V(D')| = |V(D_0)| + O(1)$ such that:
  - if $\kappa_k(D') \ge \ell$, then $S_0 = \{x, y, z_1, \dots, z_{k-2}\}$ forces two vertex-disjoint simple paths $s_1 \leadsto t_1, s_2 \leadsto t_2$ entirely inside $D_0$ (using $N^\pm(x), N^\pm(y)$ of size $\ell$, unique in-neighbor $t_1$ for $\{x, y\} \cup Z$ in $H_1$, unique in-neighbor $t_2$ for $\{y\} \cup Z$ in $H_2$, and unique in/out-neighbor $s_2$ for $x$ in $H_2$);
  - if $D_0$ has disjoint paths $P_1: s_1 \leadsto t_1$ and $P_2: s_2 \leadsto t_2$, then **every** $k$-subset $S \subseteq V(D')$ admits $\ell$ explicit pairwise internally vertex-disjoint and arc-disjoint strong subgraphs $H_1, \dots, H_\ell$ containing $S$.

### Explicit Non-Claims
- Does **not** address planar digraphs or digraphs of bounded directed treewidth (`Open Problems` sentences 5–6).
- Does **not** address the undirected generalized $k$-connectivity question (which is in $\mathsf{P}$ for fixed $k, \ell$ by Li–Li 2014).
- Does **not** address strong subgraph $k$-arc-connectivity $\lambda_k(D) \ge \ell$ (`1805.01687`).

## Gate 1 Novelty Receipt (`2026-12-23T00:12Z`)

- `tools/isitsolved_watch.py query --no-fail`: `"1803.00284"` -> `{}`; `"Yuefang Sun"` -> `{}`; `"strong subgraph"` -> `0` relevant hits; `"Gutin"` -> connection refused residual (recheck at Gate 2).
- `tools/novelty_grep.py "1803.00284" "strong subgraph"` -> only `watch/snapshots/watch-3/oa-recheck-hist-548-594-2026-12-21.md` citation list (no claim).
- `tools/arxiv_fetch.py query 'all:"strong subgraph" AND (all:"NP-complete" OR all:"complexity")'` -> `5` total (`1803.00284v1`, `1805.01687v1`, `1808.02740v1` survey still stating Conjecture `\ref{conj1}` open, `2110.12783v1` `.tex`-scanned: only $\kappa_S(D)$ on symmetric/Eulerian digraphs).
- `CrossRef`: `10.1002/jgt.22437` (`17` cites); `10.1142/s0219265921420044` (`2` cites).
- `DataCite`: `1803.00284` -> `200`, `1` (itself).
- `Zenodo`: `"strong subgraph" AND "NP-complete"` -> `200`, `0`.
- `HAL`: `"strong subgraph"` -> `200`, `1` (unrelated spanning strong subgraph bound).
- `Figshare` (POST): `"strong subgraph connectivity"` -> `200`, `0`.
- `search_web`: `0` papers resolving Conjecture 1 ($\kappa_k(D) \ge \ell$ for fixed $k, \ell \ge 2$).
- **Residuals:** `S2` `429`, `OCv2`/`OA`/`isitsolved("Gutin")` transient connection-refused, `GitHub` unquoted `"strong subgraph"` too broad (`5568`), paywalled *JGT* 2019 (`10.1002/jgt.22437`) and Sun 2026 SpringerBrief Ch. 4 (`10.1007/978-981-95-8743-8_4`, *Steiner Type Packing Problems in Digraphs*).

## Verification

- Script: [verify.py](verify.py) (exact integer/set/graph arithmetic, zero floats; imports: `itertools`).
- Run `.venv/bin/python -B -W error -u targets/sun-1803.00284-strong-subgraph-kconn-npc/verify.py`: exhaustively verifies every single $k$-subset $S \subseteq V(D')$ across 3 YES-instances and $(k, \ell) \in \{(2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,3)\}$, verifies soundness on 3 NO-instances (incl. exact neighborhoods, unique in-neighbors, and 2-linkage obstruction), and brute-forces ALL maximal vertex partitions on `cross4` for $k=2,3$.
