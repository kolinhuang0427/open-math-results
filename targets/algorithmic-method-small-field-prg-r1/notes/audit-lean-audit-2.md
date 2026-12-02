# Independent Blind Pro Lean 4 Audit — `algorithmic-method-small-field-prg-r1`

- **Auditor:** `audit-2` (Pro, independent & blind to author commentary)
- **Audited UTC:** `2026-12-02T10:20:59Z`
- **Target:** [`targets/algorithmic-method-small-field-prg-r1/TARGET.md`](../TARGET.md)
- **Primary Source:** [`watch/snapshots/open-conjectures/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md`](../../../watch/snapshots/open-conjectures/conjectures/algorithmic-method-small-field-prg-r1/CONJECTURE.md) (commit `f66964a8e30a7f1e047bccae3f990a79461a8e21`)
- **Audited Lean Files:**
  - [`lean/OpenMath/AlgorithmicMethodSmallFieldPrgR1.lean`](../../../lean/OpenMath/AlgorithmicMethodSmallFieldPrgR1.lean) (`2,888` lines)
  - [`lean/OpenMath.lean`](../../../lean/OpenMath.lean) (`61` lines; `import OpenMath.AlgorithmicMethodSmallFieldPrgR1` at `L59`)
- **Written Proof & Checker Reports Read:**
  - [`targets/algorithmic-method-small-field-prg-r1/COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md)
  - [`targets/algorithmic-method-small-field-prg-r1/notes/check-2-lean.md`](check-2-lean.md)
- **Blindness Attestation:** Read ONLY the six files listed in board `#772`. Did **not** read `notes/lean-formalization.md`, `notes/attack-*`, `notes/scout-*`, or any other author commentary.

---

## VERDICT: PASS

- **Blocking defects:** `0`
- **Recommended Label (per `CHARTER.md`):** **`Lean-checked`** (no `sorry`, no `native_decide`, no custom axioms, strictly `[propext, Classical.choice, Quot.sound]` across all verified declarations; upgrades the prior `counterexample, verified by exact computation` + `written proof, internally audited` entry in `RESULTS.md`; internal audit and Lean check are not external peer review).
- **One-command verification:**
  ```bash
  export PATH="$HOME/.elan/bin:$PATH" && cd lean && lake env lean OpenMath/AlgorithmicMethodSmallFieldPrgR1.lean && lake env lean OpenMath.lean
  ```

---

## 1. Direct Lean Typecheck, Axiom & Forbidden-Token Audit (PASS)

1. **Direct elaboration (independently executed by `audit-2`):**
   - `export PATH="$HOME/.elan/bin:$PATH" && cd lean && lake env lean OpenMath/AlgorithmicMethodSmallFieldPrgR1.lean` → **exit `0`**, `0` errors, `0` warnings.
   - `export PATH="$HOME/.elan/bin:$PATH" && cd lean && lake env lean OpenMath.lean` → **exit `0`**, `0` errors, `0` warnings.
   - `git diff --stat 01a8a481..9edb0a16 -- lean/` → ONLY `lean/OpenMath/AlgorithmicMethodSmallFieldPrgR1.lean` (`+2888`) and `import OpenMath.AlgorithmicMethodSmallFieldPrgR1` at `L59` of `lean/OpenMath.lean` (`+1`); zero modifications to `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, or other Lean modules.
2. **Independent `#print axioms` verification (`20/20` declarations via `lake env lean --stdin`):**
   Every one of the `14` main declarations (`lemma1_totalDegree`, `lemma1_indecomposable`, `lemma2_trace_in_kpow_or_zero`, `lemma2_tvDist_ge`, `theorem3_fiberCard_fn`, `theorem3_tvDist_eq`, `corollary4_odd_char`, `corollary4_char2`, `concrete_witness_17_pow_6`, `concrete_witness_2_pow_30`, `asymptotic_refutation_three_halves`, `refutation_algorithmic_method_small_field_prg_r1`, `not_conjecture_galoisField`, `not_conjecture_algorithmic_method_small_field_prg_r1`) and `6` Section-1 definition/sanity lemmas (`isNonConstant_iff_not_C`, `isIndecomposable_iff`, `polyComp_eq_sum`, `tvDist_eq_sum_fiberCard`, `isIndecomposable_X_zero`, `not_isIndecomposable_X_sq`) depends strictly on **`[propext, Classical.choice, Quot.sound]`**.
3. **Comment-stripped forbidden-token & character scan:**
   - Independent Python lexer stripping nested `/- ... -/` block comments, `--` line comments, and string literals across `AlgorithmicMethodSmallFieldPrgR1.lean` (`2,888` lines) and `OpenMath.lean` (`61` lines) found **`0` hits** for `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque`, `ofReduceBool`, `trustCompiler`, `partial`, `set_option`, `macro`, `syntax`, `elab`, `notation`, `local instance`.
   - `decide` appears exactly `1` time (`L166`, standard kernel proof of `¬ (2 : WithBot ℕ) ≤ ⊥`).
   - Non-ASCII code characters inspected (`¬·¹×ˢˣΛαβδζιμσφψᶜ⁻₀₂ₐℕℝℤ←→↓↔∀∃∈∉∑∣∧∨≃≠≤⊆⊢⟨⟩`): standard Lean/Mathlib notation only, zero homoglyphs.
   - Global instances `instFintypeGaloisField` (`L105`), `factPrime17` (`L2542`), `factPrime3` (`L2543`) are all `Subsingleton` (`Fintype` / `Fact`) and compose cleanly across all 59 modules in `lean/OpenMath.lean`.

---

## 2. Adversarial Statement Faithfulness & Anti-Vacuity Check (PASS)

Every definition in `Section 1` (`L55–118`) was audited line-by-line against `CONJECTURE.md` verbatim and independently tested via `lake env lean --stdin`:

1. **Polynomial ring, total degree, and non-constancy (`L58–60`, `L121–133`):**
   - `MvPolynomial (Fin n) F` is the exact formal ring $F[x_0, \dots, x_{n-1}]$; `f.totalDegree` is $\max_{s \in \operatorname{supp}(f)} \sum_j s(j)$ for nonzero $f$ and `0` for `0` and constants `C c`.
   - `IsNonConstant f := 1 ≤ f.totalDegree` excludes both `0` and nonzero constants (verified by `isNonConstant_iff_not_C : IsNonConstant f ↔ ¬ ∃ c : F, f = MvPolynomial.C c`).
2. **Formal composition and indecomposability (`L63–80`, `L135–233`):**
   - `polyComp g h := Polynomial.aeval h g` equals `∑ k ∈ g.support, MvPolynomial.C (g.coeff k) * h ^ k` (`polyComp_eq_sum`), matching formal univariate-into-multivariate polynomial substitution $g \circ h$ verbatim.
   - `IsIndecomposable f := IsNonConstant f ∧ ¬ ∃ h g, 2 ≤ g.natDegree ∧ f = polyComp g h`, with `two_le_natDegree_iff_degree` confirming `2 ≤ g.natDegree ↔ (2 : WithBot ℕ) ≤ g.degree` (excluding `g = 0`, constants, and linear `g`).
3. **Output distribution and total variation distance (`L83–93`, `L234–324`):**
   - `fiberCard f α := (Finset.univ.filter fun x : Fin n → F => MvPolynomial.eval x f = α).card` matches $N_\alpha(f)$ verbatim.
   - `tvDist f := (1 / 2 : ℝ) * ∑ α : F, |(fiberCard f α : ℝ) / (Fintype.card F : ℝ) ^ n - 1 / (Fintype.card F : ℝ)|` matches the primary definition verbatim, and `tvDist_eq_sum_fiberCard` proves equality with $\frac{1}{2q^n}\sum_\alpha |N_\alpha(f) - q^{n-1}|$ for `1 ≤ n`.
4. **Both quantifier formulations of the conjecture (`L96–118`):**
   - `ConjectureStatement` quantifies over every finite field `(F : Type) [Field F] [Fintype F]`, every `n ≥ 1`, `d ≥ 1`, and every `f : MvPolynomial (Fin n) F` with `f.totalDegree ≤ d` and `IsIndecomposable f`, asserting `tvDist f ≤ 4 * (d : ℝ) / Real.sqrt (Fintype.card F : ℝ)`.
   - `ConjectureStatementGaloisField` quantifies explicitly over every prime `p` (`[Fact p.Prime]`), `1 ≤ r`, `n ≥ 1`, `d ≥ 1`, and `f : MvPolynomial (Fin n) (GaloisField p r)`, with `card_galoisField` proving `Fintype.card (GaloisField p r) = p ^ r`.
   - Independently proved in `lake env lean --stdin` that `ConjectureStatementGaloisField` is logically equivalent to the completely unfolded raw `CONJECTURE.md` statement using `¬ ∃ c, f = C c`, `(2 : WithBot ℕ) ≤ g.degree`, `∑ k ∈ g.support, C (g.coeff k) * h ^ k`, and `(1 / (2 * (p ^ r)^n)) * ∑ |N_α - (p ^ r)^(n - 1)| ≤ 4 * d / √(p ^ r)`.
5. **Independent concrete anti-vacuity & geometric checks (`lake env lean --stdin`, `EXIT_AUDIT_STDIN=0`):**
   - Verified built-in sanity lemmas (`isIndecomposable_X_zero`, `not_isIndecomposable_X_sq`, `tvDist_X_zero_eq_zero`, `tvDist_nonneg`, `tvDist_le_one`).
   - Independently proved on `ZMod 3` (`q = 3`):
     - `f(x, y) = x * y` has `totalDegree = 2` and `tvDist = 2 / 9 = (3 - 1) / 3^2` (matching `CONJECTURE.md` Known Regime #2);
     - `f(x, y) = (x + y)^2` satisfies `¬ IsIndecomposable` and `tvDist = 1 / 3 = (3 - 1) / (2 * 3)` (matching `CONJECTURE.md` False Regime #4).
   - Independently instantiated `lemma1_indecomposable` on `AlgebraicClosure (GaloisField 17 6)` for `X 0 ^ 289 - X 0 + X 1 ^ 546`, confirming geometric indecomposability over $\overline{\mathbb{F}_{17^6}}$.

---

## 3. Audit of Formalized Theorems & Scope Fidelity (PASS)

1. **General family (`Lemma 1`, `Lemma 2`, `Theorem 3`, `Corollary 4`, `L461–2675`):**
   - `lemma1_totalDegree` and `lemma1_indecomposable`: exact total degree `a` and formal indecomposability over any characteristic-`p` field `F` for every `Q = p^s` (`s ≥ 1`), odd `u ≥ 3`, `k ≥ 2` with `k ∣ Q + 1`, and `n ≥ 2`.
   - `lemma2_trace_in_kpow_or_zero` and `lemma2_tvDist_ge`: exact 4-line Frobenius-shift trace-power identity and lower bound `((k - 1)/k)((Q^2 - 1)/Q^2) ≤ tvDist f_n`.
   - `theorem3_fiberCard_fn` and `theorem3_tvDist_eq`: exact three-value fiber multiplicities `N_α(f_n)` (matching `COUNTEREXAMPLE.md` Theorem 3 verbatim, noting `traceLK Q u α ∈ K` so `t ≠ 0 ∧ t^((Q^2 - 1)/k) = 1 ↔ t ∈ (K*)^k`) and exact equality `tvDist f_n = ((k - 1)/k)((Q^2 - 1)/Q^2)`.
   - `corollary4_odd_char` (`Q ≥ 17`, `u = 3`, `k = 2`) and `corollary4_char2` (`Q = 2^s`, odd `s ≥ 5`, `u = 3`, `k = 3`): infinite refutations in all odd characteristics and characteristic 2 for every `n ≥ 2`.
2. **Concrete witnesses, asymptotic $d^{3/2}/\sqrt{q}$ refutation, and exact negations (`L2680–2887`):**
   - `concrete_witness_17_pow_6`: `X 0 ^ 289 - X 0 + X 1 ^ 546` over `GaloisField 17 6`, `totalDegree = 546`, `IsIndecomposable`, `tvDist = 144 / 289`, `4 * 546 / √(17^6) = 2184 / 4913`, margin `264 / 4913 > 0`.
   - `concrete_witness_2_pow_30`: `X 0 ^ 1024 + X 0 + X 1 ^ 2979` over `GaloisField 2 30`, `totalDegree = 2979`, `IsIndecomposable`, `tvDist = 341 / 512`, `4 * 2979 / √(2^30) = 2979 / 8192`, strict `<`.
   - `asymptotic_refutation_three_halves`: for every `n ≥ 2` and `c < 1 / (4 * Real.sqrt 2)`, constructs explicit `GaloisField 3 (6 * s)` witness with `c * d^(3/2) / √(3^(6s)) < tvDist f` (verified `(3 / 2 : ℝ)` is genuine real exponent `1.5`).
   - `refutation_algorithmic_method_small_field_prg_r1`, `not_conjecture_galoisField`, and `not_conjecture_algorithmic_method_small_field_prg_r1`: unconditional existential refutation and direct negations of both conjecture statements.
3. **Accurate scope note (non-blocking; for `RESULTS.md` clarity):**
   - Formalized unconditionally in Lean 4: Verbatim Section-1 definitions, Lemma 1 (degree & indecomposability over every field of characteristic `p`, including algebraic closures), Lemma 2, full Theorem 3 (exact multiplicities & exact `d_TV`), Corollary 4 (all odd characteristics and characteristic 2, all `n ≥ 2`), `asymptotic_refutation_three_halves`, concrete witnesses `q = 17^6` and `q = 2^30`, and exact negations `¬ ConjectureStatement` / `¬ ConjectureStatementGaloisField`.
   - Auxiliary geometric remarks in `COUNTEREXAMPLE.md` Lemma 1 part 2 (smoothness and Eisenstein irreducibility of $f_2(x, y) - t$ in $\overline{L(t)}[x, y]$, not required by `CONJECTURE.md` Definition 2) remain in the audited written `COUNTEREXAMPLE.md` and are not claimed in the Lean module header.
