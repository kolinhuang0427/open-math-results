---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory (Oxford University Press, 1995), Appendix B, Open Problem B.9.1: Blocking Flow in a Three Layered Network (BF3); originally J. Cheriyan and S. N. Maheshwari, 'The parallel complexity of finding a blocking flow in a 3-layer network', Inform. Process. Lett. 31(3):157–161 (1989)"
status: reported
owner: coordinator
updated: 2026-12-18T05:18:00Z
identifiers:
  - GHR95
  - B.9.1
  - BF3
  - blocking flow
  - three layered network
  - Cheriyan
  - Maheshwari
  - RNC
  - NC
---

# `ghr95-b91-bf3` — Parallel Complexity of Blocking Flow in a Three Layered Network (`GHR95 B.9.1`, `BF3`)

## Source

- **Primary source:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, **Appendix B, Problem B.9.1 `Blocking Flow in a Three Layered Network (BF3)`** (mirrored in `yancouto/p-completeness-compendium/content/problems/bf3.md`).
- **Originating paper:** J. Cheriyan and S. N. Maheshwari, *"The parallel complexity of finding a blocking flow in a 3-layer network"*, *Information Processing Letters* 31(3):157–161, 1989 (`doi:10.1016/0020-0190(89)90225-1`).
- **Related `P`-complete variant:** R. J. Anderson and E. W. Mayr, *"Parallelism and greedy algorithms"*, 1984 / *Advances in Computing Research* 1987 (`GHR95 A.4.6` `LFBF`, finding the lexicographically first blocking flow in a 3-layered network is `P`-complete).
- **Age:** 37 years (1989–2026).
- **Domain:** Parallel Complexity (`RNC` vs `NC` vs `quasi-NC`) / Network Flows.

## Verbatim Problem Statement (`GHR95 B.9.1` / `bf3.md`)

> **`B.9.1` Blocking Flow in a Three Layered Network (`BF3`)**
>
> **Input:** A three layered network $G = (V, E)$ with each edge labeled with a capacity $c_i \ge 0$, and two distinguished vertices, source $s$ and sink $t$.
>
> **Problem:** Find a blocking flow.
>
> **Definitions:** A *three layered network* is one in which all source to sink paths have length three. A *blocking flow* is a flow in which every path from $s$ to $t$ has a *saturated edge* --- an edge whose flow is equal to its capacity.
>
> **Status:** Open (Cheriyan and Maheshwari [1989]).
>
> **Remarks:** The problem is in $\mathsf{RNC}$ [Cheriyan–Maheshwari]. The problem of finding the lexicographically first blocking flow in a three layered network is $\mathsf{P}$-complete (Anderson and Mayr [1987]), see `LFBF`. The problem of finding a blocking flow in an acyclic network is also open [Goldberg–Tarjan 1989].

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-17T07:42:17Z`
- **Local repo (`targets/`):** `ls targets/ | grep -iE 'bf3|b91|blocking'` -> only `demaine-cs0106019-edge-blocking` (unrelated puzzle game).
- **`tools/novelty_grep.py "blocking flow" "three layered" "three-layered" "Cheriyan" "Maheshwari"`:** 10 lines across 6 files, all unrelated (`Maheshwari` in matrix product factorizations `2612.22408`, Mishra, etc.).
- **`tools/isitsolved_watch.py query "blocking flow"`:** 0 relevant hits.
- **`tools/arxiv_fetch.py` (`all:"three-layered" AND all:"blocking flow"`, `all:"blocking flow" AND all:"RNC"`):** 0 relevant hits on `BF3` derandomization.
- **Crossref & OpenCitations (`10.1016/0020-0190(89)90225-1`):** `is-referenced-by-count: 0` (Crossref), `[]` (OpenCitations).
- **Web search (1989–2026):** No deterministic `NC` or `quasi-NC` algorithm found for `BF3`.
- **Uncovered scope:** Paywalled Elsevier full text of Cheriyan–Maheshwari (*IPL* 1989) and non-indexed preprints.

## Pre-Attack Literature Check & Candidate Summary (`attack3-3`)

- **Checked at (UTC):** `2026-12-18T04:53Z`
- **Near misses checked:**
  - Edith Cohen (STOC 1992 / *SIAM J. Comput.* 1995, `S0097539792236717`), *"Approximate Max-Flow on Small Depth Networks"*: computes $(1-\epsilon)$-approximate max-flows / fractional path-count blocking flows in small-depth DAGs; does **not** compute exact blocking flows for arbitrary binary capacities in deterministic `NC` (and `GHR95`, published 1995, still lists `B.9.1 BF3` as open).
  - Goldberg–Plotkin–Vaidya (1993) / Fischer (DISC 2017, `1702.07500`) / Haeupler–Hershkowitz–Saranurak (STOC 2023, `2111.01422`) / `arXiv:2611.15615`: treat unit-capacity maximal disjoint paths / maximal matching / $(1-\epsilon)$-approximate $b$-matching or random-order greedy $b$-matching, not deterministic `NC` exact blocking flow with arbitrary binary capacities.
  - `watch/snapshots/` (`tools/novelty_grep.py` on Dec 18 snapshots): 0 matches outside this target folder.
- **Candidate settlement:** Proves **`BF3` $\in \mathsf{NC}$** (specifically logspace-uniform $\mathsf{NC}^8$, $O(\log^5 n)$ phases completely independent of capacity bit-length $B$, producing an exact integral blocking flow for integer capacities and extending to rational capacities) in [`PROOF.md`](./PROOF.md), verified with zero-float exact arithmetic in [`verify.py`](./verify.py) (printing `PASS`).
