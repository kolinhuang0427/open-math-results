---
source: arXiv:1207.1838v10 (math.CO), Li–Mao survey, §2.2 Conjecture 2.9 (`\label{con2-9}`, citing W. Li Ph.D. thesis, Nankai Univ., 2012)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:1207.1838v1
  - arXiv:1207.1838v10
  - doi:10.48550/arXiv.1207.1838
  - primary-source: W. Li, "On the generalized connectivity of complete multipartite graphs", Ph.D. Thesis, Nankai University, 2012 (`\bibitem{WLi}`)
  - related-monograph: doi:10.1007/978-3-319-33828-6 (Li & Mao, *Generalized Connectivity of Graphs*, SpringerBriefs in Mathematics, 2016)
---

# Conjecture 2.9 of W. Li (2012) / Li–Mao (`arXiv:1207.1838v10`)

## Exact Statement

- **Version & dates:** `arXiv:1207.1838v1` (2012-07-08; **14.4 yrs**) through `arXiv:1207.1838v10` (2015-08-31; **11.3 yrs**), *Generalized connectivity of graphs*, by Xueliang Li and Yaping Mao.
- **File & lines:** `Li-Mao_R2_.tex` lines 910–915 (`\begin{con}{\upshape \cite{WLi}}\label{con2-9}`), citing `\bibitem{WLi}` (`Li-Mao_R2_.tex` lines 3807–3810): W. Li, *On the generalized connectivity of complete multipartite graphs*, Thesis for Doctor Degree, Nankai University, 2012.

Verbatim conjecture:
> For a complete multipartite graph $G$, we have $\kappa_k(G)=\kappa(S)$, where $S$ is a $k$-subset of $V(G)$ such that the number of vertices in each part but not in $S$ are almost the same.

Verbatim definitions (`Li-Mao_R2_.tex` lines 202–220):
> For a graph $G=(V,E)$ and a set $S\subseteq V(G)$ of at least two vertices, *an $S$-Steiner tree* or *a Steiner tree connecting $S$* (or simply, *an $S$-tree*) is a such subgraph $T=(V',E')$ of $G$ that is a tree with $S\subseteq V'$. ... Two Steiner trees $T$ and $T'$ connecting $S$ are said to be *internally disjoint* if $E(T)\cap E(T')=\varnothing$ and $V(T)\cap V(T')=S$. For $S\subseteq V(G)$ and $|S|\geq 2$, the *generalized local connectivity* $\kappa_G(S)$ is the maximum number of internally disjoint Steiner trees connecting $S$ in $G$... For an integer $k$ with $2\leq k\leq n$, the *generalized $k$-connectivity* (or *$k$-tree-connectivity*) is defined as $\kappa_k(G)=\min\{\kappa_G(S)\,|\,S\subseteq V(G),|S|=k\}$...

Context (`Li-Mao_R2_.tex` lines 865–896): In the preceding paragraphs for $K_{a,b}$ (when $k > b - a + 2$) and $K_b^3$, "almost the same" means the counts $s_i = |V_i \setminus S|$ differ by at most $1$ (and are literally *"the same"* when the number of parts divides $|V(G)| - k$).

## Claimed Result

**DISPROVED (`FALSE`)** unconditionally. See [PROOF.md](PROOF.md) and [verify.py](verify.py).

- **Theorem 1 (Infinite family, $k = 3$, all $b \ge 2$; smallest $K_{4,3,2}$):** For every integer $b \ge 2$, in $G = K_{b+2, b+1, b}$ with $k = 3$, we have $|V(G)| - k = 3b$, so the unique (up to automorphism) $3$-subset $S_{\mathrm{bal}}$ whose outside part counts differ by at most $1$ achieves exact equality $(|V_i \setminus S_{\mathrm{bal}}|) = (b, b, b)$ and satisfies $\kappa(S_{\mathrm{bal}}) = 2b + 1$. Yet $S_1$ with $(|S_1 \cap V_i|) = (1, 1, 1)$ satisfies $\kappa_3(G) \le \kappa(S_1) \le \lfloor (3b+3)/2 \rfloor < 2b + 1 = \kappa(S_{\mathrm{bal}})$, with gap at least $\lceil (b-1)/2 \rceil \to \infty$ (smallest instance $b = 2$: $K_{4,3,2}$, $\kappa_3(G) \le \kappa(S_1) = 4 < 5 = \kappa(S_{\mathrm{bal}})$).
- **Theorem 2 (Strengthened family meeting every part and satisfying $k > (n_1 - n_t) + 2$):** For $b = 6$ ($K_{8,7,6}$) and every integer $b \ge 9$ ($K_{b+2, b+1, b}$) with $k = 6$ (so $k = 6 > (b+2) - b + 2 = 4$), the unique (up to automorphism) balanced $6$-subset $S_{\mathrm{bal}}$ has $(|S_{\mathrm{bal}} \cap V_i|) = (3, 2, 1)$ (all $\ge 1$) and equal outside counts $(b-1, b-1, b-1)$. We show $\kappa(S_{\mathrm{bal}}) \ge 11 > 10 \ge \kappa(S_{\mathrm{eq}})$ for $b = 6$, and $\kappa(S_{\mathrm{bal}}) \ge \lfloor (3b+5)/2 \rfloor > \lfloor (3b+3)/2 \rfloor \ge \kappa(S_{\mathrm{eq}})$ for all $b \ge 9$, where $S_{\mathrm{eq}}$ has $(|S_{\mathrm{eq}} \cap V_i|) = (2, 2, 2)$.

**Non-claims:** Conjecture 2.8 (`\label{con2-8}`, strictly equipartition complete $a$-partite graphs $K_b^a$) is **not** refuted and remains open here.

## Gate 1 Novelty Receipt (pre-`mkdir`, `2026-12-20`)

- **Local snapshot grep (`tools/novelty_grep.py`):** `"generalized connectivity" "complete multipartite" "almost the same"` → `8` lines across `6/196` files, all unrelated (Ehrhart polytopes, fashion game, regular resolution, Schur support).
- **IsItSolved (`tools/isitsolved_watch.py query`):** `"generalized connectivity"` (`open=35, outclaim=45, report=139`) and `"complete multipartite"` (`open=3, outclaim=4, receipt=1, report=3`) → `0` hits on `con2-9` / `W. Li` / Steiner tree connectivity.
- **GitHub API (`#1194`):**
  - `issues`: `"1207.1838"` → `0`; `"complete multipartite" "generalized connectivity"` → `0`; `"kappa_k" "multipartite"` → `1` (unrelated `TauCetiReviewSite#1284` bulk issue); subsequent 3 `issues` queries hit `HTTP 403` rate limit (residual disclosed for Gate 2).
  - `repositories`: `"1207.1838"` → `0`; `"complete multipartite" "generalized connectivity"` → `0`; `"kappa_k" "multipartite"` → `0`; `"generalized connectivity" "multipartite"` → `0`; `"complete equipartition"` → `0`; `"Li" "Mao" "generalized connectivity"` → `0`.
- **Figshare POST / HexagonMath / Zenodo:**
  - `api.figshare.com/v2/articles/search` (POST): `"complete multipartite" "generalized connectivity"` → `200`, `0` hits.
  - `hexagonmath.org/api/v1/works`: `"complete multipartite generalized connectivity"` → `200`, `total=0`; `"1207.1838"` → `200`, `total=0`.
  - `zenodo.org/api/records` (quoted): `"generalized connectivity" "complete multipartite"` → `200`, `65` total; top 5 all unrelated (Ehrhart roots, HKM, lattice-ordered graphs, graph learning complexity).
- **arXiv live API & citers:**
  - `all:"generalized connectivity" AND all:"complete multipartite"` → `0`; `all:"generalized k-connectivity" AND all:"complete multipartite"` → `0`; `all:"1012.5710"` → `0`.
  - `all:"1207.1838"` → `4` papers (`1608.02055v2` total graphs, `1603.03995v1` line graph path connectivity, `1305.1089v3` large $\kappa_k$, `1304.6153v1` hardness); all 4 abstracts fetched, `0` on complete multipartite `con2-9`.
  - `all:"complete multipartite" AND all:"Steiner"` (`5` hits) and `AND all:"internally disjoint"` (`4` hits) → `0` on `con2-9`.
  - Verified `arXiv:1207.1838v10` (2015-08-31) is the latest version via `arxiv_fetch.py abs --no-cache` and `eprint --no-cache`.
- **OpenCitations / CrossRef / Web:**
  - `OC` `10.48550/arXiv.1207.1838` → `0` citers; `10.1007/978-3-319-33828-6_2` (book Ch. 2 *Results for Some Graph Classes*) → `0` citers; `10.1007/978-3-319-33828-6` (2016 SpringerBriefs monograph) → `35` citers, all titles checked via CrossRef (`2024 10.1155/2024/6606412` studies only *balanced* complete multipartite 4-/5-connectivity; `2022 10.3390/axioms11060270` studies $k$-path-connectivity of balanced tripartite graphs; `0` hits on `con2-9` or unbalanced counterexamples).
  - `CR` topic searches returned no refutation paper.
  - `search_web` across 7 queries found only `1012.5710` (*Ars Combin.* 104, 2012, $K_{a,b}$), Li–Li–Li (*Bull. Malays. Math. Sci. Soc.* 37(1), 2014, $K_b^3$), the 2016 SpringerBriefs monograph, and `10.1155/2024/6606412` (balanced networks); no disproof of `con2-9`.
- **Disclosed residuals for Gate 2/3:**
  - `OA` daily IP `HTTP 429`; `S2` `HTTP 429`; final 3 `GH issues` queries `HTTP 403` rate-limited.
  - W. Li's 2012 Nankai University Ph.D. thesis (`\bibitem{WLi}`) and the paywalled SpringerBriefs monograph `10.1007/978-3-319-33828-6` (especially Ch. 2) could not be read in full text.
