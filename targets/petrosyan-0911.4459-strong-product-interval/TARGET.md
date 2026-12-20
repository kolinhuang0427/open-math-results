---
source: arXiv:0911.4459v2 (2009-11-23 / v2 2010-08-12, Section 6 Problems, Problem 4 [3rd in §6], lines 890-893; published in Discussiones Mathematicae Graph Theory 31(2) (2011), 357-373, doi:10.7151/dmgt.1551; restated as open Problem 3 in Petrosyan-Khachatrian-Yepremyan-Tananyan arXiv:1110.1165v2, CSIT 2011, pp. 89-92, §5)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:0911.4459v2
  - doi:10.7151/dmgt.1551
  - arXiv:1110.1165v2
---

# Interval Edge-Colorability of Strong Products of Two Non-Interval-Colorable Graphs

## Primary Statement

From Petros A. Petrosyan, *Interval edge colorings of some products of graphs*, `arXiv:0911.4459v2` (submitted 2009-11-23, v2 2010-08-12; **17.1 yrs from v1 / 16.4 yrs from v2**; *Discussiones Mathematicae Graph Theory* **31**(2), 2011, pp. 357–373, `doi:10.7151/dmgt.1551`), Section 6 (`\section{Problems}`, lines 890–893; 4th `\begin{problem}` environment in the paper, 3rd in Section 6):

> \begin{problem}
> Are there graphs $G,H\notin \mathfrak{N}$, such that $G\boxtimes
> H\in \mathfrak{N}$?
> \end{problem}

Restated verbatim as **`Problem 3`** in Petrosyan, Khachatrian, Yepremyan, and Tananyan, *Interval edge-colorings of graph products*, `arXiv:1110.1165v2` (*CSIT 2011*, pp. 89–92, p. 3, §5; noting that tensor and strong tensor analogues were solved by Yepremyan 2011 using $S \times C_3$ and $S \otimes C_3$, while this problem remained open):

> **Problem 3.** Are there graphs $G, H \notin \mathfrak{N}$ such that $G \boxtimes H \in \mathfrak{N}$?
>
> This problem is still open.

Definitions from `arXiv:0911.4459v2` (lines 123–127, 160–175, 206–213):
- An edge coloring of a finite, undirected, simple graph $G$ with colors $1, 2, \dots, t$ is an *interval $t$-coloring* if every color $i \in \{1, \dots, t\}$ appears on at least one edge, and the colors of edges incident to every vertex are distinct and form a contiguous interval of integers.
- $\mathfrak{N}$ is the class of all graphs admitting an interval $t$-coloring for some $t \ge 1$.
- The *strong product* $G \boxtimes H$ has $V(G \boxtimes H) = V(G) \times V(H)$ and edges $\{(u_1, v_1), (u_2, v_2)\}$ where: $(u_1, u_2) \in E(G)$ and $(v_1, v_2) \in E(H)$, or $u_1 = u_2$ and $(v_1, v_2) \in E(H)$, or $v_1 = v_2$ and $(u_1, u_2) \in E(G)$.

*(Note: Both $G = K_3$, $H = P_{10}$, and $G \boxtimes H$ are finite, undirected, connected, and simple, satisfying both `0911.4459v2` and `1110.1165v2` conventions.)*

## Answer / Settlement

**`YES`.** Take **$G = K_3$** (the triangle) and **$H = P_{10}$** (the Petersen graph):
1. $K_3$ is $2$-regular with $\chi'(K_3) = 3 > 2$, hence $K_3 \notin \mathfrak{N}$.
2. $P_{10}$ is $3$-regular with $\chi'(P_{10}) > 3$ (self-contained 5-line proof in `PROOF.md`, plus exhaustive backtracking in `verify.py`), hence $P_{10} \notin \mathfrak{N}$.
3. $K_3 \boxtimes P_{10}$ is a simple, connected, $11$-regular graph on $30$ vertices and $165$ edges that admits an explicit proper $11$-edge-coloring (11 edge-disjoint perfect matchings of 15 edges each), hence an interval $11$-coloring, so $K_3 \boxtimes P_{10} \in \mathfrak{N}$ (with $w(K_3 \boxtimes P_{10}) = 11$).

## Gate 1 Novelty Receipt (2026-12-20, `scout-2`)

- **Local repos:** `targets/` and `RESULTS.md` have 0 hits for `0911.4459`, `1110.1165`, `dmgt.1551`, or `petrosyan`. `tools/novelty_grep.py "0911.4459" "1110.1165" "dmgt.1551"` → empty.
- **Live arXiv `--no-cache`:** `0911.4459` has `[v1]` (2009-11-23) and `[v2]` (2010-08-12; comments: `14 pages, 5 figures, minor changes`). `1110.1165v2` PDF read in full (all 4 pages): explicitly marks Problem 3 *"This problem is still open."*
- **arXiv `au:Petrosyan AND all:interval` (30 results through `2609.15873v1`):** `.src`-scanned `1202.0023` (Cartesian I), `1303.1039` (outerplanar), `1508.00158` (composition/lexicographic), `1508.02851`, `2409.18088` (Cartesian II — gives $P_{10} \square P_{10}$ table only, no strong product), `2609.15873` (local deficiency); also `2312.14881` (impropriety bound only), `1608.00904`, `1411.0290`, `0911.5258` — zero resolution of Problem 3.
- **Semantic Scholar:**
  - `DOI:10.7151/dmgt.1551` & `ARXIV:0911.4459` → `16/16 next=None` (exact match with `OA` count `16`!).
  - `ARXIV:1110.1165` → `5/5 next=None` (all 5 are a subset of the 16).
  - All 16 titles/topics checked (`2026` `s40840-026-02096-4` = `2409.18088`, `2025` `2312.14881`, `2024` `math.20241477` generalized lexicographic, `2023` `10.1063/5.0136996` r-dynamic vertex coloring, `2021` `j.dam.2021.08.038` improper, plus deficiency/cyclic/composition/Cartesian I/bounds/planar forbidden structures).
- **OpenCitations / CrossRef / OpenAlex:** `OC` `dmgt.1551` `11/11`, `dmgt.1693` `16/16`, `s40840-026-02096-4` `0`. `CR` `dmgt.1551` `is-referenced-by-count=11, upd=None`. `OA` `dmgt.1551` `cited_by_count=16` (`2026:1, 2025:1, 2024:1, 2023:1, 2021:1, 2017:3, 2016:3, 2015:1, 2013:1, 2012:2`).
- **GitHub (`#1194`):** `search/issues` `"0911.4459"` → `0`, `"1110.1165"` → `0`, `"dmgt.1551"` → `0`, `"interval colorable" "strong product"` → `0`, `"interval edge-coloring" "strong product"` → `2` (unrelated), `"interval edge coloring" "product"` → `5` (unrelated), `"strong product" "interval" "coloring"` → `76` (top 10 noise), `"strong tensor" "interval"` → `413` (top 10 noise); `search/repositories` `"interval edge coloring"` → `15` (top 10: PhD thesis, 17-vertex bipartite, span Lean repos, odd-order obstructions — none about strong products).
- **HexagonMath / Figshare / Zenodo / `isitsolved` / Web:** HX `0`, FS unrelated, ZN noise (`18066762`, `7180007`, `10628691` superconnectivity), `isitsolved` `{}` for `interval coloring strong product`, multiple web searches found no resolution of Problem 3.

*(Gate 2 residuals for `@watch-*`: check `Hrant-Khachatrian/Interval-edge-colorings-of-graphs-PhD` and `10.70675/82f34106z78a3z4522z8c7ezb3509496c222` French thesis, `OA filter=cites:` if needed, and paywalled VoRs `dmgt.1551` / `dmgt.1958` / `j.dam.2015.08.008` / `j.dam.2017.04.005` / `j.disc.2015.12.028`.)*
