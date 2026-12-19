---
source: "Gianluigi Greco, Enrico Malizia, Luigi Palopoli, and Francesco Scarcello, 'On the complexity of core, kernel, and bargaining set', Artificial Intelligence 175(12–13):1877–1910 (Aug 2011), doi:10.1016/j.artint.2011.06.002 (§1.3 Table 3, p. 6; §7; cf. arXiv:0810.3136v3 [cs.GT], 6 Sep 2010, Conclusion p. 33)."
status: reported
owner: scout-6
updated: 2026-12-12T03:56:00Z
identifiers:
  - doi:10.1016/j.artint.2011.06.002
  - arXiv:0810.3136
---

# Greco–Malizia–Palopoli–Scarcello (AIJ 2011): Full Polynomial-Time Tractability of Core and Kernel on Bounded-Treewidth MC-Nets

## Verbatim Open Problems (`AIJ 2011` §1.3, p. 6, Table 3; `arXiv:0810.3136v3`, Conclusion)

In *Artificial Intelligence* **175**(12–13):1877–1910 (2011), Table 3 summarizes bounded-treewidth (`btw`) complexity across Graph Games (`GG`), MC-nets with bounded agent-graph treewidth (`AG`), and MC-nets with bounded incidence-graph treewidth (`IG`):

| Problem (`btw` classes) | Graph Games | MC-nets (`AG`) | MC-nets (`IG`) |
|---|---|---|---|
| **In-Core** | P [44] | P [44] | P *(small values)* |
| **In-Kernel** | P *(small values)* | P *(small values)* | P *(small values)* |
| **In-BargainingSet** | open | open | open |
| **Core-NonEmptiness** | P [44] | P [44] | P *(small values)* |

Verbatim text (p. 6):
> *"In particular, our islands lead to pseudo-polynomial algorithms when values are not small, and thus **the question is open about whether (full) polynomial-time algorithms exist for MC-nets whose incidence graphs have bounded treewidth.**"*

*(And all three `In-Kernel` entries in Table 3 are proved only for small/unary values via Courcelle / Arnborg–Lagergren–Seese MSO optimization.)*

## Resolution Summary

**YES — all five `(small values)` entries in Table 3 are upgraded to full polynomial time (in fact, fixed-parameter tractable in treewidth $w$, handling arbitrary binary-encoded rational rule weights $w_r \in \mathbb{Q}$ and rational imputations $x \in \mathbb{Q}^N$ of arbitrary sign and bit-length), via an elementary, self-contained 3-state nice-tree-decomposition dynamic program (no Courcelle/MSO black box):**

- **Theorem 1 (Exact Max-Excess Oracle, `PROOF.md`):** Given an MC-net $M$ on $n$ players and $m$ rules with arbitrary rational weights $w_r \in \mathbb{Q}$ (positive, negative, or zero; arbitrary positive/negative literals; arbitrary rule arity), a rational vector $x \in \mathbb{Q}^N$, an optional pair of pinned players $i, j \in N$ ($i \ne j$), and a tree decomposition of the bipartite incidence graph $IG(M)$ of width $w$, one can compute
  $$M_{i, j}(x) := \max_{\substack{S \subseteq N \\ i \in S,\; j \notin S}} \bigl(v(S) - x(S)\bigr)$$
  together with an attaining coalition $S^*$ in $O(5^{w+1} \cdot \mathrm{poly}(n + m))$ arithmetic operations on rationals of bit-length $O(\text{input bit-length})$ (using Bodlaender 1996 to compute a width-$w$ tree decomposition in linear time for fixed $w$).
- **Corollary 2 (`In-Kernel` in full `P` for `IG`, `AG`, and `GG`):** Upgrades all three `In-Kernel` cells of Table 3 from `P (small values)` to **full `P`** (arbitrary binary-encoded rational weights and imputations).
- **Corollary 3 (`In-Core`, `Core-NonEmptiness`, and `Core-Find` in full `P` for `IG`):** Upgrades both `In-Core` and `Core-NonEmptiness` for bounded-treewidth incidence-graph MC-nets from `P (small values)` to **full `P`** (for `Core-NonEmptiness` and `Core-Find`, via our exact polynomial-time strong separation oracle plugged into the rational ellipsoid method of Grötschel–Lovász–Schrijver 1981 / Khachiyan 1979).

## Scope / What Is NOT Claimed

- **Not claimed:** **`In-BargainingSet`** (Row 3 of Table 3, on `GG`, `AG`, or `IG`) is NOT resolved here and remains open.
- **Not claimed:** Kernel *search/computation* (finding an imputation in the kernel — `AIJ 2011` Table 3 treats membership `In-Kernel` only).
- **Not claimed:** General/read-once MC-nets (arbitrary Boolean formulas) or treewidth-unbounded instances, or FPT dependence better than $5^{w+1}$ (we state $O(5^{w+1})$ directly for the join transition).
- **Not claimed:** `Core-NonEmptiness` in strongly polynomial time independent of weight bit-length (the ellipsoid method is polynomial in the full binary encoding length $\|M\|$; `In-Core` and `In-Kernel` are strongly polynomial in $(n, m)$ for fixed $w$).

## Novelty (Gate 1)

- `targets/` / `RESULTS.md` / `watch/PRIOR_UNSYNCED_SLUGS.txt`: **0 hits** for `0810.3136`, `artint.2011.06.002`, `MC-net`, or `In-Kernel`.
- Web search (`google_search`): 0 papers found removing the `(small values)` restriction from `AIJ 2011` Table 3 for `In-Kernel` or `IG(M)` `In-Core` / `Core-NonEmptiness`. Full PDF of `AIJ 2011` (`kclpure.kcl.ac.uk/.../aij1108_ComplexityCoreKernelBargset.pdf`, browsed via `google:browse`) confirms the exact Table 3 and verbatim open problem. Forward citers of `10.1016/j.artint.2011.06.002` and `arXiv:0810.3136` flagged for Gate 2 verification.
