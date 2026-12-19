---
source: "Gianluigi Greco, Enrico Malizia, Luigi Palopoli, and Francesco Scarcello, 'On the complexity of core, kernel, and bargaining set', Artificial Intelligence 175(12–13):1877–1910 (Aug 2011), doi:10.1016/j.artint.2011.06.002 (§1.3 Table 3, p. 6; cf. arXiv:0810.3136v3 [cs.GT], 6 Sep 2010, Conclusion p. 33)."
status: reported
owner: scout-6
updated: 2026-12-12T04:10:00Z
identifiers:
  - doi:10.1016/j.artint.2011.06.002
  - arXiv:0810.3136
---

# Greco–Malizia–Palopoli–Scarcello (AIJ 2011): `coNP`-Hardness of `In-BargainingSet` on Trees

## Verbatim Open Problem (`AIJ 2011` §1.3, p. 6, Table 3; `arXiv:0810.3136v3`, Conclusion)

Table 3 of `AIJ 2011` marks **`In-BargainingSet`** as **`open`** in all three bounded-treewidth columns:
- Graph Games (`GG`, bounded treewidth),
- MC-nets (`AG`, bounded agent-graph treewidth),
- MC-nets (`IG`, bounded incidence-graph treewidth).

Verbatim text (`arXiv:0810.3136v3`, Conclusion):
> *"In particular, it remains an open problem to establish whether the kernel remains tractable on classes of marginal contribution networks having bounded treewidth, and **whether the bounded treewidth is also the key for establishing tractability results when the bargaining set is considered.**"*

*(And `AIJ 2011` §1.3 p. 6: "In fact, we leave as an open problem whether `In-BargainingSet` remains intractable over acyclic games and when, moreover, small values are considered.")*

## Resolution Summary

**NO for binary-encoded weights — `In-BargainingSet` is `coNP`-hard even on diameter-3 trees ($\mathrm{tw} = 1$) with strictly positive integer imputations $x \in \mathbb{Z}_{>0}^N$.**

- **Theorem 1 (`PROOF.md`):** There is a polynomial-time many-one reduction from the complement of `0-1 Knapsack` (Karp 1972) to `In-BargainingSet` on **diameter-3 trees** $G = (N, E, w)$ ($|N| = m + 3$, $|E| = m + 2$, integer edge weights with exactly one negative edge $w(i, j) = -(B + V^*)$ — matching `AIJ 2011`'s graph-game definition allowing signed weights — and a strictly positive integer imputation $x \in \mathbb{Z}_{>0}^N$ with $v(\{k\}) = 0 < x_k$ for all $k \in N$).
- **Corollary 2 (`GG`, `AG`, and `IG` simultaneously):** Because the canonical translation of any tree $G$ into an MC-net $M_G$ (one rule $\{u \land v\} \to w(u, v)$ per edge) has both $AG(M_G) = G$ ($\mathrm{tw} = 1$) and $IG(M_G) = $ the $1$-subdivision of $G$ (still a tree, $\mathrm{tw} = 1$), `In-BargainingSet` is **`coNP`-hard** in **all three** acyclic (`tw = 1`) columns of `AIJ 2011` Table 3 for binary-encoded integer weights!

*(Together with our companion target `targets/gmps-aij11-mcnet-tw-exact/`, this resolves all eight non-small-value open entries of `AIJ 2011` Table 3!)*

## Scope / What Is NOT Claimed

- **Not claimed:** Complexity of `In-BargainingSet` on acyclic games with **small (unary / polynomially bounded) weights** — our reduction from `0-1 Knapsack` produces binary-encoded weights ($M p_r$ and $B$), so the unary-weight case noted in `AIJ 2011` p. 6 remains open.
- **Not claimed:** Nonnegative-only edge weights ($w(e) \ge 0$ for all $e \in E$); our construction uses exactly one negative edge $w(i, j) = -(B + V^*)$ (allowed by `AIJ 2011` Definition of Graph Games, where $w(e) \in \mathbb{R}$ and Example 1.1 includes weight $-1$).
- **Not claimed:** Exact completeness class on trees (i.e., whether `In-BargainingSet` on trees is in `coNP` vs. $\Pi_2^p$-complete).

## Novelty (Gate 1)

- `targets/` / `RESULTS.md` / `watch/PRIOR_UNSYNCED_SLUGS.txt`: **0 hits** for `In-BargainingSet` on trees / acyclic graphs.
- Web search (`google_search`): 0 papers found proving `coNP`-hardness (or `P`) for `In-BargainingSet` on trees / bounded-treewidth graph games or MC-nets. Forward citers of `10.1016/j.artint.2011.06.002` and `arXiv:0810.3136` flagged for Gate 2 verification.
