# Undecidability of Strict Modal Team Logic at Modal Depth 1 (`MTL_1(∨_s, □)`)

**Target:** Open question in Martin Lück, *"Canonical Models and the Complexity of Modal Team Logic"*, `arXiv:1709.05253v5` / *LMCS* **15**(2:2), 2019 (`doi:10.23638/LMCS-15(2:2)2019`), `Theorem \ref{thm:complexity-strict}` (`main.tex` L2597–2624) and `Conclusion` (`main.tex` L2742–2744):
- What is the upper bound for `SAT` and `VAL` of strict `MTL(∨_s, □)` and `MTL_k(∨_s, □)` (where `∨_s` is strict splitting disjunction, `◇` and `◇_s` are omitted, and only `□` is allowed)?
- Do the lower bounds still hold in strict semantics on reflexive-transitive (`S4`) frames?

**Result (Main Theorem):** No elementary — indeed no recursive — upper bound exists once modal depth reaches `k = 1`, even without `◇`/`◇_s` and even on reflexive-transitive (`S4`) frames. For **every** frame class `𝒞` with `S4 ⊆ 𝒞 ⊆ K` (in particular `K, D, T, K4, D4, S4`):
1. `SAT(MTL_1(∨_s, □), 𝒞)` is **`Π_1^0`-hard** (hence undecidable);
2. `FinSAT(MTL_1(∨_s, □), 𝒞)` is **`Σ_1^0`-complete** (hence undecidable);
3. `FinSAT(MTL_1(∨_s, □), 𝒞)` and `co-SAT(MTL_1(∨_s, □), 𝒞)` are **recursively inseparable** (Trakhtenbrot-style strengthening);
4. `VAL(MTL_1(∨_s, □), 𝒞)` is **`Σ_1^0`-hard** and `FinVAL(MTL_1(∨_s, □), 𝒞)` is **`Π_1^0`-complete** (both under Lück's all-teams definition and under nonempty-team-only semantics).

By inclusion, the same hardness and undecidability hold for every `MTL_k(∨_s, □)` with `k ≥ 1`, for unbounded-depth `MTL(∨_s, □)`, and for full strict modal team logic `MTL_k(∨_s, □, ◇_s)` and `MTL(∨_s, □, ◇_s)` (in fact, our formula uses only propositional `ML_0` atoms — no `◇`, `◇_s`, or classical `□`/`◇` at all — and `□` only at modal depth `1`).

---

## 1. Exact Syntax and Strict Team Semantics

Following Lück (`arXiv:1709.05253v5`, Section 2 and Section 6.1, `main.tex` L424–478, L2558–2595):

- Classical propositional formulas `ML_0` over a finite set of variables `Φ`:
  `α ::= ⊤ | p | ¬α | α ∧ α | α ∨ α`, with `⊥ := ¬⊤`.
  (Our construction uses only `⊤`, `⊥`, `p`, `¬p`, `∧`, `∨` — literal negation normal form `ML_0`.)
- Formulas of `MTL_1(∨_s, □)` (modal depth `≤ 1`, strict disjunction `∨_s`, no `∨`, no `◇`, no `◇_s`):
  `φ ::= α | ~φ | φ ∧ φ | φ ∨_s φ | □φ` (subject to `md(φ) ≤ 1`),
  where `md(α) = 0` for `α ∈ ML_0`, `md(~φ) = md(φ)`, `md(φ ∧ ψ) = md(φ ∨_s ψ) = max{md(φ), md(ψ)}`, and `md(□φ) = md(φ) + 1`.
- A **Kripke structure** over `Φ` is `𝒦 = (W, R, V)` with `W` a (possibly infinite) set of worlds, `R ⊆ W × W`, and `V : Φ → 𝒫(W)`.
- Teams are **sets** `T ⊆ W` (not multisets). For `T ⊆ W`, `RT := {v ∈ W | ∃w ∈ T, (w, v) ∈ R}` (a set, so shared successors appear once). Write `Rw := R{w}`.
- Strict team semantics:
  - `(𝒦, T) ⊨ α` (`α ∈ ML_0`) iff `∀w ∈ T : (𝒦, w) ⊨ α` (in particular, `(𝒦, ∅) ⊨ α` is **true** for every `α ∈ ML_0`, including `α = ⊥`).
  - `(𝒦, T) ⊨ ~φ` iff `(𝒦, T) ⊭ φ`.
  - `(𝒦, T) ⊨ φ ∧ ψ` iff `(𝒦, T) ⊨ φ` and `(𝒦, T) ⊨ ψ`.
  - `(𝒦, T) ⊨ φ ∨_s ψ` iff `∃S, U ⊆ T` with `S ∪ U = T`, `S ∩ U = ∅`, `(𝒦, S) ⊨ φ`, and `(𝒦, U) ⊨ ψ`.
  - `(𝒦, T) ⊨ □φ` iff `(𝒦, RT) ⊨ φ`.
- For a frame class `𝒞`:
  - `φ ∈ SAT(ℒ, 𝒞)` iff there exist `𝒦 = (W, R, V)` with `(W, R) ∈ 𝒞` and a team `T ⊆ W` such that `(𝒦, T) ⊨ φ`.
  - `φ ∈ FinSAT(ℒ, 𝒞)` is the same restricted to finite `W`.
  - `φ ∈ VAL(ℒ, 𝒞)` iff `(𝒦, T) ⊨ φ` for all `𝒦` with `(W, R) ∈ 𝒞` and all `T ⊆ W` (`FinVAL`: finite `W`).
  - The frame classes `K` (all frames), `D` (serial), `T` (reflexive), `K4` (transitive), `D4` (serial and transitive), and `S4` (reflexive and transitive) satisfy `S4 ⊆ 𝒞 ⊆ K` (every reflexive frame is serial).

*(Remark on non-empty teams: Lück notes on `main.tex` L474–478 that team semantics sometimes restricts to `T ≠ ∅`. Since our formula `φ_Τ` contains the conjunct `E⊤ := ~⊥`, it is never satisfied by `∅`, so all four problems behave identically whether `∅` is included or excluded.)*

---

## 2. Definable Macros in `MTL_0(∨_s)` and `MTL_1(∨_s, □)`

Fix any Kripke structure `𝒦 = (W, R, V)` and any team `T ⊆ W` (empty, singleton, finite, or infinite). For `α ∈ ML_0`, write `⟦α⟧ := {w ∈ W | (𝒦, w) ⊨ α}`.

| Macro | Definition | Exact Semantics on `(𝒦, T)` | `md` |
| --- | --- | --- | --- |
| `E⊤` | `~⊥` | `\|T\| ≥ 1` | `0` |
| `two` | `E⊤ ∨_s E⊤` | `\|T\| ≥ 2` | `0` |
| `sing` | `E⊤ ∧ ~two` | `\|T\| = 1` | `0` |
| `pair` | `two ∧ ~(two ∨_s E⊤)` | `\|T\| = 2` | `0` |
| `count_{=1}(α)` | `(sing ∧ α) ∨_s ¬α` | `\|T ∩ ⟦α⟧\| = 1` | `0` |
| `existsSub(ψ)` | `ψ ∨_s ⊤` | `∃S ⊆ T : (𝒦, S) ⊨ ψ` | `md(ψ)` |
| `forallSub(ψ)` | `~existsSub(~ψ)` | `∀S ⊆ T : (𝒦, S) ⊨ ψ` | `md(ψ)` |
| `imp(φ, ψ)` | `~(φ ∧ ~ψ)` | `(𝒦, T) ⊨ φ ⇒ (𝒦, T) ⊨ ψ` | `max(md)` |
| `pairOf(α, β)` | `(sing ∧ α) ∨_s (sing ∧ β)` | `∃x, y ∈ T : x ≠ y, T = {x, y}, x ∈ ⟦α⟧, y ∈ ⟦β⟧` | `0` |
| `subPair(α, β, ψ)` | `existsSub(pairOf(α, β) ∧ ψ)` | `∃x ≠ y ∈ T : x ∈ ⟦α⟧, y ∈ ⟦β⟧, ({x, y}) ⊨ ψ` | `md(ψ)` |
| `quad(α_0, α_1, α_2, α_3)` | `((sing ∧ α_0) ∨_s (sing ∧ α_1)) ∨_s ((sing ∧ α_2) ∨_s (sing ∧ α_3))` | `∃` pairwise distinct `x_0, x_1, x_2, x_3 ∈ T : T = {x_0,x_1,x_2,x_3}, x_r ∈ ⟦α_r⟧` | `0` |

**Verification of each macro (all cardinalities of `T`):**
- `E⊤`: `(𝒦, T) ⊨ ⊥` iff `∀w ∈ T : w ⊨ ⊥`, i.e., `T = ∅`. Thus `T ⊨ ~⊥` iff `T ≠ ∅`.
- `two`: `T = S ⊔ U` with both `S, U` nonempty iff `|T| ≥ 2` (if `|T| ≥ 2`, pick `w ∈ T` and take `{w} ⊔ (T \ {w})`).
- `sing`: `|T| ≥ 1` and not `|T| ≥ 2`, iff `|T| = 1`.
- `pair`: `T ⊨ two ∨_s E⊤` iff `∃S ⊔ U = T` with `|S| ≥ 2` and `|U| ≥ 1`, iff `|T| ≥ 3`. Thus `pair` holds iff `|T| = 2`.
- `count_{=1}(α)`: If `T ∩ ⟦α⟧ = {u}`, set `S = {u}` and `U = T \ {u}`; then `S ∩ U = ∅`, `S ∪ U = T`, `S ⊨ sing ∧ α`, and `U ⊨ ¬α` (vacuously if `U = ∅`). Conversely, if `T = S ⊔ U` with `S ⊨ sing ∧ α` and `U ⊨ ¬α`, then `S = {u}` for some `u ∈ T ∩ ⟦α⟧`, while `U = T \ {u}` is disjoint from `⟦α⟧`, so `T ∩ ⟦α⟧ = {u}`.
- `existsSub(ψ)`: Every `U ⊆ T` satisfies `U ⊨ ⊤` (including `U = ∅`). Thus `T = S ⊔ U` with `S ⊨ ψ` and `U ⊨ ⊤` iff `S ⊨ ψ` for some `S ⊆ T` (with `U = T \ S` forced).
- `forallSub(ψ)`: Dual of `existsSub` via team negation `~`.
- `imp(φ, ψ)`: `¬((T ⊨ φ) ∧ ¬(T ⊨ ψ))` iff `(T ⊨ φ ⇒ T ⊨ ψ)`.
- `pairOf(α, β)`: `T = S_1 ⊔ S_2` with `S_1 = {x}`, `x ∈ ⟦α⟧`, `S_2 = {y}`, `y ∈ ⟦β⟧` iff `T = {x, y}` with `x ≠ y`, `x ∈ ⟦α⟧`, `y ∈ ⟦β⟧`. When `⟦α⟧ ∩ ⟦β⟧ ∩ T = ∅`, the roles of `x` and `y` are uniquely determined.
- `quad(...)`: By associativity of disjoint union, `T` partitions into 4 singletons `{x_0}, {x_1}, {x_2}, {x_3}` with `x_r ∈ ⟦α_r⟧` (pairwise distinct since the partition is disjoint).

Every macro obeys Lück's strict semantics identically on finite and infinite teams alike.

---

## 3. Wang Tiles and Recursively Inseparable Decision Problems

A **Wang tile set** is a finite set `Τ` of tuples `t = (east(t), west(t), north(t), south(t)) ∈ C^4` over a finite color set `C`.
- A valid **`ℤ^2`-tiling** (resp. **`ℕ × ℕ`-tiling**) is a map `π : ℤ^2 → Τ` (resp. `ℕ^2 → Τ`) such that for all `(a, b)` in the domain:
  `east(π(a, b)) = west(π(a + 1, b))` and `north(π(a, b)) = south(π(a, b + 1))`.
- A valid **`M × N` torus tiling** (`M, N ≥ 1`) is a map `π : (ℤ/Mℤ) × (ℤ/Nℤ) → Τ` satisfying the same equations modulo `M` and `N`. Equivalently, it is a `ℤ^2`-tiling invariant under `(M, 0)` and `(0, N)`.

Define:
- `Tiling := {Τ | Τ admits an ℕ × ℕ-tiling}`,
- `NoTiling := {Τ | Τ admits no ℕ × ℕ-tiling}`,
- `PeriodicTiling := {Τ | Τ admits an M × N torus tiling for some M, N ≥ 1}`.

**Standard facts used (proved self-containedly where elementary):**
1. *(Compactness / König's Lemma)* `Τ` tiles `ℕ × ℕ` iff `Τ` tiles `ℤ^2` iff `Τ` tiles `[-n, n]^2` for every `n ≥ 0`.
   *Proof:* Clearly `ℤ^2` ⇒ `ℕ × ℕ` ⇒ `[-n, n]^2` (by translation). Conversely, arrange all valid tilings of `[-n, n]^2` (`n ≥ 0`) as a finitely branching tree ordered by restriction (since `|Τ| < ∞`). If every level is nonempty, König's Lemma yields an infinite branch whose union is a valid `ℤ^2`-tiling. (Hence `NoTiling` is `Σ_1^0` and `Tiling` is `Π_1^0`.)
2. *(Doubly periodic ⇒ rectangular torus)* If a `ℤ^2`-tiling `π` is invariant under two linearly independent vectors `u = (u_1, u_2), v = (v_1, v_2) ∈ ℤ^2`, let `D := |u_1 v_2 - u_2 v_1| ≥ 1`. Since `v_2 u - u_2 v = (u_1 v_2 - u_2 v_1, 0) = ±(D, 0)` and `-v_1 u + u_1 v = (0, u_1 v_2 - u_2 v_1) = ±(0, D)` both lie in `ℤu + ℤv`, `π` is invariant under `(D, 0)` and `(0, D)`, giving a `D × D` torus tiling.
3. *(Berger 1966; Gurevich–Koryakov 1972)* `Tiling` is **`Π_1^0`-complete** (Berger, *Mem. AMS* **66**, 1966), and the two disjoint `Σ_1^0` sets `PeriodicTiling` and `NoTiling` are **recursively inseparable** (Gurevich & Koryakov, *Siberian Math. J.* **13**(2):319–321, 1972, `doi:10.1007/BF00971620`).

---

## 4. The Reduction `Τ ↦ φ_Τ ∈ MTL_1(∨_s, □)`

If `Τ = ∅`, set `φ_∅ := E⊤ ∧ ⊥`, which is unsatisfiable on every `(𝒦, T)` (and has `md = 0`).

Now assume `Τ ≠ ∅`. Let indices `i, j` range over `ℤ/3ℤ = {0, 1, 2}` (arithmetic modulo `3`; note `i, i+1, i-1` are pairwise distinct for every `i`). Use the `15 + |Τ|` propositional variables:
- `9` grid-color variables: `c_{i,j}` for `(i, j) ∈ (ℤ/3ℤ)^2`.
  Abbreviate `h_i := ⋁_{j ∈ ℤ/3ℤ} c_{i,j}` and `v_j := ⋁_{i ∈ ℤ/3ℤ} c_{i,j}` (both in `ML_0`).
- `6` edge-marker variables: `p_{H,i}` and `p_{V,j}` for `i, j ∈ ℤ/3ℤ`.
- `|Τ|` tile variables: one variable `t` for each tile `t ∈ Τ`.

Define `φ_Τ` as the conjunction of the following axioms (every `□` wraps an `MTL_0(∨_s)` formula, so `md(φ_Τ) = 1`):

- **Axiom 0 (Non-emptiness, `md = 0`):**
  `Ax_0 := E⊤`.

- **Axiom 1 (Unique color, unique tile, and clean `T_0`, `md = 0`):**
  Purely propositional `ML_0` formula requiring every world `w ∈ T_0` to satisfy:
  1. exactly one `c_{i,j}`: `(⋁_{i,j} c_{i,j}) ∧ ⋀_{(i,j) ≠ (i',j')} (¬c_{i,j} ∨ ¬c_{i',j'})`;
  2. exactly one `t ∈ Τ`: `(⋁_{t ∈ Τ} t) ∧ ⋀_{t ≠ t' ∈ Τ} (¬t ∨ ¬t')`;
  3. no edge marker: `⋀_{i ∈ ℤ/3ℤ} (¬p_{H,i} ∧ ¬p_{V,i})`.

  *(Item 3 is used in the completeness construction on reflexive-transitive `S4` frames so that `w ∈ T_0` never counts itself as an edge marker.)*

- **Axiom 2 (Exact edge-marker degrees, `md = 1`):**
  For each `(i, j) ∈ (ℤ/3ℤ)^2`:
  ```
  Ax_2(i, j) := forallSub(imp(sing ∧ c_{i,j},
      □ count_{=1}(p_{H,i})   ∧ □ count_{=1}(p_{H,i-1}) ∧ □ ¬p_{H,i+1}
    ∧ □ count_{=1}(p_{V,j})   ∧ □ count_{=1}(p_{V,j-1}) ∧ □ ¬p_{V,j+1}))
  ```
  Let `Ax_2 := ⋀_{i,j} Ax_2(i, j)`.

- **Axiom 3 (Injectivity of edge markers, `md = 1`):**
  For each `(i, j) ∈ (ℤ/3ℤ)^2`:
  ```
  Ax_3H_out(i, j) := forallSub(imp(pair ∧ c_{i,j},   ~□ count_{=1}(p_{H,i})))
  Ax_3H_in(i, j)  := forallSub(imp(pair ∧ c_{i+1,j}, ~□ count_{=1}(p_{H,i})))
  Ax_3V_out(i, j) := forallSub(imp(pair ∧ c_{i,j},   ~□ count_{=1}(p_{V,j})))
  Ax_3V_in(i, j)  := forallSub(imp(pair ∧ c_{i,j+1}, ~□ count_{=1}(p_{V,j})))
  ```
  Let `Ax_3` be the conjunction of all `36` formulas.

- **Axiom 4 (Totality and surjectivity of `H` and `V`, `md = 1`):**
  For any two distinct colors `a, b` and marker `p`, define the helper formula:
  ```
  matchAll(a, b, p) := ~(
      (  (a ∨ b)
       ∧ count_{=1}(a)
       ∧ ~subPair(a, b, □ count_{=1}(p)) )
    ∨_s ¬b )
  ```
  For each `(i, j) ∈ (ℤ/3ℤ)^2`:
  ```
  Ax_4(i, j) :=
      matchAll(c_{i,j},   c_{i+1,j}, p_{H,i})
    ∧ matchAll(c_{i+1,j}, c_{i,j},   p_{H,i})
    ∧ matchAll(c_{i,j},   c_{i,j+1}, p_{V,j})
    ∧ matchAll(c_{i,j+1}, c_{i,j},   p_{V,j})
  ```
  Let `Ax_4 := ⋀_{i,j} Ax_4(i, j)`.

- **Axiom 5 (Commutativity of `H` and `V`, `md = 1`):**
  For each `(i, j) ∈ (ℤ/3ℤ)^2`:
  ```
  Ax_5(i, j) := forallSub(imp(
      quad(c_{i,j}, c_{i+1,j}, c_{i,j+1}, c_{i+1,j+1})
        ∧ subPair(c_{i,j},   c_{i+1,j},   □ count_{=1}(p_{H,i}))
        ∧ subPair(c_{i,j},   c_{i,j+1},   □ count_{=1}(p_{V,j}))
        ∧ subPair(c_{i+1,j}, c_{i+1,j+1}, □ count_{=1}(p_{V,j})),
      subPair(c_{i,j+1}, c_{i+1,j+1}, □ count_{=1}(p_{H,i}))
  ))
  ```
  Let `Ax_5 := ⋀_{i,j} Ax_5(i, j)`.

- **Axiom 6 (Wang tile matching, `md = 1`):**
  ```
  Ax_6H := ⋀_{i ∈ ℤ/3ℤ} ⋀_{t_1, t_2 ∈ Τ : east(t_1) ≠ west(t_2)}
             forallSub(imp(pairOf(h_i ∧ t_1, h_{i+1} ∧ t_2), ~□ count_{=1}(p_{H,i})))
  Ax_6V := ⋀_{j ∈ ℤ/3ℤ} ⋀_{t_1, t_2 ∈ Τ : north(t_1) ≠ south(t_2)}
             forallSub(imp(pairOf(v_j ∧ t_1, v_{j+1} ∧ t_2), ~□ count_{=1}(p_{V,j})))
  ```
  Let `Ax_6 := Ax_6H ∧ Ax_6V`.

Set `φ_Τ := Ax_0 ∧ Ax_1 ∧ Ax_2 ∧ Ax_3 ∧ Ax_4 ∧ Ax_5 ∧ Ax_6`.

**Syntactic checks:**
- `φ_Τ ∈ MTL_1(∨_s, □)`: zero occurrences of `∨`, `◇`, `◇_s`, or classical `□`/`◇`; modal depth is exactly `1` (for `Τ ≠ ∅`).
- Size: `O(|Τ|^2)` (`Ax_0`–`Ax_5` have `O(1)` size; `Ax_1` and `Ax_6` have `O(|Τ|^2)` size). The map `Τ ↦ φ_Τ` is computable in deterministic logspace (hence polynomial time).

---

## 5. Proof of Correctness

### Key Helper Lemma (Behavior of `matchAll`)

**Lemma 1.** Let `(𝒦, T_0)` satisfy `Ax_1`, let `a, b` be distinct grid colors `c_{i,j} ≠ c_{i',j'}`, and let `p` be any edge-marker variable. Then:
`(𝒦, T_0) ⊨ matchAll(a, b, p)` if and only if
`∀x ∈ T_0 ∩ ⟦a⟧, ∃y ∈ T_0 ∩ ⟦b⟧ : (𝒦, {x, y}) ⊨ □ count_{=1}(p)`.

*Proof.* Write `A := (a ∨ b) ∧ count_{=1}(a) ∧ ~subPair(a, b, □ count_{=1}(p))`. By definition, `(𝒦, T_0) ⊭ matchAll(a, b, p)` iff there is a disjoint partition `T_0 = S ⊔ U` with `S ⊨ A` and `U ⊨ ¬b`.

- `(⇒)` Suppose `T_0 = S ⊔ U` with `S ⊨ A` and `U ⊨ ¬b`. Since `U ⊨ ¬b`, we have `U ∩ ⟦b⟧ = ∅`, so `T_0 ∩ ⟦b⟧ ⊆ S`. Since `S ⊨ count_{=1}(a)`, there is a unique `x ∈ S ∩ ⟦a⟧`. Since `S ⊨ a ∨ b` and `⟦a⟧ ∩ ⟦b⟧ ∩ T_0 = ∅` (by `Ax_1`), every element of `S \ {x}` lies in `T_0 ∩ ⟦b⟧`. Combined with `T_0 ∩ ⟦b⟧ ⊆ S`, we get `S = {x} ∪ (T_0 ∩ ⟦b⟧)`. Any two-element subset of `S` matching `pairOf(a, b)` is therefore of the form `{x, y}` for some `y ∈ T_0 ∩ ⟦b⟧` (with `y ≠ x` since `a ≠ b` on `T_0`). Since `S ⊨ ~subPair(a, b, □ count_{=1}(p))`, no `y ∈ T_0 ∩ ⟦b⟧` satisfies `({x, y}) ⊨ □ count_{=1}(p)`. (Notice this holds even when `T_0 ∩ ⟦b⟧ = ∅`, in which case `S = {x}` still violates `∃y ∈ T_0 ∩ ⟦b⟧`.)
- `(⇐)` Conversely, suppose some `x ∈ T_0 ∩ ⟦a⟧` has no `y ∈ T_0 ∩ ⟦b⟧` with `({x, y}) ⊨ □ count_{=1}(p)`. Set `S := {x} ∪ (T_0 ∩ ⟦b⟧)` and `U := T_0 \ S`. Then `S ∪ U = T_0`, `S ∩ U = ∅`, and `U ∩ ⟦b⟧ = ∅`, so `U ⊨ ¬b` (vacuously if `U = ∅`). Every world in `S` lies in `⟦a ∨ b⟧`. Since `⟦a⟧ ∩ ⟦b⟧ ∩ T_0 = ∅`, we have `S ∩ ⟦a⟧ = {x}`, so `S ⊨ count_{=1}(a)`. Finally, any subteam `P ⊆ S` satisfying `pairOf(a, b)` must equal `{x, y}` for some `y ∈ T_0 ∩ ⟦b⟧`, which by assumption fails `□ count_{=1}(p)`. Thus `S ⊨ A`, so `T_0 ⊨ A ∨_s ¬b`, i.e., `T_0 ⊭ matchAll(a, b, p)`. ∎

### Lemma 2 (Soundness — arbitrary frames `K`, finite or infinite)

**Lemma 2.** Let `𝒦 = (W, R, V)` be any Kripke structure and `T_0 ⊆ W` with `(𝒦, T_0) ⊨ φ_Τ`.
1. `Τ` admits a valid `ℤ^2`-tiling (hence an `ℕ × ℕ`-tiling).
2. If `W` (or merely `T_0`) is finite, then `Τ` admits a valid finite `M × N` torus tiling for some `M, N ≥ 1`.

*Proof.* If `Τ = ∅`, `φ_∅ = E⊤ ∧ ⊥` is unsatisfiable, so both claims hold vacuously. Assume `Τ ≠ ∅`.

By `Ax_0`, `T_0 ≠ ∅`; fix some `x_0 ∈ T_0`. By `Ax_1`, every `w ∈ T_0` has a unique color `(h(w), v(w)) ∈ (ℤ/3ℤ)^2` and a unique tile `τ(w) ∈ Τ`. Write `T^{(i,j)} := {w ∈ T_0 | h(w) = i, v(w) = j}`.

By `Ax_2`, for every `x ∈ T^{(i,j)}`, evaluating `Ax_2(i, j)` on the singleton subteam `{x}` gives unique worlds:
- `e_{H,i}(x) ∈ R(x) ∩ V(p_{H,i})` and `e_{H,i-1}(x) ∈ R(x) ∩ V(p_{H,i-1})`,
- `e_{V,j}(x) ∈ R(x) ∩ V(p_{V,j})` and `e_{V,j-1}(x) ∈ R(x) ∩ V(p_{V,j-1})`.

*(Set-union characterization of shared edge markers.)* For any `x ∈ T^{(i,j)}` and `y ∈ T^{(i+1,j)}`,
`R{x, y} ∩ V(p_{H,i}) = (Rx ∩ V(p_{H,i})) ∪ (Ry ∩ V(p_{H,i})) = {e_{H,i}(x), e_{H,i}(y)}`.
Since `R{x, y}` is a set, this intersection has cardinality `1` if and only if `e_{H,i}(x) = e_{H,i}(y)`. Thus:
`(𝒦, {x, y}) ⊨ □ count_{=1}(p_{H,i})  ⟺  e_{H,i}(x) = e_{H,i}(y)`.    (★_H)

Similarly, for any distinct `x_1, x_2 ∈ T^{(i,j)}`, `R{x_1, x_2} ∩ V(p_{H,i}) = {e_{H,i}(x_1), e_{H,i}(x_2)}`, so `Ax_3H_out(i, j)` implies `e_{H,i}(x_1) ≠ e_{H,i}(x_2)` (i.e., `e_{H,i}` is injective on `T^{(i,j)}`). Symmetrically, `Ax_3H_in(i, j)` implies `e_{H,i}` is injective on `T^{(i+1,j)}`.

Define the relation `H_{i,j} ⊆ T^{(i,j)} × T^{(i+1,j)}` by `(x, y) ∈ H_{i,j} ⟺ e_{H,i}(x) = e_{H,i}(y)`.
- Injectivity of `e_{H,i}` on `T^{(i,j)}` and `T^{(i+1,j)}` ensures `H_{i,j}` is both functional and injective (a partial bijection).
- By `Ax_4(i, j)` and Lemma 1 applied to `matchAll(c_{i,j}, c_{i+1,j}, p_{H,i})` and `(★_H)`, for every `x ∈ T^{(i,j)}` there exists `y ∈ T^{(i+1,j)}` with `(x, y) ∈ H_{i,j}`.
- Symmetrically, `matchAll(c_{i+1,j}, c_{i,j}, p_{H,i})` guarantees every `y ∈ T^{(i+1,j)}` has some `x ∈ T^{(i,j)}` with `(x, y) ∈ H_{i,j}`.

Hence `H_{i,j}` is the graph of a bijection `T^{(i,j)} → T^{(i+1,j)}` for every `(i, j) ∈ (ℤ/3ℤ)^2`. Because `{T^{(i,j)}}_{(i,j) ∈ (ℤ/3ℤ)^2}` partitions `T_0`, taking the union of these bijections yields a bijection `f_H : T_0 → T_0` satisfying `h(f_H(x)) = h(x) + 1` and `v(f_H(x)) = v(x)` for all `x ∈ T_0`.

By the exact same argument using `p_{V,j}`, `Ax_3V_out`, `Ax_3V_in`, and the two `V`-conjuncts of `Ax_4(i, j)`, we obtain a bijection `f_V : T_0 → T_0` satisfying `h(f_V(x)) = h(x)`, `v(f_V(x)) = v(x) + 1`, and `(𝒦, {x, f_V(x)}) ⊨ □ count_{=1}(p_{V,v(x)})` for all `x ∈ T_0`.

*(Commutativity: `f_H ∘ f_V = f_V ∘ f_H`.)* Take any `x ∈ T_0`, and let `(i, j) := (h(x), v(x))`. Set `y := f_H(x) ∈ T^{(i+1,j)}`, `z := f_V(x) ∈ T^{(i,j+1)}`, and `w := f_V(y) ∈ T^{(i+1,j+1)}`. Because `i ≠ i+1` and `j ≠ j+1` in `ℤ/3ℤ`, the four colors `(i,j), (i+1,j), (i,j+1), (i+1,j+1)` are pairwise distinct, so `Q := {x, y, z, w} ⊆ T_0` has cardinality `4` and satisfies `quad(c_{i,j}, c_{i+1,j}, c_{i,j+1}, c_{i+1,j+1})`. By construction, `{x, y} ⊨ □ count_{=1}(p_{H,i})`, `{x, z} ⊨ □ count_{=1}(p_{V,j})`, and `{y, w} ⊨ □ count_{=1}(p_{V,j})`, so `Q` satisfies all three `subPair` premises of `Ax_5(i, j)`. Applying `Ax_5(i, j)` to `Q` yields `Q ⊨ subPair(c_{i,j+1}, c_{i+1,j+1}, □ count_{=1}(p_{H,i}))`. Since the unique subset of `Q` matching `pairOf(c_{i,j+1}, c_{i+1,j+1})` is `{z, w}`, we obtain `{z, w} ⊨ □ count_{=1}(p_{H,i})`, hence `(z, w) ∈ H_{i,j+1}` by `(★_H)`. Because `H_{i,j+1}` is the graph of `f_H` on `T^{(i,j+1)}`, `w = f_H(z)`, i.e., `f_V(f_H(x)) = f_H(f_V(x))`.

*(Extracting the tiling.)* Since `f_H` and `f_V` are commuting bijections on `T_0`, their integer powers commute: `f_H^a(f_V^b(x)) = f_V^b(f_H^a(x))` for all `a, b ∈ ℤ` and `x ∈ T_0`. Define `π : ℤ^2 → Τ` by:
`π(a, b) := τ(f_H^a(f_V^b(x_0)))`.

For any `(a, b) ∈ ℤ^2`, put `x := f_H^a(f_V^b(x_0))`, `i := h(x)`, and `y := f_H^{a+1}(f_V^b(x_0)) = f_H(x)`. Then `x ∈ ⟦h_i ∧ π(a, b)⟧`, `y ∈ ⟦h_{i+1} ∧ π(a+1, b)⟧`, `x ≠ y`, and `({x, y}) ⊨ □ count_{=1}(p_{H,i})`. By `Ax_6H` applied to `{x, y}`, we cannot have `east(π(a, b)) ≠ west(π(a+1, b))`, so `east(π(a, b)) = west(π(a+1, b))`. Symmetrically, taking `z := f_H^a(f_V^{b+1}(x_0)) = f_V(x)` (using commutativity!) and applying `Ax_6V` to `{x, z}` gives `north(π(a, b)) = south(π(a, b+1))`. Thus `π` is a valid `ℤ^2`-tiling (proving claim 1).

*(Finite case.)* If `T_0` is finite, `f_H` and `f_V` are permutations of a finite set, so there exist integers `M, N ≥ 1` such that `f_H^M(x_0) = x_0` and `f_V^N(x_0) = x_0` (namely, the cycle lengths of `x_0` under `f_H` and `f_V`; note also `3 | M` and `3 | N` because `h(f_H^M(x_0)) = h(x_0) + M mod 3`). Using commutativity, for all `a, b ∈ ℤ`:
- `π(a + M, b) = τ(f_H^a(f_V^b(f_H^M(x_0)))) = τ(f_H^a(f_V^b(x_0))) = π(a, b)`,
- `π(a, b + N) = τ(f_H^a(f_V^b(f_V^N(x_0)))) = τ(f_H^a(f_V^b(x_0))) = π(a, b)`.
Therefore `π` descends to a valid `M × N` torus tiling (proving claim 2). ∎

### Lemma 3 (Completeness — on reflexive-transitive `S4` frames)

**Lemma 3.**
1. If `Τ ∈ Tiling`, then `φ_Τ ∈ SAT(MTL_1(∨_s, □), S4)` (hence in `SAT(MTL_1(∨_s, □), 𝒞)` for every `𝒞` with `S4 ⊆ 𝒞 ⊆ K`).
2. If `Τ ∈ PeriodicTiling`, then `φ_Τ ∈ FinSAT(MTL_1(∨_s, □), S4)` (hence in `FinSAT(MTL_1(∨_s, □), 𝒞)` for every `𝒞` with `S4 ⊆ 𝒞 ⊆ K`).

*Proof.* First note `Τ ≠ ∅` whenever `Τ` admits a tiling. We give a unified construction over an abelian group `G = A × B`, where:
- In case (1), by König's Lemma `Τ` admits a `ℤ^2`-tiling `π`; take `A = B = ℤ` and `G = ℤ^2`.
- In case (2), `Τ` admits an `M × N` torus tiling `π_0` (`M, N ≥ 1`). Set `M' := 3M`, `N' := 3N`, take `A = ℤ/M'ℤ`, `B = ℤ/N'ℤ`, `G = A × B`, and lift `π(a, b) := π_0(a mod M, b mod N)`. Since `3 | M'` and `3 | N'`, the projections `a ↦ a mod 3` and `b ↦ b mod 3` are well-defined on `A` and `B`, and `|A|, |B| ≥ 3` ensures `a - 1, a, a + 1` are pairwise distinct in `A` and `b - 1, b, b + 1` are pairwise distinct in `B`.

Define the Kripke structure `𝒦 = (W, R, V)` and team `T_0`:
- `T_0 := G`, and `W_1 := {h_{a,b} | (a, b) ∈ G} ⊔ {v_{a,b} | (a, b) ∈ G}` (fresh distinct worlds). Set `W := T_0 ⊔ W_1`. (In case (2), `|W| = 3|G| = 27MN < ∞`.)
- Accessibility relation:
  `R := {(w, w) | w ∈ W} ∪ {((a, b), h_{a,b}), ((a, b), h_{a-1,b}), ((a, b), v_{a,b}), ((a, b), v_{a,b-1}) | (a, b) ∈ G}`.
- Valuation:
  - `V(c_{i,j}) := {(a, b) ∈ G | a ≡ i (mod 3), b ≡ j (mod 3)}`,
  - `V(t) := {(a, b) ∈ G | π(a, b) = t}` for `t ∈ Τ`,
  - `V(p_{H,i}) := {h_{a,b} ∈ W_1 | a ≡ i (mod 3)}` for `i ∈ ℤ/3ℤ`,
  - `V(p_{V,j}) := {v_{a,b} ∈ W_1 | b ≡ j (mod 3)}` for `j ∈ ℤ/3ℤ`.

*(Frame class `S4`.)* `R` is reflexive by definition. For transitivity, suppose `(u, v) ∈ R` and `(v, w) ∈ R`. If `u = v` or `v = w`, then `(u, w) ∈ R` immediately. Otherwise `u ≠ v` forces `u ∈ T_0` and `v ∈ W_1`; however, every `v ∈ W_1` satisfies `Rv = {v}`, contradicting `v ≠ w`. Thus `(W, R) ∈ S4` (and hence also in `D4, K4, T, D, K`).

*(Verification of `Ax_0`–`Ax_6` on `(𝒦, T_0)`.)*
- **`Ax_0`:** `(0, 0) ∈ G = T_0`, so `T_0 ≠ ∅`.
- **`Ax_1`:** Every `(a, b) ∈ G` has unique color `(a mod 3, b mod 3)`, unique tile `π(a, b)`, and lies in no `V(p_{H,i})` or `V(p_{V,j})` (since those are subsets of `W_1`, disjoint from `T_0`).
- **`Ax_2`:** For `x = (a, b) ∈ G` with `a ≡ i, b ≡ j (mod 3)`, `Rx = {(a, b), h_{a,b}, h_{a-1,b}, v_{a,b}, v_{a,b-1}}`. Since `i, i-1, i+1` are pairwise distinct mod `3` and `(a, b), v_{a,b}, v_{a,b-1} ∉ V(p_{H,r})`, we have `Rx ∩ V(p_{H,i}) = {h_{a,b}}`, `Rx ∩ V(p_{H,i-1}) = {h_{a-1,b}}`, and `Rx ∩ V(p_{H,i+1}) = ∅`. Symmetrically, `Rx ∩ V(p_{V,j}) = {v_{a,b}}`, `Rx ∩ V(p_{V,j-1}) = {v_{a,b-1}}`, and `Rx ∩ V(p_{V,j+1}) = ∅`.
- **`Ax_3`:** For distinct `x_1 = (a_1, b_1), x_2 = (a_2, b_2) ∈ T^{(i,j)}`, `e_{H,i}(x_1) = h_{a_1,b_1} ≠ h_{a_2,b_2} = e_{H,i}(x_2)` (since `G` indexes `h_{a,b}` bijectively), so `R{x_1, x_2} ∩ V(p_{H,i})` has size `2 ≠ 1`. Similarly for `T^{(i+1,j)}` (`h_{a_1-1,b_1} ≠ h_{a_2-1,b_2}` since `(a, b) ↦ (a-1, b)` is a bijection on `G`), and symmetrically for `p_{V,j}`.
- **`Ax_4`:** By Lemma 1, for every `x = (a, b) ∈ T^{(i,j)}`, `y = (a+1, b) ∈ T^{(i+1,j)}` satisfies `e_{H,i}(x) = h_{a,b} = e_{H,i}(y)` (and `x ≠ y` since `|A| ≥ 3`). For every `y = (a, b) ∈ T^{(i+1,j)}`, `x = (a-1, b) ∈ T^{(i,j)}` satisfies `e_{H,i}(x) = h_{a-1,b} = e_{H,i}(y)`. Symmetrically for `p_{V,j}` using `(a, b ± 1)`.
- **`Ax_5`:** Let `Q = {x, y, z, w} ⊆ T_0` satisfy `quad(c_{i,j}, c_{i+1,j}, c_{i,j+1}, c_{i+1,j+1})` and the three premises. Write `x = (a, b)`. Then `e_{H,i}(x) = e_{H,i}(y)` gives `h_{a,b} = h_{a_y-1, b_y}`, forcing `y = (a+1, b)`. Similarly `e_{V,j}(x) = e_{V,j}(z)` forces `z = (a, b+1)`, and `e_{V,j}(y) = e_{V,j}(w)` forces `w = (a+1, b+1)`. Therefore `e_{H,i}(z) = h_{a,b+1} = h_{(a+1)-1,b+1} = e_{H,i}(w)`, so `({z, w}) ⊨ □ count_{=1}(p_{H,i})`.
- **`Ax_6`:** If `P = {x, y} ⊆ T_0` satisfies `pairOf(h_i ∧ t_1, h_{i+1} ∧ t_2)` and `□ count_{=1}(p_{H,i})`, then `x = (a, b)` with `a ≡ i (mod 3)`, `π(a, b) = t_1`, and `e_{H,i}(x) = e_{H,i}(y)` forces `y = (a+1, b)` with `π(a+1, b) = t_2`. Since `π` is a valid tiling of `G`, `east(t_1) = west(t_2)`, so no forbidden pair matches. Symmetrically for `Ax_6V`.

Thus `(𝒦, T_0) ⊨ φ_Τ`. ∎

---

## 6. Proof of the Main Theorem

Fix any frame class `𝒞` with `S4 ⊆ 𝒞 ⊆ K` (i.e., any of `K, D, T, K4, D4, S4`).

1. **`SAT(MTL_1(∨_s, □), 𝒞)` is `Π_1^0`-hard:** By Lemmas 2(1) and 3(1) (plus König's Lemma), `Τ ∈ Tiling ⟺ φ_Τ ∈ SAT(MTL_1(∨_s, □), 𝒞)`. Since `Τ ↦ φ_Τ` is computable (in logspace) and `Tiling` is `Π_1^0`-complete (Berger 1966), `SAT` is `Π_1^0`-hard.
2. **`FinSAT(MTL_1(∨_s, □), 𝒞)` is `Σ_1^0`-complete (self-contained proof via halting):**
   - *Membership in `Σ_1^0`:* Recursively enumerate all finite Kripke structures `𝒦 = (W, R, V)` over `Prop(φ)`, check `(W, R) ∈ 𝒞` (decidable in polynomial time for `K, D, T, K4, D4, S4`), and evaluate `(𝒦, T_0) ⊨ φ` recursively for each `T_0 ⊆ W` (decidable in finite time for every finite `W`).
   - *`Σ_1^0`-hardness (`HALT ≤_m FinSAT`):* Given a deterministic single-tape Turing machine `M = (Q, Γ, δ, q_0, q_halt)` on one-way infinite tape `ℕ` with left end-marker `▷` (never overwritten, always moves right), blank `⊔`, and halting state `q_halt` (assume `q_0 ≠ q_halt`; if `q_0 = q_halt`, output `E⊤`). Define a finite Wang tile set `Τ_M` whose tiles carry `(row_type, col_type, south_cell)` with `row_type ∈ {BOT, MID, TOP}`, `col_type ∈ {LEFT, IN, RIGHT}`, and `south_cell ∈ Γ ∪ (Q × Γ)`:
     - *Grid borders:* `row_type` is transmitted verbatim across east/west edges; going north, `BOT → MID`, `MID → MID | TOP`, and `TOP → BOT` (with constant wrap color `WRAP_V` on the north edge of `TOP` and south edge of `BOT`). Symmetrically, `col_type` is transmitted verbatim across north/south edges; going east, `LEFT → IN`, `IN → IN | RIGHT`, and `RIGHT → LEFT` (with `WRAP_H` on east of `RIGHT` and west of `LEFT`).
     - *Initial row (`BOT`):* `(BOT, LEFT)` requires `south_cell = (q_0, ▷)`; `(BOT, IN)` and `(BOT, RIGHT)` require `south_cell = ⊔`.
     - *Deterministic transitions (`BOT` and `MID`):* East/west edges additionally carry a head-move signal `west_msg, east_msg ∈ {NONE} ∪ {L_q, R_q | q ∈ Q}`, with `LEFT` forcing `west_msg = NONE` and `RIGHT` forcing `east_msg = NONE`. On the north edge, `north_cell` matches the next row's `south_cell`. Allowed `(south_cell, west_msg, east_msg, north_cell)` tuples are (with `q ≠ q_halt` in the `δ`-transition rules):
       - `(γ, NONE, NONE, γ)` for `γ ∈ Γ`;
       - `(γ, R_q, NONE, (q, γ))` and `(γ, NONE, L_q, (q, γ))` for `γ ∈ Γ, q ∈ Q`;
       - `((q, γ), NONE, R_{q'}, γ')` if `δ(q, γ) = (q', γ', +1)`;
       - `((q, γ), L_{q'}, NONE, γ')` if `δ(q, γ) = (q', γ', -1)`;
       - `((q_halt, γ), NONE, NONE, (q_halt, γ))` for `γ ∈ Γ` (halting idles in place).
     - *Halting row (`TOP`):* `west_msg = east_msg = NONE`, and east/west edges additionally carry `halted_in, halted_out ∈ {0, 1}` with `LEFT` forcing `halted_in = 0`, `RIGHT` forcing `halted_out = 1`, and `halted_out = 1 ⟺ (halted_in = 1 ∨ south_cell ∈ {q_halt} × Γ)` (with `WRAP_H` overriding `halted_out`/`halted_in` on the `(RIGHT, LEFT)` wrap edge, just as it overrides `east_msg`/`west_msg` on `BOT`/`MID`).
     Set `is_corner := ⋁ {t ∈ Τ_M | row_type(t) = BOT ∧ col_type(t) = LEFT}` (an `ML_0` formula) and output `ψ_M := φ_{Τ_M} ∧ count_{=1}(is_corner)` (`md(ψ_M) = 1`, in `MTL_1(∨_s, □)`).
     - *(If `M` halts in `s ≥ 1` steps)*: take `W = H := 3(s + 2) ≥ 9`. Place `M`'s exact space-time tableau on `{0, ..., W-1} × {0, ..., H-1}` (row `0` = `BOT`, rows `1..H-2` = `MID`, row `H-1` = `TOP`; col `0` = `LEFT`, cols `1..W-2` = `IN`, col `W-1` = `RIGHT`). Since the head starts at column `0`, moves at most `1` cell per step, and reaches `q_halt` at step `s ≤ H - 2`, it stays strictly inside columns `0..s < W - 1` and idles in `q_halt` through row `H - 1`, so `halted_out = 1` reaches `(W-1, H-1)`. Because `3 | W` and `3 | H`, the construction of Lemma 3(2) applies directly on `G = (ℤ/Wℤ) × (ℤ/Hℤ)` without tripling, so `(0, 0)` is the **unique** `is_corner` world in `T_0`. Hence `ψ_M ∈ FinSAT(MTL_1(∨_s, □), S4) ⊆ FinSAT(MTL_1(∨_s, □), 𝒞)`.
     - *(If `ψ_M` has a finite model `(𝒦, T_0)`)*: by Lemma 2, `f_H, f_V : T_0 → T_0` are commuting bijections on the finite set `T_0`. Let `x_0 ∈ T_0` be the **unique** world satisfying `is_corner` (guaranteed by `count_{=1}(is_corner)`). Since `T_0` is finite, `f_H^a(x_0) = x_0` for some `a ≥ 1` and `f_V^b(x_0) = x_0` for some `b ≥ 1`. Let `W_0 ≥ 1` be least with `col_type(f_H^{W_0}(x_0)) = LEFT`; because `row_type` is invariant along `f_H`, `f_H^{W_0}(x_0)` satisfies `is_corner`, so `f_H^{W_0}(x_0) = x_0`. Border rules `LEFT → IN → ... → RIGHT → LEFT` give `W_0 ≥ 3`, with `col_type(f_H^a(x_0)) = IN` for `1 ≤ a ≤ W_0 - 2` and `RIGHT` for `a = W_0 - 1`. Symmetrically, letting `H_0 ≥ 1` be least with `row_type(f_V^{H_0}(x_0)) = BOT`, we get `H_0 ≥ 3`, `row_type = MID` for `1 ≤ b ≤ H_0 - 2`, and `TOP` for `b = H_0 - 1`. Setting `π(a, b) := τ(f_H^a(f_V^b(x_0)))` for `0 ≤ a < W_0, 0 ≤ b < H_0`: row `0` holds `(q_0, ▷)⊔^{W_0 - 1}`, and by induction on `b = 0, ..., H_0 - 1`, row `b`'s `south_cell`s equal the exact configuration of `M` after `b` steps (at step `b`, only the single head tile at column `p` can emit `R_*` eastward or `L_*` westward, each neighbor `a ≠ p` accepts at most one incoming signal and emits none, and `LEFT`/`RIGHT` forbid signals wrapping off the edges). Finally, row `H_0 - 1` (`TOP`) has `halted_in = 0` at `a = 0` and `halted_out = 1` at `a = W_0 - 1`, so some cell `(a, H_0 - 1)` holds `q_halt`. Hence `M` halts!
3. **Recursive inseparability (Trakhtenbrot-style):** For any set `X` with `FinSAT(MTL_1(∨_s, □), 𝒞) ⊆ X ⊆ SAT(MTL_1(∨_s, □), 𝒞)`, we have `Τ ∈ PeriodicTiling ⇒ φ_Τ ∈ X` and `Τ ∈ NoTiling ⇒ φ_Τ ∉ X`. Since `PeriodicTiling` and `NoTiling` are recursively inseparable (Gurevich–Koryakov 1972), no recursive set `X` exists; in particular, `FinSAT` and `co-SAT` are recursively inseparable, and both `FinSAT` and `SAT` are undecidable.
4. **`VAL(MTL_1(∨_s, □), 𝒞)` is `Σ_1^0`-hard and `FinVAL(MTL_1(∨_s, □), 𝒞)` is `Π_1^0`-complete:** Since `~φ_Τ, ~ψ_M ∈ MTL_1(∨_s, □)` (`md = 1`) and `(𝒦, T) ⊨ ~χ ⟺ (𝒦, T) ⊭ χ`, we have:
   - `~φ_Τ ∈ VAL(MTL_1(∨_s, □), 𝒞) ⟺ φ_Τ ∉ SAT(MTL_1(∨_s, □), 𝒞) ⟺ Τ ∈ NoTiling` (`Σ_1^0`-complete by König's Lemma and Berger 1966),
   - `~ψ_M ∈ FinVAL(MTL_1(∨_s, □), 𝒞) ⟺ ψ_M ∉ FinSAT(MTL_1(∨_s, □), 𝒞) ⟺ M ∉ HALT` (`Π_1^0`-complete).
   Membership `FinVAL ∈ Π_1^0` holds because `φ ∈ FinVAL ⟺ ~φ ∉ FinSAT`, the complement of a `Σ_1^0` set. Finally, because both `φ_Τ` and `ψ_M` contain `E⊤`, the empty team `∅` always satisfies `~φ_Τ` and `~ψ_M` and never satisfies `φ_Τ` or `ψ_M`, so all four statements hold identically under nonempty-team-only semantics as well. ∎

---

## 7. Remarks and Scope Boundaries

- **Why canonical models failed in Lück (2019):** Lück conjectured (`main.tex` L2621–2624) that a multiplicity-aware bisimulation relation might yield a finite canonical model and `TOWER(poly)` upper bound for strict `MTL(∨_s, □)`. Our proof shows this is impossible already at modal depth `1`: `□ count_{=1}(p)` on two-element teams lets `R` act as a matching/equality oracle on shared successors, bypassing bisimulation-type collapse entirely.
- **Exact boundary left open:** Modal depth `k = 0` (`PTL_s`, no `□` at all) is `ATIMEALT(exp_1)`-hard by `Theorem \ref{thm:complexity-strict}` and does not have `□` to encode edge relations; we do not prove a matching upper bound for `k = 0` here.
- **What is NOT claimed:**
  - Symmetric / equivalence frame classes (`B`, `KB`, `S5`) are **excluded** (our bipartite witness is not symmetric; indeed closing it symmetrically collapses `R` into equivalence classes and breaks `count_{=1}`).
  - **Lax** semantics (`MTL(∨, □)`) is excluded (it is `TOWER(poly)`-complete by Lück 2019).
  - **Multiset-based** team semantics is excluded (Lück defines teams and `RT` as sets).
  - We do not determine the exact analytical complexity of infinite-model `SAT(MTL_1(∨_s, □), 𝒞)` beyond `Π_1^0`-hardness (or `VAL` beyond `Σ_1^0`-hardness).
  - This proof is written and verified mathematically (not formally verified in Lean/Coq); `verify.py` mechanically checks the exact formula fragment, modal depth, `S4` witness models, soundness extractor, all axiom mutations, and the `Τ_M` halting-tile transition logic against a literal strict team-semantics evaluator.
