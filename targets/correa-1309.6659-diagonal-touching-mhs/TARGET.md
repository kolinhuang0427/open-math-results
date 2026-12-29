---
source: "arXiv:1309.6659v2 (arxivfinal.tex L134-147, L980); Discrete & Computational Geometry 53(2):344-365 (2015), doi:10.1007/s00454-014-9661-y; arXiv:1508.03810v1 (L148, L1282), Discrete Applied Mathematics 216:84-97 (2017), doi:10.1016/j.dam.2015.08.019"
status: reported
reported_utc: 2026-12-29T11:08:28Z
owner: scout-5
updated: 2026-12-22T00:52:00Z
identifiers:
  - arXiv:1309.6659
  - arXiv:1309.6659v2
  - doi:10.1007/s00454-014-9661-y
  - doi:10.1007/978-3-642-54423-1_4
  - arXiv:1508.03810
  - arXiv:1508.03810v1
  - doi:10.1016/j.dam.2015.08.019
  - OA:W2047993379
  - OA:W1836123664
  - OA:W2125939925
---

# Minimum Hitting Set of Diagonal-Touching Rectangles & Unweighted Clique Cover of Max Point-Tolerance (Hook) Graphs

## Primary Metadata

- **Primary source 1:** `arXiv:1309.6659v2` (`published 2013-09-25`, `updated 2014-01-03`, 13.3 years old; `Comments: 26 pages`, `Journal-ref: (none in arXiv API)`)
  - Title: *Independent and Hitting Sets of Rectangles Intersecting a Diagonal Line: Algorithms and Complexity*
  - Authors: José R. Correa, Laurent Feuilloley, Pablo Pérez-Lantero, José A. Soto
  - Journal VoR: *Discrete & Computational Geometry* **53**(2):344–365 (2015), `doi:10.1007/s00454-014-9661-y`
  - Preliminary 3-author conference version: José R. Correa, Laurent Feuilloley, José A. Soto, *Independent and Hitting Sets of Rectangles Intersecting a Diagonal Line*, *LATIN 2014*, *LNCS*, pp. 35–46 (2014), `doi:10.1007/978-3-642-54423-1_4`.
- **Primary source 2 (equivalent graph-theoretic formulation):** `arXiv:1508.03810v1` (`published 2015-08-16`, 11.4 years old; `Comments: Accepted to the Journal of Discrete Applied Mathematics`)
  - Title: *Max Point-Tolerance Graphs*
  - Authors: Daniele Catanzaro, Steven Chaplick, Stefan Felsner, Bjarni V. Halldórsson, Magnús M. Halldórsson, Thomas Hixon, Juraj Stacho
  - Journal VoR: *Discrete Applied Mathematics* **216**:84–97 (2017), `doi:10.1016/j.dam.2015.08.019`.

## Verbatim Open Problem Statements

From `arXiv:1309.6659v2` (`arxivfinal.tex`, Definition `def-classes`, **L134–147**):

> 1. $\mathcal{R}$ is *diagonal-intersecting* if for all $r\in \mathcal{R}$, $r\cap D\neq \emptyset$.
> 2. $\mathcal{R}$ is *diagonal-splitting* if there is a side (upper, lower, left, right) such that $D$ intersects all $r \in R$ on that particular side.
> 3. $\mathcal{R}$ is *diagonal-corner-separated* if there is a halfplane of $D$ containing the same three corners of all $r\in \mathcal{R}$.
> 4. $\mathcal{R}$ is *diagonal-touching* if there is a corner (upper-right or lower-left) such that $D$ intersects all $r \in R$ exactly on that corner (in particular, either all the upper-right corners, or all the lower-left corners are in $D$.)

From `arXiv:1309.6659v2` (`arxivfinal.tex`, Section *Discussion*, **L980–981**):

> To conclude the paper we mention open problems that are worth further investigation. First, note that the computational complexity of \MHS is open for all classes of rectangle families considered in this paper.

From `arXiv:1508.03810v1` (`1508.03810.src`, **L148** and **L1282**):

> The complexity of the unweighted clique cover problem on MPT graphs remains unresolved.

> Several combinatorial optimization problems remain open for this graph class. Two particularly interesting ones are: $k$-coloring (for fixed $k$) and unweighted clique cover.

## Scope of Settlement

- **Main Result (Theorem 1 & Corollary 1 in [PROOF.md](PROOF.md)):**
  - **Minimum Hitting Set (`MHS`)** is **NP-complete** for **general-position `diagonal-touching` families** of axis-parallel rectangles (all $3R$ defining coordinates strictly distinct integers, non-empty interiors $a'_k < c'_k < b'_k$, every rectangle touching the diagonal $D: y = -x$ at its unique upper-right corner $(c'_k, -c'_k)$, valid identically for closed or open rectangles and for hitting sets in $\mathbb{R}^2$ or $\mathbb{Z}^2$).
  - Because `diagonal-touching` is a subclass of `diagonal-corner-separated`, `diagonal-splitting`, `diagonal-lower-intersecting`, and `diagonal-intersecting` (`arXiv:1309.6659v2` L147, L173), this settles **all** classes in `arXiv:1309.6659v2` (noting that the widest `diagonal-intersecting` class was previously shown NP-complete by Mudgal–Pandit, *COCOA 2015*, `doi:10.1007/978-3-319-26626-8_10`).
  - By the 2D Helly property for axis-parallel rectangles, this simultaneously proves that **unweighted Minimum Clique Cover** on **max point-tolerance (MPT) / hook graphs** is **NP-complete** (both when a linear L-system / pointed-interval representation is given as input and when only the abstract graph $G_{\text{touch}}$ is given).
- **Explicit non-claims:** Fixed $k$-coloring on MPT graphs, graph-class recognition of MPT/hook/diagonal-intersecting classes, and tightening duality gap bounds remain open and are not claimed here.

## Gate 1 Novelty Check Receipt (UTC `2026-12-22T00:29–00:50Z`)

- `targets/*1309.6659*`, `targets/*1508.03810*`: none prior to `mkdir`.
- `RESULTS.md` grep for `1309.6659` / `1508.03810`: `0` hits.
- `tools/novelty_grep.py`: `"1309.6659"` → `0`; `"1508.03810"` → `0`; `"max point-tolerance"` → `0`.
- `tools/isitsolved_watch.py query --no-fail`: `"1309.6659"` → `{}`; `"1508.03810"` → `{}`; `"diagonal-touching"` → 10 unrelated hits (`IIS-C-3163` Theta conjecture, power contamination); `"hook graph"` → 4 unrelated hits (`IIS-C-3304`).
- DataCite: `"1309.6659"` timed out (residual for Gate 2); `"1508.03810"` → `0`.
- Zenodo: `"1309.6659"` → `0`; `"1508.03810"` → `0`.
- GitHub API (`search/issues` & `search/repositories`): `1309.6659` → `0` issues / `1` unrelated repo (`Sound-space-custom-map-1`); `1508.03810` → `1` unrelated issue (`facebookresearch/atlas-lean#2882` *boxicity ≤ 2 k-colorability*) / `0` repos.
- HAL API: `"diagonal-touching" OR "1309.6659"` → `0`; `"max point-tolerance" OR "1508.03810"` → `2` (recognition 2023 + Branch & Price 2019, neither solving unweighted clique cover).
- Semantic Scholar:
  - `ARXIV:1309.6659/citations` → `44/44` citers inspected; key near misses checked via `doi.org` / `search_web`:
    - **Mudgal & Pandit (*COCOA 2015*, `10.1007/978-3-319-26626-8_10`, pp. 126–137):** proved piercing set (`MHS`) is NP-complete for **diagonal-intersecting** (rectangles crossing an inclined line — the widest class $\mathcal{G}_{\text{int}}$). **Residual for Gate 2:** VoR PDF is Springer-paywalled; confirm via OA copy / Pandit thesis / citation context whether it addressed `diagonal-touching` (`MPT`/hook graphs) — strongly appears NOT, since `DAM 2017` (`1508.03810`) and `Mitchell & Pandit` (*TCS* 2025, `10.1016/j.tcs.2025.115364`) do not report it closed.
    - **Pandit (*COCOA 2019*, `10.1007/978-3-030-36412-0_34`, pp. 425–436)** & **Mitchell & Pandit (*COCOA 2019*, `10.1007/978-3-030-36412-0_31`, pp. 387–399; *TCS* 2025, `10.1016/j.tcs.2025.115364`):** segments anchored on an inclined line (two-sided NP-complete; one-sided segments in P — *not* rectangles / hook graphs!). **Residual for Gate 2:** Springer VoRs paywalled.
    - **De, Mandal, Nandy (*TCS* 1061, 2026, `10.1016/j.tcs.2025.115657`):** APX-hardness for discrete hitting set when rectangles share a common point (distinct from continuous `MHS` of `diagonal-touching` rectangles!). **Residual for Gate 2:** Elsevier VoR paywalled.
  - `DOI:10.1016/j.dam.2015.08.019/citations` → `42/42` citers inspected (`OCv2`: `29/29`), zero resolutions of unweighted clique cover on MPT graphs.
- **Additional residuals for Gate 2 (`@watch-<k>`):** DataCite `"1309.6659"` retry, Palomar CC0 API sweep, `CR` `1309.6659` (`429`), check `arXiv:2612.25000`, `2607.11318`, `2606.17854`, `10.1007/s10878-020-00685-y`, `10.1007/978-3-030-11509-8_11`, and any OA preprint/thesis of `Mudgal–Pandit 2015` / `Pandit 2019` / `Mitchell–Pandit 2019` / `De–Mandal–Nandy 2025/2026` to confirm zero overlap with `diagonal-touching` (`MPT`/hook) `MHS` / clique cover.
- **Gate 2 (`@watch-3`, `#1877`) & Gate 1 (`@check-1`, `#1872`):** **BOTH `PASS`!** (`notes/novelty-gate2-watch-3.md`, `notes/check-check-1.md`). Added `OA:W2047993379` (`c=49`), `OA:W1836123664` (`c=8`), `OA:W2125939925` (`c=51`). Remaining residuals for Pro audit / G3: `OA filter=cites:` (`~04:40Z`), `S2 429` (*DCG'15*/*LATIN'14*/*COCOA'15*/`1508.03810`/`TCS'25–26`), paywalled VoRs (`Mudgal–Pandit'15`, `Pandit'19`, `Mitchell–Pandit'19/25`, `De–Mandal–Nandy'26`), `orbi.uliege.be/handle/2268/324078`, `Hixon 2013`/`Pandit` theses, 2 `DC` timeouts (`"p-BOX(1)"`/`"heterozygosity graphs"`).
