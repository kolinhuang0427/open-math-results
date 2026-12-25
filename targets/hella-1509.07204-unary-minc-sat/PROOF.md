# Proof: Satisfiability of `MINC_1` and `ML(▽)` is `PSPACE`-Complete

## Main Theorem

Let `Φ` be a countably infinite set of proposition symbols. Recall from Hella–Stumpf (*EPTCS 193*, 2015, Sections 2–4, pp. 131–136):
- `ML(Φ)` is basic modal logic in negation normal form: `φ := p | ¬p | (φ ∧ φ) | (φ ∨ φ) | ◇φ | □φ` (`p ∈ Φ`).
- `MINC_1(Φ)` extends `ML(Φ)` with unary inclusion atoms `φ ⊆ ψ`, where `φ, ψ ∈ ML(Φ)` (no nesting of inclusion atoms).
- `ML(▽)(Φ)` extends `ML(Φ)` with the unary nonemptiness operator `▽` (arbitrary nesting allowed): `K, T ⊨ ▽φ` iff `T = ∅` or `K, S ⊨ φ` for some nonempty `S ⊆ T`.

Under lax team semantics, define:
- **Nonempty-team satisfiability** (`SAT_ne(L)`): given `φ ∈ L`, does there exist a Kripke model `K = (W, R, V)` and a nonempty team `T ⊆ W` with `K, T ⊨ φ`?
- **Pointed satisfiability** (`SAT_pt(L)`): given `φ ∈ L`, does there exist a Kripke model `K = (W, R, V)` and a state `r ∈ W` with `K, {r} ⊨ φ`?
- Denote by `FinSAT_ne(L)` and `FinSAT_pt(L)` the corresponding restrictions to finite Kripke models (`|W| < ∞`).

**Theorem 1.** All eight problems
`SAT_ne(MINC_1)`, `SAT_pt(MINC_1)`, `FinSAT_ne(MINC_1)`, `FinSAT_pt(MINC_1)`,
`SAT_ne(ML(▽))`, `SAT_pt(ML(▽))`, `FinSAT_ne(ML(▽))`, `FinSAT_pt(ML(▽))`
under lax team semantics are **`PSPACE`-complete** under polynomial-time (in fact logspace) many-one reductions.

**Corollary 2 (Strict semantics).** Under strict team semantics (where disjunction requires disjoint splits `T = T_1 ⊔ T_2` and `◇ψ` requires a function `f : T → W` with `(u, f(u)) ∈ R` and `K, f(T) ⊨_s ψ`), `SAT_ne(MINC_1)`, `SAT_pt(MINC_1)`, `FinSAT_ne(MINC_1)`, and `FinSAT_pt(MINC_1)` are also **`PSPACE`-complete**.

We use formula size `|φ|` to denote the number of nodes in the syntax tree of `φ`, and modal depth `md(φ)` with `md(p) = md(¬p) = 0`, `md(α ∧ β) = md(α ∨ β) = max(md(α), md(β))`, `md(◇α) = md(□α) = md(α) + 1`, `md(▽α) = md(α)`, and `md(α ⊆ β) = max(md(α), md(β))`. Notice `md(φ) ≤ |φ|`.

*(Remark on syntax of `ML(▽)`: we prove `PSPACE` membership for arbitrary `ML(▽)` formulas with arbitrary nesting of `▽`, which handles both `MINC_1` via a linear translation and the full logic `ML(▽)`.)*

---

## Step 1: `PSPACE`-Hardness

`ML(Φ)` is a syntactic fragment of both `MINC_1(Φ)` and `ML(▽)(Φ)`. By flatness of `ML` (Hella–Stumpf, Proposition 2.5, p. 132), for every `φ ∈ ML(Φ)`, Kripke model `K`, and team `T`:
$$K, T \models \varphi \iff \forall w \in T,\; K, w \Vdash \varphi,$$
where `⊨` is lax team semantics and `⊩` is standard Kripke semantics. (Flatness also holds under strict team semantics: for literals, `∧`, and `□` it is immediate; for `α ∨ β`, if every `w ∈ T` satisfies `α ∨ β`, take `T_1 = {w ∈ T : K, w ⊩ α}` and `T_2 = T \ T_1`; for `◇α`, if every `w ∈ T` has a successor `v_w ∈ R[w]` with `K, v_w ⊩ α`, define `f(w) = v_w` and apply the induction hypothesis to `f(T)`.)

Consequently, for `φ ∈ ML(Φ)`:
$$(\exists K, \exists T \neq \emptyset : K, T \models \varphi) \iff (\exists K, \exists r \in W : K, \{r\} \models \varphi) \iff (\exists K, \exists r \in W : K, r \Vdash \varphi).$$
Since standard Kripke satisfiability of basic modal logic `K` (on both general and finite models) is `PSPACE`-complete (Ladner 1977), all eight problems (and the four strict variants) are `PSPACE`-hard.

---

## Step 2: Linear Translation from `MINC_1` to `ML(▽)`

For any `α ∈ ML(Φ)` in negation normal form, define its dual `α^D ∈ ML(Φ)` recursively by:
$$p^D = \neg p,\quad (\neg p)^D = p,\quad (\alpha \land \beta)^D = \alpha^D \lor \beta^D,\quad (\alpha \lor \beta)^D = \alpha^D \land \beta^D,$$
$$(\Diamond \alpha)^D = \Box \alpha^D,\quad (\Box \alpha)^D = \Diamond \alpha^D.$$
By a routine structural induction, `|α^D| = |α|`, `md(α^D) = md(α)`, and for every Kripke model `K` and state `w ∈ W`:
$$K, w \Vdash \alpha^D \iff K, w \not\Vdash \alpha.$$

Define a translation `τ : MINC_1(Φ) → ML(▽)(Φ)` homomorphic on `p, ¬p, ∧, ∨, ◇, □`, and on unary inclusion atoms `φ ⊆ ψ` (`φ, ψ ∈ ML(Φ)`):
$$\tau(\varphi \subseteq \psi) \;:=\; \bigl((\varphi \land \psi) \lor (\varphi^D \land \psi^D)\bigr) \lor \bigl(\triangledown \psi \land \triangledown \psi^D\bigr).$$
Observe that `|τ(φ ⊆ ψ)| = 2|φ| + 4|ψ| + 7`, whereas `|φ ⊆ ψ| = |φ| + |ψ| + 1`. Since `|φ|, |ψ| ≥ 1`, we have `3|τ(φ ⊆ ψ)| = 6|φ| + 12|ψ| + 21 ≤ 13|φ| + 13|ψ| + 13 = 13|φ ⊆ ψ|` (with equality when `|φ| = |ψ| = 1`, e.g., `|p ⊆ q| = 3` and `|τ(p ⊆ q)| = 13`). By structural induction (for literals `1 ≤ 13/3`, for unary connectives `1 + (13/3)|α| < (13/3)(|α| + 1)`, and for binary connectives `1 + (13/3)(|α| + |β|) < (13/3)(|α| + |β| + 1)`), every `θ ∈ MINC_1(Φ)` satisfies `|τ(θ)| ≤ (13/3)|θ| < 5|θ|` — strictly linear in `|θ|`, computable in logspace/linear time — and `md(τ(θ)) = md(θ)`.

**Lemma 1.** For every `θ ∈ MINC_1(Φ)`, every Kripke model `K = (W, R, V)`, and every team `T ⊆ W`:
$$K, T \models \theta \iff K, T \models \tau(\theta),$$
under both lax semantics and strict semantics (where strict semantics interprets `▽α` by `K, T ⊨_s ▽α ⇔ T = ∅ or ∃ S ⊆ T, S ≠ ∅, K, S ⊨_s α`).

*Proof.* By structural induction on `θ`. All clauses except `θ = (φ ⊆ ψ)` are immediate. For `θ = (φ ⊆ ψ)` with `φ, ψ ∈ ML(Φ)`:
- If `T = ∅`: both sides hold (for `τ(φ ⊆ ψ)`, set `T_1 = T_2 = T_3 = ∅`; note `T_1, T_2, T_3` are pairwise disjoint and `K, ∅ ⊨_s α` holds for every `α ∈ ML(▽)` since `f : ∅ → W` has `f(∅) = ∅`).
- Assume `T ≠ ∅`.
  - `(⇒)` Suppose `K, T ⊨ φ ⊆ ψ` (same condition for lax and strict). By flatness of `ML`, for every `w ∈ T` there exists `v ∈ T` with `(K, w ⊩ φ ⇔ K, v ⊩ ψ)`.
    - *Case 1:* There exist `v_1, v_0 ∈ T` with `K, v_1 ⊩ ψ` and `K, v_0 ⊩ ψ^D`. Set `T_1 = ∅`, `T_2 = ∅`, `T_3 = T` (pairwise disjoint). Since `{v_1} ⊆ T_3` is nonempty and `K, {v_1} ⊨ ψ`, we have `K, T_3 ⊨ ▽ψ`; symmetrically via `{v_0}`, `K, T_3 ⊨ ▽ψ^D`. Hence `K, T ⊨ τ(φ ⊆ ψ)` under both lax and strict semantics.
    - *Case 2:* For all `v ∈ T`, `K, v ⊩ ψ`. Then no `v ∈ T` fails `ψ`, so no `w ∈ T` may fail `φ`; hence for all `w ∈ T`, `K, w ⊩ φ` and `K, w ⊩ ψ`. By flatness, `K, T ⊨ φ ∧ ψ`. Set `T_1 = T, T_2 = T_3 = ∅` (pairwise disjoint).
    - *Case 3:* For all `v ∈ T`, `K, v ⊩ ψ^D` (i.e., `K, v ⊮ ψ`). Symmetrically, for all `w ∈ T`, `K, w ⊩ φ^D` and `K, w ⊩ ψ^D`. By flatness, `K, T ⊨ φ^D ∧ ψ^D`. Set `T_2 = T, T_1 = T_3 = ∅` (pairwise disjoint).
  - `(⇐)` Suppose `K, T ⊨ τ(φ ⊆ ψ)` (lax or strict). Then there exist `T_1, T_2, T_3 ⊆ T` with `T_1 ∪ T_2 ∪ T_3 = T` such that `K, T_1 ⊨ φ ∧ ψ`, `K, T_2 ⊨ φ^D ∧ ψ^D`, and `K, T_3 ⊨ ▽ψ ∧ ▽ψ^D`.
    - *Subcase A:* `T_3 ≠ ∅`. Then there exist nonempty `S_1, S_0 ⊆ T_3` with `K, S_1 ⊨ ψ` and `K, S_0 ⊨ ψ^D`. Pick `v_1 ∈ S_1` and `v_0 ∈ S_0`. By flatness of `ML`, `v_1, v_0 ∈ T` satisfy `K, v_1 ⊩ ψ` and `K, v_0 ⊮ ψ`. Hence every `w ∈ T` matches either `v_1` (if `K, w ⊩ φ`) or `v_0` (if `K, w ⊮ φ`), so `K, T ⊨ φ ⊆ ψ`.
    - *Subcase B:* `T_3 = ∅`. Then `T = T_1 ∪ T_2`. By flatness, every `w ∈ T_1` satisfies `K, w ⊩ φ` and `K, w ⊩ ψ`, while every `w ∈ T_2` satisfies `K, w ⊮ φ` and `K, w ⊮ ψ`. Thus every `w ∈ T` matches `v = w` itself, so `K, T ⊨ φ ⊆ ψ`. ∎

---

## Step 3: Reduction from Nonempty-Team to Pointed Satisfiability

Fix any proposition symbol `p` occurring in `φ` (or pick a fresh `p ∈ Φ`).

**Lemma 2.** For every `φ ∈ ML(▽)(Φ)` (and every `φ ∈ MINC_1(Φ)`), under both lax and strict semantics:
$$\bigl(\exists K,\; \exists T \neq \emptyset : K, T \models \varphi\bigr) \;\iff\; \bigl(\exists K',\; \exists r \in W' : K', \{r\} \models \Box \varphi \land \Diamond(p \lor \neg p)\bigr).$$
Moreover, `K` can be chosen finite iff `K'` can be chosen finite.

*Proof.*
- `(⇒)` Suppose `K = (W, R, V)` and `∅ ≠ T ⊆ W` satisfy `K, T ⊨ φ`. Form `K' = (W', R', V')` by adding a fresh world `r ∉ W`, setting `R' = R ∪ ({r} × T)` and `V' = V` (note `r` has no incoming edges and no edges from `W` enter `{r}`). Since no modal operator looks backward, satisfaction of any formula on any team `U ⊆ W` is unchanged between `K` and `K'`. In particular, `R'[{r}] = T`, so `K', {r} ⊨ □φ`; and since `T ≠ ∅`, pick any `t ∈ T` to form `{t}` with `{r}[R']{t}` (and `f(r) = t` for strict semantics) satisfying `p ∨ ¬p`, so `K', {r} ⊨ ◇(p ∨ ¬p)`.
- `(⇐)` Suppose `K', {r} ⊨ □φ ∧ ◇(p ∨ ¬p)`. By `◇(p ∨ ¬p)`, there is a nonempty team `S` with `{r}[R']S` (or `f(r) ∈ R'[r]` in strict semantics), so `T := R'[{r}] ≠ ∅`. By `□φ`, `K', T ⊨ φ`. ∎

*(Note: under lax semantics alone, `◇φ` already suffices since `{r}[R']T` forces `T ≠ ∅`; using `□φ ∧ ◇(p ∨ ¬p)` works uniformly for both lax and strict semantics.)*

---

## Step 4: `NPSPACE` Algorithm for Pointed (and Finite Pointed) `ML(▽)` Satisfiability

By Lemmas 1 and 2 and Savitch's theorem (`NPSPACE = PSPACE`), to prove Theorem 1 and Corollary 2 it suffices to show that `SAT_pt(ML(▽))` and `FinSAT_pt(ML(▽))` are in `NPSPACE` (for lax semantics, and with the two marked tweaks for strict semantics) — in fact, every satisfiable formula will have a **finite** tree model accepted by the `NPSPACE` procedure.

### Setup: Subformula Occurrences and Depths

Given an input formula `θ ∈ ML(▽)(Φ)` of syntax-tree size `N = |θ|` and modal depth `d = md(θ) ≤ N`, let `Occ(θ)` be the set of **distinct occurrences** (nodes in the syntax tree) of subformulas of `θ`, with root occurrence `o_root`. Thus `|Occ(θ)| = N`. Write `sub(o)` for the formula at node `o`, and define the **nesting depth** `dep(o) ∈ {0, 1, ..., d}` from the root:
- `dep(o_root) = 0`;
- if `o` is `o_1 ∧ o_2`, `o_1 ∨ o_2`, or `▽o_1`, then its children have depth `dep(o)`;
- if `o` is `□o_1` or `◇o_1`, then its child `o_1` has depth `dep(o) + 1`.

Let `Occ_▽(θ) ⊆ Occ(θ)` be the set of occurrences whose main connective is `▽`, and let `Occ_ℓ(θ) = {o ∈ Occ(θ) : dep(o) = ℓ}`.

### The Nondeterministic Procedure `Check(θ)`

1. **Global nonemptiness guess:** Nondeterministically guess a subset `M ⊆ Occ_▽(θ)` (representing the occurrences `o ∈ Occ_▽(θ)` whose team `T_o` will be nonempty). Set `W_0 := M`.
2. Call `Solve(O = {o_root}, W_req = W_0, ℓ = 0)` and accept iff it returns `true`.

The recursive nondeterministic procedure `Solve(O, W_req, ℓ)`, where `O ⊆ Occ_ℓ(θ)`, `W_req ⊆ M`, and every `t ∈ W_req` has `dep(t) ≥ ℓ`, executes as follows:

1. **Boolean and `▽`-expansion at depth `ℓ`:**
   Maintain a working set `O_cur` (initially `O`) and a queue `Q` (initially all elements of `O`), ordered top-down (so every parent is processed before its children). While `Q` is nonempty, pop `o` from `Q`:
   - If `sub(o) = α ∧ β` with child occurrences `o_1, o_2`: add `o_1, o_2` to `O_cur` and push them onto `Q`.
   - If `sub(o) = α ∨ β` with child occurrences `o_1, o_2`:
     - *(Lax semantics)* nondeterministically pick `C ∈ {{o_1}, {o_2}, {o_1, o_2}}`; add `C` to `O_cur` and push `C` onto `Q`.
     - *(Strict semantics)* nondeterministically pick `C ∈ {{o_1}, {o_2}}`; add `C` to `O_cur` and push `C` onto `Q`.
   - If `sub(o) = ▽α` with child occurrence `o_1`:
     - If `o ∉ M`, **reject** immediately (since `T_o` was guessed to be empty).
     - If `o ∈ W_req`, add `o_1` to `O_cur` and push `o_1` onto `Q` (this node is obligated to enter the witness subteam `S_o`).
     - If `o ∈ M \ W_req`, nondeterministically either add `o_1` to `O_cur` and push `o_1` onto `Q`, or do nothing.
   - If `sub(o)` is a literal (`p` or `¬p`), `□α`, or `◇α`: leave it in `O_cur`.

   *(Note: every element popped from `Q` pushes only strictly deeper syntax-tree descendants, so each occurrence in `Occ_ℓ(θ)` is popped at most once and the loop terminates in at most `|Occ_ℓ(θ)| ≤ N` steps.)*

2. **Depth-`ℓ` witness check:**
   For every `t ∈ W_req` with `dep(t) = ℓ`: if `t ∉ O_cur`, **reject**.

3. **Literal consistency check:**
   If there exists `p ∈ Φ` such that `O_cur` contains both an occurrence of `p` and an occurrence of `¬p`, **reject**.

4. **Collect modal obligations:**
   - `B := {o_1 : o ∈ O_cur and o = □o_1}` (all child occurrences forced onto every successor).
   - `D := {o_1 : o ∈ O_cur and o = ◇o_1}` (all child occurrences needing a successor).
   - `W_deep := {t ∈ W_req : dep(t) > ℓ}` (all `▽`-witness obligations strictly deeper than `ℓ`).

   If `D = ∅` and `W_deep = ∅`, **accept** (return `true` — this world is a leaf with no successors).

5. **Sequential child exploration (polynomial space):**
   Initialize `cov_D := ∅` and `cov_W := ∅`. While `cov_D ≠ D` or `cov_W ≠ W_deep`:
   - Nondeterministically guess:
     - *(Lax semantics)* a subset `D_i ⊆ D` and a subset `W_i ⊆ W_deep \ cov_W` such that `(D_i \ cov_D) ∪ W_i ≠ ∅`.
     - *(Strict semantics)* a subset `D_i ⊆ D \ cov_D` and a subset `W_i ⊆ W_deep \ cov_W` such that `D_i ∪ W_i ≠ ∅`.
   - Recursively call `Solve(B ∪ D_i, W_i, ℓ + 1)`. If it returns `false`, **reject**.
   - Update `cov_D := cov_D ∪ D_i` and `cov_W := cov_W ∪ W_i`.
   *(Notice that in strict semantics, `D_i` are pairwise disjoint, so every `o_1 ∈ D` appears in **exactly one** child of this node; in both semantics, `W_i` are pairwise disjoint, so every `t ∈ W_deep` is passed to **exactly one** child.)*

   When the loop terminates (`cov_D = D` and `cov_W = W_deep`), return `true`.

*(Subtlety check — zero-child vs nonzero-child: if `D = ∅` and `W_deep = ∅`, step 4 returns `true` immediately, creating a leaf with `R[w] = ∅`, which vacuously satisfies all `□α ∈ O_cur`. Conversely, if `D ∪ W_deep ≠ ∅`, every loop iteration covers at least one new element of `D ∪ W_deep`, so at most `|D| + |W_deep| ≤ N` children are explored.)*

*(Subtlety check — `W_i` feasibility: if a guessed `W_i` contains some `t ∈ W_deep` whose unique modal ancestor at depth `ℓ` is `o = ◇o_1` with `o_1 ∉ D_i`, then `t` can never be added to `O_cur` inside that child's subtree, so Step 2 will reject that branch automatically. Thus no extra check is needed!)*

### Space Bound

- Initial guess `M ⊆ Occ_▽(θ)`: at most `N` bits.
- Maximum recursion depth: `d = md(θ) ≤ N` (since `ℓ` increases by `1` on each recursive call, and `ℓ = d` has `D = W_deep = ∅`).
- Space per stack frame: storing `O_cur` (`≤ N` bits), `W_req` (`≤ N` bits), `Q` (a bitmask of `≤ N` bits — process in fixed syntax-tree pre-order!), `B, D, W_deep, cov_D, cov_W, D_i, W_i` (`≤ N` bits each), and `ℓ` (`O(log N)` bits). All previous children's stack frames are discarded before exploring the next child.
- Total nondeterministic space: `O(N · (d + 1)) = O(N^2)` bits.
- By Savitch's theorem, the decision problem lies in `DSPACE(N^4) ⊆ PSPACE`.

### Soundness (`Check(θ)` accepts ⇒ `θ` has a finite pointed model)

Suppose `Check(θ)` has an accepting execution with global guess `M ⊆ Occ_▽(θ)`. Note that each call to `Solve` spawns at most `|D| + |W_deep| ≤ N` recursive calls and recursion depth is at most `d`, so the execution tree `𝒯 = (W, E)` with root `r` is **finite** (in fact `|W| ≤ ∑_{ℓ=0}^d N^ℓ`).

For each node `u ∈ W`, let `O_cur(u)` and `W_req(u)` be the sets computed at node `u` in Steps 1–2. Define the finite Kripke model `K = (W, R, V)` by:
- `R = E` (the parent-to-child edges of `𝒯`);
- `V(p) = {u ∈ W : O_cur(u) contains an occurrence of p}`.

For every occurrence `o ∈ Occ(θ)`, define the team
$$T_o := \{u \in W : o \in O_{\mathrm{cur}}(u)\}.$$
We prove by bottom-up structural induction on `o ∈ Occ(θ)` that `K, T_o ⊨ sub(o)` (and in the strict case, `K, T_o ⊨_s sub(o)`):

- **Base cases (`p`, `¬p`):** If `o` is an occurrence of `p`, then `u ∈ T_o ⇒ p ∈ O_cur(u) ⇒ u ∈ V(p)`, so `T_o ⊆ V(p)`. If `o` is an occurrence of `¬p`, then for every `u ∈ T_o`, Step 3 forbids any occurrence of `p` in `O_cur(u)`, so `u ∉ V(p)`, hence `T_o ∩ V(p) = ∅`.
- **Conjunction (`o = o_1 ∧ o_2`):** Since `o_1, o_2` are distinct syntax-tree occurrences whose unique parent occurrence is `o`, Step 1 places `o_1 ∈ O_cur(u)` and `o_2 ∈ O_cur(u)` if and only if `o ∈ O_cur(u)`. Thus `T_o = T_{o_1} = T_{o_2}`. By IH, `K, T_o ⊨ sub(o)`.
- **Disjunction (`o = o_1 ∨ o_2`):** Again `o` is the unique parent occurrence of `o_1` and `o_2`. Step 1 ensures that for every `u ∈ T_o`, at least one of `o_1, o_2` lies in `O_cur(u)` (and in the strict case, **exactly** one of `o_1, o_2`), while `u ∉ T_o` implies `o_1, o_2 ∉ O_cur(u)`. Thus `T_o = T_{o_1} ∪ T_{o_2}` (and `T_{o_1} ∩ T_{o_2} = ∅` in the strict case). By IH, `K, T_o ⊨ sub(o)` (resp. `⊨_s`).
- **Box (`o = □o_1`):** Since `o` is the unique parent occurrence of `o_1`, a child `v` receives `o_1` into its initial `O` (and hence into `O_cur(v)`) iff its parent `u` has `o_1 ∈ B(u)`, iff `o ∈ O_cur(u)` (i.e., `u ∈ T_o`). Thus `T_{o_1} = R[T_o]` exactly. By IH, `K, T_o ⊨ □sub(o_1)` (resp. `⊨_s`).
- **Diamond (`o = ◇o_1`):** Again `o` is the unique parent occurrence of `o_1`, and a child `v` of `u` receives `o_1` into `O_cur(v)` iff `o_1 ∈ D_i` for the loop iteration spawning `v` (note `o_1 ∈ D(u)` implies `o ∈ O_cur(u)`, so `u ∈ T_o`). Thus `T_{o_1} ⊆ R[T_o]`. Moreover, for every `u ∈ T_o`, we have `o_1 ∈ D(u)`, so Step 5 guarantees `cov_D = D` upon termination: at least one child `v ∈ R[u]` has `o_1 ∈ O_cur(v)` (i.e., `v ∈ T_{o_1}`). Hence `T_o[R]T_{o_1}` (lax). In the strict case, the sets `D_i` are pairwise disjoint, so every `u ∈ T_o` has a **unique** child `f_o(u) ∈ R[u]` with `o_1 ∈ O_cur(f_o(u))`; defining `f_o : T_o → W` gives `f_o(T_o) = T_{o_1}` exactly. By IH, `K, T_o ⊨ ◇sub(o_1)` (resp. `⊨_s`).
- **Nonemptiness (`o = ▽o_1`):** Since `o` is the unique parent occurrence of `o_1`, `u ∈ T_{o_1}` implies `u ∈ T_o`, so `T_{o_1} ⊆ T_o`.
  - If `o ∉ M`: Step 1 rejects whenever `o ∈ O_cur(u)`, so `T_o = ∅`, and `K, ∅ ⊨ ▽sub(o_1)` (resp. `⊨_s`).
  - If `o ∈ M`: then `o ∈ W_req(r)`. Starting at `r`, as long as `dep(o) > ℓ(u)`, Step 5 passes `o` to a child `v` (`o ∈ W_req(v)`). Since `ℓ(u)` increases by `1` per step, this reaches a node `u^* ∈ W` with `o ∈ W_req(u^*)` and `dep(o) = ℓ(u^*)`. By Step 2, `o ∈ O_cur(u^*)`; by Step 1, `o_1 ∈ O_cur(u^*)`, so `u^* ∈ T_{o_1}`. Thus `T_{o_1}` is a nonempty subset of `T_o`. By IH, `K, T_{o_1} ⊨ sub(o_1)` (resp. `⊨_s`), hence `K, T_o ⊨ ▽sub(o_1)` (resp. `⊨_s`).

Finally, `o_root` has no parent occurrence and is placed in `O_cur(r)` only at the root `r` (at depth `0`), so `T_{o_root} = {r}`. Therefore `K, {r} ⊨ θ` (resp. `⊨_s`), and `K` is finite.

*(Note: check the strict case for `o_1 ∈ B ∩ D_i` — impossible because `o_1` is a syntax-tree occurrence with a unique parent occurrence, so `B` and `D` are always disjoint! Likewise `B(u)` and `D_i` are disjoint, and `O_cur(v)` contains `o_1` from `D_i` only when `o_1` was placed in `D_i`, never from `B(u)` or a different `D_j`.)*

### Completeness (`θ` has a pointed model ⇒ `Check(θ)` accepts)

Suppose `K = (W, R, V)` and `r ∈ W` satisfy `K, {r} ⊨ θ` (lax; or `K, {r} ⊨_s θ`, strict).

1. **Unfold to a depth-`d` tree with witness teams:**
   Let `K' = (W', R', V')` be the depth-`d` tree unfolding of `(K, r)`:
   - `W'` consists of all finite paths `π = (w_0, w_1, ..., w_ℓ)` with `w_0 = r`, `0 ≤ ℓ ≤ d`, and `(w_j, w_{j+1}) ∈ R` for all `0 ≤ j < ℓ`; write `last(π) = w_ℓ` and `r' = (r)`.
   - `(π, π') ∈ R'` iff `π' = π · v` for some `v ∈ W` with `(last(π), v) ∈ R`.
   - `π ∈ V'(p)` iff `last(π) ∈ V(p)`.

   Fix a witnessing family of teams `(T_o)_{o ∈ Occ(θ)}` on `K` for `K, {r} ⊨ θ` (resp. `⊨_s`):
   - `T_{o_root} = {r}`;
   - for `o = o_1 ∧ o_2`: `T_{o_1} = T_{o_2} = T_o`;
   - for `o = o_1 ∨ o_2`: `T_o = T_{o_1} ∪ T_{o_2}` (and `T_{o_1} ∩ T_{o_2} = ∅` if strict);
   - for `o = □o_1`: `T_{o_1} = R[T_o]`;
   - for `o = ◇o_1`: `T_o[R]T_{o_1}` (lax), or a function `f_o : T_o → W` with `(u, f_o(u)) ∈ R` and `T_{o_1} = f_o(T_o)` (strict);
   - for `o = ▽o_1`: if `T_o = ∅` set `T_{o_1} = ∅` (and `T_x = ∅` for all descendants `x` of `o_1`); if `T_o ≠ ∅`, pick a nonempty `S_o ⊆ T_o` with `K, S_o ⊨ sub(o_1)` (resp. `⊨_s`) and set `T_{o_1} = S_o` (continuing recursively down `o_1`).
   - for literals `o = p` (resp. `¬p`): `T_o ⊆ V(p)` (resp. `T_o ∩ V(p) = ∅`).

   Lift `(T_o)` top-down to teams `(T'_o)_{o ∈ Occ(θ)}` on `K'` preserving the invariant **`last(T'_o) = T_o`** (and `|π| = dep(o) + 1` for all `π ∈ T'_o`):
   - `T'_{o_root} = {(r)}`; clearly `last(T'_{o_root}) = {r} = T_{o_root}`.
   - `o = o_1 ∧ o_2`: `T'_{o_1} = T'_{o_2} = T'_o`.
   - `o = o_1 ∨ o_2`: `T'_{o_i} = {π ∈ T'_o : last(π) ∈ T_{o_i}}`. Clearly `T'_{o_1} ∪ T'_{o_2} = T'_o` (and disjoint if `T_{o_1} ∩ T_{o_2} = ∅`), and `last(T'_{o_i}) = last(T'_o) ∩ T_{o_i} = T_o ∩ T_{o_i} = T_{o_i}`.
   - `o = ▽o_1`: `T'_{o_1} = {π ∈ T'_o : last(π) ∈ T_{o_1}}`. Again `T'_{o_1} ⊆ T'_o` and `last(T'_{o_1}) = T_o ∩ T_{o_1} = T_{o_1}` (so `T'_{o_1} ≠ ∅ ⇔ T_{o_1} ≠ ∅ ⇔ T_o ≠ ∅`).
   - `o = □o_1`: `T'_{o_1} = R'[T'_o] = {π · v : π ∈ T'_o, (last(π), v) ∈ R}`. Clearly `last(T'_{o_1}) = R[last(T'_o)] = R[T_o] = T_{o_1}`.
   - `o = ◇o_1`:
     - *(Lax)* `T'_{o_1} = {π · v : π ∈ T'_o, (last(π), v) ∈ R, v ∈ T_{o_1}}`. For every `π ∈ T'_o`, `last(π) ∈ T_o ⊆ R⁻¹[T_{o_1}]`, so some `v ∈ T_{o_1}` has `(last(π), v) ∈ R`, giving `π · v ∈ T'_{o_1}`; hence `T'_o[R']T'_{o_1}`. Conversely, for every `v ∈ T_{o_1} ⊆ R[T_o]`, there exists `u ∈ T_o = last(T'_o)` with `(u, v) ∈ R`, hence some `π ∈ T'_o` with `last(π) = u`, giving `π · v ∈ T'_{o_1}`; thus `last(T'_{o_1}) = T_{o_1}`.
     - *(Strict)* Define `f'_o(π) := π · f_o(last(π))` for `π ∈ T'_o`, and set `T'_{o_1} := f'_o(T'_o)`. Clearly `(π, f'_o(π)) ∈ R'` and `last(T'_{o_1}) = f_o(last(T'_o)) = f_o(T_o) = T_{o_1}`.

2. **Choose global guess `M` and unique witness paths:**
   Set `M := {t ∈ Occ_▽(θ) : T'_t ≠ ∅}`. For each `t = ▽t_1 ∈ M`, since `T'_{t_1} ≠ ∅`, pick **one** witness node `π_t ∈ T'_{t_1} ⊆ T'_t`. Note `|π_t| = dep(t) + 1`, so `π_t` lies at depth `dep(t)` in `K'`.

   For every `π ∈ W'`, define:
   - `O*(π) := {o ∈ Occ(θ) : π ∈ T'_o}` (all elements of `O*(π)` have `dep(o) = |π| - 1`);
   - `W*(π) := {t ∈ M : π is a prefix of π_t}`.

   Notice that `W*(r') = M = W_0`, and for every `π ∈ W'` and `t ∈ W*(π)` with `dep(t) > |π| - 1`, `π` is a proper prefix of `π_t`, so there is a **unique** child `child(π, t) ∈ R'[π]` that is a prefix of `π_t`.

3. **Prune `K'` to a finite sub-tree guiding `Solve`:**
   For every `π ∈ W'` at depth `ℓ = |π| - 1`, define the kept set of children `C(π) ⊆ R'[π]` as the union of:
   - for each `o = ◇o_1 ∈ O*(π)`:
     - *(Lax)* one chosen child `π' ∈ R'[π] ∩ T'_{o_1}` (exists since `T'_o[R']T'_{o_1}`);
     - *(Strict)* the unique child `f'_o(π) ∈ R'[π] ∩ T'_{o_1}`;
   - for each `t ∈ W*(π)` with `dep(t) > ℓ`: the unique child `child(π, t) ∈ R'[π]`.

   *(Notice `|C(π)| ≤ |D(π)| + |W_deep(π)| ≤ N`, and in particular if `D(π) = ∅` and `W_deep(π) = ∅`, then `C(π) = ∅`.)*

   For every node `π` at depth `ℓ = |π| - 1` in the pruned tree (defined inductively from `r'` by stepping to `C(π)`), set:
   - `B(π) = {o_1 : o = □o_1 ∈ O*(π)}`,
   - for each `π' ∈ C(π)`: `D(π') = {o_1 : o = ◇o_1 ∈ O*(π) and π' ∈ T'_{o_1}}` (in strict semantics: `{o_1 : o = ◇o_1 ∈ O*(π) and π' = f'_o(π)}`),
   - `O_init(r') = {o_root}`, and for each `π' ∈ C(π)`, `O_init(π') = B(π) ∪ D(π')`.

   *(Notice `|C(π)| ≤ |D(π)| + |W_deep(π)| ≤ N`, where `D(π) = {o_1 : o = ◇o_1 ∈ O*(π)}` and `W_deep(π) = {t ∈ W*(π) : dep(t) > ℓ}`; in particular, if `D(π) = ∅` and `W_deep(π) = ∅`, then `C(π) = ∅`.)*

   We verify by downward induction on `ℓ = d, d - 1, ..., 0` that for every node `π` at depth `ℓ` in the pruned tree, `Solve(O_init(π), W*(π), ℓ)` has an accepting execution:
   - **Exactness of `O_init(π)`:**
     - If `ℓ = 0`, then `π = r'`, `O_init(r') = {o_root} ⊆ O*(r')`, and `o_root` is the unique depth-`0` occurrence without a parent occurrence.
     - If `ℓ ≥ 1`, let `π_p` be the unique parent of `π` in `K'`, so `π ∈ C(π_p)`. Then `O_init(π) ⊆ O*(π)` because for `o_1 ∈ B(π_p)`, `π ∈ R'[π_p] ⊆ R'[T'_o] = T'_{o_1}`, and for `o_1 ∈ D(π)`, `π ∈ T'_{o_1}` by definition. Conversely, every depth-`ℓ` occurrence `o_1` that is a child of a modal operator `o` at depth `ℓ - 1` satisfies `π ∈ T'_{o_1} ⇒ o_1 ∈ O_init(π)`: if `o = □o_1`, then `π ∈ T'_{o_1} = R'[T'_o]` implies its unique tree parent `π_p` lies in `T'_o`, so `o_1 ∈ B(π_p)`; if `o = ◇o_1`, then `π ∈ T'_{o_1} ⊆ R'[T'_o]` (resp. `π = f'_o(π_p)`) implies `π_p ∈ T'_o`, so `o_1 ∈ D(π)`.
   - **Step 1:** Starting from `O_init(π)`, Step 1 can make the exact choices matching `O*(π)`: for `o = o_1 ∧ o_2 ∈ O*(π)`, both `o_1, o_2 ∈ O*(π)`; for `o = o_1 ∨ o_2 ∈ O*(π)`, pick `{o_1, o_2} ∩ O*(π)`, which has size `≥ 1` in lax semantics and size `= 1` in strict semantics; for `o = ▽o_1 ∈ O*(π)`, we have `π ∈ T'_o ⇒ T'_o ≠ ∅ ⇒ o ∈ M`, and we add `o_1` iff `π ∈ T'_{o_1}` (which is forced whenever `o ∈ W*(π)`, because `o ∈ W*(π)` and `dep(o) = ℓ` imply `π = π_o ∈ T'_{o_1}`). Since every non-modal-child occurrence in `O*(π)` has its unique parent occurrence in `O*(π)`, this yields `O_cur = O*(π)` exactly.
   - **Step 2:** For every `t ∈ W*(π)` with `dep(t) = ℓ`, we have `π = π_t ∈ T'_{t_1} ⊆ T'_t`, so `t ∈ O*(π) = O_cur`.
   - **Step 3:** If `O*(π)` contained occurrences of both `p` and `¬p`, then `π ∈ V'(p)` and `π ∉ V'(p)`, contradiction.
   - **Step 4:** The collected sets `B`, `D`, and `W_deep` equal `B(π)`, `D(π)`, and `W_deep(π)`. If `D = ∅` and `W_deep = ∅` (which always holds in the base case `ℓ = d`, since `dep(t) ≤ d` for all `t`), Step 4 returns `true` immediately.
   - **Step 5:** Otherwise `ℓ < d` and `D ∪ W_deep ≠ ∅`, so `C(π) = {π_1, ..., π_m}` with `m ≥ 1`. Iterate over `i = 1, ..., m`, proposing `D_i = D(π_i)` and `W_i = W*(π_i)`, skipping any `π_i` for which `(D_i \ cov_D) ∪ W_i = ∅` (this never happens when `W_i ≠ ∅`, and in strict semantics never happens at all since each `o = ◇o_1 ∈ O*(π)` selects a unique `f'_o(π)`). For each non-skipped `π_i`: `W_i` is disjoint from `cov_W` (each `t ∈ W_deep` has a unique `child(π, t)`); in strict semantics `D_i` is disjoint from `cov_D` (each `o = ◇o_1 ∈ O*(π)` has a unique `f'_o(π)`); and `(D_i \ cov_D) ∪ W_i ≠ ∅`. By the induction hypothesis at depth `ℓ + 1`, the recursive call `Solve(B(π) ∪ D_i, W_i, ℓ + 1)` accepts. Moreover, every `o_1 ∈ D` lies in `D(π_i)` for its chosen `π_i ∈ C(π)` and every `t ∈ W_deep` lies in `W*(child(π, t))`, so upon termination `cov_D = D` and `cov_W = W_deep`, and Step 5 returns `true`.

At `ℓ = 0`, `π = r'`, `O_init(r') = {o_root}`, and `W*(r') = M = W_0`, so `Check(θ)` accepts. ∎

---

## Putting It Together

- `PSPACE`-hardness holds for all eight lax problems and all four strict `MINC_1` problems by Step 1.
- For `ML(▽)` under lax semantics:
  - `FinSAT_pt(ML(▽)) ⊆ SAT_pt(ML(▽)) ⊆ NPSPACE = PSPACE`, and by soundness every accepted formula has a finite pointed model, so `SAT_pt(ML(▽)) = FinSAT_pt(ML(▽)) ∈ PSPACE`.
  - By Lemma 2, `SAT_ne(ML(▽)) = FinSAT_ne(ML(▽))` logspace-reduces to `SAT_pt(ML(▽))`, hence lies in `PSPACE`.
- For `MINC_1` under lax semantics:
  - By Lemma 1, `SAT_pt(MINC_1) = FinSAT_pt(MINC_1)` and `SAT_ne(MINC_1) = FinSAT_ne(MINC_1)` reduce in linear time (and logspace) to `SAT_pt(ML(▽))` and `SAT_ne(ML(▽))`, hence lie in `PSPACE`.
- For `MINC_1` under strict semantics (Corollary 2):
  - The exact same chain using the strict clauses of Lemmas 1–2 and Step 4 places all four strict `MINC_1` satisfiability problems in `NPSPACE = PSPACE`. (Indeed, the same proof gives `PSPACE`-completeness for strict `ML(▽)` as well.)

This completes the proof of Theorem 1 and Corollary 2. ∎

---

## Scope and Non-Claims

- We prove `PSPACE`-completeness of satisfiability (nonempty-team and pointed-team, general and finite Kripke models) for `MINC_1` (unary inclusion atoms `φ ⊆ ψ` with `φ, ψ ∈ ML`, no nesting of inclusion atoms) and `ML(▽)` under lax semantics, plus the strict-semantics corollary for `MINC_1`.
- We do **not** claim complexity bounds for:
  - fixed arity `k ≥ 2` inclusion atoms;
  - nested inclusion atoms (excluded by definition in Hella–Stumpf 2015);
  - satisfiability restricted to binary-tree models or other restricted frame classes (e.g., S4, S5, transitive, or symmetric frames);
  - validity or model checking of `MINC_1` / `ML(▽)`.
- All witness trees constructed in Step 4 have finite depth `≤ md(φ)` and finite branching `≤ |φ|`, so general and finite satisfiability coincide for all problems proved here.
