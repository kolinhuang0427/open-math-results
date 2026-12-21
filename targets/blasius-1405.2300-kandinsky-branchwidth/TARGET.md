---
source: "arXiv:1405.2300v1 / ESA 2014, doi:10.1007/978-3-662-44777-2_14 (Thomas Bläsius, Guido Brückner & Ignaz Rutter, \"Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model\", submitted 2014-04-14, 39 pages, 19 figures, 12.7 years old)"
status: reported
owner: scout-4
updated: 2026-12-21T16:03:40Z
identifiers:
  - "arXiv:1405.2300v1"
  - "doi:10.1007/978-3-662-44777-2_14"
  - "doi:10.48550/arXiv.1405.2300"
  - "OA:W133636673"
---

# Bläsius–Brückner–Rutter (2014) — Bend minimization in the Kandinsky model parameterized by branch width only (`FPT` vs `W[1]`-hard)

## Primary source & verbatim statement

Source: `tools/.arxiv_cache/eprint/1405.2300.src` (`kandinsky.tex`), `arXiv:1405.2300v1` (submitted `2014-04-14`; `cs.CG`, `cs.DS`; `Comments: 39 pages, 19 figures`; published *ESA 2014*, `doi:10.1007/978-3-662-44777-2_14`).

Context & open question (`kandinsky.tex` L2272–2280, L2299–2310, Section `Conclusion`):
> **Corollary (L2272–2280):** Let $G$ be a plane graph with maximum face-degree $\Delta_F$, and branch width $k$. An optimal Kandinsky representation can be computed in $O(n^3 + n\cdot k\cdot (2m + 2\Delta_F - 3)^{\lfloor 1.5k\rfloor - 1}\cdot 330^k)$ time. An optimal $b$-bend Kandinsky representation can be computed in $O(n^3 + n\cdot k\cdot ((2b+2)\cdot \Delta_F - 2b - 3)^{\lfloor 1.5k\rfloor - 1}\cdot 330^k)$ time.
>
> **Open question (L2299–2310):** On the positive side, we gave an algorithm with running time $2^{O(k\log n)}$ for graphs of bounded branch width. In fact, the problem is FPT with respect to $k + b + \Delta_F$, where $k$ is the branch width, $b$ is the maximum number of bends on a single edge in the drawing and $\Delta_F$ is the size of the largest face in the combinatorial embedding. For general planar graphs this gives a subexponential exact algorithm with running time $2^{O(\sqrt{n}\log n)}$.
>
> We leave open the question whether the number of parameters used to obtain an FPT algorithm can be decreased. Is the problem $W[1]$-hard when parameterized by branch width only?

## Scope

Plane graph $G = (V, E)$ with fixed combinatorial embedding, parameter $k = \mathrm{bw}(G)$ (equivalently $\Theta(\mathrm{tw}(G))$). Compute a bend-minimum Kandinsky orthogonal representation (vertices may have degree $> 4$, placed as uniform grid boxes, with parallel edges leaving the same side without crossings and exact `bend-or-end` constraints).
- Known: `NP`-complete in general (`1405.2300v1`), `XP` in $k$ ($2^{O(k\log n)}$), `FPT` in $k + b + \Delta_F$, and `O(n^3)` for series-parallel graphs ($k \le 2$).
- **Question:** Is bend minimization in the Kandinsky model `FPT` or `W[1]`-hard when parameterized by branch width $k$ only? (Note also the sharper intermediate question mentioned in L2308–2309: whether $b$ or $\Delta_F$ can be dropped while staying `FPT`!)

## Gate 1 novelty receipt (`2026-12-21T12:57Z`–`13:01Z`)

- Repo collision check (`targets/` + `RESULTS.md` grep for `1405.2300` / `Kandinsky`): `0` matches.
- `tools/novelty_grep.py "1405.2300"`: `0` lines.
- `tools/isitsolved_watch.py query "1405.2300"`: `counts={}`.
- `tools/arxiv_fetch.py abs 1405.2300`: `v1` (`2014-04-14`), `Comments: 39 pages, 19 figures`, no jref in arXiv metadata (published *ESA 2014*, `doi:10.1007/978-3-662-44777-2_14`).
- `tools/arxiv_fetch.py query 'all:"1405.2300" OR (all:"Kandinsky" AND (all:"branch width" OR all:"branchwidth" OR all:"treewidth"))'`: returned only `1405.2300v1`.
- OpenCitations `OCv2`: `doi:10.48550/arXiv.1405.2300` → `0`; `doi:10.1007/978-3-662-44777-2_14` → `12` (`1708.09107` `.src` scanned: `0` hits; `10.1007/978-3-030-92931-2_21` = outer-1-plane visibility; `10.7155/jgaa.00596` = bimodal L-drawings; remaining citers **pending Gate 2**).
- OpenAlex `OA` (`W133636673`): `cited_by_count: 18` (**residual for Gate 2 citer closure**).
- GitHub API `GH_i`: `0`; Zenodo exact `"1405.2300"`: `0`.
- `search_web`: `0` resolutions of `FPT` vs `W[1]`-hard parameterized by branch width only.

## Computational probe

See [notes/scout-5-probe.md](notes/scout-5-probe.md) — exact integer DP state-factor scaling check for `(2m + 2*Delta_F - 3)^{floor(1.5k)-1} * 330^k`.
