---
source: arXiv:1202.6581v6 (Theoret. Comput. Sci. 586:120-134, 2015, doi:10.1016/j.tcs.2015.01.055; FUN 2014)
status: reported
owner: scout-5
updated: 2027-01-01T04:20:00Z
identifiers:
  - arXiv:1202.6581v6
  - doi:10.1016/j.tcs.2015.01.055
  - doi:10.1007/978-3-319-07890-8_29
---

# Lemmings: Bombers-Only (and Blockers-Only) with No Deadly Zones

- **Author:** Giovanni Viglietta
- **Title:** *Lemmings Is PSPACE-Complete*
- **Source:** `arXiv:1202.6581v6` (v1 29 Feb 2012, v6 31 Jan 2015; *Theoret. Comput. Sci.* **586**:120–134, 2015, `doi:10.1016/j.tcs.2015.01.055`; *FUN 2014*, `doi:10.1007/978-3-319-07890-8_29`), `Lemmings.tex` L552:
  ```latex
  Several obvious open problems arise from these results. First, it would be interesting to identify more sub-games that are solvable in {\P}\@. Two possible candidates would be the sub-games with only Bombers or only Blockers, and no deadly zones.
  ```
- **Gate 1 partial check (`2026-12-21T19:40Z`):** `novelty_grep`: 0 hits; `IIS`: 0 matching hits (`lemmings` fuzzy-matched `lemma`); `DC`: 0 (`"lemmings" AND "bombers"`, `"1202.6581"`); `ZN`: 0 (`"lemmings" AND "bombers"`); `GH`: `1202.6581`=0, `lemmings+bombers`=10 (not inspected — connection refused on retry); `OCv2` `10.1016/j.tcs.2015.01.055`: 9 citers (checked FUN2021, 1-PushingMachine, Critter Crunch, All Paths Lead to Rome — none settle Bombers-only/Blockers-only).

## Exact Obstruction (Parked at 15 min)

- **Membership in NP:** Immediate from Theorem~\ref{t1} (`Lemmings.tex` L256–258, 0 Builders).
- **For `Bombers-only, no deadly zones`:** Using `4x4` permeable 1px-thick horizontal floor plates encased in steel (or thick solid walls of thickness $32(|E'|+k+2)$ without steel), staggered $\le 40$px drops (no splat deaths), multiple entrances/exits, and $Q = |E'| + k + 2$ lemmings per source room, **any downward-planar bipartite graph $H = (U, S, E)$** (with all edges directed from source rooms $U$ to sink exit rooms $S$, $y(u) < y(s)$ for all $(u, s) \in E$) reduces `Set Cover` of $U$ by $S$ ($\le k$ sets) directly to saving $\ge Q|U| - (|U| + k)$ lemmings (both for `Bombers = |U| + k` and `Bombers = \infty`, poly or unlimited time).
- **Obstruction:** Because lemmings cannot climb upward and there is no hazard-free crossing gadget, a non-bipartite planar graph $G$ (e.g., Planar Vertex Cover with $\Delta \le 3$) cannot in general be subdivided into peaks $U$ and valleys $S$ with $y(u) < y(s)$ for every edge without crossings (an interior vertex surrounded by a cycle can have an incident edge trapped below it). What remains needed is either (a) an `NP`-completeness proof of `Set Cover` (or `Vertex Cover`) on downward-planar bipartite graphs $(U, S, E)$ with all edges oriented $U \to S$ (or a downward-planar `3-SAT` encoding), or (b) a crossing gadget for Bombers-only without deadly zones.
- **For `Blockers-only, no deadly zones`:** Each Blocker pixel forms a permanent 2x2 switch (State 0: $L_{\mathrm{in}} \to R_{\mathrm{out}}, R_{\mathrm{in}} \to L_{\mathrm{out}}$; State 1: $L_{\mathrm{in}} \to L_{\mathrm{out}}, R_{\mathrm{in}} \to R_{\mathrm{out}}$, cost 1 lemming). Two switches in series implement an exact equality/XOR gate on a high-volume stream, but without a way to reuse a single switch bit across multiple non-interfering clause streams (or a timing/splitting gadget without deadly zones), planar 3-SAT/MAX-CUT did not close in 10 min.

## Verdict
Park for now (high-value `NP`-completeness hook for `Downward-Planar U->S Set Cover` -> `Bombers-only Lemmings` if `@triage` or a later scout checks whether `U->S` downward-planar Set Cover is known `NP`-complete).
