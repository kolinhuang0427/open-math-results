# Counterexample: A Realizable Cyclic Critical Pair Need Not Yield a (Finite) Local Peak

## Answer

**NO.** There exists a 4-rule, terminating, rank non-increasing, layered term rewriting system `R` whose unique cyclic critical pair `⟨a, b⟩` is realizable (and non-joinable), yet **no finite term `u` satisfies `a ←←_R u →→_R b`** — hence `⟨a, b⟩` yields no finite `→_R`-local peak, no finite `→_{RR}`-local peak (sub-rewriting local peak), and no finite multi-step peak `←←_R · →→_R` at all.

## Construction

Signature: `F = { f/3, c/1, a/0, b/0, k/0, e/0 }`, variables `X` (with `x, y ∈ X`).

Rewrite system `R` (4 rules):
1. `f(x, x, x) → a`
2. `f(y, c(y), c(c(c(y)))) → b`
3. `k → e`
4. `k → c(e)`

(Each rule has a finite non-variable left-hand side and `Var(rhs) ⊆ Var(lhs)`; `a, b, k, e` are constants.)

## Proof of All Claims

### 1. `R` is layered (Definition 19, `(DLO)`)

The linearized left-hand sides are:
- `l1_lin = f(x1, x2, x3)`, `FPos(l1_lin) = {Λ}`,
- `l2_lin = f(y1, c(y2), c(c(c(y3))))`, `FPos(l2_lin) = {Λ, 2, 3, 3.1, 3.1.1}`,
- `l3_lin = l4_lin = k`, `FPos(k) = {Λ}`.

Every strict non-variable subterm of any linearized LHS is of the form `c(t)` (`c(y2)`, `c(c(c(y3)))`, `c(c(y3))`, `c(y3)`). No rule LHS has root symbol `c`. Therefore:
- No rule LHS linearly unifies with any strict non-variable subterm of any rule LHS (`OF(u)` holds for all strict non-variable subterms `u` of all linearized LHSs, so `SOF(l)` holds for every linearized LHS `l`).
- The only linearized overlaps are at position `p = Λ` (between `{l1_lin, l2_lin}` and `{l1_lin, l2_lin}`, and between `k` and `k`), and in each case `SOF(l|_Λ) ∧ SOF(g)` holds.

Hence `(DLO)` holds and `R` is layered.

### 2. `R` is rank non-increasing (Definitions 21–22) and terminating

**Claim.** On all finite terms `t`, `rk` satisfies:
- `rk(a) = rk(b) = rk(e) = 0`, `rk(z) = 0` for all `z ∈ X`,
- `rk(k) = 1`,
- `rk(c(s)) = rk(s)`,
- `rk(f(t1, t2, t3)) = 1 + max(rk(t1), rk(t2), rk(t3))`.

*Proof.* By structural induction on `t`. Constants `a, b, e` and variables match no linearized LHS, giving rank `0`. Constant `k` matches only rule 3/4 (no variables), giving rank `1 + 0 = 1`. Any term `c(s)` matches no linearized LHS (no LHS has root `c`), so `rk(c(s)) = rk(s)`. Any term `f(t1, t2, t3)` always matches `l1_lin = f(x1, x2, x3)`, giving `1 + max(rk(t1), rk(t2), rk(t3))`; if it also matches `l2_lin = f(y1, c(y2), c(c(c(y3))))` with `t2 = c(s2)` and `t3 = c(c(c(s3)))`, then `rk(s2) = rk(c(s2)) = rk(t2)` and `rk(s3) = rk(c(c(c(s3)))) = rk(t3)` by IH, so `l2_lin` yields the exact same value `1 + max(rk(t1), rk(t2), rk(t3))`. □

**Rank non-increasing.** Since `rk(f(t1, t2, t3)) ≥ 1 > 0 = rk(a) = rk(b)` and `rk(k) = 1 > 0 = rk(e) = rk(c(e))`, and the rank functions of `c(·)` and `f(·, ·, ·)` are monotone in every argument, rewriting any redex at any position `p` in any finite term `u` cannot increase `rk(u)`. (Moreover, every rule strictly decreases the total count of `f` and `k` symbols, so `R` is terminating.)

*(Note: Lemma 23's syntactic shortcut uses non-linear `l'` in `l[x]_p ≥• l'`, whereas Definition 21 uses linearized redexes; we therefore prove Definition 22 directly above rather than invoking Lemma 23.)*

### 3. Cyclic critical pair `⟨a, b⟩` and its canonical cyclic unifier (Definitions 8, 12, 14, 16, 32)

Take rules 1 and 2 (`Var(l1) ∩ Var(l2) = {x} ∩ {y} = ∅`) at position `p = Λ`:
`P : f(x, x, x) = f(y, c(y), c(c(c(y))))`.

Applying the unification rules of Figure 1:
- `Decomp`: `x = y ∧ x = c(y) ∧ x = c(c(c(y)))`
- `Coalesce` (`x = y`, substitute `x ↦ y`): `x = y ∧ y = c(y) ∧ y = c(c(c(y)))`
- `Merge` (`y = c(y) ∧ y = c(c(c(y)))`): `x = y ∧ y = c(y) ∧ c(y) = c(c(c(y)))`
- `Decomp`: `x = y ∧ y = c(y) ∧ y = c(c(y))`
- `Merge` (`y = c(y) ∧ y = c(c(y))`): `x = y ∧ y = c(y) ∧ c(y) = c(c(y))`
- `Decomp`: `x = y ∧ y = c(y) ∧ y = c(y)`
- `Remove`: `x = y ∧ y = c(y)`
- `Merep` (`x = y ∧ y = c(y)`): `x = c(y) ∧ y = c(y)`.

Thus `S = (x = c(y) ∧ y = c(y))` is a solved form (Definition 8):
- finite variables `x̄ = ∅`, cyclic variables `ȳ = {x, y}`, parameters `P_S = ∅`,
- left-hand sides `x, y` are distinct,
- both RHSs equal `c(y)`, with `Var(c(y)) = {y} ⊆ ȳ`, `Var(c(y)) ∩ ȳ = {y} ≠ ∅`, and `c(y) ∉ X`.

*(Note: `verify.py` exhaustively checks all normal forms reachable via Figure 1 from `P`: there are exactly two, `S = (x = c(y) ∧ y = c(y))` and `S' = (x = c(c(c(y))) ∧ y = c(y))`, depending on whether `Replace` eliminates `x` via `x = c(y)` or `x = c^3(y)` before `Merge`. Notice `θ_both = {x ↦ c(c(k)), y ↦ k}` in Section 4 simultaneously realizes both `R_S` and `R_{S'}`!)*

Hence the canonical cyclic unifier (Definition 16) is `⟨η_S = ∅, R_S = {x → c(y), y → c(y)}⟩`. Checking Definition 14:
- (i) `Dom(η_S) = Ran(η_S) = ∅`.
- (ii) Over rational trees, both `P` and `P ∧ R_S` have the unique solution `{x ↦ c^ω, y ↦ c^ω}`.
- (iii)(b) `f(x, x, x) →_{R_S}^3 f(c(y), c(y), c(y)) →_{R_S}^6 f(c^3(y), c^3(y), c^3(y))` and `f(y, c(y), c^3(y)) →_{R_S}^5 f(c^3(y), c^3(y), c^3(y))` (3 steps on the first argument, 2 steps on the second).

The resulting cyclic critical pair is `⟨rη_S, l[d]_Λ η_S⟩ = ⟨a, b⟩`. (It is non-joinable because `a` and `b` are distinct normal forms.)

### 4. `⟨a, b⟩` is realizable (Definition 32)

Let `θ = { x ↦ k, y ↦ k }`. For both rules in `R_S`:
- `x → c(y)`: `xθ = k →_{k → c(e)} c(e) ←_{k → e} c(k) = c(y)θ`,
- `y → c(y)`: `yθ = k →_{k → c(e)} c(e) ←_{k → e} c(k) = c(y)θ`.

Thus `yθ →→_R ←←_R vθ` for every `y → v ∈ R_S`, so `⟨a, b⟩` is realizable by `θ`.

*(Moreover, `θ_both = { x ↦ c(c(k)), y ↦ k }` realizes **both** Figure 1 normal forms simultaneously: for `R_S = {x → c(y), y → c(y)}` we have `c(c(k)) → c(c(e)) ← c(k)` and `k → c(e) ← c(k)`, and for `R_{S'} = {x → c^3(y), y → c(y)}` we have `c(c(k)) → c^3(e) ← c^3(k)` and `k → c(e) ← c(k)`.)*

*(The same holds for the symmetric overlap `l = f(y, c(y), c^3(y))`, `g = f(x, x, x)`, giving `⟨b, a⟩`.)*

### 5. No finite term `u` satisfies `a ←←_R u →→_R b`

For any finite term `w`, define `lead_c(w) ∈ N` as the number of leading `c` symbols: `lead_c(c(w')) = 1 + lead_c(w')`, and `lead_c(w) = 0` if `root(w) ≠ c`.

**Lemma (`lead_c` drift bound).** For every finite term `w` and all `w1, w2` with `w1 ←←_R w →→_R w2`, we have `|lead_c(w1) - lead_c(w2)| ≤ 1`.

*Proof.* Write `w = c^m(v)` with `m = lead_c(w)` and `root(v) ≠ c`. No rule of `R` has root `c` on its LHS, so every rewrite step from any `c^m(v')` occurs inside `v'`.
- If `v = k`, the only reducts of `v` are `k`, `e`, `c(e)` (with `e, c(e)` normal forms), so every reduct `w'` of `w` satisfies `lead_c(w') ∈ {m, m + 1}`.
- If `v ∈ {a, b, e} ∪ X`, then `w` is a normal form, so `lead_c(w') = m`.
- If `v = f(v1, v2, v3)`, every reduct of `v` either remains `f`-rooted or becomes `a` or `b`; in all cases `root ≠ c`, so `lead_c(w') = m`.

In every case, `lead_c(w1)` and `lead_c(w2)` differ by at most `1`. □

Now suppose for contradiction that there exists a finite term `u` (and any substitution `ρ`, which leaves constants `a, b` fixed) with `a ←←_R u →→_R b`.
- Neither `a`, `b`, `e`, nor any variable can rewrite to both `a` and `b`; `k` only rewrites to `{k, e, c(e)}`; any `c`-rooted term stays `c`-rooted forever. Thus `u = f(u1, u2, u3)` for some finite terms `u1, u2, u3`.
- Since no rule RHS contains `f`, any reduction from `f(u1, u2, u3)` to a constant `a` or `b` must keep root `f` until a single root application of rule 1 (for `a`) or rule 2 (for `b`), after which the term is immediately a normal form (`a` or `b`).
- Therefore there exist finite terms `t` and `s` such that:
  - `u1 →→_R t`, `u2 →→_R t`, `u3 →→_R t` (from `u →→_R a`), and
  - `u1 →→_R s`, `u2 →→_R c(s)`, `u3 →→_R c(c(c(s)))` (from `u →→_R b`).
- Applying the `lead_c` drift bound to `u1` gives `|lead_c(t) - lead_c(s)| ≤ 1`, hence `lead_c(t) ≤ lead_c(s) + 1`.
- Applying the `lead_c` drift bound to `u3` gives `|lead_c(t) - (lead_c(s) + 3)| ≤ 1`, hence `lead_c(t) ≥ lead_c(s) + 2`.
- Contradiction: `lead_c(s) + 2 ≤ lead_c(t) ≤ lead_c(s) + 1`. □

In particular, `⟨a, b⟩` yields no finite `→_R`-local peak, no finite sub-rewriting local peak `a ←_{RR} u →_{RR} b`, and no finite peak `a ←←_R u →→_R b` at all.

## Scope Remarks

1. **Infinite rational terms:** In `T(F, X)` including infinite rational trees, `f(c^ω, c^ω, c^ω) →_R a` and `f(c^ω, c^ω, c^ω) →_R b` is an infinite local peak (just as `f(c^ω, c^ω) → a` and `→ b` already is for `NKH` on p. 426–427). The open problem asks whether a realizable cyclic critical pair yields a *finite* local peak (specifically a sub-rewriting local peak on finite terms, matching p. 426–427 and Definition 34 / Theorem 35).
2. **Confluence on lower layers:** `R` is not Church-Rosser on `T_1` (because `e ← k → c(e)` is non-joinable). The paper's question on p. 437 does not assume lower-layer Church-Rosserness (it discusses applying Theorem 35 *negatively* to refute confluence). Note that if one strengthens the hypothesis to require `R` to be Church-Rosser on a rank layer `T_n` containing `θ` and `R_S θ` (with `c` non-erasable), then `k →→ c(w1)` and `k →→ w1` would force `w1 ↓ c(w1)` in `T_n`, generating arbitrarily deep `c^j(w_j)` reducts and creating a finite `→_{RR}`-peak for this particular `R_S`. That strengthened question remains open in general.
