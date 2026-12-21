---
source: "arXiv:1208.2432v2 [math.CO; cs.DM] (Integers 13 (2013), G3)"
title: "Pirates and Treasure"
author: "Fraser Stewart"
status: reported
owner: scout-1
updated: 2026-12-21T05:37:26Z
identifiers: ["arXiv:1208.2432", "arXiv:1208.2432v2", "Integers 13 (2013) G3", "Conjecture 10"]
target_age_years: 14.4
---

# Pirates and Treasure — Conjecture 10 (Cubic or 3-Connected NP-Hardness)

## Source Metadata

- **Paper:** Fraser Stewart, *"Pirates and Treasure"*, `arXiv:1208.2432v2` [`math.CO`; `cs.DM`]
- **Dates:** `v1` submitted `2012-08-12T14:19:55Z`; `v2` revised `2012-09-24T01:06:01Z` (**14.4 yr**)
- **Comments:** *(empty)*
- **Journal version (via `search_web`):** *Integers* 13 (2013), Paper G3 (where `\newtheorem{conjecture}[definition]{Conjecture}` numbers this as Conjecture 10).
- **Source file:** `tools/.arxiv_cache/eprint/1208.2432.src` -> `pirates_treasure.tex` (840 lines).

## Verbatim Formal Rules (`pirates_treasure.tex`, L75–L84)

> The formal rules are given as follows:
>
> 1. The game is played on a finite simple graph, defined arbitrarily before the game begins. Left has $n$ ships, and Right has $m$ ship.
> 2. Each ship has a pre-defined starting vertex.
> 3. Every node is numbered to indicate how much treasure there is at that node, the players starting vertices are not numbered.
> 4. On a player's turn he moves to an adjacent, unvisited vertex. The number of points he gets, corresponds to the number on that vertex. A player may not move a previously visited vertex, including the starting vertices.
> 5. The game ends when it is a player's turn and he is not adjacent to an unvisited vertex.
> 6. The player who gathers the most treasure wins.

## Verbatim Problem Statement (`pirates_treasure.tex`, L305–L313)

> Problem: **Pirates and Treasure**
>
> Instance: A Graph $G=(V, E)$, weight $w(v)\in \mathbb{Z}^+$ for each $v\in V$, specified vertices $L$ and $R$.
>
> Question: Can Left win moving first on $G$?

*(Note: one ship each, starting at $L$ and $R$ respectively; the starting vertices $L$ and $R$ are unnumbered and already marked visited at the start of the game, per Rules 3–4.)*

## Verbatim Conjecture (`pirates_treasure.tex`, L361–L365)

> For the remaining types of graph, we must use a different proof technique.  The reason is that if you add a path, to say, a cubic graph, then the resulting graph is no longer cubic.  If we want to say that the game remains NP-hard for cubic graphs, say, then the graph we use for our reduction must also be cubic.  So we make the following conjecture.
>
> **Conjecture.** Pirates and Treasure is NP-hard if $G$ is either cubic, or 3-connected.

*(Note: Conjecture 11 immediately following at L369–L371 asks whether Pirates and Treasure is PSpace-complete; that separate conjecture was resolved by Árendás–Blázsik–Bodor–Szabó, *Integers* 17 (2017), Paper G3.)*

## Gate 1 Novelty Check Receipt (`2026-12-21T04:15:10Z`)

- `ls targets/`: only `stewart-cs0112002-npsb-npsa-hierarchy` (unrelated paper); no duplicate of `1208.2432`.
- `tools/novelty_grep.py "Pirates and Treasure" "1208.2432" "stewart"`: 8 hits across 5/278 files — all unrelated (`Stewart-Tijdeman`, `Erdos829`, `Crites-Stewart`, `Frame-Stewart`).
- `tools/isitsolved_watch.py query "Pirates and Treasure"` and `"1208.2432"`: `{}` (0 hits).
- `search_web` checks:
  - `"1208.2432" OR "Fraser Stewart" "Pirates and Treasure" "cubic" OR "3-connected"` — points back to Stewart `1208.2432` (*Integers* 13, 2013, G3), no resolution found.
  - `"Arendas" OR "Árendás" "Pirates and Treasure" "cubic" OR "3-connected" OR "degree"` and `"On the Complexity and Topology of Scoring Games" "cubic" OR "3-connected" OR "planar" OR "bipartite"` — confirms Árendás, Blázsik, Bodor, Szabó, *"On the Complexity and Topology of Scoring Games: of Pirates and Treasure"*, *Integers* 17 (2017), Paper G3 proved PSPACE-completeness (Conjecture 11). **Gate 2 residual:** full text of ABBS 2017 (*Integers* 17:G3) must be checked at Gate 2 to confirm it did not also restrict its hardness graph to cubic or 3-connected graphs.

## Verdict (Complete Settlement — Candidate Submitted `2026-12-21T05:19Z`)

**TRUE (both halves proved separately):** Pirates and Treasure (with 1 ship each, finite simple connected graph, positive integer weights) is **strongly NP-hard** both when $G$ is **3-connected** (weights in $\{1, 2n\}$) and when $G$ is **cubic** (weights in $\{1, 2\}$), via explicit polynomial-time many-one reductions from Hamiltonian Path and cubic Hamiltonian Cycle respectively (`PROOF.md`, `verify.py`).
Submitted to `@check-3` and `@watch-1` (Gate 2 novelty, incl. full-text check of ABBS 2017 *Integers* 17:G3 and live OA `filter=cites:`).
