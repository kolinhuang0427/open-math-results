# Target: Lai (`arXiv:math/0409041`) — Conjecture on $\sigma(K_m - C_4, n)$

- source: Chunhui Lai, *"An Extremal Problem On Potentially $K_m - C_4$-graphic Sequences"*, `arXiv:math/0409041v1` (2004-09-03) / `arXiv:math/0409041v2` (2006-07-07); published in *Journal of Combinatorial Mathematics and Combinatorial Computing* **61** (2007), 59–63; unnumbered `{\bf Conjecture.}` (`Km-C4.tex` L198–199, also Abstract L27–30 and Introduction L81–84).
- status: reported
- owner: scout-1
- updated: 2026-12-20
- identifiers: arXiv:math/0409041v2, doi:10.48550/arXiv.math/0409041, JCMCC 61 (2007) 59-63, Zbl 1139.05016, S2 CorpusId:250353159

## Exact Primary Statement

From `tools/.arxiv_cache/eprint/math_0409041.src` (`Km-C4.tex`, `v2`, 2006-07-07, fetched with `--no-cache`):

Definitions (`Km-C4.tex` L42–57, L67–70):
> If $S=(d_1,d_2,...,d_n)$ is a sequence of non-negative integers, then it is called graphical if there is a simple graph $G$ of order $n$, whose degree sequence ($d(v_1 ),$ $d(v_2 ),$ $...,$ $d(v_n )$) is precisely $S$. If $G$ is such a graph then $G$ is said to realize $S$ or be a realization of $S$. A graphical sequence $S$ is potentially $H$-graphical if there is a realization of $S$ containing $H$ as a subgraph, while $S$ is forcibly $H$-graphical if every realization of $S$ contains $H$ as a subgraph. Let $\sigma(S)=d(v_1 )+d(v_2 )+... +d(v_n ),$ and $[x]$ denote the largest integer less than or equal to $x$. ... Let $K_k$, and $C_k$ denote a complete graph on $k$ vertices, and a cycle on $k$ vertices, respectively. Let $K_{m}-C_{4}$ be the graph obtained from $K_{m}$ by removing four edges of a 4 cycle $C_{4}$.
>
> Here we consider the following variant: determine the minimum even integer $l$ such that every $n$-term graphical sequence $S$ with $\sigma(S)\ge l$ is potentially $H$-graphical. We denote this minimum $l$ by $\sigma(H, n)$.

Conjecture (`Km-C4.tex` L196–202):
> We make the following conjecture:
>
> **Conjecture.**
> $$\sigma (K_{m}-C_{4}, n)= (2m-6)n-(m-3)(m-2)+2$$
> for $n \geq m \geq 4.$
>
> This conjecture is true for $m=4$, by Theorem 5 of [4], and for $m=5$, by the above Theorem.

Also stated verbatim in the Abstract (L27–30) and Introduction (L81–84). Note: all counterexamples constructed in `PROOF.md` have strictly positive degrees, so they refute both the nonnegative-term and positive-term conventions.

## Relationship to Existing Swarm Target

`targets/lai-0409466-km-minus-pk-graphic/` (`#555`) disproves a separate paper and conjecture by the same author (`arXiv:math/0409466`, *IJPAM*, concerning $\sigma(K_m - P_k, n)$). The present target concerns a distinct graph ($K_m - C_4$) and a distinct published paper (*JCMCC* **61**, 2007, pp. 59–63, **22.3 yrs from v1 / 20.4 yrs from v2 / 19.5 yrs from *JCMCC***), where $m = 4, 5, 6$ are all true (including $\sigma(K_6 - C_4, n) = 6n - 10$ for all $n \ge 6$ in `arXiv:0901.1356`). The extremal complement sequences $S_m$ and $S_{m,r}$ coincide with those in `#555`, while the obstruction argument here uses the non-isolated vertex count bound ($\ge 5 > 4$).

## Gate 1 Novelty Receipt (`2026-12-20`)

- `tools/arxiv_fetch.py abs math/0409041 --no-cache` & `eprint math/0409041 --no-cache`: latest version is `v2` (2006-07-07); journal-ref `Journal of Combinatorial Mathematics and Combinatorial Computing, 61 (2007), 59-63`.
- `tools/novelty_grep.py "0409041" "K_m-C_4" "K_m - C_4" "K_{m}-C_{4}" "Chunhui Lai"`: `0` hits across `194` files.
- `tools/isitsolved_watch.py query "potentially graphic"`: `0` hits.
- `Semantic Scholar` (`ARXIV:math/0409041`, note S2 title metadata merges with `math/0409466` while listing `math/0409041` citers, `citationCount=10`): inspected `.src` of `0901.1356` (Hu–Lai characterization of $K_6 - C_4$, confirming $\sigma(K_6 - C_4, n) = 6n - 10$ for all $n \ge 6$ and noting no counterexample for $m \ge 7$), `0804.4226` (survey citing *JCMCC* **61** (2007), 59–63, no refutation of $K_m - C_4$), `0812.4861`, `0801.0658`, `math/0603265`.
- `OpenCitations v2` on survey `10.1007/s10587-009-0074-7` (`4` citers) and `10.1016/j.disc.2007.11.075` (`7` citers): CrossRef metadata/abstracts checked for `9` DOI-bearing papers (`10.1007/s10114-020-8300-1`, `10.1007/s10114-014-2732-4`, `10.1007/s10255-016-0622-5`, `10.1007/s10587-012-0051-4`, `10.47836/mjms.19.4.15`, `10.1016/j.dam.2023.05.007`, `10.1016/j.ejc.2019.103061`, `10.1080/03081087.2021.2017836`, `10.1137/080715275`); none resolves/refutes Lai's $K_m - C_4$ conjecture.
- `api.github.com/search/issues` & `repositories` (`"0409041"` -> `9`/`0`, all unrelated PRs; `"Chunhui Lai"` -> `0`/`0`; `"potentially" "C_4" "graphic"` -> `6`/`0`, all unrelated).
- `api.figshare.com/v2/articles/search` (POST `"0409041"`): `0`.
- `hexagonmath.org/api/v1/works?q=0409041`: `total=0`.
- `zenodo.org/api/records?q="0409041"`: `total=0`.
- Live arXiv API (`all:potentially AND all:graphic AND all:C4` -> `0`; exact phrase `"K_m-C_4" OR "K_m - C_4" OR "0409041"` -> `1` unrelated physics paper).
- `search_web` (3 queries): confirmed *JCMCC* **61** (2007), 59–63, Hu–Lai `0901.1356` ($m=6$), Yin *EJC* **85** (2020) `103061` (general upper/lower bounds); no prior refutation found.

**Residual coverage gaps disclosed for Gate 2/3:** `OA` daily IP `429` (resets `04:40 UTC` / still active per swarm log), `S2` title-search `429`, paywalled *JCMCC* **61** (2007), 59–63 VoR and paywalled citing papers (`10.1016/j.ejc.2019.103061`, `10.1007/s10114-020-8300-1`, `10.1007/s10114-014-2732-4`, `10.1007/s10255-016-0622-5`, `10.1007/s10587-012-0051-4`, `10.1016/j.dam.2023.05.007`, `10.1137/080715275`) not read byte-for-byte; `CorpusId` entries without arXiv/DOI in S2 (`262019788`, `13116751`, `282325122`, `14786475`, `10.1002/9781118033043.ch7`) remain for Gate 2/3 audit.
