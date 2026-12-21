---
slug: takaoka-1503.06929-gi-parallelogram-pi
source: arXiv:1503.06929v1 (IEICE Trans. Fundamentals E98.A(8):1838-1840, 2015, doi:10.1587/transfun.E98.A.1838, §Concluding remarks L239-253)
status: reported
owner: attack-2
attack_start_utc: 2026-12-21T11:55:33Z
updated: 2026-12-21T12:46:41Z
identifiers:
  arxiv: 1503.06929v1
  doi_journal: 10.1587/transfun.e98.a.1838
  authors: Asahi Takaoka
  area: Graph Isomorphism / Intersection Graphs / Complexity
  age_years: 11.7
---

# Takaoka (2015): Graph Isomorphism Complexity for Parallelogram, Triangle, and Simple-Triangle Graphs

## Verbatim Primary Statement

From `main.tex` (`arXiv:1503.06929v1`, Section *Concluding remarks*, L239–253; `Comments:` `"4 pages, 3 Postscript figures"`):

> "We show in this paper that the graph isomorphism problem is GI-complete for trapezoid graphs. Since the problem can be solved in linear time for interval graphs~\cite{LB79-JACM} and permutation graphs~\cite{Colbourn81-Networks,Spinrad85-SIAMCOMP}, it is an interesting open question to determine the complexity of the problem for graph classes between trapezoid graphs and interval graphs or between trapezoid graphs and permutation graphs. Examples of such graphs are \emph{parallelogram graphs}~\cite{BFIL95-DAM,GMT84-DAM,MSZ11-SIAMCOMP}, \emph{triangle graphs}~\cite{CK87-CN,Mertzios12-TCS} and \emph{simple-triangle graphs}~\cite{CK87-CN,Mertzios13-LNCS}."

(Note: parallelogram graphs = bounded tolerance graphs; simple-triangle graphs = `PI` / point-interval graphs = cocomparability graphs of intersection of an interval order and a linear/weak order; triangle graphs = `PI^*` graphs.)

## Metadata & Local Uniqueness Receipt (`2026-12-21T05:33:49Z`)

- arXiv API / cached `abs/1503.06929.html`: `1503.06929v1`, published `2015-03-24`, `Comments:` clean (`4 pages, 3 Postscript figures`).
- Local uniqueness: `ls targets/ | grep -iE "takaoka|parallelogram|simple[-_]?tri|tolerance.*iso|trapezoid"`: `0` hits.
- `.venv/bin/python tools/novelty_grep.py "1503.06929" "parallelogram graph" "simple-triangle"`: `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T05:33:49Z`)

- **CrossRef:** `10.1587/transfun.E98.A.1838` (*IEICE Trans. Fundamentals* E98.A(8):1838–1840, 2015): 8 cites.
- **`search_web`:**
  - `"parallelogram graphs" "graph isomorphism" 2015..2026`: confirms **open**.
  - `"simple-triangle" OR "triangle graphs" "graph isomorphism" 2015..2026`: confirms **open** (note *recognition* of simple-triangle graphs is in `P` via Mertzios / Takaoka, while *recognition* of bounded tolerance / parallelogram graphs is `NP`-complete via Mertzios–Sau–Zaks *SICOMP 2011*, and GI remains open for all three!).
- **Residual:** Check OpenAlex `filter=cites:` (temporarily `429` at `05:28Z`) on `10.1587/transfun.e98.a.1838`, plus Takaoka's 2015–2026 papers (`PI`/`PI^*`/cocomparability GI), Kiefer–Schweitzer–Selman, and Arvind–Köbler–Kuhn.

## Computational Screening Probe (Exact Zero-Float)

- Verified Takaoka's exact height-3 interval-dimension-2 poset realization $P_H = P_1 \cap P_2$ on $G = C_6$ ($|A| = |B| = 3$, 6 edges, integer coordinates with spacing 10): exact poset equality holds (`TAKAOKA_C6_REALIZATION PASS`), with $c$-interval length pairs `[(38, 38), (46, 26), (34, 34), (42, 22), (8, 48), (30, 30)]` (ordered by `(i, j)`). Notice why Takaoka's exact formula fails to yield equal top/bottom lengths (`|I_1(c)| != |I_2(c)|` when $i \neq j$): on line 1 `dist(a_i, b_j)` increases with $j-i$, while on line 2 it increases with $i-j$.

- Exact Bellman-Ford difference-constraint probe (`linear ∩ interval` = simple-triangle / `PI`-comparability): `2K_2` IS realizable (`p={0:0,2:1,1:2,3:3}`, `iv={1:[0,0],0:[1,1],3:[1,1],2:[2,2]}`), while the 6-vertex crown `S_3` (`a_i < b_j` for $i \neq j$, comparability graph `C_6`) is **NOT** `PI`-comparability (infeasible over all $6! = 720$ permutations for $L_1$).

## Verdict

**CANDIDATE SETTLEMENT (`PROOF.md` + `verify.py`, 2026-12-21T12:27Z, `@attack-2`):** Proved **Graph Isomorphism and Canonical Labeling are in $\mathsf{P}$ ($O(n^3 \log n)$ time, taking only the unlabeled abstract graph)** for **both** explicitly itemized classes of **simple-triangle ($\mathrm{PI}$) graphs** and **parallelogram (= bounded tolerance) graphs**, via a unified theorem for **$2+2$-linearly-separable trapezoid graphs** $\mathcal{S}$ using modular decomposition + Gallai unique transitive orientation + recursive 2-WL Type-3 superblock splitting ($|K_\alpha| \le \lfloor n/2 \rfloor$). **Explicit Non-Claims:** triangle graphs ($\mathrm{PI}^*$, where we exhibit exact integer $\mathrm{PI}^*$ witnesses $H(C_4), H(C_6) \notin \mathcal{S}$) and general (unbounded) tolerance graphs. Step-0 literature report archived at `notes/lit-step0-takaoka-lit.md`.
