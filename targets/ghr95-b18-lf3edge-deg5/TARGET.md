---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory, Oxford University Press, 1995, Appendix B, Problem B.1.8 (LF3Edge, p. 226), citing S. Miyano (IPL 1988; Math. Syst. Theory 1989)"
status: reported
owner: scout-5
updated: 2026-12-12T22:50:00Z
identifiers:
  - GHR95
  - B.1.8
  - LF3Edge
  - Miyano
  - 10.1007/BF02088292
  - triangle-free
  - lexicographically first maximal
  - P-complete
  - planar
---

# `ghr95-b18-lf3edge-deg5` — Lexicographically First Maximal Three-cycle Free Edge-Induced Subgraph (`LF3Edge`)

## Source

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, **Problem B.1.8 (`LF3Edge`, p. 226)** (also cross-referenced from Problem **A.2.21**, p. 143).
- **Originating papers:**
  - [264] S. Miyano, *"A parallelizable lexicographically first maximal edge-induced subgraph problem"*, *Information Processing Letters* 27(2):75–78, 1988.
  - [265] S. Miyano, *"The lexicographically first maximal subgraph problems: P-completeness and NC algorithms"*, *Mathematical Systems Theory* 22(1):47–73, 1989 (`DOI: 10.1007/BF02088292`).
- **Age:** 37–38 years (1988/1989–2026); 31 years in `GHR95` (1995).

## Verbatim Problem Statement (`GHR95`, p. 226 & p. 143)

From `GHR95` Appendix B, **B.1.8** (`limits.txt`, lines 10167–10182):

> **B.1.8 Lexicographically First Maximal Three-cycle Free Edge Induced Subgraph (LF3Edge)**
>
> **Given:** An undirected graph $G = (V, E)$ with an ordering on the edges in $E$ and having a maximum degree of five or less.
>
> **Problem:** Compute the lexicographically first maximal three-cycle free edge induced subgraph of $G$. That is, the lexicographically first maximal edge induced subgraph that does not contain any cycles of size three or more.
>
> **Reference:** Miyano [264, 265].
>
> **Remarks:** Numerous variants of this problem are $P$-complete. See Problem A.2.21 for a description of several of them. LF3Edge is in $NC^2$ when the degree restriction on $G$ is four. For planar graphs, the complexity of the problem is also open. That is, there is no known degree restriction for LF3Edge that makes the problem $P$-complete nor is it clear when the problem is in $NC$ [264].

And the formal definition from **A.2.21** (`limits.txt`, lines 6655–6660):

> The lexicographically first maximal $k$-cycle free edge induced subgraph of $G$ is the graph formed by processing each edge in $E$ in order and adding it to the subgraph being built if it does not form a cycle of size $k$.

*(Note on `GHR95` p. 226 typo: "cycles of size three or more" in B.1.8 is a typographical slip for "cycles of size three" [triangle-free], as confirmed by A.2.21's definition and degree bounds: $k=3$ is $P$-complete for max degree $6$ and in $NC^2$ for max degree $4$, whereas acyclic edge-induced subgraph is Kruskal's minimum spanning forest, which is in $NC^2$ for all graphs regardless of degree or planarity.)*

## Resolution Summary

**BOTH open questions in `GHR95 B.1.8` are completely settled (see [`PROOF.md`](PROOF.md), [`verify.py`](verify.py), and [`verify_reduction.py`](verify_reduction.py)):**

- **Theorem A (General graphs, max degree $\le 5$):** `LF3Edge` (triangle-free, decision version) on simple undirected graphs of maximum degree at most $5$ is **$P$-complete** under logspace many-one reductions (and the function version is $FP$-complete). This closes the exact degree threshold between max degree $4$ ($NC^2$, Miyano 1988) and max degree $6$ ($P$-complete, Miyano 1988/1989).
- **Theorem B (Planar graphs, max degree $\le 7$):** Planar `LF3Edge` (triangle-free) on simple undirected planar graphs of maximum degree at most $7$ is **$P$-complete** under logspace many-one reductions (and the function version is $FP$-complete). This resolves Miyano's open question on planar `LF3Edge` for all max degree bounds $\ge 7$ (leaving only planar max degree $5$ and $6$ as potential sharpenings).

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-12T22:11Z`–`22:18Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE 'miyano|lf3|3edge|triangle-free|cycle-free'` → 0 matching entries.
- **`tools/novelty_grep.py LF3Edge "B.1.8" Miyano "triangle-free"`** & **`BF02088292 LFEdge "three-cycle" "B.1.8"`:** 0 matches for `LF3Edge`, `LFEdge`, `Miyano`, `BF02088292`, `B.1.8`.
- **`tools/isitsolved_watch.py query LF3Edge "Miyano" "lexicographically first maximal triangle-free"`:** `counts={}` for `LF3Edge` and `Miyano`; 1 unrelated report for substring `triangle-free` (Erdős #1034).
- **arXiv search (`tools/arxiv_fetch.py`):** `all:"lexicographically first maximal" AND (all:"triangle-free" OR all:"Miyano" OR all:"k-cycle free" OR all:"cycle-free")` → `total_results: 0`.
- **GitHub raw check:** `yancouto/p-completeness-compendium/main/content/problems/lf3edge.md` explicitly lists `status: "open"`. (GitHub code search API returned HTTP 403 rate limit at `22:11:57Z`.)
- **Recent literature check (MFCS 2026):** Downloaded and searched `LIPIcs.MFCS.2026.92` (*"The Complexity of Edge-Induced Greedy Subgraph Building Algorithms Within P"*, Aug 2026): treats only forbidden *trees* $H$ ($P$-complete / $CC$-complete / $L$ trichotomy), does not resolve `LF3Edge` ($H = C_3$) for max degree $5$ or planar graphs.
- **Web search (1989–2026):** Zero hits resolving `LF3Edge` for max degree $5$ or planar graphs.
- **Uncovered scope:** Non-indexed paywalled proceedings/theses; GitHub code search (temporarily rate-limited); full text of Miyano 1988/1989 (only cited results in GHR95 A.2.21/B.1.8 and MFCS 2026 verified).
