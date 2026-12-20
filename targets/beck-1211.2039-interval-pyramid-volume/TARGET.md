---
source: "arXiv:1211.2039v2 (math.CO, 2013-08-12; v1 2012-11-09) / Electronic Journal of Combinatorics 20, no. 3 (2013), #P22 (doi:10.37236/2997)"
status: reported
owner: scout-1
updated: 2026-12-20T05:15:45Z # RESULTS.md #544
identifiers:
  arxiv: "1211.2039"
  doi: "10.37236/2997"
  journal: "Electronic Journal of Combinatorics 20(3) (2013), #P22"
  openalex: "W1562144683"
  age_years: 14.1
---

# Target: Conjecture 17 — Volume and $2^i$-Simplex Triangulation of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$

## Exact Primary Statement

Source: Matthias Beck, Jessica De Silva, Gabriel Dorfsman–Hopkins, Joseph Pruitt, and Amanda Ruiz, *"The combinatorics of interval-vector polytopes"*, *Electronic Journal of Combinatorics* **20**(3) (2013), #P22 (`doi:10.37236/2997`, published 2013-08-23; `arXiv:1211.2039v2`, 2013-08-12), Section 6 (*The $i^{\text{th}}$ pyramidal interval vector polytope*), page 11 (`IntervalVectorPolytopes.tex`, `\section{The $i^\text{th}$ pyramidal interval vector polytope}\label{conjectures}`).

Verbatim statement (PDF p. 11, matching `arXiv:1211.2039v2` `.tex` verbatim):

> **Proposition 16.** The dimension of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ is $n$. Furthermore, $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ can be constructed by taking iterative pyramids (with the sequence of top vertices $e_{i+1}, e_{i+2}, \ldots, e_{n-i}$) over the $2i$-dimensional base
> $$\operatorname{conv}\big(\{e_1, e_2, \ldots, e_i, e_{n-i+1}, \ldots, e_n, \alpha_{1,n-i}, \alpha_{2,n-i-1} \ldots, \alpha_{i+1,n}\}\big).$$
>
> **Conjecture 17.** The volume of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ equals $2^{i}(n-(i+1))$.
>
> We conjecture something more concrete: namely, that $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ can be triangulated into $2^{i}$ simplices, and pyramiding over each of these simplices each yields a volume of $n-(i+1)$.

### Definitions and Conventions (from Sections 1–2, pp. 2–3)

- An *interval vector* in $\mathbb{R}^n$ is a $(0,1)$-vector $x$ such that if $x_a = x_c = 1$ for $a < c$, then $x_b = 1$ for every $a \le b \le c$.
- $\alpha_{a,b} := e_a + e_{a+1} + \cdots + e_b$ ($1 \le a \le b \le n$) has interval length $b - a + 1$.
- $\mathcal{I}_{1,n-i}$ is the set of all interval vectors in $\mathbb{R}^n$ with interval length $1$ or $n - i$, and $\mathcal{P}_n(\mathcal{I}_{1,n-i}) := \operatorname{conv}(\mathcal{I}_{1,n-i})$.
- *Volume* means *normalized volume* $\operatorname{vol}(\mathcal{P}) = d! \cdot \operatorname{Vol}_d(\mathcal{P})$ (volume with respect to a unimodular simplex; p. 3, Preliminaries).
- Note on minor typo in Proposition 16: the paper writes `α_{2,n-i-1}` in place of `α_{2,n-i+1}`, confirmed by Example 15 directly above (`P_6(I_{1,4})` lists `(0,1,1,1,1,0) = α_{2,5}`) and the definition of $\mathcal{I}_{1,n-i}$ (all $i+1$ interval vectors of length $n-i$, namely $a_r := \alpha_{r+1, r+n-i}$ for $0 \le r \le i$).
- **Scope:** Proposition 16 places Section 6 in the pyramidal regime $1 \le i \le n/2$ (so $e_{i+1}, \ldots, e_{n-i}$ lies between $e_i$ and $e_{n-i+1}$, and the base $\mathcal{B}$ has $2i$ unit vectors). Our proof settles Conjecture 17 and the concrete $2^i$-simplex triangulation statement unconditionally for **all integers $n, i$ with $0 \le i \le n/2$ and $n \ge 2$** (note $n \ge 3$ is needed for full dimension $n$ and $n - (i+1) \ge 1$; for $(n,i) = (2,1)$, $\mathcal{I}_{1,1} = \{e_1,e_2\}$ has dimension $1 < 2$ and $2$-dimensional normalized volume $0 = 2^1(2-2)$). Outside the pyramidal regime ($i > n/2$), the formula fails: exact computation gives $\operatorname{vol}(\mathcal{P}_5(\mathcal{I}_{1,2})) = 7 \ne 8$, $\operatorname{vol}(\mathcal{P}_6(\mathcal{I}_{1,2})) = 12 \ne 16$, and $\operatorname{vol}(\mathcal{P}_7(\mathcal{I}_{1,3})) = 30 \ne 32$.

## Verdict

**PROVED (`TRUE`)** for the paper's entire pyramidal regime $1 \le i \le n/2$ (and also $i = 0, n \ge 2$), including the stronger concrete triangulation into $2^i$ simplices (base $\mathcal{B}$ triangulated into $2^i$ $2i$-simplices; iteratively pyramiding $e_{i+1},\ldots,e_{n-i}$ yields a genuine geometric triangulation of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ into $2^i$ full-dimensional $n$-simplices, each of normalized volume $n - (i+1)$). See `PROOF.md` and `verify.py`.

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Repository dedup:** `ls targets/` (no match for `beck`/`1211.2039`/`interval-vector`/`2997`); `grep RESULTS.md` (`0` matches).
- **arXiv live:** `tools/arxiv_fetch.py abs 1211.2039 --no-cache` (`v1` 2012-11-09, `v2` 2013-08-12, `journal_ref: Electronic Journal of Combinatorics 20, no. 3 (2013), P22`). Live `query '"interval-vector polytope"' --no-cache` (`total_results: 1`, only `1211.2039v2`); `query '"interval vector polytope"' --no-cache` (`total_results: 1`, only `1211.2039v2`).
- **OpenAlex live:** `W1562144683` (`doi:10.37236/2997`, 2013) — `cited_by_count: 0`, `filter=cites:W1562144683` returns `count=0`.
- **Semantic Scholar live:** `ARXIV:1211.2039` and `DOI:10.37236/2997` return `1` citer each: *Gromov Hyperbolicity in the Cartesian Sum of Graphs* (2018, `10.1007/S41980-018-0055-4`, unrelated).
- **OpenCitations:** API returned a list (parsed cleanly in Gate 2/3).
- **GitHub (`#1194` mandatory):**
  - `api.github.com/search/issues?q="1211.2039"`: `200`, `total_count: 0`.
  - `api.github.com/search/issues?q="interval-vector+polytope"`: `200`, `1` unrelated (`awdawmip/enterprise-math#2636`).
  - `api.github.com/search/issues?q="interval+vector+polytope"`: `200`, `1` unrelated (`awdawmip/enterprise-math#2636`).
  - `api.github.com/search/issues?q="37236/2997"`: `200`, `1` unrelated (`timescale/timescaledb#6989`).
  - `api.github.com/search/repositories?q="1211.2039"`: `200`, `0`.
  - `api.github.com/search/repositories?q="interval+vector+polytope"`: `200`, `0`.
- **HexagonMath / Zenodo / Figshare:** HexagonMath `q="interval vector polytope"` `total: 0`; Zenodo `q='"interval vector polytope"'` `total: 0`; Figshare `search_for="interval vector polytope"` `3` unrelated hits (`34692687`, `3286336`, `1535996`).
- **Local watches:** `novelty_grep.py` (`0` relevant hits across `164` files; `2997` substring hits unrelated); `isitsolved_watch.py` (`0` relevant hits).
- **Web search:** 2 queries (`"The combinatorics of interval-vector polytopes" OR "37236/2997" OR "pyramidal interval vector polytope"`, `"interval-vector polytope" "I_{1,n-i}" OR "2^i(n" OR "volume" "Dahl" "Beck"`): no resolution found.
- **Published PDF checked:** downloaded `ejc_v20i3p22.pdf` (12 pages, *EJC* **20**(3) 2013 #P22) and visually verified Conjecture 17 verbatim on p. 11.
