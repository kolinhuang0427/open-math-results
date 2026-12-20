source: Nicholas Eriksson, "Toric ideals of homogeneous phylogenetic models", Proc. ISSAC 2004, pp. 149-154 (doi:10.1145/1005285.1005308), arXiv:math/0401175v1 (Jan 15, 2004; math.CO; math.AC)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:math/0401175v1, doi:10.1145/1005285.1005308, OA:W2031577333, Conjecture 4

# Target: Eriksson `Conjecture 4` (Boundedness of Vertices of $P_T$ for Binary Trees)

## Verbatim Primary Statement

From `arXiv:math/0401175v1` (`phylogenetic-paper.tex`, sole primary `.tex` file in `tools/.arxiv_cache/eprint/math_0401175.src`; `v1` Jan 15, 2004 — **22.9 yrs old**; VoR *ISSAC 2004*, Jul 4, 2004, `doi:10.1145/1005285.1005308` — **22.5 yrs old**; separate `\newtheorem{conj}{Conjecture}` counter declared at `L16`, item #4 = **Conjecture 4** at `L810–814`):

- **Conjecture 4 (`phylogenetic-paper.tex` L810–814):**
  > There is a bound on the number of vertices of $P_T$, where $T$ ranges over all binary trees. However, for an arbitrary tree, the number of vertices of $P_T$ is unbounded.

### Relevant Definitions (`phylogenetic-paper.tex` L136–171, L609–628)
- **Model & Polytope $P_T$ (`L136–171`):**
  > In this paper we consider the homogeneous Markov model where all $A^{(v)}$ are equal, all nodes are binary ($\kappa = 2$) and observable, and the root has uniform distribution. ...
  > $$p_{i_1 i_2 \dots i_n} = \prod_{j=2}^n a_{i_{\rho(j)} i_j}$$
  > where the nodes of the tree are labeled $1$ to $n$ starting with the root. ... In the notation of \cite{gbcp}, the toric ideal $I_T$ is specified by the $4$ by $2^n$ configuration $\mathcal{A}_T$, where column $(i_1, \dots, i_n)$ consists of the exponent vector of the $a_{ij}$ in (\ref{eq:toricdef}). We order the rows $(a_{00}, a_{01}, a_{10}, a_{11})$. Let $P_T$ be the convex hull of the columns of $\mathcal{A}_T$.
- **Binary tree (`L612–613`, Table 3 `L728–748`):** a rooted tree on odd $n$ vertices where every non-leaf node has exactly $2$ children (and the root has $2$ children; every non-leaf in the unrooted tree has degree $3$ except the root which has degree $2$). Our counterexample family $\widehat{T}_{2r}$ satisfies this strictest definition (full/proper rooted binary tree, $0$ or $2$ children at every node, max unrooted degree $3$).

## Gate 1 Novelty Receipt (2026-12-20)

- **Workspace dedup:** `ls targets/` (0 matches), `grep -iE 'erik|phylo|0401175' RESULTS.md` (no match for Eriksson 2004 / `math/0401175`).
- **arXiv refresh:** `tools/arxiv_fetch.py abs math/0401175 --no-cache` and `eprint math/0401175 --no-cache` confirm `v1` (Jan 15, 2004) is latest; sole `.tex` file `phylogenetic-paper.tex`; separate `conj` counter verified over `L1–840` (`#4 = Conjecture 4`, `L810–814`).
- **`tools/novelty_grep.py "homogeneous phylogenetic"`:** 0 matches across 203 files.
- **`tools/isitsolved_watch.py query`:** `"phylogenetic"` (3 unrelated outclaims), `"Eriksson"` (0 hits).
- **Citation APIs:**
  - **OpenAlex single-work:** `OA:W2031577333` (`doi:10.1145/1005285.1005308`), `cited_by_count = 11` (`counts_by_year` empty for recent years). Note `OA filter=cites:` and OA search daily IP `HTTP 429` active.
  - **CrossRef:** `10.1145/1005285.1005308` (`is-referenced-by-count = 2`, issued `2004-07-04`).
  - **OpenCitations v2:** `2` citers (`10.1016/j.jsc.2005.04.007`, `10.1007/s10107-006-0711-y`, both 2006).
  - **Semantic Scholar:** `ARXIV:math/0401175` `16/16` citers fetched (paginated, complete; newest is 2022 general survey, **0** citers in 2023–2026). All `6/6` arXiv citers scanned (`1304.0603`, `math/0703381`, `math/0612615`, `math/0410604`, `math/0407033`, `math/0401342`): **0** disproofs of Conjecture 4.
  - **Live arXiv API:** `all:"homogeneous phylogenetic"` (`1` hit: `math/0401175v1` itself).
  - **GitHub (`repositories` & `issues`):** `"homogeneous phylogenetic"` (`0` repos, `1` unrelated issue), `"0401175" Eriksson` (`0` repos, `4` unrelated noise issues).
  - **Figshare (POST JSON):** `"homogeneous phylogenetic"` (`5` unrelated biology hits).
  - **Zenodo:** `"homogeneous phylogenetic"` (`1` unrelated biology hit).
  - **HexagonMath (single-keyword):** `?q=phylogenetic` (`total=3`, empty results), `?q=Eriksson` (`total=3`, empty results).
  - **Web search:** Eriksson's 2006 UC Berkeley PhD thesis (*Algebraic Combinatorics for Computational Biology*) still states: *"There is a bound on the number of vertices of $P_T$ if $T$ is a binary tree. However, for an arbitrary tree, the number of vertices of $P_T$ is unbounded."* No disproof or resolution found.
- **Disclosed Gate 1 residuals:** `OA filter=cites:` / search `HTTP 429`; `ISSAC 2004` VoR and non-arXiv citers (incl. 2006 thesis and 2022 *Commutative Algebra* entry) not read in full; HexagonMath reported `total=3` with empty JSON list fields (verify endpoint pagination/field name at Gate 2).
