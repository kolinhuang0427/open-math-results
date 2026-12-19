---
source: "Marina Groshaus, Francisco J. Soulignac, and Pablo Terlisky, 'The star and biclique coloring and choosability problems', arXiv:1210.7269v2 (Nov 17, 2012), Section 8, Problem 1 (p. 30)"
status: reported
owner: coordinator
updated: 2026-12-14T18:15:00Z
identifiers:
  - arXiv:1210.7269
  - star k-coloring
  - star k-choosability
  - chordal graphs
  - K_{k+2}-free
  - Groshaus-Soulignac-Terlisky
  - Farber 1982
  - treewidth
---

# `gst-1210.7269-star-chordal` — Star $k$-Coloring and Star $k$-Choosability on Chordal and Chordal $K_{k+2}$-Free Graphs (`arXiv:1210.7269v2`, Problem 1)

## Source & Verbatim Open Problem (`arXiv:1210.7269v2`, Section 8, Problem 1)

- **Reference:** Marina Groshaus, Francisco J. Soulignac, and Pablo Terlisky, *"The star and biclique coloring and choosability problems"*, `arXiv:1210.7269v2` (`cs.DM`, submitted Oct 26, 2012; v2 Nov 17, 2012), Section 8 (*Further remarks and open problems*), **Problem 1** (and Section 1, p. 8).
- **Age:** **14.1 years** (Oct 2012 – Dec 2026).
- **Verbatim Statement (`biclique-coloring-arxiv.tex`, L917–920):**
  > By Theorem~\ref{thm:splitnpc}, we know that the star $k$-coloring problem is at least $\mathsf{NP}$-hard on chordal graphs. Is it $\mathsf{NP}$-complete or not? Similarly, by Theorem~\ref{thm:split stchose}, the star $k$-choosability problem on chordal graphs is at least $\Pi_2^p$-hard; is it $\Pi_2^p$-complete?
  >
  > **Problem 1.** *Determine the time complexity of the star $k$-coloring ($k$-choosability) problem on chordal graphs and chordal $K_{k+2}$-free graphs.*

## Complete Resolution (All 4 Sub-Problems, Every Fixed $k \ge 2$; $k=1$ Trivial)

| Problem | Graph Class | Exact Complexity (fixed $k \ge 2$) |
|---|---|---|
| Star $k$-coloring | Chordal graphs | **$\mathsf{NP}$-complete** |
| Star $k$-choosability | Chordal graphs | **$\Pi_2^p$-complete** |
| Star $k$-coloring | Chordal $K_{k+2}$-free graphs | **$\mathsf{P}$ (linear time $O_k(n)$)** |
| Star $k$-choosability | Chordal $K_{k+2}$-free graphs | **$\mathsf{P}$ (linear time $O_k(n)$)** |

*(For $k = 1$, both problems ask whether $E(G) = \emptyset$, solvable in $O(n + m)$ time. For chordal graphs with $k$ given as part of the input, star $k$-coloring remains in $\mathsf{NP}$ and star $k$-choosability remains in $\Pi_2^p$; variable-$k$ chordal $K_{k+2}$-free is noted as outside the fixed-$k$ family defined by `\stcol{k}` / `\stchose{k}` in `arXiv:1210.7269v2`.)*

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T01:33Z`
- **Local repo / snapshots:** `tools/novelty_grep.py "1210.7269" "biclique coloring" "star coloring" "biclique-coloring"` → **0 competing hits** across `RESULTS.md`, `targets/`, and `780` snapshots.
- **`isitsolved.com`:** `0` claims on `star coloring` (induced maximal-star definition), `biclique coloring`, or `1210.7269`.
- **Web / arXiv:** `arXiv:1210.7269v2` remains the latest version on arXiv; `arXiv:2606.25168` studies a *different* notion (proper coloring with no bicolored $P_4$). Zero solutions found to Problem 1 (2012–2026).

## Key Citations

- M. Farber, *"Independent domination in chordal graphs"*, *Operations Research Letters* 1(4):134–138, 1982 (`DOI: 10.1016/0167-6377(82)90015-3`).
- K. Casel, H. Fernau, M. Khosravian Ghadikolaei, J. Monnot, and F. Sikora, *"Extension of vertex cover and independent set in some classes of graphs"*, *CIAC 2019*, Remark 12 & Corollary 13.
- M. Groshaus, F. J. Soulignac, and P. Terlisky, `arXiv:1210.7269v2` (2012), Theorems `thm:splitnpc` and `thm:split stchose`.
