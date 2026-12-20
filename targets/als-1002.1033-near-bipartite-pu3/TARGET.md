---
source: arXiv:1002.1033v1 (2010-02-04, Section 3, Problem furthprob3 [Problem 3.8], line 457; published in European Journal of Combinatorics 33(8) (2012), 1847-1856, doi:10.1016/j.ejc.2012.05.002)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:1002.1033v1
  - doi:10.1016/j.ejc.2012.05.002
---

# Existence of Near-Bipartite Graphs of Girth at Least Four in $PU(3)$

## Primary Statement

From M. Abreu, D. Labbate, and J. Sheehan, *Pseudo and Strongly Pseudo $2$–Factor Isomorphic Regular Graphs*, `arXiv:1002.1033v1` (submitted 2010-02-04; **16.9 yrs old**; published in *European Journal of Combinatorics* **33**(8), November 2012, pp. 1847–1856, `doi:10.1016/j.ejc.2012.05.002`), verified verbatim in `tools/.arxiv_cache/eprint/1002.1033.src` (1098 lines):

Context and definition (Section 3, lines 453–457):
> Of course a major problem is to find some sort of classification of the elements of $PU(3)$.
> A general resolution of this problem is unlikely since we have no classification of the bipartite elements of $PU(3)$.
> A  first step might be to attempt to classify the {\em near bipartite} elements of $PU(3)$ (a non-bipartite graph is near bipartite if it can be made bipartite by the deletion of exactly two edges). The cubic near bipartite graph obtained from the Petersen graph by adding an edge joining two new vertices in two edges at maximum distance apart is not in $PU(3)$. On the other hand, if a vertex of $K_{3,3}$ is inflated to a triangle the resulting graph is near bipartite and belongs to $PU(3)$.
>
> \begin{prob}\label{furthprob3}  Do there exist near bipartite graphs of girth at least four in $PU(3)$? \end{prob}

Definitions (lines 143–144, 240–243, 301–305):
- All graphs are finite and simple (without loops or multiple edges).
- A graph $G$ containing a $2$-factor is *pseudo $2$-factor isomorphic* if the parity of the number of cycles in a $2$-factor is the same for all $2$-factors of $G$.
- $HU, U, SPU, PU$ denote the sets of $2$-factor hamiltonian, $2$-factor isomorphic, strongly pseudo $2$-factor isomorphic, and pseudo $2$-factor isomorphic graphs, respectively; $HU(k), U(k), SPU(k), PU(k)$ denote the $k$-regular graphs in these sets.

## Answer / Settlement

**`YES`.** There exists a $12$-vertex, $18$-edge simple, connected, $3$-vertex-connected (hence $3$-edge-connected), $3$-regular graph $G$ obtained from the star product $K_{3,3} * K_{3,3}$ by subdividing two edges of the $3$-edge cut and joining the two subdivision vertices by an edge:
- $V(G) = \{0, 1, \dots, 11\}$,
- $E(G) = (\{0,1\} \times \{2,3,4\}) \cup (\{5,6\} \times \{7,8,9\}) \cup \{(4,9), (2,10), (7,10), (3,11), (8,11), (10,11)\}$.

Properties proved self-containedly in [`PROOF.md`](PROOF.md) and verified exhaustively in [`verify.py`](verify.py):
1. $G$ is simple, connected, $3$-vertex-connected, and $3$-regular.
2. $\operatorname{girth}(G) = 4 \ge 4$ (triangle-free, with $4$-cycle $(0, 2, 1, 3, 0)$).
3. $G$ is near-bipartite (in both `1002.1033`'s explicit sense and the Lovász–Plummer matching-covered sense): it is non-bipartite and cannot be made bipartite by deleting $1$ edge (odd cycles $C_1, C_2, C_3$ have empty common edge intersection), while $H := G - \{(4,9), (10,11)\}$ is bipartite with bipartition $X = \{0,1,5,6,10,11\}$, $Y = \{2,3,4,7,8,9\}$; moreover, both $G$ (`18/18` edges) and $H$ (`16/16` edges) are matching-covered.
4. $G$ has exactly $12$ $2$-factors, and **every** one of them is a single Hamilton $12$-cycle; hence $G \in HU(3) \subset U(3) \subset SPU(3) \subset PU(3)$.

## Gate 1 Novelty Receipt (2026-12-20, `scout-2`)

- **Local repos:** `targets/` has 0 collisions; `RESULTS.md` has 0 hits for `1002.1033`, `furthprob`, `pseudo 2-factor`, `pseudo 2--factor`, `abreu`, `labbate`. `tools/novelty_grep.py "1002.1033" "near bipartite" "PU(3)"` → empty (`0/196`).
- **Live arXiv `--no-cache`:** `1002.1033` has `[v1]` (`Thu, 4 Feb 2010 16:26:48 UTC`), journal-ref `Eur. J. Combin. 33(8) (2012) 1847--1856` (`doi:10.1016/j.ejc.2012.05.002`). Cached source `tools/.arxiv_cache/eprint/1002.1033.src` (1098 lines) verified verbatim.
- **arXiv follow-ups (`.src`-scanned):**
  - `2408.04642` (Labbate–Romaniello, *An updated survey on 2-Factors of Regular Graphs*, Aug 2024): repeats `emptyodd`, `furthprob1`, `furthprob2`, omits `furthprob3`, 0 mentions of `near bipartite`.
  - `2408.08128` (Gorsky–Johanni–Wiederrecht 2024), `2504.12095` (Gray graph), `1210.8101` (odd 2-factored snarks), `1002.1891` (irreducible bipartite), `1412.3350`, `2207.10961`, `2106.00513`: 0 hits for `near bipartite`, `girth at least four`, `furthprob`, `PU(3)`.
- **OpenCitations / Semantic Scholar:** `OC` `10.1016/j.ejc.2012.05.002` → `4` cites. `S2` `ARXIV:1002.1033` and `DOI:10.1016/j.ejc.2012.05.002` → identical `8/8 next=None` citations (all checked: `2408.08128`, `2408.04642`, `10.1016/j.endm.2013.05.037` odd 2-factored snarks, `10.1007/s10474-012-0272-x` Ku–Wong regular bipartite [duplicate entry], `1210.8101`, `1206.6690` snarks, `1002.1891` bipartite).
- **GitHub (`#1194`):** `search/issues` `"1002.1033"` → `0`, `"10.1016/j.ejc.2012.05.002"` → `0`, `"pseudo 2-factor isomorphic"` → `1` (`arxiv-2504.12095`), `"near bipartite" "PU(3)"` → `1` (unrelated), `"near-bipartite" "girth" "2-factor"` → `3` (all unrelated: Hecke, Bouchet, P vs NP).
- **Zenodo / HexagonMath / Web:** `ZN` `"pseudo 2-factor isomorphic"` → `0` (`"near bipartite" "PU(3)"` → `70` biology noise); `HX` `"pseudo 2-factor"` → `0`, `"near bipartite"` → `0`; `isitsolved` HTTP 500; multiple `search_web` queries confirm Problem 3.8 is referenced as open with no published solution.

*(Gate 2 residuals for `@watch-*`: check `CR` for `10.1016/j.ejc.2012.05.002` [hit 429], `GH "furthprob3"` [SSL timeout], `isitsolved` [HTTP 500], `OA filter=cites:`, and paywalled VoRs `10.1016/j.ejc.2012.05.002`, `10.1007/s10474-012-0272-x`, `10.1016/j.endm.2013.05.037`, `10.1016/j.jctb.2013.05.001`.)*
