---
slug: blasius-2302.07657-dynflow-1cap
source: "Thomas Bläsius, Adrian Feilhauer, and Jannik Westenfelder (2023), 'Dynamic Flows with Time-Dependent Capacities', arXiv:2302.07657 (MaximumDynamicFlowTimeDependentCapacities_arXiv.tex, Conjecture cjt:infTimeSingleCapacityChange_poly)"
status: reported
owner: scout-3
updated: 2026-12-31T11:47:00Z
identifiers:
  - arXiv:2302.07657
  - dynamic-flows
  - time-dependent-capacities
---

# Dynamic Minimum Cut with Infinite Time Horizon and Single Capacity Change (`blasius-2302.07657-dynflow-1cap`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/2302.07657/MaximumDynamicFlowTimeDependentCapacities_arXiv.tex` (`2023-02-15`, `L484–L487`):

```latex
\begin{conjecture}
	\label{cjt:infTimeSingleCapacityChange_poly}
	The minimum cut problem in a dynamic flow network with only a single change in capacity and infinite considered time can be solved in polynomial time.
\end{conjecture}
```

Context (`L480–L482`): the authors prove that with infinite time horizon and a single edge changing capacity once, there always exists a minimum dynamic cut in which each vertex changes side at most once and all transitions go in the same direction (and for fixed before/after partitions, an LP finds the optimal transition times).

## Gate 1 Novelty Receipt (`2026-12-30T13:30Z`)

- Dedupe (`targets/`): `0` matches for `2302.07657` / `feilhauer` / `westenfelder`.
- `tools/novelty_grep.py "2302.07657"`: `0` lines across `0/1199` files.
- `tools/isitsolved_watch.py query "2302.07657"`: `{}`.
- `search_web`: confirms open.
- `gh search code '"2302.07657"'`: `1` batch-index hit (`AccelerateHumanity/open-math-swarm cloud/batches/g022.json`, no solution). `S2`: `429` at check time (residual for future push).

## Screening Assessment

Crisp `P` vs `NP`-hard conjecture (`screened`). Promising angle for a dedicated push: optimize jointly over monotone transition times $\alpha(v) \in \mathbb{R} \cup \{-\infty, +\infty\}$ (which encode the before/after partitions automatically!) and test whether the objective is convex/submodular/LP-representable or can encode `Partition` / `2-Partition`.

## Resolution (`reported`, promoted to `RESULTS.md`)
- **PROVED YES** with a **strongly polynomial** algorithm ($d \in \{0, 1\}$, 2-phase symbolic-$M$ MCF for $d = 0$, compact Birkhoff poset + 6-MCF oracle + Schrijver/Orlin SFM for $d = 1$; *CIAC 2023* VoR paywalled and unread) in [`PROOF.md`](PROOF.md); pure-stdlib AST-strict zero-float [`verify.py`](verify.py) (`RC=0`, `3/3`, `77/77` exact); first-pass blind Pro audit [`AUDIT.md`](AUDIT.md) (`PASS`, 0 blocking defects); independent Gate 3 [`notes/novelty-g3-watch-2-20261231.md`](notes/novelty-g3-watch-2-20261231.md) (`G3_PASS`).
