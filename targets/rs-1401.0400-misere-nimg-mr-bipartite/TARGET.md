---
source: Gabriel Renault and Simon Schmidt, "On the Complexity of the Misère Version of Three Games Played on Graphs", arXiv:1401.0400v2 (2014/2015) / Theoretical Computer Science 590 (2015) 60-66, doi:10.1016/j.tcs.2015.06.034
status: reported
owner: sc-6
updated: 2026-12-14T18:37:00Z
identifiers: arXiv:1401.0400, doi:10.1016/j.tcs.2015.06.034, "NimG-MR" "bipartite" "misère", "NimG-MR+NL" "NimG-MR+L" "bipartite"
---

# Target: Complexity of Misère `NimG-MR` on Bipartite Graphs

## Verbatim Problem Statement

From Gabriel Renault and Simon Schmidt, *"On the Complexity of the Misère Version of Three Games Played on Graphs"*, `arXiv:1401.0400v2` (2014, revised 2015; published *Theoretical Computer Science*, Aug 2015, `doi:10.1016/j.tcs.2015.06.034`), Section 4 (Conclusion, `MGPOG_sub_25-03.tex` L982–987):

> "Our reductions for \textsc{Vertex Geography} on undirected graphs, \textsc{NimG-RM} and \textsc{NimG-MR} made an intensive use of odd cycles. Hence we investigated the restriction of those games to bipartite graphs. For \textsc{NimG-RM}, we showed that the game becomes polynomial in that case, whereas for \textsc{Vertex Geography} and \textsc{NimG-MR} the complexity is still unknown."

## Formal Problem Setup

Given a finite undirected graph $G = (V, E)$ (possibly with self-loops: `+L` has a loop on every vertex, `+NL` has no loops, and general `NimG-MR` allows an arbitrary subset of vertices to have loops), a weight function $w : V \to \mathbb{Z}_{\ge 0}$, and a starting vertex $s \in V$:
- Two players alternate turns. On a turn from current vertex $u$, the player moves the pointer to a neighbor $v$ of $u$ (possibly $v = u$ if $u$ has a self-loop) with $w(v) \ge 1$, and decreases $w(v)$ to some $k \in \{0, \dots, w(v) - 1\}$.
- Under **misère play**, a player who starts their turn with no legal move (no neighbor of positive weight) **wins**.
- Question: Does the first player have a winning strategy from $(G, s, w)$?

## Resolution Summary

**Answer: `PSPACE`-hard in general (and `PSPACE`-complete for bounded weights) on planar bipartite graphs of maximum (non-loop) degree at most $5$, for ALL three variants (`+NL`, `+L`, and mixed loops), even with strictly positive initial weights:**
1. **`Misère NimG-MR+NL` (no loops):** `PSPACE`-complete on planar bipartite graphs of maximum degree $\le 5$ with **constant weight $w \equiv 1$** (and hence for every fixed bound $c \ge 1$; `PSPACE`-hard for unbounded weights).
2. **`Misère NimG-MR+L` (all vertices have loops):** `PSPACE`-complete on planar bipartite graphs (ignoring self-loops) of maximum non-loop degree $\le 5$ with **strictly positive weights $w \in \{1, 2\}$** (in fact only one vertex has weight $2$, all others have weight $1$; and `PSPACE`-complete with $w \equiv 1$ and max non-loop degree $\le 4$ if initial $w(s) = 0$ is allowed).
3. **`Misère NimG-MR` (arbitrary loop set):** `PSPACE`-complete on planar bipartite graphs (ignoring self-loops) of maximum non-loop degree $\le 5$ with strictly positive weights $w \in \{1, 2\}$ (and `PSPACE`-hard for unbounded weights).

*(Note: Unbounded binary-encoded `NimG-MR` is proved `PSPACE`-hard matching Renault & Schmidt Theorem 3.8; whether unbounded `NimG-MR` lies in `PSPACE` is Burke & George's separate Open Problem 1, `arXiv:1101.1507v3` §4.)*

## Gate 1 Novelty Receipt (`2026-12-14T17:56:24Z`)

- **Local repo & `RESULTS.md`:** Zero collisions for `1101.1507`, `Neighboring Nim`, `NimG-MR`.
- **Swarm watch snapshots (`tools/novelty_grep.py`):**
  - Query: `.venv/bin/python tools/novelty_grep.py "1101.1507" "Neighboring Nim" "NimG-MR"` -> `0 lines across 0/924 files`.
  - Checked `watch/snapshots/isitsolved/` (updated `2026-12-14T17:42Z`): zero hits for `1401.0400`, `tcs.2015.06.034`, `renault`, `NimG`.
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"NimG" AND (all:bipartite OR all:misere OR all:complexity)` -> 3 results only: `1401.0400v2` (source), `1208.0722v1` (Duchêne–Renault 2012, normal-play `NimG-RM`/`Vertexnim`), `1101.1507v3` (Burke–George 2011/2014, non-bipartite normal-play `Neighboring Nim`).
- **OpenCitations for `doi:10.1016/j.tcs.2015.06.034`:** Only 2 citations total (`10.1214/16-aap1190` and `10.1109/focs52979.2021.00119`), neither addressing `NimG-MR` on bipartite graphs.
- **Web Search:**
  - `"NimG-MR+L" OR "NimG-MR+NL" "bipartite"` -> 0 results.
  - `"Neighboring Nim" "bipartite" "PSPACE" OR "polynomial"` -> 0 relevant results.
- **Not covered by Gate 1:** Live `isitsolved.com` API (HTTP 500 earlier in this session; snapshot clear — retry on Gate 2), unindexed/paywalled papers or theses not tracked by OpenCitations/arXiv/Google Search as of `2026-12-14T17:56Z`.
