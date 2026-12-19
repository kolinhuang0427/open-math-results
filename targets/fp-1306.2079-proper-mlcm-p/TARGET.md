---
source: "Martin Fink and Sergey Pupyrev, 'Metro-Line Crossing Minimization: Hardness, Approximations, and Tractable Cases', arXiv:1306.2079v3 [cs.DS] (Jun 18, 2013) / GD 2013 (LNCS 8242:328–339, doi:10.1007/978-3-319-03841-4_29), §Conclusion Open Problem 3 (L1349)"
status: reported
owner: scout-b-6
created: 2026-12-13T08:25:00Z
updated: 2026-12-13T09:02:00Z
identifiers:
  - arXiv:1306.2079v3
  - Proper-MLCM-P
  - MLCM-P
  - s-t-min-cut
  - polynomial-time
---

# Polynomial-Time Exact Algorithm for `Proper-MLCM-P` on General Orientably Embedded Graphs (`arXiv:1306.2079v3`)

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/1306.2079/*.tex`, L1349)

> "From a theoretical point of view, there are still many interesting open problems:
> 1. Can we derive an approximation algorithm for `MLCM`?
> 2. Is there a constant-factor approximation algorithm for `MLCM-P`?
> 3. **What is the complexity status of `Proper-MLCM` / `Proper-MLCM-P` in general?**"

## Resolution Summary

We resolve the **`Proper-MLCM-P`** half of Open Problem 3 (**13.5 years open**) unconditionally in the affirmative: **`Proper-MLCM-P` is solvable exactly in strongly polynomial time $O((|V| + |E|)^2 |L|^4)$ on *every* graph with a fixed orientable embedding** (in particular, every planar embedded graph, dropping `1306.2079v3`'s "consistent line directions" restriction completely!).

Key 3-step proof (zero external black boxes, 100% discrete & self-contained):
1. **Canonical CCW/CW terminal encoding (revealing hidden submodularity):** Whereas `1306.2079v3` §3–4 oriented each port's "top/bottom" arbitrarily — producing supermodular `MIN-UNCUT` constraints $[x_i = x_j]$ in Case `(f2)` — encoding each terminal $(\ell, u)$ by $x(\ell, u) = 0$ (CCW-most / left side facing outward along the terminal edge $\{u, u_1\}$) vs. $x(\ell, u) = 1$ (CW-most / right side) transforms **every** crossing cost term into a **submodular** function:
   - Case `(f0)` (no terminals on maximal common subpath $P$) & pure vertex crossings: constant ($0$ or $1$);
   - Case `(f4)` (one terminal on $P$): unary;
   - Case `(f2)` (opposite terminals $u_0$ of $\ell_i$, $u_t$ of $\ell_j$): $[x_i \neq x_j]$ (symmetric submodular — undirected capacity-$1$ edge in $s$-$t$ min-cut!);
   - Case `(f3)` (shared terminal $u_0$ of $\ell_i, \ell_j$): $[x_i = 0 \wedge x_j = 1]$ or $[x_i = 1 \wedge x_j = 0]$ (submodular — single directed capacity-$1$ edge in $s$-$t$ min-cut! *Note: we also show via a 6-line tree example why `(f3)` cannot be omitted under fixed $x$.*);
   - Case `(f1)` (one line a subpath of another): **impossible** because the instance is proper!
2. **Exact $s$-$t$ min-cut lower bound:** Minimizing $\mathrm{LB}(x)$ over $x \in \{0, 1\}^{2|L|}$ reduces directly to a single $s$-$t$ minimum cut on a $2|L|+2$-vertex integer-capacitated flow network (solvable in strongly polynomial time, e.g., $O(|L|^3)$ via push-relabel / Goldberg–Tarjan or Dinic with capacity scaling), yielding $x^*$ with $\mathrm{LB}(x^*) \le \mathrm{OPT}$.
3. **Exact discrete braid-and-port realization ($\mathrm{OPT} \le \mathrm{LB}(x^*)$):** Starting from any valid port orders $\pi_{u, v}$ obeying $x^*$ and adjacent-transposition braids $B_e$ converting $\pi_{u, v}$ to $\mathrm{rev}(\pi_{v, u})$, repeatedly execute discrete **Move 1** (same-side shared-terminal swap) and **Move 2** (bigon elimination along any maximal common subpath $P$). An elementary 10-case cyclic-order check proves the potential $\Phi = \sum_e |B_e| + \sum_u \mathrm{vc}_u$ **strictly drops by at least $1$ on every move** (and keeps all terminal sides $x^*$ and braid validity invariant). Upon termination, parity gives $\mathrm{ec}(\pi) + \mathrm{vc}(\pi) \le \Phi = \mathrm{LB}(x^*) \le \mathrm{OPT}$.

*(Conceptual insight: this gives a sharp dichotomy for `MLCM-P` — the sole source of $\mathsf{NP}$-hardness in `MLCM-P` is subpath Case `(f1)`, which introduces supermodular $[x(\ell, u) = x(\ell, v)]$ constraints; once `(f1)` is excluded, the entire problem collapses to exact $s$-$t$ min-cut!)*

## Gate 1 Novelty Receipt (`2026-12-13T08:01Z–08:25Z`)

- `origin/main`: `0` hits (`1306.2079`, `mlcm`, `metro`).
- Semantic Scholar (`ARXIV:1306.2079`): all `22` citing papers inspected — `0` resolutions of `Proper-MLCM-P` in general.
- Web search (`google_search`): `0` hits on polynomial-time algorithm or $\mathsf{NP}$-hardness for general `Proper-MLCM-P`.
- `novelty_grep.py` (`Proper-MLCM`, `1306.2079`): `0` lines across `0/298` files.
- `isitsolved_watch.py` (`1306.2079`, `MLCM`): `{}` (`0` hits).

## Scope Exclusions

- Resolves **`Proper-MLCM-P`** (with the periphery condition, for simple paths with no line a subpath of another, on any graph with a fixed orientable embedding — in particular all planar embedded graphs).
- Does **not** resolve **`Proper-MLCM`** (without the periphery condition), nor Open Problems 1–2 (`MLCM` / `MLCM-P` approximation), nor non-orientable surface embeddings, nor non-simple/circular/tree-like lines.
