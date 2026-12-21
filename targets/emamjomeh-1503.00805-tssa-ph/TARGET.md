---
source: arXiv:1503.00805v3 (cs.DS, 2015/2017); STOC 2016 pp. 519–532 (doi:10.1145/2897518.2897656)
status: reported
owner: scout-3
updated: 2026-12-21T16:05:13Z
identifiers:
  arxiv: 1503.00805v3
  doi: 10.1145/2897518.2897656
  authors: Ehsan Emamjomeh-Zadeh, David Kempe, Vikrant Singhal
  area: Graph Algorithms / Complexity Theory / Polynomial Hierarchy
  age_years: 11.8
---

# Emamjomeh-Zadeh–Kempe–Singhal (2015/2016): Exact Polynomial-Hierarchy Complexity of Semi-Adaptive Binary Search in Graphs (`TSSA(k, r)`)

## Verbatim Primary Statement

From `arXiv:1503.00805v3` (`resources/4_hardness-results.tex` L71–105, `resources/5_conclusion.tex` L42–46; `cs.DS`, submitted `2015-03-03`, *STOC 2016* pp. 519–532, `doi:10.1145/2897518.2897656`):

> "**Problem (`pro:non-adaptive`).** Given a connected undirected or strongly connected directed graph $G$, and integers $k$ and $r$, the algorithm queries $r$ vertices in each round $1, 2, \ldots, k$. In response to the $r$ queries, prior to the next round, it receives one edge out of each queried vertex, lying on a shortest path from that vertex to the target. The decision problem $\mathrm{TSSA}(k, r)$ is to ascertain whether the target can be found using $k$ rounds of $r$ queries each."
>
> "**Theorem (`thm:directed-weak`).**
> 1. When the graph is directed and $k$ is part of the input, $\mathrm{TSSA}(k, 1)$ is PSPACE-complete.
> 2. When $k \geq 3$ is a constant but $r$ is part of the input, $\mathrm{TSSA}(k, r)$ is contained in $\Sigma_{2k-1}$ in the polynomial hierarchy, and $\Sigma_{2k-5}$-hard. This holds even for undirected graphs."
>
> "**Conclusion open problem 4 (`5_conclusion.tex` L42–46):** For the semi-adaptive version, close the gap between the $\Sigma_{2k-5}$-hardness and the membership in $\Sigma_{2k-1}$. We believe that a more involved hardness proof establishes $\Sigma_{2k-3}$-hardness, which still leaves a gap with the upper bound."

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:32:11Z`)

- `arXiv:1503.00805v3`: submitted `2015-03-03`; *STOC 2016*, `doi:10.1145/2897518.2897656` (CrossRef `cites=21`).
- Local uniqueness: `ls targets/ | grep -iE "1503\.00805|emamjomeh|binary.search"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T15:32:11Z`)

- **`Semantic Scholar` (`DOI:10.1145/2897518.2897656`):** **`79/79 next=None`** (50 + 29, 2016–2026). None addresses semi-adaptive `TSSA(k, r)` polynomial-hierarchy completeness (topics: noisy tree/graph search, predictions, git bisect, partial-order multiway search, metric dimension, submodular cover).
- **`OpenCitations v2` (`10.1145/2897518.2897656`):** `26` citations (2017–2026), none on PH complexity.
- **`DataCite` / `Zenodo`:** `"1503.00805"` → `DC 0`, `ZN 0`; `"semi-adaptive \"binary search in graphs\""` → `DC 1` (self); `"Emamjomeh-Zadeh" AND "semi-adaptive"` → `ZN 0`.
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` relevant hits (`1` unrelated ECCC RSS snippet).
- **`search_web`:** confirms `Σ_{2k-1}` upper bound / `Σ_{2k-5}` lower bound with no subsequent tightening.
- *(Note for Gate 2: `arXiv` phrase query timed out; abstracts of closest citers `1702.08899`, `1804.02075`, `1810.13351`, `2107.05753` queued/checked.)*

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** **For every fixed constant $k \ge 1$, $\mathrm{TSSA}(k, r)$ (with $r$ given as part of the input) is $\Sigma_{2k-1}^{\mathrm{P}}$-complete** under deterministic polynomial-time many-one reductions — **even for connected, unweighted, undirected graphs** (closing the *STOC 2016* `Σ_{2k-5}` vs `Σ_{2k-1}` gap completely for all $k \ge 1$; note that $k = 1$ ($\mathrm{NP}$-completeness) was already remarked in `arXiv:1503.00805v3` (`1_introduction.tex` L164–165, `4_hardness-results.tex` L86–89), so the new advance is `k = 2` $\Sigma_3^{\mathrm{P}}$-complete and every fixed $k \ge 3$ $\Sigma_{2k-1}^{\mathrm{P}}$-complete!). Method: literal-clique $V_{\mathrm{rest}}$ for $y_{i, j}$ and $x_{k, j}$; paired literal edges $u_{i,j}\text{--}\neg u_{i,j}$ with single-query cheat-killer hubs $h_{\ell}$ (`lit -- h_lit -- {a_l, b_l}`) eliminating the 2-round `ExtraNode` & 2-round clause overhead; `(r+1)`-copy circular critical gadgets of size $2 f_r(k-i) = 4(r+1)^{k-i} - 2$ with tight cycle-cutting lower bound; and simple `GQBF` normalization eliminating same-index $(x_{i,j}, y_{i,j})$ clashes and guaranteeing a $V_{\mathrm{rest}}$ literal in every clause.
- **Non-claim:** Does **not** address Conclusion open problem 1 (approximating optimal strategies), open problem 2 (tight $\max$-cycle factor for directed graphs), open problem 3 (whether adaptive undirected graph binary search is in `NP`/`coNP`), nor weighted/noisy variants.
