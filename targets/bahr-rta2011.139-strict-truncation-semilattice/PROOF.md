# Complete Semilattices Compatible with Bahr's Strict-Truncation Metric `d_ł`

**Answer: YES.** We prove that for every countable signature `Σ` (where, per Bahr *RTA 2011*, p. 140, every symbol `f ∈ Σ` has a finite arity `ar(f) ∈ ℕ`), there exists a complete semilattice on `G^∞_C(Σ_⊥)` that conservatively extends `(T^∞(Σ_⊥), ≤_⊥)` and satisfies Proposition 5.7 of *RTA 2011* verbatim for the strict-truncation metric `d_ł`.

In fact, we establish **two** such complete semilattices illuminating the exact trade-off between maximality of total graphs and Proposition 5.5:

1. **Theorem 1 (`≤_⊥^2`, Bahr's own §4 order):** `(G^∞_C(Σ_⊥), ≤_⊥^2)` is a complete semilattice, conservatively extends `(T^∞(Σ_⊥), ≤_⊥)`, has maximal elements equal to *exactly* `G^∞_C(Σ)` (for `Σ ≠ ∅`), and satisfies **Proposition 5.7 verbatim** for `d_ł` under *every* isomorphism-invariant fringe-node convention.
2. **Proposition 2 (trade-off for `≤_⊥^2`):** `≤_⊥^2` fails `g ł d ≤_⊥^2 g` (Figure 2b; and fails `g|d ≤_⊥^2 g`, Figure 2a) and fails **Proposition 5.5** (`lim_{d_ł} = lim inf`), witnessed by `g_k = f(n: a, h^k(n))` (`k ≥ 1`).
3. **Theorem 3 (`≤_A`, hybrid strict-truncation/tree order):** `(G^∞_C(Σ_⊥), ≤_A)` is a complete semilattice, conservatively extends `(T^∞(Σ_⊥), ≤_⊥)`, satisfies `g ł d ≤_A g` for all `d ∈ ℕ ∪ {∞}`, satisfies `sim_ł(g, h) = ⊥-depth(g ⊓_A h)` for all `g, h ∈ G^∞_C(Σ)`, and satisfies **both Proposition 5.5 and Proposition 5.7** for `d_ł` (and therefore both directions of Theorem 6.3 for `d_ł`). Its trade-off is that partial non-trees (such as `f(n: ⊥, n: ⊥)`) are also maximal in `≤_A`.

---

## 0. Preliminaries and Notation (Bahr, *RTA 2011*)

Let `Σ` be a countable signature with finite arities `ar: Σ → ℕ`, and let `Σ_⊥ = Σ ⊎ {⊥}` with `ar(⊥) = 0`. For a term graph `g = (N^g, lab^g, suc^g, r^g) ∈ G^∞(Σ_⊥)`:

- `P_g(n) ⊆ ℕ^*` is the set of occurrences (paths from `r^g`) of `n ∈ N^g`, and `P(g) = ⋃_{n ∈ N^g} P_g(n)`.
- `node_g(π)` is the unique node `n` with `π ∈ P_g(n)`, and `g(π) = lab^g(node_g(π))`.
- `π ~_g π'` iff `node_g(π) = node_g(π')`.
- `depth_g(n) = min { |π| : π ∈ P_g(n) }`.
- `g` is a *term tree* iff `|P_g(n)| = 1` for every `n ∈ N^g`; `T^∞(Σ_⊥)` denotes the set of canonical term trees over `Σ_⊥`, and `T^∞(Σ) = T^∞(Σ_⊥) ∩ G^∞_C(Σ)`.
- `G^∞_C(Σ_⊥)` is the class of *canonical* term graphs (`n = P_g(n)` for all `n ∈ N^g`), with canonicalisation map `C: G^∞(Σ_⊥) → G^∞_C(Σ_⊥)` satisfying `C(g) = C(h) ⇔ g ≅ h` (Prop. 3.7).
- **Labelled quotient trees (Def. 3.9, Lem. 3.10):** A triple `(P, l, ~)` with `∅ ≠ P ⊆ ℕ^*`, `l: P → Σ_⊥`, and an equivalence relation `~` on `P` satisfying
  - *(reachability)* `π · i ∈ P ⇒ π ∈ P` and `i < ar(l(π))`,
  - *(congruence)* `π ~ π' ⇒ l(π) = l(π')` and `π · j ~ π' · j` for all `j < ar(l(π))`,
  uniquely determines a canonical term graph `g ∈ G^∞_C(Σ_⊥)` with `(P(g), g(·), ~_g) = (P, l, ~)`.
- **Complete semilattice:** A poset `(A, ≤)` with a least element `⊥`, least upper bounds `⊔ D` for every directed subset `D ⊆ A` (a *cpo*), and greatest lower bounds `⊓ B` for every non-empty subset `B ⊆ A`. By Proposition 4.8 (Kahn & Plotkin), a cpo is a complete semilattice iff every pair `{x, y}` having an upper bound has a least upper bound.
- **Limit inferior:** For a non-empty ordinal-indexed sequence `(g_ι)_{ι<α}` in a complete semilattice, `lim inf_{ι→α} g_ι = ⊔_{β<α} (⊓_{β ≤ ι < α} g_ι)`.
- **Strict truncation `g ł d` (*RTA 2011*, Fig. 2b, §7 p. 153):** For `g ∈ G^∞_C(Σ_⊥)` and `d ∈ ℕ`:
  - If `d = 0`, `g ł 0 = ⊥` (the single canonical `⊥`-node).
  - If `d ≥ 1`, let `M_g^{<d} = {n ∈ N^g : depth_g(n) < d}` be the retained nodes, and let
    `E_cut(g, d) = { (n, i) : n ∈ M_g^{<d}, 0 ≤ i < ar_g(n), suc_i^g(n) ∉ M_g^{<d} }`
    be the cut edges. For each `(n, i) ∈ E_cut(g, d)`, let `n^i` be a fresh distinct node outside `N^g`. Define the pre-canonical graph `g ł_pre d` with node set `M_g^{<d} ⊎ {n^i : (n, i) ∈ E_cut(g, d)}`, root `r^g`, `lab(n) = lab^g(n)` for `n ∈ M_g^{<d}`, `lab(n^i) = ⊥`, and for `n ∈ M_g^{<d}`, `0 ≤ i < ar_g(n)`:
    `suc_i(n) = suc_i^g(n)` if `suc_i^g(n) ∈ M_g^{<d}`, else `n^i`.
    Set `g ł d := C(g ł_pre d) ∈ G^∞_C(Σ_⊥)`, and `g ł ∞ := g`.
  - Under an arbitrary *isomorphism-invariant fringe-node convention* `F`, the cut edges `E_cut(g, d)` are mapped to `⊥`-labelled fringe nodes via an isomorphism-invariant partition of `E_cut(g, d)` that may depend on `M_g^{<d}`, the cut edges, and the labels/identities of their target nodes (all at depth `d`); this yields `g ł_F d`. Examples: fresh unshared per cut edge (Fig. 2b), one shared `⊥`-node for all cut edges, or one `⊥`-node per distinct target node `suc_i^g(n)`.
  - Define `sim_ł(g, h) = max ({d ∈ ℕ : g ł d = h ł d} ∪ {∞ if g = h})` and `d_ł(g, h) = 2^{-sim_ł(g, h)}` (with `2^{-∞} = 0`), and analogously `sim_ł^F`, `d_ł^F`. Note that `lim_{ι→α} g_ι = ḡ` in `d_ł^F` means: for every `d ∈ ℕ`, there exists `β < α` such that for all `β ≤ ι < α`, `g_ι ł_F d = ḡ ł_F d` (equivalently `g_ι ł_F,pre d ≅ ḡ ł_F,pre d`).

> **Note on `Σ = ∅`.** If `Σ = ∅`, then `G^∞_C(Σ) = ∅` and `G^∞_C(Σ_⊥) = {⊥}`, which is trivially a complete semilattice on which Proposition 5.5 and Proposition 5.7 hold vacuously. All arguments below handle `Σ = ∅` as well (we note `Σ ≠ ∅` only for the converse of maximality in Claim 1.2).

> **Note on finite branching.** Because every symbol in `Σ` has finite arity, for every `g ∈ G^∞_C(Σ_⊥)` and every `d ∈ ℕ`, the set `{n ∈ N^g : depth_g(n) ≤ d}` is finite (by induction on `d`: only `r^g` has depth `0`, and each node of depth `k+1` is a successor of one of finitely many nodes of depth `k`, each with finitely many successors). Consequently, `{π ∈ P(g) : |π| ≤ d}` is also finite.

---

## 1. Theorem 1: `(G^∞_C(Σ_⊥), ≤_⊥^2)` is a Complete Semilattice Compatible with `d_ł`

Recall Bahr's definition (*RTA 2011*, §4, p. 146): for `g, h ∈ G^∞_C(Σ_⊥)`, define `g ≤_⊥^2 h` iff there exists a `⊥`-homomorphism `φ: g →_⊥ h` such that

`P_h(φ(n)) = P_g(n)` for all `n ∈ N^g` with `lab^g(n) ≠ ⊥`.

(The exact same condition on `G^∞(Σ_⊥)` is isomorphism-invariant and defines a preorder `≤_⊥^2` on `G^∞(Σ_⊥)/≃`, order-isomorphic to `(G^∞_C(Σ_⊥), ≤_⊥^2)` via `C` as in Remark 3.8 of *RTA 2011*.)

### Claim 1.1 (Quotient-tree characterisation)
For `g, h ∈ G^∞_C(Σ_⊥)`, we have `g ≤_⊥^2 h` iff for all `π ∈ P(g)` (with `π' ∈ P(g)` in (a) and `π' ∈ P(h)` in (b)):
- **(a)** `π ~_g π' ⇒ π ~_h π'`,
- **(b)** `π ~_h π' ⇒ π ~_g π'` whenever `g(π) ∈ Σ`,
- **(c)** `g(π) = h(π)` whenever `g(π) ∈ Σ`.

*(In particular, (a)–(c) imply `P(g) ⊆ P(h)` by Lemma 3.4, and (b) implies `π' ∈ P(g)` whenever `π ∈ P(g)`, `g(π) ∈ Σ`, `π' ∈ P(h)`, and `π ~_h π'`.)*

**Proof.**
*(⇒)* Let `φ: g →_⊥ h` witness `g ≤_⊥^2 h`. By Lemma 3.4, (a) and (c) hold. For (b), suppose `π ∈ P(g)` with `g(π) ∈ Σ`, `π' ∈ P(h)`, and `π ~_h π'`. Let `n = node_g(π)`. Since `lab^g(n) = g(π) ∈ Σ`, we have `lab^g(n) ≠ ⊥`, so `P_h(φ(n)) = P_g(n) = n`. By Lemma 3.2(a), `π ∈ n ⊆ P_h(φ(n))`, so `node_h(π) = φ(n)`. Since `π ~_h π'`, we get `π' ∈ P_h(φ(n)) = P_g(n)`, hence `π ~_g π'`.

*(⇐)* Assume (a)–(c). By Lemma 3.4, (a) and (c) yield a `⊥`-homomorphism `φ: g →_⊥ h`. Let `n ∈ N^g` with `lab^g(n) ≠ ⊥`. By Lemma 3.2(a), `P_g(n) = n ⊆ φ(n) = P_h(φ(n))`. Conversely, let `π' ∈ P_h(φ(n))`. Pick any `π ∈ n` (non-empty by reachability). Then `π, π' ∈ P_h(φ(n))`, so `π ~_h π'`. Since `g(π) = lab^g(n) ∈ Σ` and `π' ∈ P(h)`, condition (b) gives `π ~_g π'`, so `π' ∈ P_g(n)`. Thus `P_h(φ(n)) = P_g(n)`. `□`

### Claim 1.2 (Partial order, conservative extension, maximality)
1. `≤_⊥^2` is a partial order on `G^∞_C(Σ_⊥)`.
2. Restricted to `T^∞(Σ_⊥)`, `≤_⊥^2` coincides with `≤_⊥`.
3. Every `g ∈ G^∞_C(Σ)` is maximal in `(G^∞_C(Σ_⊥), ≤_⊥^2)`. If `Σ ≠ ∅`, then the maximal elements are *exactly* `G^∞_C(Σ)`.

**Proof.**
1. *Reflexivity:* identity map. *Transitivity:* if `φ: g →_⊥ h` and `ψ: h →_⊥ k` witness `g ≤_⊥^2 h ≤_⊥^2 k`, then `ψ ∘ φ: g →_⊥ k` is a `⊥`-homomorphism, and for any `n ∈ N^g` with `lab^g(n) ≠ ⊥`, we have `lab^h(φ(n)) = lab^g(n) ≠ ⊥`, so `P_k(ψ(φ(n))) = P_h(φ(n)) = P_g(n)`. *Antisymmetry:* if `g ≤_⊥^2 h` and `h ≤_⊥^2 g`, then `g ≅_⊥ h` by Prop. 2.6, `g ≅ h` by Cor. 3.6, and `g = h` by Prop. 3.7.
2. For term trees `s, t ∈ T^∞(Σ_⊥)`, `~_s` and `~_t` are equality on `P(s)` and `P(t)`, so (b) holds automatically (`π ~_t π' ⇒ π = π' ⇒ π ~_s π'`), while (a) reduces to `P(s) ⊆ P(t)` and follows from (c) by induction on `|π|` (as in *RTA 2011*, p. 148: `⟨⟩ ∈ P(t)`, and if `π · i ∈ P(s)` then `π ∈ P(t)` by IH and `i < ar(s(π)) = ar(t(π))`, since `ar(s(π)) ≥ 1` implies `s(π) ∈ Σ`), leaving just (c), which characterises `≤_⊥`.
3. Suppose `g ∈ G^∞_C(Σ)` and `g ≤_⊥^2 h`. For every `π ∈ P(g)`, `g(π) ∈ Σ`, so `h(π) = g(π) ∈ Σ` by (c). We verify `P(h) = P(g)` by induction on `|π|`: `⟨⟩ ∈ P(g)`; if `π · i ∈ P(h)`, then `π ∈ P(h) = P(g)` by IH and `i < ar(h(π)) = ar(g(π))`, so `π · i ∈ P(g)`. By (a) and (b), `~_g = ~_h`, and by (c), `g(π) = h(π)` for all `π ∈ P(g) = P(h)`. By Cor. 3.5(ii) and Prop. 3.7, `g = h`. Conversely, assume `Σ ≠ ∅`, pick `f ∈ Σ` with arity `k ≥ 0`, and let `g ∈ G^∞_C(Σ_⊥) \ G^∞_C(Σ)`. Pick `n_0 ∈ N^g` with `lab^g(n_0) = ⊥`. Construct `h` from `g` by changing `lab(n_0)` to `f` and attaching `k` fresh unshared `⊥`-nodes `m_0, ..., m_{k-1} ∉ N^g` as `suc_0(n_0), ..., suc_{k-1}(n_0)`. Because `n_0` had no outgoing edges in `g`, adding edges out of `n_0` to fresh nodes creates no new paths to any node of `N^g`, so `P_h(n) = P_g(n)` for every `n ∈ N^g` (and every `m_i` is reachable from `r^g` via `n_0`). The inclusion `N^g ↪ N^h` is therefore a `≤_⊥^2`-morphism, giving `g ≤_⊥^2 C(h)`, while `C(h) ≠ g` since `C(h)` has strictly fewer `⊥`-nodes at `P_g(n_0)` (its label changed from `⊥` to `f`). `□`

### Claim 1.3 (`(G^∞_C(Σ_⊥), ≤_⊥^2)` is a cpo)
The least element is `⊥`, and every directed subset `G ⊆ G^∞_C(Σ_⊥)` has a least upper bound `ḡ`.

**Proof.**
For any `g ∈ G^∞_C(Σ_⊥)`, the map `r^⊥ ↦ r^g` vacuously satisfies the `≤_⊥^2` condition (no non-`⊥` nodes in `⊥`). Now let `G ⊆ G^∞_C(Σ_⊥)` be directed (in particular, non-empty). Define `(P, l, ~)` by:
- `P := ⋃_{g ∈ G} P(g)`,
- `l(π) := f` if `f ∈ Σ` and `∃ g ∈ G. g(π) = f`, and `l(π) := ⊥` otherwise,
- `~ := ⋃_{g ∈ G} ~_g`.

We check Definition 3.9:
- *Non-emptiness:* `⟨⟩ ∈ P(g) ⊆ P` for any `g ∈ G`.
- *Well-definedness of `l`:* if `g_1(π) = f_1 ∈ Σ` and `g_2(π) = f_2 ∈ Σ`, pick an upper bound `h ∈ G` of `{g_1, g_2}`; by Claim 1.1(c), `f_1 = h(π) = f_2`.
- *Reachability:* if `π · i ∈ P(g)`, then `π ∈ P(g) ⊆ P` and `i < ar(g(π))`. Since `ar(g(π)) ≥ 1`, `g(π) ∈ Σ`, so `l(π) = g(π)` and `i < ar(l(π))`.
- *Equivalence relation:* reflexivity and symmetry are immediate from each `~_g`. For transitivity, if `π_1 ~_{g_1} π_2` and `π_2 ~_{g_2} π_3`, pick an upper bound `h ∈ G` of `{g_1, g_2}`; by Claim 1.1(a), `π_1 ~_h π_2` and `π_2 ~_h π_3`, so `π_1 ~_h π_3`, hence `π_1 ~ π_3`.
- *Congruence:* suppose `π ~_g π'`. If `l(π) = f ∈ Σ`, pick `g' ∈ G` with `g'(π) = f`, and let `h ∈ G` be an upper bound of `{g, g'}`. By (a), `π ~_h π'`, and by (c), `h(π) = g'(π) = f`, hence `h(π') = f`, so `l(π') = f = l(π)`. By symmetry, `l(π) = ⊥ ⇔ l(π') = ⊥`. Moreover, for every `j < ar(l(π)) = ar(f) = ar(h(π))`, we have `suc_j^h(node_h(π)) = suc_j^h(node_h(π'))`, so `π · j ~_h π' · j`, hence `π · j ~ π' · j`.

By Lemma 3.10, `(P, l, ~)` defines a unique canonical term graph `ḡ ∈ G^∞_C(Σ_⊥)`.
- *Upper bound:* let `g ∈ G`. Conditions (a) and (c) of Claim 1.1 hold directly by definition of `~` and `l`. For (b), suppose `π ∈ P(g)` with `g(π) ∈ Σ`, `π' ∈ P`, and `π ~ π'`. Pick `g' ∈ G` with `π ~_{g'} π'`, and let `h ∈ G` be an upper bound of `{g, g'}`. By (a) for `g' ≤_⊥^2 h`, we have `π ~_h π'`, and in particular `π' ∈ P(h)`. By (b) for `g ≤_⊥^2 h` (since `g(π) ∈ Σ`), we obtain `π ~_g π'`. Thus `g ≤_⊥^2 ḡ`.
- *Least upper bound:* let `h ∈ G^∞_C(Σ_⊥)` be any upper bound of `G`. Then `P = ⋃_{g ∈ G} P(g) ⊆ P(h)`. Conditions (a) and (c) for `ḡ ≤_⊥^2 h` hold immediately from `g ≤_⊥^2 h` for all `g ∈ G`. For (b), suppose `π ∈ P` with `l(π) ∈ Σ`, `π' ∈ P(h)`, and `π ~_h π'`. Pick `g ∈ G` with `g(π) = l(π) ∈ Σ`. By (b) for `g ≤_⊥^2 h`, we have `π ~_g π'`, hence `π ~ π'`. Thus `ḡ ≤_⊥^2 h`. `□`

### Claim 1.4 (Compatible pairs have lubs; complete semilattice)
If `{g_1, g_2} ⊆ G^∞_C(Σ_⊥)` has an upper bound in `≤_⊥^2`, then it has a least upper bound in `≤_⊥^2`. Hence `(G^∞_C(Σ_⊥), ≤_⊥^2)` is a complete semilattice.

**Proof.**
We work in the isomorphic quotient category `(G^∞(Σ_⊥)/≃, ≤_⊥^2)` (Remark 3.8). Let `g_1, g_2` have an upper bound `ĝ` with witnessing `≤_⊥^2`-morphisms `φ_j: g_j →_⊥ ĝ` (`j = 1, 2`). Tagging nodes to ensure disjointness, write `g_j = (N^j, lab^j, suc^j, r^j)` with nodes `n^j ∈ N^j` and `M̄ = N^1 ⊎ N^2`. Define a reflexive, symmetric relation `~` on `M̄` by

`n^j ~ m^k  iff  P_{g_j}(n^j) ∩ P_{g_k}(m^k) ≠ ∅`,

and let `~^+` be its transitive closure (an equivalence relation on `M̄`). Define `ḡ = (N̄, lab̄, suc̄, r̄)` (depending *only* on `g_1, g_2`, not on `ĝ`) by:
- `N̄ := M̄ / ~^+`,
- `r̄ := [r^1]_{~^+}` (note `⟨⟩ ∈ P_{g_1}(r^1) ∩ P_{g_2}(r^2)`, so `r^1 ~ r^2` and `r̄ = [r^2]_{~^+}`),
- `lab̄(N) := f` if `f ∈ Σ` and `∃ n^j ∈ N. lab^j(n^j) = f`, else `⊥`,
- `suc̄_i(N) := N'` iff `∃ n^j ∈ N. suc_i^j(n^j) ∈ N'`.

For any upper bound `ĝ` with `≤_⊥^2`-witnesses `φ_j: g_j →_⊥ ĝ` (`j = 1, 2`), we first prove two facts:
- **(1)** `n^j ~^+ m^k ⇒ φ_j(n^j) = φ_k(m^k)` for all `n^j, m^k ∈ M̄`.
  *Proof:* If `n^j ~ m^k`, pick `π ∈ P_{g_j}(n^j) ∩ P_{g_k}(m^k)`. Since `φ_j, φ_k` are `⊥`-homomorphisms, `π ∈ P_{ĝ}(φ_j(n^j)) ∩ P_{ĝ}(φ_k(m^k))`, so `φ_j(n^j) = node_{ĝ}(π) = φ_k(m^k)`. Induction on chain length gives (1).
- **(1')** If `lab^j(n^j), lab^k(m^k) ∈ Σ` and `φ_j(n^j) = φ_k(m^k)`, then `P_{g_j}(n^j) = P_{g_k}(m^k)` (and in particular `n^j ~ m^k`).
  *Proof:* `P_{g_j}(n^j) = P_{ĝ}(φ_j(n^j)) = P_{ĝ}(φ_k(m^k)) = P_{g_k}(m^k) ≠ ∅`.

*Well-definedness of `ḡ`:*
- `lab̄`: if `n^j, m^k ∈ N` satisfy `lab^j(n^j) = f_1 ∈ Σ` and `lab^k(m^k) = f_2 ∈ Σ`, then by (1) `φ_j(n^j) = φ_k(m^k)`, so `f_1 = lab^{ĝ}(φ_j(n^j)) = lab^{ĝ}(φ_k(m^k)) = f_2`.
- `suc̄`: if `lab̄(N) = f ∈ Σ`, some `n^j ∈ N` has `lab^j(n^j) = f`, so `suc_i^j(n^j)` exists for all `0 ≤ i < ar(f)`. Conversely, if `suc_i^j(n^j)` exists, then `lab^j(n^j) ∈ Σ`, so `lab̄(N) = lab^j(n^j)` and `i < ar(lab̄(N))`. For uniqueness, if `n^j, m^k ∈ N` both have `i`-th successors, then `lab^j(n^j), lab^k(m^k) ∈ Σ`; by (1) and (1'), pick `π ∈ P_{g_j}(n^j) ∩ P_{g_k}(m^k)`. Then `π · i ∈ P_{g_j}(suc_i^j(n^j)) ∩ P_{g_k}(suc_i^k(m^k))`, so `suc_i^j(n^j) ~ suc_i^k(m^k)` and `[suc_i^j(n^j)]_{~^+} = [suc_i^k(m^k)]_{~^+}`.
- *Reachability and **(2)** `P_{g_j}(n^j) ⊆ P_{ḡ}([n^j]_{~^+})` for all `n^j ∈ M̄`:* by induction on `|π|`, if `π ∈ P_{g_j}(n^j)`, then `π ∈ P_{ḡ}([n^j]_{~^+})` (base `π = ⟨⟩`: `r̄ = [r^j]_{~^+}`; step `π = π' · i`: `suc̄_i([node_{g_j}(π')]_{~^+}) = [suc_i^j(node_{g_j}(π'))]_{~^+}`). Since every `n^j ∈ N^j` has some occurrence in `g_j`, every `[n^j]_{~^+} ∈ N̄` is reachable from `r̄`. Thus `ḡ ∈ G^∞(Σ_⊥)`.

Next we prove:
- **(3)** For every `N ∈ N̄` with `lab̄(N) ∈ Σ` and every `π ∈ P_{ḡ}(N)`, there exists `p^k ∈ N` with `lab^k(p^k) ∈ Σ` and `π ∈ P_{g_k}(p^k)`.
  *Proof (by induction on `|π|`):*
  - Base `π = ⟨⟩`: `N = r̄`. Since `lab̄(r̄) ∈ Σ`, pick `p^k ∈ r̄` with `lab^k(p^k) ∈ Σ`. By (1), `φ_k(p^k) = φ_1(r^1) = r^{ĝ}`. Hence `P_{g_k}(p^k) = P_{ĝ}(φ_k(p^k)) = P_{ĝ}(r^{ĝ}) ∋ ⟨⟩`.
  - Step `π = π' · i`: let `N' = node_{ḡ}(π')`, so `suc̄_i(N') = N` (hence `lab̄(N') ∈ Σ`) and `π' ∈ P_{ḡ}(N')`. By IH, there exists `m^j ∈ N'` with `lab^j(m^j) ∈ Σ` and `π' ∈ P_{g_j}(m^j)`. Let `o^j = suc_i^j(m^j)`. By definition of `suc̄_i`, we have `o^j ∈ N`, and `π = π' · i ∈ P_{g_j}(o^j)`. Since `lab̄(N) ∈ Σ`, pick any `p^k ∈ N` with `lab^k(p^k) ∈ Σ`. Since `o^j ~^+ p^k`, (1) yields `φ_j(o^j) = φ_k(p^k)`. Therefore
    `π ∈ P_{g_j}(o^j) ⊆ P_{ĝ}(φ_j(o^j)) = P_{ĝ}(φ_k(p^k)) = P_{g_k}(p^k)`.

*Upper bound (`[g_j]_≃ ≤_⊥^2 [ḡ]_≃`, `j = 1, 2`):* Define `ψ_j: N^j → N̄` by `ψ_j(n^j) = [n^j]_{~^+}`. Clearly `ψ_j(r^j) = r̄`, and whenever `lab^j(n^j) ∈ Σ`, `lab̄(ψ_j(n^j)) = lab^j(n^j)` and `ψ_j(suc_i^j(n^j)) = suc̄_i(ψ_j(n^j))`; so `ψ_j: g_j →_⊥ ḡ`. For preservation of `P`, let `n^j ∈ N^j` with `lab^j(n^j) ∈ Σ`. By (2), `P_{g_j}(n^j) ⊆ P_{ḡ}(ψ_j(n^j))`. Conversely, if `π ∈ P_{ḡ}(ψ_j(n^j))`, since `lab̄(ψ_j(n^j)) ∈ Σ`, by (3) there exists `p^k ∈ ψ_j(n^j)` with `lab^k(p^k) ∈ Σ` and `π ∈ P_{g_k}(p^k)`. Since `n^j ~^+ p^k`, (1) and (1') give `P_{g_k}(p^k) = P_{g_j}(n^j)`, so `π ∈ P_{g_j}(n^j)`.

*Least upper bound (`[ḡ]_≃ ≤_⊥^2 [ĝ]_≃` for any upper bound `ĝ`):* Define `ψ: N̄ → N^{ĝ}` by `ψ([n^j]_{~^+}) = φ_j(n^j)`. This is well-defined by (1), satisfies `ψ(r̄) = φ_1(r^1) = r^{ĝ}`, and preserves labels and successors on all `N ∈ N̄` with `lab̄(N) ∈ Σ` (picking any witness `n^j ∈ N` with `lab^j(n^j) ∈ Σ`). Finally, for any `N ∈ N̄` with `lab̄(N) ∈ Σ`, pick `n^j ∈ N` with `lab^j(n^j) ∈ Σ`; using `ψ_j` above, we get `P_{ĝ}(ψ(N)) = P_{ĝ}(φ_j(n^j)) = P_{g_j}(n^j) = P_{ḡ}(ψ_j(n^j)) = P_{ḡ}(N)`.

Hence `C(ḡ)` is the lub of `{g_1, g_2}` in `(G^∞_C(Σ_⊥), ≤_⊥^2)`. By Claim 1.3 and Proposition 4.8 (Kahn & Plotkin), `(G^∞_C(Σ_⊥), ≤_⊥^2)` is a complete semilattice. `□`

### Claim 1.5 (Proposition 5.7 holds verbatim for `d_ł` under *any* fringe-node convention)
Let `(g_ι)_{ι<α}` be a non-empty sequence in `G^∞_C(Σ_⊥)` (for any non-zero ordinal `α`, limit or successor), and let `ḡ = lim inf_{ι→α} g_ι` in `(G^∞_C(Σ_⊥), ≤_⊥^2)`. If `ḡ ∈ G^∞_C(Σ)`, then `lim_{ι→α} g_ι = ḡ` in `d_ł^F` for **every** isomorphism-invariant fringe-node convention `F`.

**Proof.**
Let `h_β := ⊓_{β ≤ ι < α} g_ι` for `β < α`, so `(h_β)_{β<α}` is a `≤_⊥^2`-chain (hence directed) with `ḡ = ⊔_{β<α} h_β ∈ G^∞_C(Σ)`. Fix any `d ∈ ℕ`. If `d = 0`, `g_ι ł_F 0 = ⊥ = ḡ ł_F 0` for all `ι < α`. Assume `d ≥ 1`.

Let `M' := {n ∈ N^{ḡ} : depth_{ḡ}(n) ≤ d}` and `M := {n ∈ N^{ḡ} : depth_{ḡ}(n) < d} ⊆ M'`. Since all arities in `Σ` are finite, `M'` is finite. For each `n ∈ M'`, fix an occurrence `π_n ∈ P_{ḡ}(n)` of length `depth_{ḡ}(n) ≤ d` (taking `π_{r^{ḡ}} = ⟨⟩`). By Claim 1.3, `ḡ(π_n) ∈ Σ` implies there exists `β_n < α` such that `π_n ∈ P(h_{β_n})` and `h_{β_n}(π_n) = ḡ(π_n) ∈ Σ`. Because `M'` is non-empty (it contains `r^{ḡ}`) and finite, `β := max_{n ∈ M'} β_n` satisfies `β < α`.

Fix any `ι` with `β ≤ ι < α`. Since `h_{β_n} ≤_⊥^2 h_β` for all `n ∈ M'`, we have `π_n ∈ P(h_β)` and `h_β(π_n) = ḡ(π_n) ∈ Σ` for every `n ∈ M'`. Moreover, `h_β ≤_⊥^2 g_ι` and `h_β ≤_⊥^2 ḡ`; let `φ_ι: h_β →_⊥ g_ι` and `φ̄: h_β →_⊥ ḡ` witness these inequalities. For each `n ∈ M'`, set `n_β := node_{h_β}(π_n)` (so `lab^{h_β}(n_β) = ḡ(π_n) ∈ Σ` and `φ̄(n_β) = node_{ḡ}(π_n) = n`), and define `ψ_ι: M' → N^{g_ι}` by `ψ_ι(n) := φ_ι(n_β)`.

We verify five properties of `ψ_ι`:
1. *Labels:* for all `n ∈ M'`, `lab^{g_ι}(ψ_ι(n)) = lab^{h_β}(n_β) = lab^{ḡ}(n) ∈ Σ`.
2. *Exact occurrence sets:* for all `n ∈ M'`, since `lab^{h_β}(n_β) ∈ Σ`,
   `P_{g_ι}(ψ_ι(n)) = P_{g_ι}(φ_ι(n_β)) = P_{h_β}(n_β) = P_{ḡ}(φ̄(n_β)) = P_{ḡ}(n)`.
3. *Injectivity and depth preservation:* if `ψ_ι(n) = ψ_ι(n')`, then `P_{ḡ}(n) = P_{g_ι}(ψ_ι(n)) = P_{g_ι}(ψ_ι(n')) = P_{ḡ}(n')`, so `n = n'`. Moreover, `depth_{g_ι}(ψ_ι(n)) = min{|π| : π ∈ P_{g_ι}(ψ_ι(n))} = min{|π| : π ∈ P_{ḡ}(n)} = depth_{ḡ}(n)` for every `n ∈ M'`.
4. *Surjectivity onto `{m ∈ N^{g_ι} : depth_{g_ι}(m) ≤ d}`:* by induction on `k ∈ {0, ..., d}`, every `m ∈ N^{g_ι}` of depth `k` lies in `ψ_ι(M')`.
   - Base `k = 0`: `m = r^{g_ι} = φ_ι(r^{h_β}) = φ_ι((r^{ḡ})_β) = ψ_ι(r^{ḡ}) ∈ ψ_ι(M')`.
   - Step `k + 1 ≤ d`: pick `π · i ∈ P_{g_ι}(m)` of length `k + 1`. Then `m' := node_{g_ι}(π)` has `depth_{g_ι}(m') ≤ k`, so by IH `m' = ψ_ι(n')` for some `n' ∈ M'` with `depth_{ḡ}(n') = depth_{g_ι}(m') ≤ k < d`. Since `π ∈ P_{g_ι}(m') = P_{ḡ}(n')` and `i < ar_{g_ι}(m') = ar_{ḡ}(n')`, the successor `n := suc_i^{ḡ}(n')` satisfies `π · i ∈ P_{ḡ}(n)`, hence `depth_{ḡ}(n) ≤ k + 1 ≤ d`, so `n ∈ M'`. Furthermore, `π · i ∈ P_{ḡ}(n) = P_{g_ι}(ψ_ι(n))`, so `ψ_ι(n) = node_{g_ι}(π · i) = m`.
   Combining (3) and (4), `ψ_ι` is a bijection from `M'` to `{m ∈ N^{g_ι} : depth_{g_ι}(m) ≤ d}`, restricting to a bijection from `M` to `M_{g_ι}^{<d}`.
5. *Root and all edges leaving `M`:* `ψ_ι(r^{ḡ}) = r^{g_ι}`. For every `n' ∈ M` and `0 ≤ i < ar_{ḡ}(n') = ar_{g_ι}(ψ_ι(n'))`, the successor `n := suc_i^{ḡ}(n')` has `depth_{ḡ}(n) ≤ depth_{ḡ}(n') + 1 ≤ d`, so `n ∈ M'`. Picking any `π ∈ P_{ḡ}(n') = P_{g_ι}(ψ_ι(n'))`, we have `π · i ∈ P_{ḡ}(n) = P_{g_ι}(ψ_ι(n))`, so `suc_i^{g_ι}(ψ_ι(n')) = node_{g_ι}(π · i) = ψ_ι(suc_i^{ḡ}(n'))`.

Therefore, `ψ_ι` maps `M` bijectively onto `M_{g_ι}^{<d}`, maps `M'` bijectively onto `{m ∈ N^{g_ι} : depth_{g_ι}(m) ≤ d}`, preserves the root, all labels in `M'`, all edges from `M` (hence distinguishes retained edges from cut edges identically), and preserves all equalities and labels among cut-edge targets in `M' \ M`. Thus `g_ι ł_F,pre d ≅ ḡ ł_F,pre d`, i.e. `g_ι ł_F d = ḡ ł_F d`, for **all** `β ≤ ι < α`. Hence `lim_{ι→α} g_ι = ḡ` in `d_ł^F`. `□`

*(Note: when `α = γ + 1` is a successor ordinal, `h_γ = g_γ = ḡ`, and the proof applies verbatim with `β = γ < α`.)*

---

## 2. Proposition 2: Limitations of `≤_⊥^2` (Truncation Monotonicity and Proposition 5.5 Fail)

Over `Σ = {f/2, h/1, a/0}`:

1. **Failure of `g ł d ≤_⊥^2 g` (and of `g|d ≤_⊥^2 g`):**
   - *Figure 2a (Bahr's Def. 5.2 truncation `g|2`):* `g = (r: h(n), n: h(r))` has `P_g(r) = {⟨⟩, ⟨0,0⟩, ...}`, while `g|2 = (r: h(n), n: h(⊥))` (which cuts the cycle-closing edge `(n, 0)` per Def. 5.2(iii)) has `P_{g|2}(r) = {⟨⟩} ≠ P_g(r)`, so `g|2 ≰_⊥^2 g`. (Note: under *strict* truncation, `r ∈ M_g^{<2}`, so `g ł 2 = g`.)
   - *Figure 2b (strict truncation `g ł 2`):* `g = (r: f(u_3, u_1), u_1: h(u_2), u_2: h(u_3), u_3: h(a))` has `P_g(u_3) = {⟨0⟩, ⟨1,0,0⟩}`, while `g ł 2 = (r: f(u_3, u_1), u_1: h(⊥), u_3: h(⊥))` has `P_{g ł 2}(u_3) = {⟨0⟩} ≠ P_g(u_3)`, so `g ł 2 ≰_⊥^2 g`.

2. **Failure of Proposition 5.5 (`lim_{d_ł} = lim inf_{≤_⊥^2}`):**
   For each integer `k ≥ 1`, define `g_k ∈ G^∞_C(Σ)` with nodes `{r, u_1, ..., u_k, n}` by:
   `lab(r) = f`, `suc(r) = (n, u_1)`; `lab(u_j) = h`, `suc(u_j) = (u_{j+1})` for `1 ≤ j < k`; `lab(u_k) = h`, `suc(u_k) = (n)`; `lab(n) = a`.
   Then `P_{g_k}(r) = {⟨⟩}`, `P_{g_k}(u_j) = {⟨1⟩·⟨0⟩^{j-1}}` (`1 ≤ j ≤ k`), and `P_{g_k}(n) = {⟨0⟩, ⟨1⟩·⟨0⟩^k}`.
   - *Metric limit:* for any `d ≥ 2` and any `k ≥ d`, the nodes of depth `< d` in `g_k` are `{r, n, u_1, ..., u_{d-1}}`, and the sole cut edge is `(u_{d-1}, 0)` (going to `u_d` at depth `d`), so `g_k ł d = f(a, h^{d-1}(⊥))` (and `g_k ł 0 = ⊥`, `g_k ł 1 = f(⊥, ⊥)`). Thus `(g_k)_{k≥1}` is `d_ł`-Cauchy and converges in `d_ł` to the infinite term tree `g^* = f(a, h^ω) ∈ G^∞_C(Σ)`.
   - *Limit inferior in `≤_⊥^2`:* we claim `⊓_{k ≥ m}^{≤_⊥^2} g_k = w_m := f(⊥, h^m(⊥))` for every `m ≥ 1`.
     - Clearly `w_m ≤_⊥^2 g_k` for all `k ≥ m`: every non-`⊥` node of `w_m` (`r`, `u_1, ..., u_m`) has unique occurrence `{⟨⟩}` or `{⟨1⟩·⟨0⟩^{j-1}}`, matching `P_{g_k}(r)` and `P_{g_k}(u_j)` identically (while the two `⊥`-nodes map to `n` and either `u_{m+1}` if `k > m` or `n` if `k = m`).
     - Conversely, let `w ∈ G^∞_C(Σ_⊥)` satisfy `w ≤_⊥^2 g_k` for all `k ≥ m`. First, we cannot have `w(⟨0⟩) ∈ Σ`: otherwise, by Claim 1.1(c), `w(⟨0⟩) = a`; by Claim 1.1(b) applied to `w ≤_⊥^2 g_k` with `⟨0⟩ ~_{g_k} ⟨1⟩·⟨0⟩^k`, we get `⟨1⟩·⟨0⟩^k ∈ P(w)` and `w(⟨1⟩·⟨0⟩^k) = g_k(⟨1⟩·⟨0⟩^k) = a` for all `k ≥ m`. Taking `k = m` gives `w(⟨1⟩·⟨0⟩^m) = a` (arity `0`), contradicting `⟨1⟩·⟨0⟩^{m+1} ∈ P(w)` (which requires `ar(w(⟨1⟩·⟨0⟩^m)) ≥ 1`). Hence `w(⟨0⟩) = ⊥` (or `w(⟨⟩) = ⊥`, giving `w = ⊥ ≤_⊥^2 w_m` immediately). Next, `g_m(⟨1⟩·⟨0⟩^m) = a ≠ h = g_{m+1}(⟨1⟩·⟨0⟩^m)`, so `⟨1⟩·⟨0⟩^m` cannot carry a `Σ`-label in `w`. Moreover, `g_{m+1}(⟨0⟩) = a ≠ h = g_{m+1}(⟨1⟩·⟨0⟩^m)` implies `⟨0⟩ ≁_{g_{m+1}} ⟨1⟩·⟨0⟩^m`, so the two `⊥`-nodes cannot be shared either (ruling out `f(x: ⊥, h^m(x: ⊥))`). On the remaining prefix `{⟨⟩, ⟨1⟩, ⟨1,0⟩, ..., ⟨1,0^{m-1}⟩}`, all nodes in `g_m` are distinct and agree with `w_m`, so `~_w` is equality on `P(w)` and `w ≤_⊥^2 w_m`.
   - Therefore `lim inf_{k→ω}^{≤_⊥^2} g_k = ⊔_{m≥1}^{≤_⊥^2} f(⊥, h^m(⊥)) = f(⊥, h^ω) ≠ f(a, h^ω) = lim_{k→ω}^{d_ł} g_k`. `□`

*(Remark: in `≤_A` below, `d_{tree}(g_k) = k` and `t_{g_k} = f(a, h^{k-1}(⊥))` for `k ≥ 2` [with `t_{g_1} = f(⊥, ⊥)`], so `lim inf_{k→ω}^{≤_A} g_k = f(a, h^ω) = lim_{k→ω}^{d_ł} g_k`!)*

---

## 3. Theorem 3: The Hybrid Order `(G^∞_C(Σ_⊥), ≤_A)` Satisfies Both Propositions 5.5 and 5.7

Throughout this section, `g ł d` denotes the Fig. 2b strict truncation with **fresh unshared** `⊥`-labelled fringe nodes (canonicalised in `G^∞_C(Σ_⊥)`), and `g ł ∞ := g`.

### Lemma 3.1 (Properties of strict truncation `g ł d`)
For all `g, h ∈ G^∞_C(Σ_⊥)` and `d, d_1, d_2 ∈ ℕ ∪ {∞}`:
1. *(Functoriality / idempotence)* `(g ł d_1) ł d_2 = g ł min(d_1, d_2)`.
2. *(Determination by truncations)* If `g ł d = h ł d` for all `d ∈ ℕ`, then `g = h`.
3. *(Tree cutoff)* If `g ∈ T^∞(Σ_⊥)`, then `g ł d ∈ T^∞(Σ_⊥)` for all `d ∈ ℕ ∪ {∞}`. If `g ∉ T^∞(Σ_⊥)`, then `{d ∈ ℕ : g ł d ∈ T^∞(Σ_⊥)} = {0, 1, ..., d_{tree}(g)}` for a unique finite `d_{tree}(g) ∈ ℕ`.
4. *(Invariance under non-tree truncation)* Set `t_g := g` if `g ∈ T^∞(Σ_⊥)`, and `t_g := g ł d_{tree}(g)` if `g ∉ T^∞(Σ_⊥)`. If `g ∉ T^∞(Σ_⊥)` and `g = h ł d`, then `h ∉ T^∞(Σ_⊥)`, `d_{tree}(g) = d_{tree}(h)`, and `t_g = t_h`.
5. *(Fringe depth for total graphs)* If `g ∈ G^∞_C(Σ)` and `d ∈ ℕ`, then either `g ł d = g` (no `⊥`-nodes), or `⊥-depth(g ł d) = d` (and every `⊥`-node is a fresh unshared fringe node of depth `d`).

**Proof.**
1. If `d_1 = 0` or `d_2 = 0`, both sides equal `⊥`. If `d_1 = ∞` or `d_2 = ∞`, trivial. Assume `1 ≤ d_1, d_2 < ∞` and set `k := g ł_pre d_1`. For every retained node `n ∈ M_g^{<d_1}`, any path in `k` from `r^g` to `n` avoids fringe nodes (arity `0`), hence is a path in `g`; conversely, any shortest path in `g` to `n` has length `depth_g(n) < d_1`, so all its prefixes stay in `M_g^{<d_1}`, hence it is a path in `k`. Thus `depth_k(n) = depth_g(n)` for all `n ∈ M_g^{<d_1}`. Every fringe node `m^i` of `k` has unique parent `m ∈ M_g^{<d_1}` with `depth_g(suc_i^g(m)) ≥ d_1`, so `depth_g(m) = d_1 - 1` and `depth_k(m^i) = d_1` (and `m^i` has arity `0`).
   - If `d_2 ≤ d_1`, then `M_k^{<d_2} = M_g^{<d_2}`, and for `n ∈ M_g^{<d_2}`, `suc_i^k(n) ∈ M_k^{<d_2} ⇔ suc_i^g(n) ∈ M_g^{<d_2}` (with equal values); replacing remaining edges by fresh unshared `⊥`-nodes yields `k ł_pre d_2 ≅ g ł_pre d_2`, hence `(g ł d_1) ł d_2 = g ł d_2`.
   - If `d_2 > d_1`, then `M_k^{<d_2}` contains all of `M_g^{<d_1}` and all fringe nodes `m^i` (since `depth_k(m^i) = d_1 < d_2`), and `k` has no edges leaving `M_k^{<d_2}`, so `k ł_pre d_2 = k`, hence `(g ł d_1) ł d_2 = g ł d_1`.
2. For any `π ∈ ℕ^*`, set `d := |π| + 1`. In `g ł d`, every node reachable by a path of length `≤ |π|` lies in `M_g^{<d}` (so is not a fringe node), hence `π ∈ P(g) ⇔ π ∈ P(g ł d)` and (when present) `g(π) = (g ł d)(π)`. Similarly, for any `π, π' ∈ P(g)`, set `d := max(|π|, |π'|) + 1`: then `π ~_g π' ⇔ π ~_{g ł d} π'`. By Cor. 3.5(ii) and Prop. 3.7, `g = h`.
3. If `g ∈ T^∞(Σ_⊥)`, each node `n ∈ M_g^{<d}` has a single occurrence `π_n`, so each fresh fringe node `n^i` has the single occurrence `π_n · i`; thus `g ł d ∈ T^∞(Σ_⊥)`. If `g ∉ T^∞(Σ_⊥)`, pick `n ∈ N^g` with distinct `π_1 ≠ π_2 ∈ P_g(n)`, and let `D := max(|π_1|, |π_2|) + 1`. Every prefix of `π_1, π_2` has length `< D` and thus hits `M_g^{<D}`, so `π_1, π_2 ∈ P_{g ł D}(n)` and `g ł D ∉ T^∞(Σ_⊥)`. Moreover, if `d_1 ≤ d_2` and `g ł d_2 ∈ T^∞(Σ_⊥)`, then `g ł d_1 = (g ł d_2) ł d_1 ∈ T^∞(Σ_⊥)`. Since `g ł 0 = ⊥ ∈ T^∞(Σ_⊥)`, the set `{d ∈ ℕ : g ł d ∈ T^∞(Σ_⊥)}` is `{0, ..., d_{tree}(g)}` with `0 ≤ d_{tree}(g) < D`.
4. By (3), `h ∉ T^∞(Σ_⊥)`. Let `d_0 := d_{tree}(h)`. Since `h ł d = g ∉ T^∞(Σ_⊥)`, we have `d > d_0`. By (1), for `e ≤ d_0`, `g ł e = h ł e ∈ T^∞(Σ_⊥)`, while `g ł (d_0 + 1) = h ł (d_0 + 1) ∉ T^∞(Σ_⊥)`. Thus `d_{tree}(g) = d_0` and `t_g = g ł d_0 = h ł d_0 = t_h`.
5. For `d = 0`, `g ł 0 = ⊥` has `⊥-depth = 0 = d` (and `g ≠ ⊥` since `g ∈ G^∞_C(Σ)`). For `d ≥ 1`, all nodes of `M_g^{<d}` have labels in `Σ`, so any `⊥`-node in `g ł_pre d` is a fresh unshared fringe node `m^i`, which has `depth(m^i) = d` as shown in (1). If no fringe node exists, `E_cut(g, d) = ∅`, so by reachability `M_g^{<d} = N^g` and `g ł d = g`; otherwise `⊥-depth(g ł d) = d`. `□`

### Definition (`≤_A`)
For `g, h ∈ G^∞_C(Σ_⊥)`, define `g ≤_A h` iff:
- if `g ∈ T^∞(Σ_⊥)`: `g ≤_⊥ t_h`;
- if `g ∉ T^∞(Σ_⊥)`: `h ∉ T^∞(Σ_⊥)` and there exists `d ∈ ℕ ∪ {∞}` such that `g = h ł d`.

### Lemma 3.2 (Complete semilattice, conservative extension, truncation monotonicity, glb formula)
1. `≤_A` is a partial order on `G^∞_C(Σ_⊥)` with least element `⊥`.
2. Restricted to `T^∞(Σ_⊥)`, `≤_A` coincides with `≤_⊥`.
3. For all `g ∈ G^∞_C(Σ_⊥)` and `d ∈ ℕ ∪ {∞}`, `g ł d ≤_A g`.
4. `(G^∞_C(Σ_⊥), ≤_A)` is a complete semilattice.
5. For any `g, h ∈ G^∞_C(Σ_⊥)`:
   - if `g ∈ T^∞(Σ_⊥)` or `h ∈ T^∞(Σ_⊥)`, then `g ⊓_A h = t_g ⊓_⊥ t_h`;
   - if `g = h`, then `g ⊓_A h = g`;
   - if `g, h ∉ T^∞(Σ_⊥)` and `g ≠ h`, let `d^* := max {d ∈ ℕ : g ł d = h ł d} ∈ ℕ` (finite by Lemma 3.1(2)); then `g ⊓_A h = g ł d^*` if `d^* > d_{tree}(g)`, and `g ⊓_A h = t_g ⊓_⊥ t_h` if `d^* ≤ d_{tree}(g)`.

**Proof.**
1. *Least element:* `⊥ ∈ T^∞(Σ_⊥)` and `⊥ ≤_⊥ t_h` for all `h`. *Reflexivity:* `t_g = g` for trees; `g = g ł ∞` for non-trees. *Antisymmetry:* if `g ≤_A h ≤_A g`, then either both are trees (so `g ≤_⊥ h ≤_⊥ g ⇒ g = h`), or both are non-trees with `g = h ł d_1` and `h = g ł d_2`. If `d_1 ≤ d_2`, Lemma 3.1(1) gives `h = (h ł d_1) ł d_2 = h ł d_1 = g`; if `d_2 ≤ d_1`, `g = (g ł d_2) ł d_1 = g ł d_2 = h`. *Transitivity:* suppose `g ≤_A h ≤_A k`. If `g, h` are trees, `g ≤_⊥ h ≤_⊥ t_k ⇒ g ≤_A k`. If `g` is a tree and `h` is a non-tree, then `k` is a non-tree and `h = k ł d`, so `t_h = t_k` by Lemma 3.1(4), giving `g ≤_⊥ t_k ⇒ g ≤_A k`. If `g, h` are non-trees, then `k` is a non-tree, `g = h ł d_1`, `h = k ł d_2`, so `g = k ł min(d_1, d_2)` by Lemma 3.1(1), giving `g ≤_A k`.
2. For `s, t ∈ T^∞(Σ_⊥)`, `t_t = t`, so `s ≤_A t ⇔ s ≤_⊥ t`.
3. If `g ł d ∉ T^∞(Σ_⊥)`, then `g ∉ T^∞(Σ_⊥)` by Lemma 3.1(3), so `g ł d ≤_A g` directly. If `g ł d ∈ T^∞(Σ_⊥)` and `g ∈ T^∞(Σ_⊥)`, then `g ł d ≤_⊥ g = t_g`. If `g ł d ∈ T^∞(Σ_⊥)` and `g ∉ T^∞(Σ_⊥)`, then `d ≤ d_{tree}(g)`, so by Lemma 3.1(1), `g ł d = (g ł d_{tree}(g)) ł d = t_g ł d ≤_⊥ t_g`, hence `g ł d ≤_A g`.
4. *Cpo (directed lubs):* Let `D ⊆ G^∞_C(Σ_⊥)` be directed.
   - *Case 1 (`D ⊆ T^∞(Σ_⊥)`):* Since `(T^∞(Σ_⊥), ≤_⊥)` is a complete semilattice, `t^* := ⊔_⊥ D ∈ T^∞(Σ_⊥)` exists. Any upper bound `u` of `D` in `≤_A` satisfies `s ≤_⊥ t_u` for all `s ∈ D`, so `t^* ≤_⊥ t_u`, hence `t^* ≤_A u`. Thus `⊔_A D = t^*`.
   - *Case 2 (`D` contains some non-tree `g_0`):* Set `D' := D \ T^∞(Σ_⊥)`. For every `x ∈ D`, an upper bound `y ∈ D` of `{x, g_0}` is a non-tree (hence in `D'`), so `D'` is cofinal in `D` and has the same upper bounds. Moreover, `D'` is a chain: for any `g_1, g_2 ∈ D'`, pick an upper bound `h ∈ D'`, write `g_1 = h ł d_1`, `g_2 = h ł d_2`; assuming w.l.o.g. `d_1 ≤ d_2`, Lemma 3.1(1) gives `g_1 = (h ł d_2) ł d_1 = g_2 ł d_1 ≤_A g_2`.
     - If `D'` has a maximum element `g^*`, then `⊔_A D = ⊔_A D' = g^*`.
     - Suppose `D'` has no maximum element. Then for every `g ∈ D'`, there exists `h ∈ D'` with `g <_A h`, so `g = h ł d` for some `d ∈ ℕ` with `g ≠ h`; by Lemma 3.1(1), `g ł d = g`. Thus `δ(g) := min {d ∈ ℕ : g ł d = g} ∈ ℕ` is well-defined for all `g ∈ D'`. If `g <_A h` in `D'` with `g = h ł d` (`d ∈ ℕ`), then `δ(g) ≤ d < δ(h)` (if `δ(h) ≤ d`, then `g = h ł d = (h ł δ(h)) ł d = h ł δ(h) = h`, contradiction). Hence `{δ(g) : g ∈ D'}` is unbounded in `ℕ`. Moreover, if `g, h ∈ D'` have `δ(g) ≤ δ(h)`, then `g ≤_A h` (since `D'` is a chain and `<_A` strictly increases `δ`), and writing `g = h ł d` with `d ≥ δ(g)` gives `h ł δ(g) = (h ł d) ł δ(g) = g ł δ(g) = g`.
       For each `d ∈ ℕ`, pick any `h ∈ D'` with `δ(h) > d` and set `k_d := h ł d`. This is independent of `h` (if `h_1, h_2 ∈ D'` satisfy `δ(h_1), δ(h_2) > d`, w.l.o.g. `h_1 ≤_A h_2`, so `h_1 = h_2 ł d'` with `d' ≥ δ(h_1) > d`, and `h_1 ł d = (h_2 ł d') ł d = h_2 ł d`), and satisfies `k_{d_2} ł d_1 = k_{d_1}` whenever `d_1 ≤ d_2`.
       Define a labelled quotient tree `(P, l, ~)` by:
       - `P := {π ∈ ℕ^* : π ∈ P(k_{|π|+1})}`,
       - `l(π) := k_{|π|+1}(π)`,
       - `π ~ π'` iff `π ~_{k_d} π'` where `d := max(|π|, |π'|) + 1`.
       First observe that for all `d > |π|`, we have `π ∈ P(k_d) ⇔ π ∈ P` and `k_d(π) = l(π)` (by induction on `|π|`, since `k_{|π|+1} = k_d ł (|π|+1)` preserves all nodes reachable by paths of length `≤ |π|`, and preserves labels of all nodes at depth `≤ |π|`). Likewise, for all `d' > max(|π|, |π'|)`, we have `π ~_{k_{d'}} π' ⇔ π ~_{k_d} π'` (since `k_d = k_{d'} ł d` retains all nodes of depth `< d`, including `node(π)` and `node(π')`). Hence:
       - `⟨⟩ ∈ P(k_1)`, so `P ≠ ∅`.
       - *Reachability:* if `π · i ∈ P`, then `π · i ∈ P(k_{|π|+2})`, so `π ∈ P(k_{|π|+2})` and `i < ar(k_{|π|+2}(π))`; since `|π|+2 > |π|`, we get `π ∈ P` and `i < ar(l(π))`.
       - *Equivalence:* reflexivity and symmetry are immediate; for transitivity, if `π_1 ~ π_2 ~ π_3`, pick `d := max(|π_1|, |π_2|, |π_3|) + 1` to get `π_1 ~_{k_d} π_2 ~_{k_d} π_3`, hence `π_1 ~ π_3`.
       - *Congruence:* if `π ~ π'`, with `d = max(|π|, |π'|) + 1` we have `l(π) = k_d(π) = k_d(π') = l(π')`; for `j < ar(l(π))`, taking `d' = d + 1 > max(|π·j|, |π'·j|)` gives `π ~_{k_{d'}} π'`, hence `π·j ~_{k_{d'}} π'·j`, so `π·j ~ π'·j`.
       Let `g^* ∈ G^∞_C(Σ_⊥)` be the canonical term graph of `(P, l, ~)` (Lemma 3.10). We show `g^* ł d = k_d` for every `d ∈ ℕ`:
       - For `d = 0`, both equal `⊥`.
       - For `d ≥ 1`, for each `n ∈ M_{g^*}^{<d}`, pick a shortest occurrence `π ∈ P_{g^*}(n)` (`|π| < d`); then `π ∈ P(k_d)` and define `θ(n) := node_{k_d}(π) ∈ M_{k_d}^{<d}`. Because `π_1 ~ π_2 ⇔ π_1 ~_{k_d} π_2` whenever `|π_1|, |π_2| < d`, `θ` is well-defined and injective. For any `m ∈ M_{k_d}^{<d}`, picking a shortest `π ∈ P_{k_d}(m)` (`|π| < d`) gives `π ∈ P`, `n := node_{g^*}(π) ∈ M_{g^*}^{<d}`, and `θ(n) = m`, so `θ` is surjective. Clearly `θ(r^{g^*}) = r^{k_d}` and `lab^{g^*}(n) = l(π) = k_d(π) = lab^{k_d}(θ(n))`. For `n ∈ M_{g^*}^{<d}` (shortest `π`, `|π| < d`) and `0 ≤ i < ar_{g^*}(n)`:
         - If `n' := suc_i^{g^*}(n) ∈ M_{g^*}^{<d}`, pick shortest `ρ ∈ P_{g^*}(n')` (`|ρ| < d`). Then `ρ ~ π·i`, so with `d' = d + 1 > max(|ρ|, |π·i|)`, `ρ ~_{k_{d'}} π·i`. Since `k_d = k_{d'} ł d` and `node_{k_{d'}}(ρ)` has depth `≤ |ρ| < d`, `node_{k_{d'}}(π·i) ∈ M_{k_{d'}}^{<d}`, so `suc_i^{k_d}(θ(n)) = node_{k_d}(π·i) = node_{k_d}(ρ) = θ(n') ∈ M_{k_d}^{<d}`.
         - Conversely, if `m' := suc_i^{k_d}(θ(n)) ∈ M_{k_d}^{<d}`, pick shortest `ρ ∈ P_{k_d}(m')` (`|ρ| < d`). Since `k_d = k_{d+1} ł d` and `m' ∈ M_{k_d}^{<d}`, we have `ρ ~_{k_{d+1}} π·i`, hence `ρ ~ π·i`. Thus `n' := node_{g^*}(π·i) = node_{g^*}(ρ)` has `depth_{g^*}(n') ≤ |ρ| < d`, so `n' ∈ M_{g^*}^{<d}` and `θ(n') = m'`.
         Since both `g^* ł d` and `k_d` (note `k_d = k_{d+1} ł d`!) place fresh unshared `⊥`-labelled fringe nodes on all cut edges, `g^* ł d = k_d`.
       Now `g_0 = k_{δ(g_0)} = g^* ł δ(g_0)` is a non-tree, so `g^* ∉ T^∞(Σ_⊥)` (Lemma 3.1(3)), and every `g ∈ D'` satisfies `g = k_{δ(g)} = g^* ł δ(g) ≤_A g^*`. Finally, let `u` be any upper bound of `D'`. Then `u ∉ T^∞(Σ_⊥)`, and every `g ∈ D'` satisfies `g = u ł d_g` with `d_g ∈ ℕ` (if `d_g = ∞`, then `u = g ∈ D'`, impossible since `D'` has no maximum). For every `d ∈ ℕ`, pick `g ∈ D'` with `d < δ(g) ≤ d_g`; then `u ł d = (u ł d_g) ł d = g ł d = k_d = g^* ł d`. By Lemma 3.1(2), `u = g^*`. Hence `⊔_A D = ⊔_A D' = g^*`.
   - *Compatible pairs have lubs:* Let `u` be an upper bound of `{g_1, g_2}` in `≤_A`.
     - If both `g_1, g_2 ∈ T^∞(Σ_⊥)`, then `g_1, g_2 ≤_⊥ t_u`, so `g_1 ⊔_⊥ g_2 ∈ T^∞(Σ_⊥)` exists; for any upper bound `v` in `≤_A`, `g_1, g_2 ≤_⊥ t_v ⇒ g_1 ⊔_⊥ g_2 ≤_⊥ t_v ⇒ g_1 ⊔_⊥ g_2 ≤_A v`.
     - If both `g_1, g_2 ∉ T^∞(Σ_⊥)`, then `u ∉ T^∞(Σ_⊥)`, `g_1 = u ł d_1`, `g_2 = u ł d_2`; w.l.o.g. `d_1 ≤ d_2`, so `g_1 = g_2 ł d_1 ≤_A g_2`, hence `g_1 ⊔_A g_2 = g_2`.
     - If `g_1 ∈ T^∞(Σ_⊥)` and `g_2 ∉ T^∞(Σ_⊥)`, then `u ∉ T^∞(Σ_⊥)` and `g_2 = u ł d_2`, so `t_{g_2} = t_u` (Lemma 3.1(4)); thus `g_1 ≤_⊥ t_u = t_{g_2}`, giving `g_1 ≤_A g_2`, hence `g_1 ⊔_A g_2 = g_2`.
   By Proposition 4.8, `(G^∞_C(Σ_⊥), ≤_A)` is a complete semilattice.
5. If `g` or `h` is a tree, every lower bound `w` is a tree with `w ≤_⊥ t_g` and `w ≤_⊥ t_h`, so `g ⊓_A h = t_g ⊓_⊥ t_h`. If `g = h`, trivial. Assume `g, h ∉ T^∞(Σ_⊥)`, `g ≠ h`, and `d^* := max {d ∈ ℕ : g ł d = h ł d} ∈ ℕ`.
   - If `d^* > d_{tree}(g)`, then `g ł d^* = h ł d^*` is a non-tree common lower bound of `g` and `h`. For any lower bound `w`: if `w` is a tree, `w ≤_⊥ t_g = t_{g ł d^*}`, so `w ≤_A g ł d^*`; if `w` is a non-tree, `w = g ł d_1 = h ł d_2` for `d_1, d_2 ∈ ℕ ∪ {∞}`. If `d_1 = ∞`, then `w = g = h ł d_2` with `d_2 ∈ ℕ` (since `g ≠ h`); then `g ł d_2 = g = h ł d_2`, so `d_2 ≤ d^*` and `w = g = g ł d_2 = (g ł d^*) ł d_2 ≤_A g ł d^*` (similarly if `d_2 = ∞`). If both `d_1, d_2 ∈ ℕ`, let `d := min(d_1, d_2)`; then `g ł d = w ł d = h ł d`, so `d ≤ d^*`, and `w = w ł d = g ł d = (g ł d^*) ł d ≤_A g ł d^*`. Thus `g ⊓_A h = g ł d^*`.
   - If `d^* ≤ d_{tree}(g)`, no non-tree `w` can be a common lower bound: if `w = g ł d_1 = h ł d_2` were a non-tree, then if `d_1 = ∞`, `g = h ł d_2` (`d_2 ∈ ℕ`) gives `g ł d_2 = h ł d_2` so `d_2 ≤ d^* ≤ d_{tree}(g)`, contradicting that `g = h ł d_2` is a non-tree (similarly if `d_2 = ∞`, since `g ł d^* = h ł d^*` is a tree implies `d^* ≤ d_{tree}(h)`). If both `d_1, d_2 ∈ ℕ`, `d := min(d_1, d_2)` gives `g ł d = h ł d`, so `d ≤ d^* ≤ d_{tree}(g)`, making `w = w ł d = g ł d` a tree, contradiction. Hence every lower bound is a tree, and `g ⊓_A h = t_g ⊓_⊥ t_h`. `□`

### Lemma 3.3 (Metric compatibility: `sim_ł(g, h) = ⊥-depth(g ⊓_A h)`)
For all `g, h ∈ G^∞_C(Σ)`, we have `sim_ł(g, h) = ⊥-depth(g ⊓_A h)`.

**Proof.**
If `g = h`, both sides are `∞`. Assume `g ≠ h`, and let `d^* := sim_ł(g, h) = max {d ∈ ℕ : g ł d = h ł d} < ∞`.
- *Case 1 (`g ⊓_A h = g ł d^*`, a non-tree with `d^* > d_{tree}(g)`):* Since `g ≠ h`, we cannot have `g ł d^* = g` (otherwise `h ł d^* = g`, so `h ≠ h ł d^*` and `h ł d^*` has a `⊥`-node by Lemma 3.1(5), contradicting `g ∈ G^∞_C(Σ)`). By Lemma 3.1(5), `⊥-depth(g ⊓_A h) = ⊥-depth(g ł d^*) = d^*`.
- *Case 2 (`g ⊓_A h = t_g ⊓_⊥ t_h`, a tree):* Since `g` and `h` are total, if `g ∉ T^∞(Σ)` then `g ≠ t_g`, so by Lemma 3.1(5), `⊥-depth(t_g) = d_{tree}(g)` (and similarly `⊥-depth(t_h) = d_{tree}(h)` if `h ∉ T^∞(Σ)`). Also, `g ł d^* = h ł d^*` is a tree in Case 2 (if both are non-trees, `d^* ≤ d_{tree}(g)`; if one is a tree, its truncation is a tree), so `d^* ≤ d_{tree}(g)` whenever `g ∉ T^∞(Σ)`, and `d^* ≤ d_{tree}(h)` whenever `h ∉ T^∞(Σ)`.
  - *(Lower bound `≥ d^*`):* By Lemma 3.1(1), `g ł d^* = t_g ł d^* ≤_⊥ t_g` and `h ł d^* = t_h ł d^* ≤_⊥ t_h`. Since `g ł d^* = h ł d^*`, we get `g ł d^* ≤_⊥ t_g ⊓_⊥ t_h`, hence `⊥-depth(t_g ⊓_⊥ t_h) ≥ ⊥-depth(g ł d^*) ≥ d^*`.
  - *(Upper bound `≤ d^*`):* Suppose for contradiction that `⊥-depth(t_g ⊓_⊥ t_h) ≥ d^* + 1`. Then `⊥-depth(t_g) ≥ d^* + 1` and `⊥-depth(t_h) ≥ d^* + 1`, so `d_{tree}(g) ≥ d^* + 1` (if `g ∉ T^∞(Σ)`) and `d_{tree}(h) ≥ d^* + 1` (if `h ∉ T^∞(Σ)`). Moreover, `t_g` and `t_h` agree with `Σ`-labels on all positions of length `≤ d^*`, so `t_g ł (d^* + 1) = t_h ł (d^* + 1)`. By Lemma 3.1(1), `g ł (d^* + 1) = t_g ł (d^* + 1) = t_h ł (d^* + 1) = h ł (d^* + 1)`, contradicting maximality of `d^*`. `□`

### Lemma 3.4 (Total truncation rigidity)
For every `g ∈ G^∞_C(Σ)`, `h ∈ G^∞_C(Σ_⊥)`, and `d ∈ ℕ`, if `g ł d ≤_A h`, then `h ł d = g ł d`.

**Proof.**
If `d = 0`, both sides equal `⊥`. Suppose `g ł d = g` (so `g` is finite and has no `⊥`-nodes). If `g ∉ T^∞(Σ)`, then `h ∉ T^∞(Σ)` and `g = h ł e`; since `g` has no `⊥`-nodes, `h ł e` has no cut edges, so `h = g` and `h ł d = g = g ł d`. If `g ∈ T^∞(Σ)`, then `g ≤_⊥ t_h`; since `g` has no `⊥`-nodes, `t_h = g`; if `h` were a non-tree, then either `d_{tree}(h) = 0` (so `t_h = h ł 0 = ⊥` is a `⊥`-node) or `d_{tree}(h) ≥ 1` (so `t_h = h ł d_{tree}(h) ≠ h` has at least one cut edge and hence a `⊥`-node), contradiction; thus `h = t_h = g` and `h ł d = g = g ł d`.

Now assume `g ł d ≠ g` (so `d ≥ 1`). By Lemma 3.1(5), `⊥-depth(g ł d) = d`, and all nodes at depth `< d` have labels in `Σ`.
- If `g ł d ∉ T^∞(Σ_⊥)`, then `h ∉ T^∞(Σ_⊥)` and `g ł d = h ł e` for some `e ∈ ℕ ∪ {∞}`. Since `g ł d` has a node of depth `d` and every node of `h ł e` has depth `≤ e`, we have `e ≥ d`. By Lemma 3.1(1), `h ł d = (h ł e) ł d = (g ł d) ł d = g ł d`.
- If `g ł d ∈ T^∞(Σ_⊥)`, then `g ł d ≤_⊥ t_h`. Because every node of `g ł d` at depth `< d` has a `Σ`-label, `t_h` agrees with `g ł d` on all positions of length `< d` (and has no other positions of length `< d`), so `t_h ł d = g ł d` and `⊥-depth(t_h) ≥ d`. If `h ∈ T^∞(Σ_⊥)`, then `h = t_h` and `h ł d = g ł d`. If `h ∉ T^∞(Σ_⊥)`, then `d_{tree}(h) ≥ 1` (if `d_{tree}(h) = 0`, then `t_h = h ł 0 = ⊥` would have `⊥-depth(t_h) = 0`, contradicting `⊥-depth(t_h) ≥ d ≥ 1`), so `t_h = h ł d_{tree}(h) ≠ h` has at least one fringe `⊥`-node at depth `d_{tree}(h)`, giving `d_{tree}(h) ≥ ⊥-depth(t_h) ≥ d`; by Lemma 3.1(1), `h ł d = (h ł d_{tree}(h)) ł d = t_h ł d = g ł d`. `□`

### Theorem 3 (Propositions 5.5 and 5.7 for `(G^∞_C(Σ_⊥), ≤_A)` and `d_ł`)
1. **(Proposition 5.5)** Let `(g_ι)_{ι<α}` be a non-empty `d_ł`-Cauchy sequence in `G^∞_C(Σ)`, and let `ḡ = lim inf_{ι→α} g_ι` in `(G^∞_C(Σ_⊥), ≤_A)`. Then `ḡ ∈ G^∞_C(Σ)` and `lim_{ι→α} g_ι = ḡ` in `d_ł`.
2. **(Proposition 5.7)** Let `(g_ι)_{ι<α}` be a non-empty sequence in `G^∞_C(Σ_⊥)`, and let `ḡ = lim inf_{ι→α} g_ι` in `(G^∞_C(Σ_⊥), ≤_A)`. If `ḡ ∈ G^∞_C(Σ)`, then `lim_{ι→α} g_ι = ḡ` in `d_ł`.

**Proof.**
Write `h_β := ⊓_{β ≤ ι < α}^A g_ι` for `β < α`, so `ḡ = ⊔_{β < α}^A h_β`.

1. Fix any `d ∈ ℕ`. Since `(g_ι)_{ι<α}` is `d_ł`-Cauchy, there exists `β < α` such that `g_ι ł d = g_β ł d` for all `β ≤ ι < α`. By Lemma 3.2(3), `g_β ł d = g_ι ł d ≤_A g_ι` for all `β ≤ ι < α`, hence `g_β ł d ≤_A h_β ≤_A ḡ`. By Lemma 3.4 (since `g_β ∈ G^∞_C(Σ)`), `ḡ ł d = g_β ł d`. In particular, for all `β ≤ ι < α`, `g_ι ł d = g_β ł d = ḡ ł d` (so `d_ł(g_ι, ḡ) ≤ 2^{-d}`), and `ḡ` has no `⊥`-node at depth `< d`. Since `d ∈ ℕ` was arbitrary, `ḡ ∈ G^∞_C(Σ)` and `lim_{ι→α} g_ι = ḡ` in `d_ł`.

2. Suppose `ḡ ∈ G^∞_C(Σ)`. Fix any `d ∈ ℕ` (case `d = 0` is trivial).
   - *Case A (`ḡ ∈ T^∞(Σ)`):* Since no non-tree is `≤_A` a tree, every `h_β` is a term tree, and `ḡ = ⊔_{β < α}^⊥ h_β`. Because `{π ∈ P(ḡ) : |π| < d}` is finite and `ḡ(π) ∈ Σ` for each such `π`, pick `β_π < α` with `h_{β_π}(π) = ḡ(π) ∈ Σ` and set `β := max_{|π| < d} β_π < α` (or `β := 0` if `d = 0`). Then `ḡ ł d ≤_⊥ h_β`, so `ḡ ł d ≤_A h_β ≤_A g_ι` for all `β ≤ ι < α`. By Lemma 3.4, `g_ι ł d = ḡ ł d` for all `β ≤ ι < α`.
   - *Case B (`ḡ ∈ G^∞_C(Σ) \ T^∞(Σ)`):* Not every `h_β` can be a term tree (otherwise `ḡ = ⊔_{β < α}^⊥ h_β ∈ T^∞(Σ_⊥)`, contradiction). Pick `β_0 < α` with `h_{β_0} ∉ T^∞(Σ_⊥)`. Then for all `β ≥ β_0`, `h_β ∉ T^∞(Σ_⊥)` and `h_β = ḡ ł d_β` for some `d_β ∈ ℕ ∪ {∞}`.
     - If some `β ≥ β_0` satisfies `h_β = ḡ`, then `ḡ ł d ≤_A ḡ = h_β ≤_A g_ι` for all `β ≤ ι < α`, so Lemma 3.4 yields `g_ι ł d = ḡ ł d` (in fact `g_ι = ḡ`).
     - Otherwise `h_β ≠ ḡ` for all `β ≥ β_0`, so `d_β ∈ ℕ`. We claim there exists `β ≥ β_0` with `d_β ≥ d`. Suppose to the contrary that `d_β < d` for all `β ≥ β_0`. Then `h_β = ḡ ł d_β ≤_A ḡ ł (d - 1)` for all `β ≥ β_0`, hence `ḡ = ⊔_{β ≥ β_0}^A h_β ≤_A ḡ ł (d - 1) ≤_A ḡ`, so `ḡ = ḡ ł (d - 1)`. Then `{h_β : β ≥ β_0}` is a non-empty chain inside the finite set `{ḡ ł 0, ..., ḡ ł (d - 1)}`, so it attains its maximum `h_β = ⊔_{β' ≥ β_0}^A h_{β'} = ḡ`, contradicting `h_β ≠ ḡ`. Picking `β ≥ β_0` with `d_β ≥ d`, Lemma 3.1(1) gives `ḡ ł d = (ḡ ł d_β) ł d = h_β ł d ≤_A h_β ≤_A g_ι` for all `β ≤ ι < α`. By Lemma 3.4, `g_ι ł d = ḡ ł d` for all `β ≤ ι < α`.

   Thus `lim_{ι→α} g_ι = ḡ` in `d_ł`. `□`

### Remarks on Theorem 3
1. **Consequence for Theorem 6.3:** Together, items (1) and (2) of Theorem 3 yield *both* directions of Bahr's Theorem 6.3 (*RTA 2011*, p. 153) for `≤_A` and `d_ł`: a transfinite reduction `S: g →_R h` in `R_⊥` is total `p`-convergent (under `≤_A`) iff it is `m`-convergent (under `d_ł`).
2. **Other fringe-node conventions:** For any isomorphism-invariant fringe-node convention `F` that depends on cut-edge target equality (e.g. per-target `⊥`), `g_ι ł (d+1) = ḡ ł (d+1)` implies `g_ι ł_F d = ḡ ł_F d` (and conversely `g_ι ł_F (d+1) = ḡ ł_F (d+1)` implies `g_ι ł d = ḡ ł d`); for the single shared-`⊥` convention, `g_ι ł d = ḡ ł d` directly implies `g_ι ł_F d = ḡ ł_F d`. Hence both Proposition 5.5 and Proposition 5.7 also hold for `d_ł^F`.
3. **Honest caveat (maximality):** In `(G^∞_C(Σ_⊥), ≤_A)`, partial non-trees can be maximal. For example, `g = f(n: ⊥, n: ⊥)` is a non-tree with `g ł 1 = f(⊥, ⊥)` and `g ł 2 = g`; no non-tree `h ≠ g` satisfies `h ł d = g` for any `d ∈ ℕ`:
   - if `d = 0`, then `h ł 0 = ⊥ ≠ g`;
   - if `d = 1`, then `M_h^{<1} = {r^h}` has a single node and every depth-`1` node of `h ł_pre 1` is a fresh unshared fringe `⊥`-node of in-degree `1`, whereas `n` in `g` has depth `1` and in-degree `2` (occurrences `⟨0⟩, ⟨1⟩`), so `h ł 1 ≠ g`;
   - if `d ≥ 2`, then every node of `g = h ł d` has depth `≤ 1 < d`, whereas every fringe node of `h ł_pre d` has depth `d`, so `E_cut(h, d) = ∅`, `M_h^{<d} = N^h`, and `h = h ł d = g`.
   Thus `≤_⊥^2` achieves *exact* maximality of `G^∞_C(Σ)` (with Proposition 5.7) while failing Proposition 5.5, whereas `≤_A` achieves *both* Propositions 5.5 and 5.7 (plus `g ł d ≤_A g` and `sim_ł(g, h) = ⊥-depth(g ⊓_A h)`) while allowing partial non-trees to be maximal.
