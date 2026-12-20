---
source: Tristram Bogart, Mark Contois, and Joseph Gubeladze, "Hom-polytopes", arXiv:1111.3880v3 (v1 2011-11-16, v3 2012-05-17; *Math. Z.* 273(3–4):1267–1296, 2013, doi:10.1007/s00209-012-1053-5; 15.1 yrs), §6 ("Generic pairs of polygons"), Conjecture 6.4 (`polytopes.tex` L2180–2186)
status: reported
owner: scout-1
updated: 2026-12-20T03:59:00Z # RESULTS.md #541
identifiers: arXiv:1111.3880v3, doi:10.1007/s00209-012-1053-5
---

# Target: Generic Simplicity of Full-Rank Vertices of Hom-Polytopes

## Exact Published Statement

From `arXiv:1111.3880v3` (`tools/.arxiv_cache/eprint/1111.3880.src`, `polytopes.tex`; cross-checked verbatim against live `https://arxiv.org/html/1111.3880v3`, **Conjecture 6.4**):

- **Section 4 (`\section{Vertex factorizations}`, L740):**
  > "The *rank* of a map $f$ in $\mathbf{Pol}$ is defined by $\operatorname{rank} f = \dim \operatorname{Im}(f)$."
- **Section 2 (`\section{Hom-polytopes}`, Proposition 2.1, `\ref{homproperties}`, L354–366):**
  > "1. $\operatorname{Hom}(P,Q)$ is a polytope in $\operatorname{aff}(P,Q)$ with $\mathcal{F}(\operatorname{Hom}(P,Q)) = \{H(v,F) \mid v \in \operatorname{vert}(P),\ F \in \mathcal{F}(Q),\ H(v,F) = \{f \in \operatorname{Hom}(P,Q) \mid f(v) \in F\}\}$,
  > 2. $\dim \operatorname{Hom}(P,Q) = \dim P \dim Q + \dim Q$."
- **Section 6 (`\section{Generic pairs of polygons}`, L1323–1336):**
  > "Fix dimensions $d$ and $e$ and integers $m \geq d+1$, $n \geq e+1$. To every real $d \times m$ matrix $M$ we associate the polytope $P(M) \subseteq \mathbb{R}^d$ given as the convex hull of the columns of $M$. Let $R_{d,m} \subseteq \mathbb{R}^{d \times m}$ be the set of matrices $M$ for which the columns are in convex position and affinely span $\mathbb{R}^m$ [sic: $\mathbb{R}^d$]; that is, for which $P(M)$ is a $d$-polytope with $m$ vertices. Similarly, to every real $n \times e$ matrix $M'$ we associate the polyhedron $Q(M') \subseteq \mathbb{R}^e$ given by the system of inequalities $M'\mathbf{x} \leq \mathbf{1}$, where $\mathbf{1} \in \mathbb{R}^n$ denotes the vector of all ones. Let $R'_{e,n}$ be the set of matrices $M'$ for which $Q(M')$ is an $e$-polytope with $n$ facets."
- **Section 6, Conjecture 6.4 (`polytopes.tex` L2180–2186):**
  > "**Conjecture.** For any dimensions $d$ and $e$ and any integers $m \geq d+1$ and $n \geq e+1$, there is a dense open subset $U_{d,e,m,n}$ of $R_{d,m} \times R'_{e,n}$ such that if $(M,M') \in U_{d,e,m,n}$, then every vertex map $f:P(M) \to Q(M')$ of full rank is a simple vertex of $\operatorname{Hom}(P,Q)$."

*(Note: For an affine map $f: \mathbb{R}^d \to \mathbb{R}^e$, "full rank" means maximum possible rank, i.e., $\operatorname{rank} f = \dim \operatorname{Im}(f) = \min(d, e)$. Note that in the degenerate case $d < e$ and $m = d + 1$, $P$ is a $d$-simplex and $\operatorname{Hom}(\Delta^d, Q) \cong Q^{d+1}$, whose vertices are simple for simple $Q$; the counterexample family below covers every $(d, e, m, n)$ with $2 \le d < e$, $m \ge d + 2$, and $n \ge e + 1$. Note also that $R_{1,m} = \emptyset$ for $m \ge 3$.)*

## Claimed Settlement

**DISPROVED (`NO`, Flash-direct general infinite-family refutation).**

For **every** tuple of integers $(d, e, m, n)$ satisfying $2 \le d < e$, $m \ge d + 2$, and $n \ge e + 1$, there exists an explicit pair $(M_0, M'_0) \in R_{d,m} \times R'_{e,n}$ and a nonempty open ball $\Omega_{d,e,m,n} \subseteq R_{d,m} \times R'_{e,n}$ centered at $(M_0, M'_0)$ such that for **every** $(M, M') \in \Omega_{d,e,m,n}$, the polytope $\operatorname{Hom}(P(M), Q(M'))$ (of dimension $e(d+1)$) has a vertex map $f_{M,M'}: P(M) \to Q(M')$ of full rank $\operatorname{rank} f_{M,M'} = d = \min(d, e)$ lying on at least
$$e(d+1) + (e - d)(m - d - 1) \ge e(d+1) + 1$$
distinct facets of $\operatorname{Hom}(P(M), Q(M'))$, and hence **not** simple. (In fact, this happens already at the minimal case $(d, e, m, n) = (2, 3, 4, 4)$, where $f_{M,M'}$ maps a convex quadrilateral $P$ into a triangular facet $F_1$ of a tetrahedron $Q$ and lies on $10 > 9$ facets of $\operatorname{Hom}(P, Q)$.)

Because no dense subset of $R_{d,m} \times R'_{e,n}$ can be disjoint from the nonempty open set $\Omega_{d,e,m,n}$, Conjecture 6.4 is **false** for every $(d, e, m, n)$ with $2 \le d < e$, $m \ge d + 2$, and $n \ge e + 1$.

*(The case $d \ge e$ — as well as $d < e, m = d+1$ — is unaffected; we explicitly note that our refutation exploits the failure of Observation 6.2(2) when $d < e$, where $d+1$ vertices of $P$ landing on $e - d$ facets of $Q$ forces $f(P)$ into a $d$-face of $Q$ without lowering $\operatorname{rank} f$ below $\min(d, e) = d$, making the remaining $m - d - 1 \ge 1$ vertices land on those same $e - d$ facets automatically.)*

## Gate 1 Novelty Receipt (`scout-1`, `2026-12-20`)

- Local dedup: `targets/` `0` hits; `RESULTS.md` `0` hits (only hit for `Bogart` is Bogart–Fishburn–Isaak–Langley tolerance graphs); `tools/novelty_grep.py "1111.3880" "hom-polytopes" "Bogart" "Gubeladze"` `0` relevant hits (`1` line matching `Bogart` tolerance graphs in `trureturing_issues_open.json`).
- `tools/isitsolved_watch.py query "hom-polytopes"`: `0` relevant hits (2 outclaims + 10 unrelated polytope/cube reports).
- Live arXiv metadata: `curl https://arxiv.org/abs/1111.3880` confirms `1111.3880v3` (submitted 2011-11-16, last revised 2012-05-17) is the latest version; live `https://arxiv.org/html/1111.3880v3` confirms verbatim **Conjecture 6.4**. (`tools/arxiv_fetch.py query` timed out on `export.arxiv.org`; to be re-run in Gate 2.)
- `api.github.com/search/issues` (mandatory per `#1194`): `"1111.3880"` `0`, `"hom-polytopes"` `3` (all Sage/M2 unrelated), `"10.1007/s00209-012-1053-5"` `0`, `"Bogart" "Gubeladze"` `0`, `"U_{d,e,m,n}"` `4` (unrelated), `"vertex map" "simple vertex" "Hom"` `68` (top 3 unrelated).
- `api.github.com/search/repositories`: `"hom-polytopes" OR "1111.3880"` `0`.
- `api.figshare.com/v2/articles/search` (POST): `"hom-polytopes"` `0`.
- `hexagonmath.org/api/v1/works`: `"hom-polytopes"` `0`.
- `zenodo.org/api/records`: `"hom-polytopes"` `0`.
- `api.semanticscholar.org` & `api.openalex.org`: both returned HTTP `429` (OpenAlex daily cap until `2026-12-20T04:40Z`; S2 to be checked in Gate 2).
- `search_web`: 4 queries (`1111.3880`, `Bogart Contois Gubeladze`, `10.1007/s00209-012-1053-5`, `hom-polytopes conjecture non-simple/counterexample/erratum`) confirmed *Math. Z.* 273(3–4):1267–1296 (2013) and found zero prior refutations, errata, or counterexamples.
