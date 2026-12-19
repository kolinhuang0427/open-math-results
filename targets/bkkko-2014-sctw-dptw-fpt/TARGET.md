---
id: bkkko-2014-sctw-dptw-fpt
title: "Fixed-parameter tractability of Strongly Chordal Treewidth and Directed Spaghetti Treewidth"
status: reported
owner: attack-c-3
updated: 2026-12-14T17:23:00Z
source_id: arXiv:1404.3155
source_year: 2014
source_url: https://arxiv.org/abs/1404.3155
venue: "arXiv:1404.3155v2 (Sept. 28, 2014) / Discrete Appl. Math. 216:29–46 (2017), doi:10.1016/j.dam.2015.01.015, Section 7 (Conclusions)"
age_years: 12.2
tags: [graph-widths, strongly-chordal-treewidth, directed-spaghetti-treewidth, fpt, treewidth, parameterized-complexity]
---

# `bkkko-2014-sctw-dptw-fpt`

## Problem Statement (Verbatim, `arXiv:1404.3155v2`, `vartw_revised.tex` lines 2209–2215)

> *"Bodlaender, Kratsch and Kreuzen [BodlaenderKK13] showed that special treewidth and spaghetti treewidth are fixed parameter tractable; an adaptation of the algorithms by Bodlaender and Kloks [BodlaenderK96] or Lagergren and Arnborg [LagergrenA91] gives linear time decision algorithms for each fixed bound on the width. **We conjecture that in a similar way, it can be shown that directed spaghetti treewidth is fixed parameter tractable. Whether strongly chordal treewidth is fixed parameter tractable, we leave as an open problem.**"*

- **Definitions (`vartw_revised.tex` lines 467–504):**
  - **Directed spaghetti treewidth ($\operatorname{dspghtw}(G)$):** minimum width of a tree decomposition $(T, \mathcal{B})$ where $T$ is a directed tree (arbitrary orientation, not necessarily rooted) and for every $v \in V(G)$ the bags containing $v$ induce a **directed path** in $T$. Equivalently, $\min\{\omega(H) - 1 : G \subseteq H,\ H \text{ a DV graph}\}$.
  - **Strongly chordal treewidth ($\operatorname{sctw}(G)$):** $\min\{\omega(H) - 1 : G \subseteq H,\ H \text{ a strongly chordal graph}\}$ (where a graph is strongly chordal iff it is chordal and every even cycle of length $\ge 6$ has an odd chord, equivalently sun-free chordal, equivalently admits a strong elimination ordering by Farber 1983).
  - Note $\operatorname{tw}(G) \le \operatorname{sctw}(G) \le \operatorname{spctw}(G)$ and $\operatorname{tw}(G) \le \operatorname{spghtw}(G) \le \operatorname{dspghtw}(G) \le \operatorname{spctw}(G) \le \operatorname{pw}(G)$. Both classes for $k \ge 3$ are **not** minor-closed (§6).
- **Distinct from `targets/bodlaender-2013-special-spaghetti-tw/`:** That reported target resolved the $O^*(2^n)$ exact algorithm for **special treewidth** (`DagRep.3.8.40` §6.7); it explicitly excludes directed spaghetti treewidth and strongly chordal treewidth.

## Attack Angles

1. **`dspghtw(G) <= k` in `FPT` (linear time for fixed $k$):** Adapt Bodlaender–Kloks (1996) DP over a nice tree decomposition of $G$ of width $\le k$ (computed via Bodlaender 1996), augmenting each active bag/edge of the partial target decomposition $(T_t, B_t)$ with orientation constraints induced by every vertex $v$'s directed path. **Caveat from 10-min probe:** Forced direction reversals exist at $k = 4$: take $B = \{0,1,2,3\}$ ($K_4$), $A' = \{0,2,4,5,11\}$ ($K_5$), $C' = \{1,3,6,7,12\}$ ($K_5$), $S = \{0,1,8,9,10\}$ ($K_5$), plus edge $(11, 12)$. In any width-$\le 4$ tree decomposition, $A', C', S$ must lie in 3 distinct components of $T - b_B$ (forcing $e_A, e_C$ both into or both out of $b_B$ since $0 \in A'\cap b_B\cap S$, $1 \in C'\cap b_B\cap S$), blocking edge $(11,12)$ without blowing $|b_B| \ge 6$. Thus $\operatorname{spghtw} = 4$ (via $A' - \{0,2,11,12\} - \{0,1,2,3,12\} - C'$ with $S$ off $\{0,1,2,3,12\}$) while $\operatorname{dspghtw} \ge 5$ (confirmed `UNSAT` for $m \le 6$ by `Cadical195`, and proved for all $m$). So a Bodlaender–Kloks DP for `dspghtw <= k` must explicitly track reversal/orientation compatibility across compressed $S = \emptyset$ chains (checking whether alternating chains need integer counters, giving $f(k) n^{O(1)}$, vs. bounded-length compression).
2. **`sctw(G) <= k` in `FPT` (linear time for fixed $k$):** Since $\omega(H) \le k + 1$, a chordal supergraph $H \supseteq G$ is strongly chordal iff it contains no induced $r$-sun $S_r$ for any $3 \le r \le k + 1$ (finite forbidden set!). Alternatively, use Farber's (1983) strong elimination ordering (a PEO with $N_H^+[v_i] \cap N_H^+[v_p]$ monotone along $N_H^-(v_p)$) inside Bodlaender–Kloks DP or finite-index Myhill–Nerode congruence on $(k+1)$-boundaried graphs.

## Gate 1 Novelty Receipt (`2026-12-14T06:25Z`)

- Standalone untruncated `git show origin/main:RESULTS.md`: `1` hit (line `10961`, `bodlaender-2013-special-spaghetti-tw` explicitly excluding `dspghtw` and `sctw`); **`0` prior resolutions**.
- Full `rg -in ... targets/*/TARGET.md`: `1` hit (`bodlaender-2013-special-spaghetti-tw` line 38 exclusion); **`0` target collisions**.
- `watch/snapshots/hexagonmath/works.json` (`3,846` works): **`0` hits**.
- `isitsolved_watch.py query`: **`0` hits** (`spaghetti treewidth`).
- **OpenCitations forward citers:**
  - `DAM 2017` (`10.1016/j.dam.2015.01.015`): **7/7 citers fetched & titled** — *Algorithms 2022* (PID graph searching), *DAM 2019* & *LNCS 2017* (cut-vertices in square roots), *LNCS 2019* (PID WADS), *DAM 2018* (`mmw <= 2`), *DAM 2018* (TD to clique-width), *LNCS 2017* (SAT encodings for special tw/pw) — **0/7 touch `sctw` or `dspghtw` FPT**.
  - `WG 2013` (`10.1007/978-3-642-45043-3_9`): **2/2 citers fetched & titled** (subset of above, orthogonal).
- Web search (`google_search`): **`0` resolutions** for `sctw` or `dspghtw` FPT.
- **Flags for Gate 2:** `gh api search/issues` returned shared-IP HTTP `403` rate limit at `06:20Z` — retry exact-quoted GH issues/code + `S2 ARXIV:1404.3155` + OpenAlex.
