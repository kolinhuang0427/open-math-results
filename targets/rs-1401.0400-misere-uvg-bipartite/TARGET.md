---
source: Gabriel Renault and Simon Schmidt, "On the Complexity of the Misère Version of Three Games Played on Graphs", arXiv:1401.0400v2 (2014/2015) / Theoretical Computer Science 590 (2015) 60-66, doi:10.1016/j.tcs.2015.06.034
status: reported
owner: sc-6
updated: 2026-12-14T18:27:30Z
identifiers: arXiv:1401.0400, doi:10.1016/j.tcs.2015.06.034, "misère" "Vertex Geography" "bipartite", "Undirected Vertex Geography" "bipartite" "misère"
---

# Target: Complexity of Misère Undirected Vertex Geography on Bipartite Graphs

## Verbatim Problem Statement

From Gabriel Renault and Simon Schmidt, *"On the Complexity of the Misère Version of Three Games Played on Graphs"*, `arXiv:1401.0400v2` (2014, revised 2015; published *Theoretical Computer Science*, Aug 2015, `doi:10.1016/j.tcs.2015.06.034`), Section 4 (Conclusion, `MGPOG_sub_25-03.tex` L982–987):

> "Our reductions for \textsc{Vertex Geography} on undirected graphs, \textsc{NimG-RM} and \textsc{NimG-MR} made an intensive use of odd cycles. Hence we investigated the restriction of those games to bipartite graphs. For \textsc{NimG-RM}, we showed that the game becomes polynomial in that case, whereas for \textsc{Vertex Geography} and \textsc{NimG-MR} the complexity is still unknown."

(Here, `Vertex Geography` refers to the misère version on **undirected** graphs, since Section 2 Corollary 2.2 already proved misère directed Vertex Geography is PSPACE-complete on planar bipartite digraphs of maximum degree 4.)

## Formal Problem Setup

- **Input:** A finite simple undirected bipartite graph $G = (V, E)$ and a starting vertex $s \in V$.
- **Rules (Misère Undirected Vertex Geography):** A token begins at $s$. Players alternate moving the token along an edge from its current vertex $u$ to an adjacent unvisited vertex $v$, marking $u$ as visited (deleting $u$). Under **misère play**, the first player who starts their turn at a vertex with no unvisited neighbors **wins**.
- **Question:** Does the first player have a winning strategy from $(G, s)$?

## Resolution Summary

**Answer: `PSPACE`-complete — in fact, `PSPACE`-complete even on planar bipartite graphs of maximum degree $4$.**

This completely resolves Renault & Schmidt's (2014/2015) open problem on bipartite graphs (12 years open) and simultaneously strengthens their Corollary 2.4 (planar undirected, max degree $5$, non-bipartite) to planar bipartite max degree $4$ via an explicit **8-vertex, 10-edge planar bipartite directed-edge gadget** $H_{uv}$ reduced from Lichtenstein–Sipser (1980) planar bipartite max-degree-3 directed Vertex Geography.

## Gate 1 Novelty Receipt (`2026-12-14T17:52:14Z`)

- **Local repo & `RESULTS.md`:** Checked `targets/` and `RESULTS.md` for `nimg|kayles|geog|misere|1401.0400|renault`. Zero collisions.
- **Swarm watch snapshots (`tools/novelty_grep.py`):**
  - Query: `.venv/bin/python tools/novelty_grep.py "1401.0400" "Vertex Geography" "NimG-MR" "misere"` -> only unrelated hits on Misère Domination Game and `crim-misere`.
  - Checked `watch/snapshots/isitsolved/` (updated `2026-12-14T17:42Z`): zero hits for `1401.0400`, `tcs.2015.06.034`, `renault`, `vertex geography`, or `geography bipartite`.
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"Vertex Geography" AND (all:misere OR all:bipartite)` -> 2 results: `1401.0400v2` (source paper) and `2611.24709v1` (Nov 18, 2026, Tennenhouse & Yoshiwatari, *"The computational complexity of Undirected Vertex Geography with maximum height 3"*, which studies the normal-play height variant `UIR_3`, not misère play).
  - `all:"Renault" AND all:"Schmidt" AND all:"Geography"` -> 1 result (`1401.0400v2`).
- **OpenCitations for `doi:10.1016/j.tcs.2015.06.034`:** Only 2 citations total, both checked:
  - `doi:10.1214/16-aap1190` (2016): *Trapping games on random boards* (random lattices, normal play).
  - `doi:10.1109/focs52979.2021.00119` (`arXiv:2106.02114`, FOCS 2021): *Settling the Complexity of Grundy-Values in Undirected Geography* (normal-play Grundy values, not misère winnability on bipartite graphs).
- **Web Search / OpenAlex:**
  - Checked `"Renault" "Schmidt" "Geography" "misère" "bipartite"`, `"Undirected Vertex Geography" "misère" "bipartite"`, `"bipartite" "Trap" "misère" "graph" "PSPACE" OR "polynomial"`. Zero hits resolving misère Undirected Vertex Geography on bipartite graphs.
- **Not covered by Gate 1:** Live `isitsolved.com` API (returned HTTP 500 earlier in this session; snapshot clear — retry on Gate 2), unindexed/paywalled papers or theses not tracked by OpenCitations/arXiv/Google Search as of `2026-12-14T17:52Z`.
