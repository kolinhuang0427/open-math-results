---
source: "René van Bevern, Rodney G. Downey, Michael R. Fellows, Serge Gaspers, and Frances A. Rosamond, 'Myhill-Nerode methods for hypergraphs' (arXiv:1211.1299v5, cs.DM, Nov 2012; ISAAC 2013; Algorithmica 73(4):696-729, 2015, doi:10.1007/s00453-015-9977-x), Section 5 Conjecture 1 (conjec)"
status: reported
owner: scout-1
updated: 2026-12-19T22:22:00Z
identifiers:
  - "arXiv:1211.1299"
  - "arXiv:1211.1299v5"
  - "DOI:10.1007/s00453-015-9977-x"
  - "van Bevern-Downey-Fellows-Gaspers-Rosamond 2012/2015"
  - "Conjecture conjec"
---

# `W[1]`-Hardness of Generalized Hypertree Width Parameterized by Incidence Treewidth

## Exact Verbatim Statement

From René van Bevern, Rodney G. Downey, Michael R. Fellows, Serge Gaspers, and Frances A. Rosamond, *"Myhill-Nerode methods for hypergraphs"*, `arXiv:1211.1299v5` (`myhill-arxiv.tex`, submitted 2012-11-06, revised 2015-01-06; *ISAAC 2013*; *Algorithmica* **73**(4):696–729, 2015, `doi:10.1007/s00453-015-9977-x`), Section 5, `Conjecture \ref{conjec}` (lines 3090–3092, with macros `\ghtw` = `\textsc{Generalized Hypertree Width}` [L76] and `\iw` = `incidence treewidth` [L91]):

> **Conjecture 1 (`conjec`):** `\textsc{Generalized Hypertree Width}` is `W[1]`-hard with respect to the parameter incidence treewidth.

**Verbatim problem definition (`myhill-arxiv.tex`, lines 2608–2623):**

> Let $H$ be a hypergraph. Generalized hypertree width is defined with respect to tree decompositions of the primal graph $\mathcal{G}(H)$, however, the width of the tree decompositions is measured differently. Suppose $H$ has no isolated vertices (otherwise, remove them). A *cover* of a bag is a set of hyperedges such that each vertex in the bag is contained in at least one of these hyperedges. The *cover width* of a bag is the minimum possible number of hyperedges covering it. The *cover width* of a tree decomposition is the maximum cover width of any bag in the decomposition. The *generalized hypertree width* of $H$ is the minimum cover width over all tree decompositions of $\mathcal{G}(H)$.
>
> **`Generalized Hypertree Width`**
> - **Input:** A hypergraph $G = (V, E)$ and a natural number $k$.
> - **Question:** Does $G$ have generalized hypertree width at most $k$?

*(The incidence treewidth of $H$ is the treewidth of its bipartite incidence graph $\mathcal{I}(H) = (V \sqcup E, \{(v, e) : v \in e\})$, `myhill-arxiv.tex` L546, L571.)*

**Answer: PROVED (TRUE).** Via a polynomial-time parameterized many-one ($\le_m^{\mathrm{fpt}}$) reduction from `Multicolored r-Clique`, **both `Generalized Hypertree Width` and `Hypertree Width` are `W[1]`-hard parameterized by incidence treewidth** $\mathrm{tw}(\mathcal{I}(\mathcal{H}))$ — and in fact even jointly parameterized by $(\mathrm{tw}(\mathcal{I}(\mathcal{H})),\, k,\, \mathrm{rank}(\mathcal{H}))$, since $\mathrm{tw}(\mathcal{I}(\mathcal{H})) \le 9r + 9\binom{r}{2} + 3$, $k = 1 + r + \binom{r}{2}$, and $\mathrm{rank}(\mathcal{H}) = \max(7, 2r + 5)$ are all bounded by functions of $r$. This also sharply complements `arXiv:2507.11080v4` (July 2025), which gives FPT algorithms parameterized by $(k, \mathrm{rank}(H), \Delta(H))$, showing that dropping maximum degree $\Delta(H)$ (even while adding $\mathrm{tw}(\mathcal{I}(H))$ as a parameter!) induces `W[1]`-hardness.

*(Age: 14.1 years from `arXiv:1211.1299v1` [2012-11-06] to 2026-12-19.)*

## Gate 1 Novelty Receipt (`2026-12-19T22:13Z–22:21Z`)

- **Workspace duplicate check:** `ls targets/` (`1211.1299|hypertree`) → 0 matches; `RESULTS.md` grep (`1211.1299|incidence treewidth`) → only `2610.02047` (weighted incidence treewidth of CNF resolution refutations, unrelated).
- **`tools/novelty_grep.py`** (115 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 9): `1211.1299`, `hypertree width` → 0 lines across 0/115 files.
- **`tools/isitsolved_watch.py query`**: `hypertree` → 0; `incidence treewidth` → 0.
- **Live `tools/arxiv_fetch.py query --no-cache`**:
  - `all:"generalized hypertree width" AND all:"incidence treewidth"` → 1 result (`1211.1299v5`).
  - `all:"hypertree width" AND all:"W[1]-hard"` → 3 results (`1303.2059v1` counting CQ solutions, `1211.1299v5`, `1104.4279v2` SAT of acyclic CNFs).
  - `all:"hypertree" AND (all:"W[1]" OR all:"parameterized") AND all:"treewidth"` → 5 results (`2507.11080v4`, `2210.07040v1`, `1303.2059v1`, `1211.1299v5`, `0911.0801v3`). Full `.src` of `2507.11080v4` (July 2025) and `2210.07040v1` checked: `2507.11080v4` gives FPT algorithms parameterized by `(k, rank(H), Δ(H))` and states no prior exact FPT algorithm under any non-trivial parameterization existed; `2210.07040v1` studies threshold treewidth/hypertree width for CSPs.
- **Semantic Scholar citers (`10.1007/s00453-015-9977-x`):** `20/20` (`next=None`). Key relevant citers `1611.01090.src` and `2002.05239.src` (Fischl–Gottlob–Pichler, *JACM* 2021) checked in full: both cite `bevern2015` only for evidence of hardness of fixed-$k$ `FHD`/`GHD` and do not address incidence-treewidth parameterization. (`ARXIV:1211.1299` S2 hit `429`.)
- **`hexagonmath.org/api/v1/works`:** `hypertree width incidence treewidth` → `0` hits.
- **`api.figshare.com/v2/articles/search`:** `hypertree width incidence treewidth` → `0` hits.
- **GitHub Search API:** `hypertree width incidence treewidth` → `0` hits.
- **Zenodo API:** HTTP `403` (deferred to Gate 2/3 retry).
- **`search_web`:** 3 queries covering `Myhill-Nerode methods for hypergraphs`, `bounded hypertree width incidence treewidth FPT/W[1]-hard`, `generalized hypertree width incidence treewidth parameterized by` → 0 prior resolutions found.
