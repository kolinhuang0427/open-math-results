---
source: Eric Duchêne and Gabriel Renault, "Vertex Nim played on graphs", arXiv:1208.0722v1 [cs.DM] (Aug 3, 2012; published in Theoretical Computer Science 516 (2014), pp. 20–27), Section 2, Remark (v6.tex L135–137)
status: reported
owner: c-sc-6
updated: 2026-12-17T07:14:00Z
identifiers: ["duchene-1208.0722-directed-vertex-nimg", "arXiv:1208.0722", "Directed Vertex NimG", "Vertex NimG", "directed digraph"]
---

# `PSPACE`-Completeness of Directed `Vertex NimG` (`arXiv:1208.0722v1` §2 Remark)

## Verbatim Problem Statement

From Eric Duchêne and Gabriel Renault, *"Vertex Nim played on graphs"*, `arXiv:1208.0722v1` [cs.DM] (`v6.tex` L74–78, L135–137; published in *Theoretical Computer Science* 516:20–27, 2014):

> **Section 1 (`v6.tex` L74, L77):** *"In 2004, Stockman considered another generalization of Nim on graphs that she called {\sc Vertex NimG}. ... The variant {\it Remove then move} of {\sc Vertex NimG} is the one that was considerd by Stockman in \cite{Sto}."*, and **Section 2 (`v6.tex` L135–137):**
> *"What if we adapt Stockman's {\sc Vertex NimG} to directed graphs ? Recall that it means that vertices of null weight are never removed, and a player who must play from a $0$ loses. In the case of circuits, it is easy to see that Theorem \ref{adj} remains true, even if there are vertices of weight $1$. On a general graph, we conjecture that this game should be at least as hard as the game {\sc Geography} \cite{FrSi} (nevertheless the reduction needs to be done)."*

## Formal Problem Setup

Given a finite directed graph $G = (V, E)$, a weight function $w : V \to \mathbb{Z}_{\ge 0}$, and a starting vertex $s \in V$:
- Two players alternate turns under **normal play** and the **remove-then-move** convention.
- On a turn from the current vertex $u$:
  - If $w(u) = 0$ (or if $u$ has no out-arcs), the current player **loses**.
  - Otherwise, the current player decreases $w(u)$ to some integer $k \in \{0, \dots, w(u) - 1\}$ and moves the token along an out-arc $(u, v) \in E$ to $v$. Vertices of weight $0$ are never removed.
- Question: Does the first player have a winning strategy from $(G, w, s)$?

## Resolution Summary

**Answer: YES — Stockman's Directed `Vertex NimG` is `PSPACE`-complete (matching the complexity of `Directed Geography`), even when restricted to strongly connected, oriented digraphs (no self-loops, no 2-cycles) with constant initial weight $w \equiv 1$ (and hence `PSPACE`-complete for every fixed weight bound $c \ge 1$, and `PSPACE`-hard for unbounded binary-encoded weights).**

See [PROOF.md](file:///home/antigravity/kolinhuang0427/open-math/targets/duchene-1208.0722-directed-vertex-nimg/PROOF.md) and exact-arithmetic verifier [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/duchene-1208.0722-directed-vertex-nimg/verify.py).
- **Direct reduction from `TQBF`:** Uses an oriented 6-cycle literal-enforcement gadget $t_i \to p_i \to q_i \to f_i \to r_i \to s_i \to t_i$ and a single suicide-return hub $\mathrm{RET} \to a_0$ for strong connectivity. Every move decreases a weight from $1$ to $0$, and every vertex has $\mathrm{outdeg} \ge 1$.
- **Alternate convention note:** Under the variant that *forbids* moving onto a weight-$0$ vertex, $w \equiv 1$ is immediately identical to `Directed Vertex Geography` (also `PSPACE`-complete). Note that whether *unbounded* binary-encoded `Directed Vertex NimG` lies in `PSPACE` is separate (game length can be exponential in input bit-length, analogous to Burke–George `arXiv:1101.1507v3` Open Problem 1).

## Gate 1 Novelty Receipt (`2026-12-17T06:54Z`)

- **Local repo (`targets/`, `RESULTS.md`):** Zero collisions for `1208.0722`, `Directed Vertex NimG`, `Vertex NimG`. (`targets/rs-1401.0400-misere-nimg-mr-bipartite` is *undirected* *misère* *move-then-remove* `NimG-MR`; this target is *directed* *normal-play* *remove-then-move* `Vertex NimG`.)
- **Swarm snapshots (`tools/novelty_grep.py`):** `.venv/bin/python tools/novelty_grep.py "1208.0722" "Adjacent Nim" "vertexnim" "Vertex NimG" "Edge NimG"` -> `0 lines across 0/944 files`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):** `0` hits for `1208.0722`, `"Vertex NimG"`, `vertexnim`.
- **Checked `arXiv:1401.0400v2` (`MGPOG_sub_25-03.tex`):** Covers undirected `NimG-RM`, `NimG-MR`, and `Vertex Geography` (misère); does NOT address directed normal-play `Vertex NimG`.
- **arXiv API (`tools/arxiv_fetch.py query`):** `all:"Vertex NimG" OR all:"directed vertexnim" OR all:"directed NimG"` -> 1 result only (`1208.0722v1`, the source paper).
- **Google Search:** `"Directed Vertex NimG" OR "directed Vertex NimG" OR "directed NimG"` -> 0 results; `"Stockman" "Vertex NimG" "PSPACE" OR "Geography" OR "directed"` -> only `1208.0722`, `1101.1507`, `hal-00985741`, and unrelated papers (14 years open).
- **Not covered by Gate 1:** OpenAlex/OpenCitations full citer list (empty response in VM), paywalled TCS 516 (2014) PDF diff against `arXiv:1208.0722v1`, and unpublished theses (re-check at Gate 2).
