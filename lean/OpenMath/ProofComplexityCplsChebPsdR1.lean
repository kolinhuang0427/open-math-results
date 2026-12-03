import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic

/-!
# Refutation of `proof-complexity-cpls-cheb-psd-r1`

Formalizes the complete exact refutation of the conjecture:

> For every integer `t ≥ 1` and every integer `n ≥ t^2 + 4`, setting `d := 2 * t` and letting
> `π_{n, t} ∈ Δ({1, ..., n})` and `μ(π_{n, t}) = ∑_{k=1}^{d+2} (-1)^(k-1) C(d+2, k) D_k(π_{n, t})`
> be the Chebyshev–Lagrange multi-colour path pseudoexpectation on `CPLS_n`,
> `𝔼_{μ(π_{n, t})}[p^2] ≥ 0` for every `p ∈ A(X)_{≤ t}`.

## Structure

1. **Section 1 (Verbatim Definitions & Anti-Vacuity Checks):**
   - `CPLSVar n`, `Val n`, `FullAssign n`, indicator functions `ind v a`, defining relations of the
     indicator algebra ideal `𝒥` (`sum_ind_eq_one`, `ind_sq_eq`, `ind_mul_ne_eq_zero`), partial
     assignment monomials `chi dom σ`, and block-degree subspace `BlockDegLe n r`.
   - Top-to-bottom path bijection `pathPerm`, full assignment constructor `mkAssign`, valid
     colourless path subsets `ValidS n k hn`, single-path colour distribution `singlePathWeight`,
     verbatim Definition 2 sampling equivalence (`singlePathExpect_eq_def2_sampling`), total mass 1
     (`expectDk_const_one`), Lagrange pseudoexpectation `expectMu`, Chebyshev extrema nodes
     `chebNode`, Lagrange basis evaluations `lagrangeZero`, Chebyshev–Lagrange distribution
     `piCheb`, and exact `ConjectureStatement`.
2. **Section 2 (Exact Parameters at `(t, n) = (2, 8)` & Witness Polynomial `p ∈ A(X)_{≤ 2}`):**
   - Exact computation `chebNode 8 2 = [1, 4, 8]`, `π_{8,2} = (32/49) δ_1 + (14/49) δ_4 + (3/49) δ_8`,
     and raw moments `m_0 = 1, m_1 = 16/7, m_2 = 64/7, m_3 = 352/7, m_4 = 2272/7`.
   - Explicit integer witness `witnessP := 7*b₀ - 3*b₁ + b₂ + 7*b₃` and proof
     `witnessP_mem_blockDegLe : witnessP ∈ BlockDegLe 8 2`.
3. **Section 3 (Lemmas 1–2: Path-Bijection Identity & Single-Path `S_8`-Symmetry Moments):**
   - Lemma 1 (`lemma1_witness_on_mkAssign`): pointwise reduction of `b₀, b₁, b₂, b₃ = W_{2,3}`
     on `mkAssign`, eliminating `perms` and `eInt` completely (`expectDk_of_indep`).
   - Exact product factorization over independent paths (`expectCondS_finset_prod`) and single-path
     `S_8`-symmetry moment identities (`singlePathExpect_card_pow`, `singlePathExpect_mem`,
     `singlePathExpect_card_pow_mul_mem`, `singlePathExpect_eq_mul_card_pow`,
     `singlePathExpect_eq_mul_mem`).
   - Lemma 2 (`lemma2_cond_witness_sq`): exact closed-form conditional expectation
     `𝔼[p^2 | S]` depending solely on `(I₁, I₂, c)` where `I_i = 1[i ∉ S]` and `c = 8 - k - I₁ - I₂`.
4. **Section 4 (Lemma 3, Concrete Refutation at `(t, n) = (2, 8)`, and `¬ ConjectureStatement`):**
   - Exact combinatorial counting of `ValidS 8 k` partitioned by `(1 ∈ S, 2 ∈ S)`.
   - Exact `𝔼_{D_k(π_{8,2})}[p^2]` for `k = 1..6` (`1555194/2401`, `15197516/16807`,
     `45834710/50421`, `13017800/16807`, `1397314/2401`, `392396/1029` — all strictly positive),
     exact `𝔼_{μ(π_{8,2})}[p^2] = -29488/7203 < 0`.
   - Headline theorems `concrete_refutation_t2_n8` and
     `not_conjecture_proof_complexity_cpls_cheb_psd_r1 : ¬ ConjectureStatement`.
-/

namespace ProofComplexityCplsChebPsdR1

open scoped BigOperators

/-! ## Section 1: Verbatim Definitions from `CONJECTURE.md` & Anti-Vacuity Checks -/

/-! ### Definition 1: `CPLS_n` Variables, Indicator Algebra `A(X)`, and Block-Degree `A(X)_{≤ r}` -/

/-- Multivalued variables of `CPLS_n` on the `n × n` grid (0-indexed: row `i`, col `j`, colour `α`):
- `act i j`: node activity `a_{(i+1, j+1)} ∈ {0, 1}`
- `succ i j`: successor pointer `s_{(i+1, j+1)} ∈ [n]` (`i < n - 1`)
- `col i j α`: colour indicator `c_{(i+1, j+1), α+1} ∈ {0, 1}`
- `sel i j`: colour selector `e_{(i+1, j+1)} ∈ [n]`. -/
inductive CPLSVar (n : ℕ) : Type
  | act (i j : Fin n)
  | succ (i : Fin (n - 1)) (j : Fin n)
  | col (i j α : Fin n)
  | sel (i j : Fin n)
  deriving DecidableEq

/-- Value domain `S_x` of each multivalued variable `x ∈ X`:
`{0, 1}` is represented by `Bool` (`false = 0`, `true = 1`), and `[n]` by `Fin n`. -/
def Val (n : ℕ) : CPLSVar n → Type
  | .act _ _ => Bool
  | .succ _ _ => Fin n
  | .col _ _ _ => Bool
  | .sel _ _ => Fin n

instance instDecidableEqVal (n : ℕ) (v : CPLSVar n) : DecidableEq (Val n v) := by
  cases v <;> dsimp only [Val] <;> infer_instance

instance instFintypeVal (n : ℕ) (v : CPLSVar n) : Fintype (Val n v) := by
  cases v <;> dsimp only [Val] <;> infer_instance

/-- Full assignment `x ∈ ∏_{(v, S_v) ∈ X} S_v`. -/
abbrev FullAssign (n : ℕ) : Type := (v : CPLSVar n) → Val n v

/-- Canonical indicator `⟦v = a⟧ : FullAssign n → ℝ` (realizing `A(X) = ℝ[I(X)] / 𝒥`). -/
def ind {n : ℕ} (v : CPLSVar n) (a : Val n v) (x : FullAssign n) : ℝ :=
  if x v = a then 1 else 0

/-- Anti-vacuity check: defining relations of the indicator ideal `𝒥` hold identically. -/
lemma sum_ind_eq_one {n : ℕ} (v : CPLSVar n) (x : FullAssign n) :
    ∑ a : Val n v, ind v a x = 1 := by
  unfold ind
  rw [Finset.sum_ite_eq Finset.univ (x v)]
  simp

lemma ind_sq_eq {n : ℕ} (v : CPLSVar n) (a : Val n v) (x : FullAssign n) :
    ind v a x * ind v a x = ind v a x := by
  unfold ind
  split_ifs <;> norm_num

lemma ind_mul_ne_eq_zero {n : ℕ} (v : CPLSVar n) {a b : Val n v} (hab : a ≠ b)
    (x : FullAssign n) :
    ind v a x * ind v b x = 0 := by
  unfold ind
  split_ifs with h1 h2
  · exact absurd (h1.symm.trans h2) hab
  all_goals norm_num

/-- Partial assignment indicator `χ_σ(x) := ∏_{v ∈ dom} ⟦v = σ(v)⟧`. -/
def chi {n : ℕ} (dom : Finset (CPLSVar n)) (σ : FullAssign n) (x : FullAssign n) : ℝ :=
  ∏ v ∈ dom, ind v (σ v) x

/-- Verbatim Definition 1: block-degree `≤ r` subspace `A(X)_{≤ r} := span_ℝ {χ_σ : |dom(σ)| ≤ r}`. -/
def BlockDegLe (n r : ℕ) : Submodule ℝ (FullAssign n → ℝ) :=
  Submodule.span ℝ {f | ∃ (dom : Finset (CPLSVar n)) (σ : FullAssign n),
    dom.card ≤ r ∧ f = chi dom σ}

/-- Helper: extend a single variable assignment `v ↦ a` to a full assignment (for `n ≥ 1`). -/
def defaultAssign {n : ℕ} (hn : 1 ≤ n) : FullAssign n
  | .act _ _ => false
  | .succ _ _ => ⟨0, hn⟩
  | .col _ _ _ => false
  | .sel _ _ => ⟨0, hn⟩

lemma ind_mem_blockDegLe {n r : ℕ} (hn : 1 ≤ n) (hr : 1 ≤ r)
    (v : CPLSVar n) (a : Val n v) :
    ind v a ∈ BlockDegLe n r := by
  apply Submodule.subset_span
  refine ⟨{v}, Function.update (defaultAssign hn) v a, by simp [hr], ?_⟩
  funext x
  simp [chi, Function.update_self]

lemma ind_mul_ind_mem_blockDegLe {n r : ℕ} (hn : 1 ≤ n) (hr : 2 ≤ r)
    (v₁ : CPLSVar n) (a₁ : Val n v₁) (v₂ : CPLSVar n) (a₂ : Val n v₂) :
    (fun x => ind v₁ a₁ x * ind v₂ a₂ x) ∈ BlockDegLe n r := by
  by_cases hv : v₁ = v₂
  · subst hv
    by_cases ha : a₁ = a₂
    · subst ha
      have h : (fun x => ind v₁ a₁ x * ind v₁ a₁ x) = ind v₁ a₁ := funext (ind_sq_eq v₁ a₁)
      rw [h]
      exact ind_mem_blockDegLe hn (by omega) v₁ a₁
    · have h : (fun x => ind v₁ a₁ x * ind v₁ a₂ x) = 0 := funext (ind_mul_ne_eq_zero v₁ ha)
      rw [h]
      exact Submodule.zero_mem _
  · apply Submodule.subset_span
    let σ : FullAssign n := Function.update (Function.update (defaultAssign hn) v₂ a₂) v₁ a₁
    refine ⟨{v₁, v₂}, σ, by rw [Finset.card_pair hv]; exact hr, ?_⟩
    funext x
    simp only [chi, Finset.prod_pair hv, σ, Function.update_self,
      Function.update_of_ne (Ne.symm hv)]

/-! ### Definition 2: Multi-Colour Path Distributions `D_k(π)` and Lagrange Measure `μ(π)` -/

/-- Composition of layer permutations `π_0, ..., π_{r-1}` sending top-row path index `i` to the
column of path `P_i` at row `r`. -/
def pathPerm {n : ℕ} (perms : Fin (n - 1) → Equiv.Perm (Fin n)) :
    (r : ℕ) → (r < n) → Equiv.Perm (Fin n)
  | 0, _ => Equiv.refl (Fin n)
  | r + 1, hr => (pathPerm perms r (by omega)).trans (perms ⟨r, by omega⟩)

/-- Deterministic full assignment constructed from `(perms, eInt, γ, C)` in Definition 2:
- `a_{(i,j)} = 1` for `i < n - 1`, `0` for `i = n - 1`;
- `s_{(i,j)} = perms i j`;
- `e_{(i,j)} = eInt (i, j)` for `i < n - 1`, and `e_{u_p} = γ p` at the bottom node `u_p ∈ P_p`;
- `c_{v, α} = 1[α ∈ C_p]` for every node `v ∈ P_p`. -/
def mkAssign (n : ℕ) (_hn : 1 ≤ n)
    (perms : Fin (n - 1) → Equiv.Perm (Fin n))
    (eInt : Fin (n - 1) × Fin n → Fin n)
    (γ : Fin n → Fin n)
    (C : Fin n → Finset (Fin n)) : FullAssign n
  | .act r _ => decide (r.val < n - 1)
  | .succ r j => perms r j
  | .col r j α => decide (α ∈ C ((pathPerm perms r.val r.isLt).symm j))
  | .sel r j =>
      if hr : r.val < n - 1 then eInt (⟨r.val, hr⟩, j)
      else γ ((pathPerm perms (n - 1) (by omega)).symm j)

/-- Set of valid colourless path subsets `S ⊆ [n]` with `0 ∈ S` (representing `1 ∈ S`) and `|S| = k`. -/
def ValidS (n k : ℕ) (hn : 1 ≤ n) : Finset (Finset (Fin n)) :=
  Finset.univ.filter fun S : Finset (Fin n) => (⟨0, hn⟩ : Fin n) ∈ S ∧ S.card = k

/-- Single-path conditional probability weight of colour set `A` given `(inS, g)` under `π`:
- if `inS = true`: deterministic `A = ∅` (`1` if `A = ∅`, else `0`);
- if `inS = false`: draw `z ~ π` (size `z + 1`) and uniform `R ⊆ [n] \ {g}` of size `z`, setting
  `A = insert g R`, giving exact probability `π(|A| - 1) / C(n - 1, |A| - 1)` when `g ∈ A`. -/
noncomputable def singleColorProb {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (g : Fin n) (A : Finset (Fin n)) : ℝ :=
  if inS then
    if A = ∅ then 1 else 0
  else
    if g ∈ A then
      if hne : 1 ≤ A.card then
        π ⟨A.card - 1, by
          have := Finset.card_le_univ A
          rw [Fintype.card_fin] at this
          omega⟩ / ((Nat.choose (n - 1) (A.card - 1) : ℕ) : ℝ)
      else 0
    else 0

/-- Joint conditional probability of colour-set vector `C : Fin n → Finset (Fin n)` given `(S, γ)`. -/
noncomputable def colorSetProb {n : ℕ} (π : Fin n → ℝ) (S : Finset (Fin n))
    (γ : Fin n → Fin n) (C : Fin n → Finset (Fin n)) : ℝ :=
  ∏ i : Fin n, singleColorProb π (decide (i ∈ S)) (γ i) (C i)

/-- Single-path joint weight of `(g, A)` (combining `g ~ Unif([n])` with `singleColorProb`). -/
noncomputable def singlePathWeight {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (g : Fin n) (A : Finset (Fin n)) : ℝ :=
  ((n : ℝ)⁻¹) * singleColorProb π inS g A

/-- Single-path expectation `𝔼_{(g, A)}[F g A]`. -/
noncomputable def singlePathExpect {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (F : Fin n → Finset (Fin n) → ℝ) : ℝ :=
  ∑ g : Fin n, ∑ A : Finset (Fin n), singlePathWeight π inS g A * F g A

/-- Conditional expectation over `(γ, C)` given `S`. -/
noncomputable def expectCondS {n : ℕ} (π : Fin n → ℝ) (S : Finset (Fin n))
    (F : (Fin n → Fin n) → (Fin n → Finset (Fin n)) → ℝ) : ℝ :=
  ∑ γ : Fin n → Fin n, ∑ C : Fin n → Finset (Fin n),
    (∏ i : Fin n, singlePathWeight π (decide (i ∈ S)) (γ i) (C i)) * F γ C

/-- Verbatim Definition 2: expectation `𝔼_{x ~ D_k(π)}[f(x)]`. -/
noncomputable def expectDk {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ) (k : ℕ)
    (f : FullAssign n → ℝ) : ℝ :=
  (((ValidS n k hn).card : ℝ)⁻¹) *
  (((Fintype.card (Fin (n - 1) → Equiv.Perm (Fin n)) : ℝ)⁻¹)) *
  (((Fintype.card (Fin (n - 1) × Fin n → Fin n) : ℝ)⁻¹)) *
  (((Fintype.card (Fin n → Fin n) : ℝ)⁻¹)) *
  ∑ S ∈ ValidS n k hn,
    ∑ perms : Fin (n - 1) → Equiv.Perm (Fin n),
      ∑ eInt : Fin (n - 1) × Fin n → Fin n,
        ∑ γ : Fin n → Fin n,
          ∑ C : Fin n → Finset (Fin n),
            colorSetProb π S γ C * f (mkAssign n hn perms eInt γ C)

/-- Lagrange coefficient `ω_k^{(d + 2)} = (-1)^(k - 1) * C(d + 2, k)`. -/
def lagrangeWeight (d k : ℕ) : ℝ :=
  ((-1 : ℝ) ^ (k - 1)) * ((Nat.choose (d + 2) k : ℕ) : ℝ)

/-- Verbatim Definition 2: degree-`d` Lagrange signed pseudoexpectation `𝔼_{μ(π)}[f]`. -/
noncomputable def expectMu {n : ℕ} (hn : 1 ≤ n) (d : ℕ) (π : Fin n → ℝ)
    (f : FullAssign n → ℝ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 (d + 2), lagrangeWeight d k * expectDk hn π k f

/-! ### Definition 3: Chebyshev Extrema Nodes `z_j` and Exact Rational Measure `π_{n, t}` -/

/-- Verbatim Definition 3: the `t + 1` integer Chebyshev extrema nodes `z_0, ..., z_t` on `[1, n]`. -/
noncomputable def chebNode (n t : ℕ) (j : Fin (t + 1)) : ℕ :=
  if j.val = 0 then 1
  else if j.val = t then n
  else Nat.ceil (((n : ℝ) + 1) / 2 -
    ((n : ℝ) - 1) / 2 * Real.cos ((j.val : ℝ) * Real.pi / (t : ℝ)) - 1 / 2)

/-- Verbatim Definition 3: Lagrange basis evaluation `ℓ_j(0) = ∏_{m ≠ j} (-z_m) / (z_j - z_m)`. -/
noncomputable def lagrangeZero (n t : ℕ) (j : Fin (t + 1)) : ℝ :=
  ∏ m ∈ Finset.univ.erase j,
    (0 - (chebNode n t m : ℝ)) / ((chebNode n t j : ℝ) - (chebNode n t m : ℝ))

/-- Verbatim Definition 3: exact Chebyshev–Lagrange probability measure `π_{n, t}` on `{1, ..., n}`
(0-indexed: `m : Fin n` represents multiplicity `m.val + 1`). -/
noncomputable def piCheb (n t : ℕ) (m : Fin n) : ℝ :=
  (∑ j : Fin (t + 1), if chebNode n t j = m.val + 1 then |lagrangeZero n t j| else 0) /
    (∑ j : Fin (t + 1), |lagrangeZero n t j|)

/-! ### Verbatim Main Conjecture Statement -/

/-- Verbatim Main Conjecture (`proof-complexity-cpls-cheb-psd-r1`):
For every integer `t ≥ 1` and `n ≥ t^2 + 4`, setting `d := 2 * t`, the moment functional
`𝔼_{μ(π_{n, t})}` on `A(X)_{≤ t}` is positive semidefinite: `𝔼_{μ(π_{n, t})}[p^2] ≥ 0`
for all `p ∈ A(X)_{≤ t}`. -/
def ConjectureStatement : Prop :=
  ∀ (t n : ℕ) (_ht : 1 ≤ t) (hn : t ^ 2 + 4 ≤ n),
    ∀ p : FullAssign n → ℝ,
      p ∈ BlockDegLe n t →
      0 ≤ expectMu (by omega : 1 ≤ n) (2 * t) (piCheb n t) (fun x => (p x) ^ 2)

/-! ### Anti-Vacuity Checks: Verbatim Definition 2 Sampling Equivalence & Normalization -/

/-- Exact equivalence between `∑ A, singleColorProb π false g A * F A` and literal Definition 2
sampling: draw `z ~ π` and uniform `R ∈ powersetCard z ([n] \ {g})`, setting `C = insert g R`. -/
lemma sum_singleColorProb_false_eq_def2 {n : ℕ} (π : Fin n → ℝ) (g : Fin n)
    (F : Finset (Fin n) → ℝ) :
    ∑ A : Finset (Fin n), singleColorProb π false g A * F A =
      ∑ z : Fin n, π z *
        (((Nat.choose (n - 1) z.val : ℕ) : ℝ)⁻¹ *
          ∑ R ∈ Finset.powersetCard z.val (Finset.univ.erase g), F (insert g R)) := by
  have hpart : ∑ A : Finset (Fin n), singleColorProb π false g A * F A =
      ∑ A ∈ Finset.univ.filter (fun A : Finset (Fin n) => g ∈ A),
        singleColorProb π false g A * F A := by
    symm
    refine Finset.sum_subset (Finset.filter_subset _ _) fun A _ hA => ?_
    have hg : g ∉ A := by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hA
      exact hA
    simp [singleColorProb, hg]
  rw [hpart]
  have hfiber := Finset.sum_fiberwise_of_maps_to
    (s := Finset.univ.filter (fun A : Finset (Fin n) => g ∈ A))
    (t := (Finset.univ : Finset (Fin n)))
    (g := fun A => (⟨A.card - 1, by
      have hg := g.isLt
      have := Finset.card_le_univ A
      rw [Fintype.card_fin] at this
      omega⟩ : Fin n))
    (f := fun A => singleColorProb π false g A * F A)
    (fun _ _ => Finset.mem_univ _)
  rw [← hfiber]
  refine Finset.sum_congr rfl fun z _ => ?_
  rw [← mul_assoc, Finset.mul_sum]
  symm
  refine Finset.sum_bij (fun R _ => insert g R) ?_ ?_ ?_ ?_
  · intro R hR
    rcases Finset.mem_powersetCard.mp hR with ⟨hsub, hcard⟩
    have hgR : g ∉ R := fun hg => (Finset.mem_erase.mp (hsub hg)).1 rfl
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert, true_or]
    apply Fin.ext
    dsimp only
    rw [Finset.card_insert_of_notMem hgR, hcard]
    omega
  · intro R₁ hR₁ R₂ hR₂ heq
    have hg₁ : g ∉ R₁ := fun hg =>
      (Finset.mem_erase.mp ((Finset.mem_powersetCard.mp hR₁).1 hg)).1 rfl
    have hg₂ : g ∉ R₂ := fun hg =>
      (Finset.mem_erase.mp ((Finset.mem_powersetCard.mp hR₂).1 hg)).1 rfl
    have h1 := congrArg (fun S => S.erase g) heq
    simpa [Finset.erase_insert hg₁, Finset.erase_insert hg₂] using h1
  · intro A hA
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hA
    rcases hA with ⟨hgA, hcard⟩
    have hval := congrArg Fin.val hcard
    dsimp only at hval
    have hpos : 1 ≤ A.card := Finset.card_pos.mpr ⟨g, hgA⟩
    refine ⟨A.erase g, Finset.mem_powersetCard.mpr ⟨?_, ?_⟩, Finset.insert_erase hgA⟩
    · intro x hx
      rcases Finset.mem_erase.mp hx with ⟨hne, _⟩
      exact Finset.mem_erase.mpr ⟨hne, Finset.mem_univ _⟩
    · rw [Finset.card_erase_of_mem hgA]; omega
  · intro R hR
    rcases Finset.mem_powersetCard.mp hR with ⟨hsub, hcard⟩
    have hgR : g ∉ R := fun hg => (Finset.mem_erase.mp (hsub hg)).1 rfl
    have hcard_ins : (insert g R).card = z.val + 1 := by
      rw [Finset.card_insert_of_notMem hgR, hcard]
    simp only [singleColorProb, Bool.false_eq_true, ↓reduceIte, Finset.mem_insert, true_or,
      hcard_ins, Nat.le_add_left, ↓reduceDIte, Nat.add_sub_cancel, Fin.eta, div_eq_mul_inv]

lemma singlePathExpect_eq_def2_sampling {n : ℕ} (π : Fin n → ℝ) (F : Fin n → Finset (Fin n) → ℝ) :
    singlePathExpect π false F =
      ((n : ℝ)⁻¹) * ∑ g : Fin n, ∑ z : Fin n, π z *
        (((Nat.choose (n - 1) z.val : ℕ) : ℝ)⁻¹ *
          ∑ R ∈ Finset.powersetCard z.val (Finset.univ.erase g), F g (insert g R)) := by
  unfold singlePathExpect singlePathWeight
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun g _ => ?_
  rw [← sum_singleColorProb_false_eq_def2, Finset.mul_sum]
  refine Finset.sum_congr rfl fun A _ => by ring

lemma singlePathExpect_true {n : ℕ} (_hn : 1 ≤ n) (π : Fin n → ℝ)
    (F : Fin n → Finset (Fin n) → ℝ) :
    singlePathExpect π true F = ((n : ℝ)⁻¹) * ∑ g : Fin n, F g ∅ := by
  unfold singlePathExpect singlePathWeight singleColorProb
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun g _ => ?_
  simp only [↓reduceIte, mul_ite, mul_one, mul_zero, ite_mul, zero_mul,
    Finset.sum_ite_eq', Finset.mem_univ]

lemma singlePathExpect_of_card {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ)
    (φ : ℕ → ℝ) :
    singlePathExpect π false (fun _ A => φ A.card) =
      ∑ z : Fin n, π z * φ (z.val + 1) := by
  rw [singlePathExpect_eq_def2_sampling]
  have hinner : ∀ g : Fin n,
      ∑ z : Fin n, π z * (((Nat.choose (n - 1) z.val : ℕ) : ℝ)⁻¹ *
        ∑ R ∈ Finset.powersetCard z.val (Finset.univ.erase g), φ (insert g R).card) =
      ∑ z : Fin n, π z * φ (z.val + 1) := by
    intro g
    refine Finset.sum_congr rfl fun z _ => ?_
    have hconst : ∑ R ∈ Finset.powersetCard z.val (Finset.univ.erase g), φ (insert g R).card =
        ((Nat.choose (n - 1) z.val : ℕ) : ℝ) * φ (z.val + 1) := by
      have hcongr : ∀ R ∈ Finset.powersetCard z.val (Finset.univ.erase g),
          φ (insert g R).card = φ (z.val + 1) := by
        intro R hR
        rcases Finset.mem_powersetCard.mp hR with ⟨hsub, hcard⟩
        have hgR : g ∉ R := fun hg => (Finset.mem_erase.mp (hsub hg)).1 rfl
        rw [Finset.card_insert_of_notMem hgR, hcard]
      rw [Finset.sum_congr rfl hcongr, Finset.sum_const, Finset.card_powersetCard,
        Finset.card_erase_of_mem (Finset.mem_univ g), Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul]
    rw [hconst, ← mul_assoc]
    have hpos : 0 < Nat.choose (n - 1) z.val := Nat.choose_pos (by omega)
    have hne : ((Nat.choose (n - 1) z.val : ℕ) : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hpos.ne'
    rw [mul_assoc (π z), inv_mul_cancel_left₀ hne]
  simp_rw [hinner]
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, ← mul_assoc,
    inv_mul_cancel₀ (Nat.cast_ne_zero.mpr (by omega : n ≠ 0)), one_mul]

lemma singlePathExpect_one {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ) (hπ : ∑ z : Fin n, π z = 1)
    (inS : Bool) :
    singlePathExpect π inS (fun _ _ => 1) = 1 := by
  cases inS
  · have := singlePathExpect_of_card hn π (fun _ => 1)
    simpa [hπ] using this
  · rw [singlePathExpect_true hn]
    have hn0 : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
    simp [inv_mul_cancel₀ hn0]

lemma singlePathExpect_card_pow {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ) (inS : Bool) (r : ℕ)
    (hr : 1 ≤ r) :
    singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r) =
      if inS then 0 else ∑ z : Fin n, π z * ((z.val + 1 : ℕ) : ℝ) ^ r := by
  cases inS
  · simp only [Bool.false_eq_true, ↓reduceIte]
    exact singlePathExpect_of_card hn π (fun c => (c : ℝ) ^ r)
  · simp only [↓reduceIte]
    rw [singlePathExpect_true hn]
    have h0 : (0 : ℝ) ^ r = 0 := zero_pow (by omega)
    simp [h0]

lemma singlePathExpect_mem_self {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ)
    (hπ : ∑ z : Fin n, π z = 1) (inS : Bool) :
    singlePathExpect π inS (fun g A => if g ∈ A then 1 else 0) = if inS then 0 else 1 := by
  cases inS
  · simp only [Bool.false_eq_true, ↓reduceIte]
    rw [singlePathExpect_eq_def2_sampling]
    have hinner : ∀ g : Fin n,
        ∑ z : Fin n, π z * (((Nat.choose (n - 1) z.val : ℕ) : ℝ)⁻¹ *
          ∑ R ∈ Finset.powersetCard z.val (Finset.univ.erase g),
            if g ∈ insert g R then (1 : ℝ) else 0) = 1 := by
      intro g
      have h1 : ∀ z : Fin n,
          π z * (((Nat.choose (n - 1) z.val : ℕ) : ℝ)⁻¹ *
            ∑ R ∈ Finset.powersetCard z.val (Finset.univ.erase g),
              if g ∈ insert g R then (1 : ℝ) else 0) = π z := by
        intro z
        have hpos : 0 < Nat.choose (n - 1) z.val := Nat.choose_pos (by omega)
        have hne : ((Nat.choose (n - 1) z.val : ℕ) : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hpos.ne'
        simp [Finset.card_powersetCard, Finset.card_erase_of_mem, hne]
      simp_rw [h1]
      exact hπ
    simp_rw [hinner]
    have hn0 : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
    simp [inv_mul_cancel₀ hn0]
  · simp only [↓reduceIte]
    rw [singlePathExpect_true hn]
    simp

/-- Product factorization of `expectCondS` over independent paths. -/
lemma expectCondS_prod {n : ℕ} (π : Fin n → ℝ) (S : Finset (Fin n))
    (f : (i : Fin n) → Fin n → Finset (Fin n) → ℝ) :
    expectCondS π S (fun γ C => ∏ i : Fin n, f i (γ i) (C i)) =
      ∏ i : Fin n, singlePathExpect π (decide (i ∈ S)) (f i) := by
  unfold expectCondS singlePathExpect
  have h1 : ∀ γ : Fin n → Fin n,
      ∑ C : Fin n → Finset (Fin n),
        (∏ i : Fin n, singlePathWeight π (decide (i ∈ S)) (γ i) (C i)) *
          (∏ i : Fin n, f i (γ i) (C i)) =
      ∏ i : Fin n, ∑ A : Finset (Fin n),
        singlePathWeight π (decide (i ∈ S)) (γ i) A * f i (γ i) A := by
    intro γ
    simp_rw [← Finset.prod_mul_distrib]
    exact (Fintype.prod_sum (fun i A =>
      singlePathWeight π (decide (i ∈ S)) (γ i) A * f i (γ i) A)).symm
  simp_rw [h1]
  exact (Fintype.prod_sum (fun i g =>
    ∑ A : Finset (Fin n), singlePathWeight π (decide (i ∈ S)) g A * f i g A)).symm

/-- Factorization on any subset `T ⊆ Fin n` of coordinates (unused paths marginalize to `1`). -/
lemma expectCondS_finset_prod {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ)
    (hπ : ∑ z : Fin n, π z = 1) (S T : Finset (Fin n))
    (f : (i : Fin n) → Fin n → Finset (Fin n) → ℝ) :
    expectCondS π S (fun γ C => ∏ i ∈ T, f i (γ i) (C i)) =
      ∏ i ∈ T, singlePathExpect π (decide (i ∈ S)) (f i) := by
  let f' : (i : Fin n) → Fin n → Finset (Fin n) → ℝ :=
    fun i g A => if i ∈ T then f i g A else 1
  have heq : (fun (γ : Fin n → Fin n) (C : Fin n → Finset (Fin n)) => ∏ i ∈ T, f i (γ i) (C i)) =
      (fun γ C => ∏ i : Fin n, f' i (γ i) (C i)) := by
    funext γ C
    symm
    rw [← Finset.prod_subset (Finset.subset_univ T) (fun i _ hi => by simp [f', hi])]
    refine Finset.prod_congr rfl fun i hi => by simp [f', hi]
  rw [heq, expectCondS_prod]
  rw [← Finset.prod_subset (Finset.subset_univ T) (fun i _ hi => by
    have : f' i = fun _ _ => 1 := by funext g A; simp [f', hi]
    rw [this, singlePathExpect_one hn π hπ])]
  refine Finset.prod_congr rfl fun i hi => by
    have : f' i = f i := by funext g A; simp [f', hi]
    rw [this]

/-- Reduction of `expectDk` to `expectCondS` whenever `f (mkAssign ...)` does not depend on
`(perms, eInt)`. -/
lemma expectDk_of_indep {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ) (k : ℕ)
    (f : FullAssign n → ℝ) (F : (Fin n → Fin n) → (Fin n → Finset (Fin n)) → ℝ)
    (hind : ∀ perms eInt γ C, f (mkAssign n hn perms eInt γ C) = F γ C) :
    expectDk hn π k f =
      (((ValidS n k hn).card : ℝ)⁻¹) * ∑ S ∈ ValidS n k hn, expectCondS π S F := by
  unfold expectDk expectCondS
  simp_rw [hind]
  have hinner : ∀ S ∈ ValidS n k hn,
      ∑ _perms : Fin (n - 1) → Equiv.Perm (Fin n),
        ∑ _eInt : Fin (n - 1) × Fin n → Fin n,
          ∑ γ : Fin n → Fin n, ∑ C : Fin n → Finset (Fin n), colorSetProb π S γ C * F γ C =
      (Fintype.card (Fin (n - 1) → Equiv.Perm (Fin n)) : ℝ) *
      (Fintype.card (Fin (n - 1) × Fin n → Fin n) : ℝ) *
      (Fintype.card (Fin n → Fin n) : ℝ) *
      ∑ γ : Fin n → Fin n, ∑ C : Fin n → Finset (Fin n),
        (∏ i : Fin n, singlePathWeight π (decide (i ∈ S)) (γ i) (C i)) * F γ C := by
    intro S _
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    have hcard_γ : (Fintype.card (Fin n → Fin n) : ℝ) = (n : ℝ) ^ n := by
      simp [Fintype.card_fin]
    have hprod_w : ∀ (γ : Fin n → Fin n) (C : Fin n → Finset (Fin n)),
        (∏ i : Fin n, singlePathWeight π (decide (i ∈ S)) (γ i) (C i)) =
          ((n : ℝ) ^ n)⁻¹ * colorSetProb π S γ C := by
      intro γ C
      unfold singlePathWeight colorSetProb
      rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin, inv_pow]
    simp_rw [hprod_w, mul_assoc, ← Finset.mul_sum]
    have hnpos : (0 : ℝ) < (n : ℝ) ^ n := by positivity
    rw [hcard_γ]
    field_simp [ne_of_gt hnpos]
  rw [Finset.sum_congr rfl hinner]
  simp_rw [← Finset.mul_sum]
  have h1 : (Fintype.card (Fin (n - 1) → Equiv.Perm (Fin n)) : ℝ) ≠ 0 := by
    have hne : Nonempty (Fin (n - 1) → Equiv.Perm (Fin n)) := ⟨fun _ => Equiv.refl _⟩
    exact Nat.cast_ne_zero.mpr (@Fintype.card_pos _ _ hne).ne'
  have h2 : (Fintype.card (Fin (n - 1) × Fin n → Fin n) : ℝ) ≠ 0 := by
    have hne : Nonempty (Fin (n - 1) × Fin n → Fin n) := ⟨fun _ => ⟨0, hn⟩⟩
    exact Nat.cast_ne_zero.mpr (@Fintype.card_pos _ _ hne).ne'
  have h3 : (Fintype.card (Fin n → Fin n) : ℝ) ≠ 0 := by
    have hne : Nonempty (Fin n → Fin n) := ⟨fun _ => ⟨0, hn⟩⟩
    exact Nat.cast_ne_zero.mpr (@Fintype.card_pos _ _ hne).ne'
  field_simp [h1, h2, h3]

/-- Anti-vacuity check: `D_k(π)` is a true probability distribution (`𝔼_{D_k(π)}[1] = 1`)
for every `1 ≤ k ≤ n` and every probability distribution `π`. -/
lemma expectDk_const_one {n k : ℕ} (hn : 1 ≤ n) (hk1 : 1 ≤ k) (hkn : k ≤ n)
    (π : Fin n → ℝ) (hπ : ∑ z : Fin n, π z = 1) :
    expectDk hn π k (fun _ => 1) = 1 := by
  rw [expectDk_of_indep hn π k _ (fun _ _ => 1) (fun _ _ _ _ => rfl)]
  have hcond : ∀ S ∈ ValidS n k hn, expectCondS π S (fun _ _ => 1) = 1 := by
    intro S _
    have := expectCondS_finset_prod hn π hπ S ∅ (fun _ _ _ => 1)
    simpa using this
  rw [Finset.sum_congr rfl hcond, Finset.sum_const, nsmul_eq_mul, mul_one]
  have hne : (ValidS n k hn).Nonempty := by
    have hcard : (Finset.univ.erase (⟨0, hn⟩ : Fin n)).card = n - 1 := by
      rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, Fintype.card_fin]
    have hle : k - 1 ≤ (Finset.univ.erase (⟨0, hn⟩ : Fin n)).card := by omega
    obtain ⟨T, hT⟩ := Finset.exists_subset_card_eq hle
    refine ⟨insert ⟨0, hn⟩ T, Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.mem_insert_self _ _, ?_⟩⟩
    have h0T : (⟨0, hn⟩ : Fin n) ∉ T := fun h => (Finset.mem_erase.mp (hT.1 h)).1 rfl
    rw [Finset.card_insert_of_notMem h0T, hT.2]; omega
  exact inv_mul_cancel₀ (Nat.cast_ne_zero.mpr (Finset.card_pos.mpr hne).ne')

/-! ### Linearity & Single-Path `S_n`-Symmetry Identities -/

lemma expectCondS_add {n : ℕ} (π : Fin n → ℝ) (S : Finset (Fin n))
    (F G : (Fin n → Fin n) → (Fin n → Finset (Fin n)) → ℝ) :
    expectCondS π S (fun γ C => F γ C + G γ C) = expectCondS π S F + expectCondS π S G := by
  unfold expectCondS
  simp_rw [mul_add, Finset.sum_add_distrib]

lemma expectCondS_sub {n : ℕ} (π : Fin n → ℝ) (S : Finset (Fin n))
    (F G : (Fin n → Fin n) → (Fin n → Finset (Fin n)) → ℝ) :
    expectCondS π S (fun γ C => F γ C - G γ C) = expectCondS π S F - expectCondS π S G := by
  unfold expectCondS
  simp_rw [mul_sub, Finset.sum_sub_distrib]

lemma expectCondS_const_mul {n : ℕ} (π : Fin n → ℝ) (S : Finset (Fin n)) (c : ℝ)
    (F : (Fin n → Fin n) → (Fin n → Finset (Fin n)) → ℝ) :
    expectCondS π S (fun γ C => c * F γ C) = c * expectCondS π S F := by
  unfold expectCondS
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun γ _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun C _ => by ring

lemma expectCondS_sum {n : ℕ} {ι : Type*} (π : Fin n → ℝ) (S : Finset (Fin n))
    (s : Finset ι) (F : ι → (Fin n → Fin n) → (Fin n → Finset (Fin n)) → ℝ) :
    expectCondS π S (fun γ C => ∑ a ∈ s, F a γ C) = ∑ a ∈ s, expectCondS π S (F a) := by
  unfold expectCondS
  simp_rw [Finset.mul_sum]
  have hinner : ∀ γ : Fin n → Fin n,
      ∑ C : Fin n → Finset (Fin n), ∑ a ∈ s,
        (∏ i : Fin n, singlePathWeight π (decide (i ∈ S)) (γ i) (C i)) * F a γ C =
      ∑ a ∈ s, ∑ C : Fin n → Finset (Fin n),
        (∏ i : Fin n, singlePathWeight π (decide (i ∈ S)) (γ i) (C i)) * F a γ C :=
    fun _ => Finset.sum_comm
  simp_rw [hinner]
  exact Finset.sum_comm

lemma singlePathExpect_add {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (F G : Fin n → Finset (Fin n) → ℝ) :
    singlePathExpect π inS (fun g A => F g A + G g A) =
      singlePathExpect π inS F + singlePathExpect π inS G := by
  unfold singlePathExpect
  simp_rw [mul_add, Finset.sum_add_distrib]

lemma singlePathExpect_sub {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (F G : Fin n → Finset (Fin n) → ℝ) :
    singlePathExpect π inS (fun g A => F g A - G g A) =
      singlePathExpect π inS F - singlePathExpect π inS G := by
  unfold singlePathExpect
  simp_rw [mul_sub, Finset.sum_sub_distrib]

lemma singlePathExpect_sum {n : ℕ} {ι : Type*} (π : Fin n → ℝ) (inS : Bool)
    (s : Finset ι) (F : ι → Fin n → Finset (Fin n) → ℝ) :
    singlePathExpect π inS (fun g A => ∑ a ∈ s, F a g A) =
      ∑ a ∈ s, singlePathExpect π inS (F a) := by
  unfold singlePathExpect
  simp_rw [Finset.mul_sum]
  have hinner : ∀ g : Fin n,
      ∑ A : Finset (Fin n), ∑ a ∈ s, singlePathWeight π inS g A * F a g A =
      ∑ a ∈ s, ∑ A : Finset (Fin n), singlePathWeight π inS g A * F a g A :=
    fun _ => Finset.sum_comm
  simp_rw [hinner]
  exact Finset.sum_comm

lemma singlePathWeight_perm {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (σ : Equiv.Perm (Fin n)) (g : Fin n) (A : Finset (Fin n)) :
    singlePathWeight π inS (σ g) (A.map σ.toEmbedding) = singlePathWeight π inS g A := by
  unfold singlePathWeight singleColorProb
  congr 1
  cases inS
  · simp only [Bool.false_eq_true, ↓reduceIte, Finset.card_map, Finset.mem_map,
      Equiv.coe_toEmbedding]
    have hmem : (∃ x ∈ A, σ x = σ g) ↔ g ∈ A := by
      constructor
      · rintro ⟨x, hx, h⟩; rwa [← σ.injective h]
      · intro hg; exact ⟨g, hg, rfl⟩
    simp only [hmem]
  · simp only [↓reduceIte, Finset.map_eq_empty]

/-- `S_n`-invariance of `singlePathExpect`: permuting colours preserves every single-path moment. -/
lemma singlePathExpect_perm {n : ℕ} (π : Fin n → ℝ) (inS : Bool)
    (σ : Equiv.Perm (Fin n)) (F : Fin n → Finset (Fin n) → ℝ) :
    singlePathExpect π inS (fun g A => F (σ g) (A.map σ.toEmbedding)) =
      singlePathExpect π inS F := by
  unfold singlePathExpect
  have hA : ∀ g : Fin n,
      ∑ A : Finset (Fin n), singlePathWeight π inS g A * F (σ g) (A.map σ.toEmbedding) =
      ∑ A : Finset (Fin n), singlePathWeight π inS (σ g) A * F (σ g) A := by
    intro g
    let e : Finset (Fin n) ≃ Finset (Fin n) :=
      { toFun := fun A => A.map σ.toEmbedding
        invFun := fun A => A.map σ.symm.toEmbedding
        left_inv := fun A => by
          ext x
          simp only [Finset.mem_map, Equiv.coe_toEmbedding]
          constructor
          · rintro ⟨y, ⟨z, hz, rfl⟩, rfl⟩; simpa using hz
          · intro hx; exact ⟨σ x, ⟨x, hx, rfl⟩, by simp⟩
        right_inv := fun A => by
          ext x
          simp only [Finset.mem_map, Equiv.coe_toEmbedding]
          constructor
          · rintro ⟨y, ⟨z, hz, rfl⟩, rfl⟩; simpa using hz
          · intro hx; exact ⟨σ.symm x, ⟨x, hx, rfl⟩, by simp⟩ }
    rw [← Equiv.sum_comp e (fun A => singlePathWeight π inS (σ g) A * F (σ g) A)]
    refine Finset.sum_congr rfl fun A _ => ?_
    change singlePathWeight π inS g A * F (σ g) (A.map σ.toEmbedding) =
      singlePathWeight π inS (σ g) (A.map σ.toEmbedding) * F (σ g) (A.map σ.toEmbedding)
    rw [singlePathWeight_perm]
  simp_rw [hA]
  exact Equiv.sum_comp σ (fun g => ∑ A : Finset (Fin n), singlePathWeight π inS g A * F g A)

/-- `𝔼[|A|^r * 1[α ∈ A]] = 𝔼[|A|^{r+1}] / n` for every `α : Fin n`. -/
lemma singlePathExpect_card_pow_mul_mem {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ) (inS : Bool)
    (r : ℕ) (α : Fin n) :
    singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r * if α ∈ A then 1 else 0) =
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ (r + 1)) / (n : ℝ) := by
  have hconst : ∀ β : Fin n,
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r * if β ∈ A then 1 else 0) =
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r * if α ∈ A then 1 else 0) := by
    intro β
    let σ := Equiv.swap β α
    rw [← singlePathExpect_perm π inS σ (fun _ A => (A.card : ℝ) ^ r * if α ∈ A then 1 else 0)]
    refine congrArg (singlePathExpect π inS) ?_
    funext g A
    simp only [Finset.card_map, Finset.mem_map, Equiv.coe_toEmbedding]
    have hmem : (∃ x ∈ A, σ x = α) ↔ β ∈ A := by
      constructor
      · rintro ⟨x, hx, h⟩
        have : x = β := σ.injective (by simp [σ, h])
        rwa [← this]
      · intro hβ; exact ⟨β, hβ, by simp [σ]⟩
    simp only [hmem]
  have hsum : ∑ β : Fin n,
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r * if β ∈ A then 1 else 0) =
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ (r + 1)) := by
    rw [← singlePathExpect_sum]
    refine congrArg (singlePathExpect π inS) ?_
    funext g A
    rw [← Finset.mul_sum]
    have hcard : ∑ β : Fin n, (if β ∈ A then (1 : ℝ) else 0) = (A.card : ℝ) := by
      simp
    rw [hcard, pow_succ]
  rw [Finset.sum_congr rfl (fun β _ => hconst β), Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul] at hsum
  have hn0 : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  rw [eq_div_iff hn0, mul_comm, hsum]

/-- `𝔼[1[g = α] * |A|^r] = 𝔼[|A|^r] / n` for every `α : Fin n`. -/
lemma singlePathExpect_eq_mul_card_pow {n : ℕ} (hn : 1 ≤ n) (π : Fin n → ℝ) (inS : Bool)
    (r : ℕ) (α : Fin n) :
    singlePathExpect π inS (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ) ^ r) =
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r) / (n : ℝ) := by
  have hconst : ∀ β : Fin n,
      singlePathExpect π inS (fun g A => (if g = β then (1 : ℝ) else 0) * (A.card : ℝ) ^ r) =
      singlePathExpect π inS (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ) ^ r) := by
    intro β
    let σ := Equiv.swap β α
    rw [← singlePathExpect_perm π inS σ
      (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ) ^ r)]
    refine congrArg (singlePathExpect π inS) ?_
    funext g A
    have heq : (σ g = α) ↔ (g = β) := by
      constructor
      · intro h; exact σ.injective (by simp [σ, h])
      · rintro rfl; simp [σ]
    simp only [Finset.card_map, heq]
  have hsum : ∑ β : Fin n,
      singlePathExpect π inS (fun g A => (if g = β then (1 : ℝ) else 0) * (A.card : ℝ) ^ r) =
      singlePathExpect π inS (fun _ A => (A.card : ℝ) ^ r) := by
    rw [← singlePathExpect_sum]
    refine congrArg (singlePathExpect π inS) ?_
    funext g A
    rw [← Finset.sum_mul]
    simp
  rw [Finset.sum_congr rfl (fun β _ => hconst β), Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul] at hsum
  have hn0 : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  rw [eq_div_iff hn0, mul_comm, hsum]

/-- Transitivity of `S_n` on ordered pairs of distinct elements `(u₁, v₁)` and `(u₂, v₂)`. -/
lemma exists_perm_pair {n : ℕ} {u₁ v₁ u₂ v₂ : Fin n} (h1 : u₁ ≠ v₁) (h2 : u₂ ≠ v₂) :
    ∃ σ : Equiv.Perm (Fin n), σ u₁ = u₂ ∧ σ v₁ = v₂ := by
  let τ₁ := Equiv.swap u₁ u₂
  have hne : τ₁ v₁ ≠ u₂ := by
    intro h
    have : v₁ = u₁ := τ₁.injective (by simp [τ₁, h])
    exact h1 this.symm
  let τ₂ := Equiv.swap (τ₁ v₁) v₂
  refine ⟨τ₁.trans τ₂, ?_, ?_⟩
  · simp only [Equiv.trans_apply, τ₁, Equiv.swap_apply_left, τ₂]
    exact Equiv.swap_apply_of_ne_of_ne hne.symm h2
  · simp [τ₂]

/-- `𝔼[1[g = α] * 1[β ∈ A]]`:
- for `α = β`: `𝔼[1[g ∈ A]] / n`;
- for `α ≠ β`: `(𝔼[|A|] - 𝔼[1[g ∈ A]]) / (n * (n - 1))`. -/
lemma singlePathExpect_eq_mul_mem {n : ℕ} (hn : 2 ≤ n) (π : Fin n → ℝ)
    (hπ : ∑ z : Fin n, π z = 1) (inS : Bool) (α β : Fin n) :
    singlePathExpect π inS (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0) =
      if α = β then
        (if inS then 0 else 1) / (n : ℝ)
      else
        (singlePathExpect π inS (fun _ A => (A.card : ℝ)) - (if inS then 0 else 1)) /
          ((n : ℝ) * ((n : ℝ) - 1)) := by
  by_cases hab : α = β
  · subst hab
    simp only [↓reduceIte]
    have hconst : ∀ u : Fin n,
        singlePathExpect π inS
          (fun g A => (if g = u then (1 : ℝ) else 0) * if u ∈ A then 1 else 0) =
        singlePathExpect π inS
          (fun g A => (if g = α then (1 : ℝ) else 0) * if α ∈ A then 1 else 0) := by
      intro u
      let σ := Equiv.swap u α
      rw [← singlePathExpect_perm π inS σ
        (fun g A => (if g = α then (1 : ℝ) else 0) * if α ∈ A then 1 else 0)]
      refine congrArg (singlePathExpect π inS) ?_
      funext g A
      have h1 : (σ g = α) ↔ (g = u) := ⟨fun h => σ.injective (by simp [σ, h]), fun h => by simp [σ, h]⟩
      have h2 : (α ∈ A.map σ.toEmbedding) ↔ (u ∈ A) := by
        simp only [Finset.mem_map, Equiv.coe_toEmbedding]
        exact ⟨fun ⟨x, hx, h⟩ => (σ.injective (h.trans (Equiv.swap_apply_left u α).symm)) ▸ hx,
          fun hu => ⟨u, hu, by simp [σ]⟩⟩
      simp only [h1, h2]
    have hsum : ∑ u : Fin n,
        singlePathExpect π inS
          (fun g A => (if g = u then (1 : ℝ) else 0) * if u ∈ A then 1 else 0) =
        if inS then 0 else 1 := by
      rw [← singlePathExpect_sum, ← singlePathExpect_mem_self (by omega) π hπ inS]
      refine congrArg (singlePathExpect π inS) ?_
      funext g A
      have : ∑ u : Fin n, (if g = u then (1 : ℝ) else 0) * (if u ∈ A then 1 else 0) =
          ∑ u : Fin n, if u = g then (if u ∈ A then (1 : ℝ) else 0) else 0 := by
        refine Finset.sum_congr rfl fun u _ => ?_
        by_cases h : u = g
        · subst h; simp
        · simp [h, Ne.symm h]
      rw [this, Finset.sum_ite_eq']
      simp
    rw [Finset.sum_congr rfl (fun u _ => hconst u), Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul] at hsum
    have hn0 : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
    rw [eq_div_iff hn0, mul_comm, hsum]
  · simp only [hab, ↓reduceIte]
    have hconst : ∀ u : Fin n, ∀ v ∈ Finset.univ.erase u,
        singlePathExpect π inS
          (fun g A => (if g = u then (1 : ℝ) else 0) * if v ∈ A then 1 else 0) =
        singlePathExpect π inS
          (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0) := by
      intro u v hv
      have huv : u ≠ v := (Finset.mem_erase.mp hv).1.symm
      obtain ⟨σ, hσu, hσv⟩ := exists_perm_pair huv hab
      rw [← singlePathExpect_perm π inS σ
        (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0)]
      refine congrArg (singlePathExpect π inS) ?_
      funext g A
      have h1 : (σ g = α) ↔ (g = u) :=
        ⟨fun h => σ.injective (h.trans hσu.symm), fun h => h ▸ hσu⟩
      have h2 : (β ∈ A.map σ.toEmbedding) ↔ (v ∈ A) := by
        simp only [Finset.mem_map, Equiv.coe_toEmbedding]
        exact ⟨fun ⟨x, hx, h⟩ => (σ.injective (h.trans hσv.symm)) ▸ hx, fun hvA => ⟨v, hvA, hσv⟩⟩
      simp only [h1, h2]
    have hsum : ∑ u : Fin n, ∑ v ∈ Finset.univ.erase u,
        singlePathExpect π inS
          (fun g A => (if g = u then (1 : ℝ) else 0) * if v ∈ A then 1 else 0) =
        singlePathExpect π inS (fun _ A => (A.card : ℝ)) - (if inS then 0 else 1) := by
      simp_rw [← singlePathExpect_sum]
      rw [← singlePathExpect_mem_self (by omega) π hπ inS, ← singlePathExpect_sub]
      refine congrArg (singlePathExpect π inS) ?_
      funext g A
      have hinner : ∀ u : Fin n,
          ∑ v ∈ Finset.univ.erase u, (if g = u then (1 : ℝ) else 0) * (if v ∈ A then 1 else 0) =
          (if g = u then (1 : ℝ) else 0) * ((A.card : ℝ) - if u ∈ A then 1 else 0) := by
        intro u
        rw [← Finset.mul_sum]
        congr 1
        have htot : ∑ v : Fin n, (if v ∈ A then (1 : ℝ) else 0) = (A.card : ℝ) := by simp
        rw [← htot, ← Finset.add_sum_erase _ _ (Finset.mem_univ u)]
        ring
      simp_rw [hinner]
      have : ∑ u : Fin n, (if g = u then (1 : ℝ) else 0) * ((A.card : ℝ) - if u ∈ A then 1 else 0) =
          ∑ u : Fin n, if u = g then ((A.card : ℝ) - if u ∈ A then 1 else 0) else 0 := by
        refine Finset.sum_congr rfl fun u _ => ?_
        by_cases h : u = g
        · subst h; simp
        · simp [h, Ne.symm h]
      rw [this, Finset.sum_ite_eq']
      simp
    have hcnt : ∑ u : Fin n, ∑ v ∈ Finset.univ.erase u,
        singlePathExpect π inS
          (fun g A => (if g = u then (1 : ℝ) else 0) * if v ∈ A then 1 else 0) =
        ((n : ℝ) * ((n : ℝ) - 1)) *
        singlePathExpect π inS
          (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0) := by
      have h1 : ∀ u : Fin n,
          ∑ v ∈ Finset.univ.erase u,
            singlePathExpect π inS
              (fun g A => (if g = u then (1 : ℝ) else 0) * if v ∈ A then 1 else 0) =
          ((n : ℝ) - 1) * singlePathExpect π inS
            (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0) := by
        intro u
        rw [Finset.sum_congr rfl (hconst u), Finset.sum_const,
          Finset.card_erase_of_mem (Finset.mem_univ u), Finset.card_univ, Fintype.card_fin,
          nsmul_eq_mul, Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one]
      simp_rw [h1]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, ← mul_assoc]
    rw [hcnt] at hsum
    have hden0 : (n : ℝ) * ((n : ℝ) - 1) ≠ 0 := by
      have hnR : (2 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
      nlinarith
    rw [eq_div_iff hden0, mul_comm, hsum]

/-! ## Section 2: Exact Parameters at `(t, n) = (2, 8)` and Witness Polynomial `p ∈ A(X)_{≤ 2}` -/

lemma chebNode_8_2 :
    chebNode 8 2 0 = 1 ∧ chebNode 8 2 1 = 4 ∧ chebNode 8 2 2 = 8 := by
  refine ⟨by simp [chebNode], ?_, by simp [chebNode]⟩
  unfold chebNode
  simp only [Fin.val_one, one_ne_zero, ↓reduceIte, show (1 : ℕ) ≠ 2 by omega, Nat.cast_ofNat,
    Nat.cast_one, one_mul, Real.cos_pi_div_two, mul_zero, sub_zero]
  norm_num

lemma lagrangeZero_8_2 :
    lagrangeZero 8 2 0 = 32 / 21 ∧
    lagrangeZero 8 2 1 = -2 / 3 ∧
    lagrangeZero 8 2 2 = 1 / 7 := by
  obtain ⟨h0, h1, h2⟩ := chebNode_8_2
  have he0 : (Finset.univ : Finset (Fin 3)).erase 0 = {1, 2} := by decide
  have he1 : (Finset.univ : Finset (Fin 3)).erase 1 = {0, 2} := by decide
  have he2 : (Finset.univ : Finset (Fin 3)).erase 2 = {0, 1} := by decide
  refine ⟨?_, ?_, ?_⟩
  · unfold lagrangeZero; rw [he0, Finset.prod_pair (by decide), h0, h1, h2]; norm_num
  · unfold lagrangeZero; rw [he1, Finset.prod_pair (by decide), h0, h1, h2]; norm_num
  · unfold lagrangeZero; rw [he2, Finset.prod_pair (by decide), h0, h1, h2]; norm_num

lemma piCheb_8_2 (m : Fin 8) :
    piCheb 8 2 m =
      if m = 0 then 32 / 49
      else if m = 3 then 14 / 49
      else if m = 7 then 3 / 49
      else 0 := by
  obtain ⟨h0, h1, h2⟩ := chebNode_8_2
  obtain ⟨l0, l1, l2⟩ := lagrangeZero_8_2
  unfold piCheb
  rw [Fin.sum_univ_three, Fin.sum_univ_three, h0, h1, h2, l0, l1, l2]
  fin_cases m <;> norm_num

lemma sum_piCheb_8_2 : ∑ m : Fin 8, piCheb 8 2 m = 1 := by
  rw [Fin.sum_univ_eight]
  simp only [piCheb_8_2]
  norm_num

lemma moments_piCheb_8_2 :
    (∑ z : Fin 8, piCheb 8 2 z * ((z.val + 1 : ℕ) : ℝ) ^ 1) = 16 / 7 ∧
    (∑ z : Fin 8, piCheb 8 2 z * ((z.val + 1 : ℕ) : ℝ) ^ 2) = 64 / 7 ∧
    (∑ z : Fin 8, piCheb 8 2 z * ((z.val + 1 : ℕ) : ℝ) ^ 3) = 352 / 7 ∧
    (∑ z : Fin 8, piCheb 8 2 z * ((z.val + 1 : ℕ) : ℝ) ^ 4) = 2272 / 7 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    (rw [Fin.sum_univ_eight]; simp only [piCheb_8_2]; norm_num)

/-! ### Explicit Block-Degree-`2` Witness Polynomial `p ∈ A(X)_{≤ 2}` -/

/-- Row-0 (1-indexed Row-1) colour count observable `Z_i := ∑_α ⟦c_{(0, i), α} = 1⟧ ∈ A(X)_{≤ 1}`. -/
def ZObs (i : Fin 8) (x : FullAssign 8) : ℝ :=
  ∑ α : Fin 8, ind (.col 0 i α) true x

/-- Basis element `b₀ := Z_1 - Z_2` (1-indexed `Z_2 - Z_3`). -/
def b0 (x : FullAssign 8) : ℝ := ZObs 1 x - ZObs 2 x

/-- Basis element `b₁ := Z_1^2 - Z_2^2` (1-indexed `Z_2^2 - Z_3^2`). -/
def b1 (x : FullAssign 8) : ℝ := (ZObs 1 x) ^ 2 - (ZObs 2 x) ^ 2

/-- Background columns `{3, 4, 5, 6, 7}` (1-indexed `{4, 5, 6, 7, 8}`). -/
def bgCols : Finset (Fin 8) := {3, 4, 5, 6, 7}

/-- Basis element `b₂ := (Z_1 - Z_2) * ∑_{k ∈ {3..7}} Z_k`. -/
def b2 (x : FullAssign 8) : ℝ := (ZObs 1 x - ZObs 2 x) * ∑ k ∈ bgCols, ZObs k x

/-- Cross-row observable `b₃ := W_{2,3} := ∑_j ∑_α ⟦e_{(7, j)} = α⟧ (⟦c_{(0, 1), α} = 1⟧ - ⟦c_{(0, 2), α} = 1⟧)`. -/
def b3 (x : FullAssign 8) : ℝ :=
  ∑ j : Fin 8, ∑ α : Fin 8,
    ind (.sel 7 j) α x * (ind (.col 0 1 α) true x - ind (.col 0 2 α) true x)

/-- Explicit integer witness polynomial `p := 7 b₀ - 3 b₁ + b₂ + 7 b₃ ∈ A(X)_{≤ 2}`. -/
def witnessP (x : FullAssign 8) : ℝ :=
  7 * b0 x - 3 * b1 x + b2 x + 7 * b3 x

lemma ZObs_mem_blockDegLe (i : Fin 8) : ZObs i ∈ BlockDegLe 8 2 := by
  have h : ZObs i = ∑ α : Fin 8, ind (.col 0 i α) true := by
    funext x; simp [ZObs]
  rw [h]
  exact Submodule.sum_mem _ fun α _ => ind_mem_blockDegLe (by omega) (by omega) (.col 0 i α) true

lemma ZObs_mul_ZObs_mem_blockDegLe (i j : Fin 8) :
    (fun x => ZObs i x * ZObs j x) ∈ BlockDegLe 8 2 := by
  have h : (fun x => ZObs i x * ZObs j x) =
      ∑ α : Fin 8, ∑ β : Fin 8, (fun x => ind (.col 0 i α) true x * ind (.col 0 j β) true x) := by
    funext x
    rw [ZObs, ZObs, Finset.sum_mul]
    simp only [Finset.sum_apply]
    exact Finset.sum_congr rfl fun α _ => Finset.mul_sum _ _ _
  rw [h]
  exact Submodule.sum_mem _ fun α _ => Submodule.sum_mem _ fun β _ =>
    ind_mul_ind_mem_blockDegLe (by omega) (le_refl 2) (.col 0 i α) true (.col 0 j β) true

lemma b0_mem_blockDegLe : b0 ∈ BlockDegLe 8 2 :=
  Submodule.sub_mem _ (ZObs_mem_blockDegLe 1) (ZObs_mem_blockDegLe 2)

lemma b1_mem_blockDegLe : b1 ∈ BlockDegLe 8 2 := by
  have h : b1 = (fun x => ZObs 1 x * ZObs 1 x) - (fun x => ZObs 2 x * ZObs 2 x) := by
    funext x; simp [b1, sq]
  rw [h]
  exact Submodule.sub_mem _ (ZObs_mul_ZObs_mem_blockDegLe 1 1) (ZObs_mul_ZObs_mem_blockDegLe 2 2)

lemma b2_mem_blockDegLe : b2 ∈ BlockDegLe 8 2 := by
  have h : b2 = ∑ k ∈ bgCols,
      ((fun x => ZObs 1 x * ZObs k x) - (fun x => ZObs 2 x * ZObs k x)) := by
    funext x
    simp only [b2, Finset.sum_apply, Pi.sub_apply, Finset.mul_sum, sub_mul]
  rw [h]
  exact Submodule.sum_mem _ fun k _ =>
    Submodule.sub_mem _ (ZObs_mul_ZObs_mem_blockDegLe 1 k) (ZObs_mul_ZObs_mem_blockDegLe 2 k)

lemma b3_mem_blockDegLe : b3 ∈ BlockDegLe 8 2 := by
  have h : b3 = ∑ j : Fin 8, ∑ α : Fin 8,
      ((fun x => ind (.sel 7 j) α x * ind (.col 0 1 α) true x) -
       (fun x => ind (.sel 7 j) α x * ind (.col 0 2 α) true x)) := by
    funext x
    simp only [b3, Finset.sum_apply, Pi.sub_apply, mul_sub]
  rw [h]
  exact Submodule.sum_mem _ fun j _ => Submodule.sum_mem _ fun α _ =>
    Submodule.sub_mem _
      (ind_mul_ind_mem_blockDegLe (by omega) (le_refl 2) (.sel 7 j) α (.col 0 1 α) true)
      (ind_mul_ind_mem_blockDegLe (by omega) (le_refl 2) (.sel 7 j) α (.col 0 2 α) true)

theorem witnessP_mem_blockDegLe : witnessP ∈ BlockDegLe 8 2 := by
  have h : witnessP = (7 : ℝ) • b0 - (3 : ℝ) • b1 + b2 + (7 : ℝ) • b3 := by
    funext x; simp [witnessP]
  rw [h]
  exact Submodule.add_mem _
    (Submodule.add_mem _
      (Submodule.sub_mem _
        (Submodule.smul_mem _ _ b0_mem_blockDegLe)
        (Submodule.smul_mem _ _ b1_mem_blockDegLe))
      b2_mem_blockDegLe)
    (Submodule.smul_mem _ _ b3_mem_blockDegLe)

/-! ## Section 3: Lemmas 1 & 2 (Path-Bijection Identity & Exact Conditional Gram Matrix) -/

/-- Path-indexed observable `b0` on `(γ, C)`. -/
def b0F (_γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) : ℝ :=
  ((C 1).card : ℝ) - ((C 2).card : ℝ)

/-- Path-indexed observable `b1` on `(γ, C)`. -/
def b1F (_γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) : ℝ :=
  ((C 1).card : ℝ) ^ 2 - ((C 2).card : ℝ) ^ 2

/-- Path-indexed observable `b2` on `(γ, C)`. -/
def b2F (_γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) : ℝ :=
  (((C 1).card : ℝ) - ((C 2).card : ℝ)) * ∑ k ∈ bgCols, ((C k).card : ℝ)

/-- Single-path indicator difference `Y_i := 1[γ_i ∈ C_1] - 1[γ_i ∈ C_2]`. -/
def YTerm (i : Fin 8) (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) : ℝ :=
  (if γ i ∈ C 1 then (1 : ℝ) else 0) - (if γ i ∈ C 2 then (1 : ℝ) else 0)

/-- Path-indexed observable `b3 = W_{2,3} = ∑_{i=0}^7 Y_i` on `(γ, C)`. -/
def b3F (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) : ℝ :=
  ∑ i : Fin 8, YTerm i γ C

/-- Path-indexed witness `p` on `(γ, C)`. -/
def witnessPF (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) : ℝ :=
  7 * b0F γ C - 3 * b1F γ C + b2F γ C + 7 * b3F γ C

lemma ZObs_on_mkAssign (perms : Fin 7 → Equiv.Perm (Fin 8))
    (eInt : Fin 7 × Fin 8 → Fin 8) (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8))
    (i : Fin 8) :
    ZObs i (mkAssign 8 (by omega) perms eInt γ C) = ((C i).card : ℝ) := by
  have hcol : ∀ α : Fin 8,
      ind (.col 0 i α) true (mkAssign 8 (by omega) perms eInt γ C) =
        if α ∈ C i then 1 else 0 := by
    intro α
    dsimp only [ind, mkAssign]
    change (if decide (α ∈ C i) = true then (1 : ℝ) else 0) = if α ∈ C i then 1 else 0
    simp
  unfold ZObs
  simp_rw [hcol]
  simp

/-- **Lemma 1 (Pointwise Path-Bijection Identity):**
On every assignment in the support of `D_k(π)`, `b₀, b₁, b₂, b₃` (and hence `witnessP`) depend
ONLY on `(γ, C)`, completely independent of `perms` and `eInt`. -/
lemma lemma1_b3_on_mkAssign (perms : Fin 7 → Equiv.Perm (Fin 8))
    (eInt : Fin 7 × Fin 8 → Fin 8) (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) :
    b3 (mkAssign 8 (by omega) perms eInt γ C) = b3F γ C := by
  unfold b3 b3F YTerm
  let τ : Equiv.Perm (Fin 8) := pathPerm perms 7 (by omega)
  have hsel : ∀ (j α : Fin 8),
      ind (.sel 7 j) α (mkAssign 8 (by omega) perms eInt γ C) =
        if γ (τ.symm j) = α then 1 else 0 := by
    intro j α
    have hval : mkAssign 8 (by omega) perms eInt γ C (.sel 7 j) = γ (τ.symm j) := by
      change (if hr : (7 : Fin 8).val < 8 - 1 then eInt (⟨(7 : Fin 8).val, hr⟩, j)
        else γ (τ.symm j)) = γ (τ.symm j)
      split_ifs with hr
      · exact absurd hr (by decide)
      · rfl
    unfold ind
    rw [hval]
    rfl
  have hcol : ∀ (p α : Fin 8),
      ind (.col 0 p α) true (mkAssign 8 (by omega) perms eInt γ C) =
        if α ∈ C p then 1 else 0 := by
    intro p α
    dsimp only [ind, mkAssign]
    change (if decide (α ∈ C p) = true then (1 : ℝ) else 0) = if α ∈ C p then 1 else 0
    simp
  simp_rw [hsel, hcol]
  rw [← Equiv.sum_comp τ (fun j => ∑ α : Fin 8,
    (if γ (τ.symm j) = α then (1 : ℝ) else 0) *
      ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)))]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Equiv.symm_apply_apply]
  have hrew : ∀ α : Fin 8,
      (if γ i = α then (1 : ℝ) else 0) *
        ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) =
      if α = γ i then
        ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0))
      else 0 := by
    intro α
    by_cases h : α = γ i
    · subst h; simp
    · simp [h, Ne.symm h]
  simp_rw [hrew]
  rw [Finset.sum_ite_eq']
  simp

lemma lemma1_witness_on_mkAssign (perms : Fin 7 → Equiv.Perm (Fin 8))
    (eInt : Fin 7 × Fin 8 → Fin 8) (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) :
    witnessP (mkAssign 8 (by omega) perms eInt γ C) = witnessPF γ C := by
  unfold witnessP witnessPF b0 b1 b2 b0F b1F b2F
  simp_rw [ZObs_on_mkAssign, lemma1_b3_on_mkAssign]

/-! ### Helper Specializations of Product Factorization & Single-Path Moments at `π_{8,2}` -/

/-- Indicator `I_i(S) := 1[i ∉ S]` as a real number in `{0, 1}`. -/
def indNotInS (S : Finset (Fin 8)) (i : Fin 8) : ℝ :=
  if i ∈ S then 0 else 1

lemma indNotInS_sq (S : Finset (Fin 8)) (i : Fin 8) :
    indNotInS S i * indNotInS S i = indNotInS S i := by
  unfold indNotInS; split_ifs <;> norm_num

lemma sp_card_pow_8_2 (S : Finset (Fin 8)) (i : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun _ A => (A.card : ℝ) ^ 1) =
      indNotInS S i * (16 / 7) ∧
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun _ A => (A.card : ℝ) ^ 2) =
      indNotInS S i * (64 / 7) ∧
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun _ A => (A.card : ℝ) ^ 3) =
      indNotInS S i * (352 / 7) ∧
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun _ A => (A.card : ℝ) ^ 4) =
      indNotInS S i * (2272 / 7) := by
  obtain ⟨hm1, hm2, hm3, hm4⟩ := moments_piCheb_8_2
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [singlePathExpect_card_pow (by omega) _ _ 1 (by omega), hm1]
    unfold indNotInS; by_cases hi : i ∈ S <;> simp [hi]
  · rw [singlePathExpect_card_pow (by omega) _ _ 2 (by omega), hm2]
    unfold indNotInS; by_cases hi : i ∈ S <;> simp [hi]
  · rw [singlePathExpect_card_pow (by omega) _ _ 3 (by omega), hm3]
    unfold indNotInS; by_cases hi : i ∈ S <;> simp [hi]
  · rw [singlePathExpect_card_pow (by omega) _ _ 4 (by omega), hm4]
    unfold indNotInS; by_cases hi : i ∈ S <;> simp [hi]

lemma sp_card_8_2 (S : Finset (Fin 8)) (i : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun _ A => (A.card : ℝ)) =
      indNotInS S i * (16 / 7) := by
  simpa only [pow_one] using (sp_card_pow_8_2 S i).1

lemma sp_mem_8_2 (S : Finset (Fin 8)) (i α : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun _ A => if α ∈ A then 1 else 0) =
      indNotInS S i * (2 / 7) := by
  have h := singlePathExpect_card_pow_mul_mem (by omega) (piCheb 8 2) (decide (i ∈ S)) 0 α
  simp only [pow_zero, one_mul, zero_add] at h
  rw [h, (sp_card_pow_8_2 S i).1]
  ring

lemma sp_card_mul_mem_8_2 (S : Finset (Fin 8)) (i α : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S))
      (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0) =
      indNotInS S i * (8 / 7) := by
  have h := singlePathExpect_card_pow_mul_mem (by omega) (piCheb 8 2) (decide (i ∈ S)) 1 α
  simp only [pow_one] at h
  rw [h, (sp_card_pow_8_2 S i).2.1]
  ring

lemma sp_card_sq_mul_mem_8_2 (S : Finset (Fin 8)) (i α : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S))
      (fun _ A => (A.card : ℝ) ^ 2 * if α ∈ A then 1 else 0) =
      indNotInS S i * (44 / 7) := by
  have h := singlePathExpect_card_pow_mul_mem (by omega) (piCheb 8 2) (decide (i ∈ S)) 2 α
  rw [h, (sp_card_pow_8_2 S i).2.2.1]
  ring

lemma sp_eq_8_2 (S : Finset (Fin 8)) (i α : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S)) (fun g _ => if g = α then 1 else 0) =
      (1 / 8 : ℝ) := by
  have h := singlePathExpect_eq_mul_card_pow (by omega) (piCheb 8 2) (decide (i ∈ S)) 0 α
  simp only [pow_zero, mul_one] at h
  rw [h, singlePathExpect_one (by omega) _ sum_piCheb_8_2]
  norm_num

lemma sp_eq_mul_card_8_2 (S : Finset (Fin 8)) (i α : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S))
      (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ)) =
      indNotInS S i * (2 / 7) := by
  have h := singlePathExpect_eq_mul_card_pow (by omega) (piCheb 8 2) (decide (i ∈ S)) 1 α
  simp only [pow_one] at h
  rw [h, sp_card_8_2 S i]
  ring

lemma sp_eq_mul_card_sq_8_2 (S : Finset (Fin 8)) (i α : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S))
      (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ) ^ 2) =
      indNotInS S i * (8 / 7) := by
  have h := singlePathExpect_eq_mul_card_pow (by omega) (piCheb 8 2) (decide (i ∈ S)) 2 α
  rw [h, (sp_card_pow_8_2 S i).2.1]
  ring

lemma sp_eq_mul_mem_8_2 (S : Finset (Fin 8)) (i α β : Fin 8) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S))
      (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0) =
      if α = β then indNotInS S i * (1 / 8)
      else indNotInS S i * (9 / 392) := by
  rw [singlePathExpect_eq_mul_mem (by omega) _ sum_piCheb_8_2, sp_card_8_2]
  have hI : (if decide (i ∈ S) = true then (0 : ℝ) else 1) = indNotInS S i := by
    unfold indNotInS; by_cases hi : i ∈ S <;> simp [hi]
  rw [hI]
  split_ifs <;> ring

/-- Pointwise on the support of `singlePathWeight`: `1[g ∈ A] = indNotInS S i`! -/
lemma sp_mul_mem_self (S : Finset (Fin 8)) (i : Fin 8)
    (F : Fin 8 → Finset (Fin 8) → ℝ) :
    singlePathExpect (piCheb 8 2) (decide (i ∈ S))
      (fun g A => F g A * if g ∈ A then 1 else 0) =
    indNotInS S i * singlePathExpect (piCheb 8 2) (decide (i ∈ S)) F := by
  unfold singlePathExpect singlePathWeight singleColorProb indNotInS
  by_cases hi : i ∈ S
  · simp only [hi, decide_true, ↓reduceIte, zero_mul]
    refine Finset.sum_eq_zero fun g _ => Finset.sum_eq_zero fun A _ => ?_
    by_cases hA : A = ∅
    · subst hA; simp
    · simp [hA]
  · simp only [hi, decide_false, Bool.false_eq_true, ↓reduceIte, one_mul]
    refine Finset.sum_congr rfl fun g _ => Finset.sum_congr rfl fun A _ => ?_
    by_cases hg : g ∈ A <;> simp [hg]

/-- One-coordinate, two-coordinate, three-coordinate, and four-coordinate factorization helpers. -/
lemma ec_one (S : Finset (Fin 8)) (i : Fin 8) (f : Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S (fun γ C => f (γ i) (C i)) =
      singlePathExpect (piCheb 8 2) (decide (i ∈ S)) f := by
  have h := expectCondS_finset_prod (by omega) (piCheb 8 2) sum_piCheb_8_2 S {i}
    (fun _ => f)
  simpa using h

lemma ec_two (S : Finset (Fin 8)) {i j : Fin 8} (hij : i ≠ j)
    (f₁ f₂ : Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S (fun γ C => f₁ (γ i) (C i) * f₂ (γ j) (C j)) =
      singlePathExpect (piCheb 8 2) (decide (i ∈ S)) f₁ *
      singlePathExpect (piCheb 8 2) (decide (j ∈ S)) f₂ := by
  let F : Fin 8 → Fin 8 → Finset (Fin 8) → ℝ := fun p g A => if p = i then f₁ g A else f₂ g A
  have h := expectCondS_finset_prod (by omega) (piCheb 8 2) sum_piCheb_8_2 S {i, j} F
  simpa [F, Finset.prod_pair hij, hij.symm] using h

lemma ec_three (S : Finset (Fin 8)) {i j k : Fin 8} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k)
    (f₁ f₂ f₃ : Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S
      (fun γ C => f₁ (γ i) (C i) * f₂ (γ j) (C j) * f₃ (γ k) (C k)) =
      singlePathExpect (piCheb 8 2) (decide (i ∈ S)) f₁ *
      singlePathExpect (piCheb 8 2) (decide (j ∈ S)) f₂ *
      singlePathExpect (piCheb 8 2) (decide (k ∈ S)) f₃ := by
  let F : Fin 8 → Fin 8 → Finset (Fin 8) → ℝ :=
    fun p g A => if p = i then f₁ g A else if p = j then f₂ g A else f₃ g A
  have hi : i ∉ ({j, k} : Finset (Fin 8)) := by simp [hij, hik]
  have h := expectCondS_finset_prod (by omega) (piCheb 8 2) sum_piCheb_8_2 S (insert i {j, k}) F
  simp only [Finset.prod_insert hi, Finset.prod_pair hjk, F, ↓reduceIte, hij.symm, hik.symm,
    hjk.symm] at h
  simpa only [mul_assoc] using h

lemma ec_four (S : Finset (Fin 8)) {i j k l : Fin 8}
    (hij : i ≠ j) (hik : i ≠ k) (hil : i ≠ l) (hjk : j ≠ k) (hjl : j ≠ l) (hkl : k ≠ l)
    (f₁ f₂ f₃ f₄ : Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S
      (fun γ C => f₁ (γ i) (C i) * f₂ (γ j) (C j) * f₃ (γ k) (C k) * f₄ (γ l) (C l)) =
      singlePathExpect (piCheb 8 2) (decide (i ∈ S)) f₁ *
      singlePathExpect (piCheb 8 2) (decide (j ∈ S)) f₂ *
      singlePathExpect (piCheb 8 2) (decide (k ∈ S)) f₃ *
      singlePathExpect (piCheb 8 2) (decide (l ∈ S)) f₄ := by
  let F : Fin 8 → Fin 8 → Finset (Fin 8) → ℝ :=
    fun p g A => if p = i then f₁ g A else if p = j then f₂ g A else if p = k then f₃ g A else f₄ g A
  have hi : i ∉ insert j ({k, l} : Finset (Fin 8)) := by simp [hij, hik, hil]
  have hj : j ∉ ({k, l} : Finset (Fin 8)) := by simp [hjk, hjl]
  have h := expectCondS_finset_prod (by omega) (piCheb 8 2) sum_piCheb_8_2 S
    (insert i (insert j {k, l})) F
  simp only [Finset.prod_insert hi, Finset.prod_insert hj, Finset.prod_pair hkl, F, ↓reduceIte,
    hij.symm, hik.symm, hil.symm, hjk.symm, hjl.symm, hkl.symm] at h
  simpa only [mul_assoc] using h

/-- Rewrite `1[γ i ∈ C p]` as `∑ α, 1[γ i = α] * 1[α ∈ C p]`. -/
lemma mem_eq_sum_eq_mul_mem (g : Fin 8) (A : Finset (Fin 8)) :
    (if g ∈ A then (1 : ℝ) else 0) =
      ∑ α : Fin 8, (if g = α then (1 : ℝ) else 0) * (if α ∈ A then (1 : ℝ) else 0) := by
  have : ∀ α : Fin 8, (if g = α then (1 : ℝ) else 0) * (if α ∈ A then (1 : ℝ) else 0) =
      if α = g then (if α ∈ A then (1 : ℝ) else 0) else 0 := by
    intro α
    by_cases h : α = g
    · subst h; simp
    · simp [h, Ne.symm h]
  simp_rw [this]
  rw [Finset.sum_ite_eq']
  simp

/-- Pointwise on the support of `expectCondS`: `1[γ p ∈ C p] = indNotInS S p` inside ANY product! -/
lemma expectCondS_replace_mem_self (S : Finset (Fin 8)) (p : Fin 8)
    (F : (Fin 8 → Fin 8) → (Fin 8 → Finset (Fin 8)) → ℝ) :
    expectCondS (piCheb 8 2) S (fun γ C => F γ C * if γ p ∈ C p then 1 else 0) =
      indNotInS S p * expectCondS (piCheb 8 2) S F := by
  rw [← expectCondS_const_mul]
  unfold expectCondS
  refine Finset.sum_congr rfl fun γ _ => Finset.sum_congr rfl fun C _ => ?_
  by_cases h0 : singlePathWeight (piCheb 8 2) (decide (p ∈ S)) (γ p) (C p) = 0
  · have hp0 : (∏ i : Fin 8, singlePathWeight (piCheb 8 2) (decide (i ∈ S)) (γ i) (C i)) = 0 :=
      Finset.prod_eq_zero (Finset.mem_univ p) h0
    simp [hp0]
  · have hmem : (if γ p ∈ C p then (1 : ℝ) else 0) = indNotInS S p := by
      unfold singlePathWeight singleColorProb at h0
      unfold indNotInS
      by_cases hpS : p ∈ S
      · simp only [hpS, decide_true, ↓reduceIte] at h0 ⊢
        have hCp : C p = ∅ := by by_contra hne; simp [hne] at h0
        simp [hCp]
      · simp only [hpS, decide_false, Bool.false_eq_true, ↓reduceIte] at h0 ⊢
        have hgp : γ p ∈ C p := by by_contra hnm; simp [hnm] at h0
        simp [hgp]
    dsimp only
    rw [hmem]; ring

/-! ### Exact Conditional Gram Entries Given `S` (Lemma 2) -/

/-- The closed-form conditional Gram entries as functions of `(I₁, I₂, c)` at `π_{8,2}`. -/
noncomputable def M00 (I₁ I₂ : ℝ) : ℝ := (I₁ + I₂) * (64 / 7) - 2 * I₁ * I₂ * (16 / 7) ^ 2
noncomputable def M01 (I₁ I₂ : ℝ) : ℝ := (I₁ + I₂) * (352 / 7) - 2 * I₁ * I₂ * (16 / 7) * (64 / 7)
noncomputable def M11 (I₁ I₂ : ℝ) : ℝ := (I₁ + I₂) * (2272 / 7) - 2 * I₁ * I₂ * (64 / 7) ^ 2
noncomputable def M02 (I₁ I₂ c : ℝ) : ℝ := c * (16 / 7) * M00 I₁ I₂
noncomputable def M12 (I₁ I₂ c : ℝ) : ℝ := c * (16 / 7) * M01 I₁ I₂
noncomputable def M22 (I₁ I₂ c : ℝ) : ℝ := (c * (64 / 7) + c * (c - 1) * (16 / 7) ^ 2) * M00 I₁ I₂
noncomputable def M03 (I₁ I₂ : ℝ) : ℝ := (7 / 8) * M00 I₁ I₂ + (I₁ + I₂ - 2 * I₁ * I₂) * (16 / 7)
noncomputable def M13 (I₁ I₂ : ℝ) : ℝ := (7 / 8) * M01 I₁ I₂ + (I₁ + I₂ - 2 * I₁ * I₂) * (64 / 7)
noncomputable def M23 (I₁ I₂ c : ℝ) : ℝ := c * (16 / 7) * M03 I₁ I₂
noncomputable def M33 (I₁ I₂ : ℝ) : ℝ :=
  6 * ((I₁ + I₂) * (16 / 7) / 8 - 2 * I₁ * I₂ * (16 / 7) ^ 2 / 64) +
  30 * M00 I₁ I₂ / 64 +
  (I₁ + I₂) + (I₁ + I₂ - 4 * I₁ * I₂) * (16 / 7) / 8 +
  (3 / 2) * ((1 / 8) * M00 I₁ I₂ + (I₁ + I₂ - 2 * I₁ * I₂) * (16 / 7)) +
  2 * ((I₁ + I₂) * (16 / 7) / 8 - I₁ * I₂ - I₁ * I₂ * (1 / 8 + ((16 / 7) - 1) ^ 2 / 56))

/-- Closed-form conditional expectation `𝔼[p^2 | S]` as a polynomial in `(I₁, I₂, c)`. -/
noncomputable def condWitnessSq (I₁ I₂ c : ℝ) : ℝ :=
  49 * M00 I₁ I₂ + 9 * M11 I₁ I₂ + M22 I₁ I₂ c + 49 * M33 I₁ I₂ -
  42 * M01 I₁ I₂ + 14 * M02 I₁ I₂ c + 98 * M03 I₁ I₂ -
  6 * M12 I₁ I₂ c - 42 * M13 I₁ I₂ + 14 * M23 I₁ I₂ c

/-- Number of coloured background paths `c(S) := ∑_{k ∈ {3..7}} I_k(S)`. -/
def bgCount (S : Finset (Fin 8)) : ℝ := ∑ k ∈ bgCols, indNotInS S k

lemma ec_b0_b0 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b0F γ C) =
      M00 (indNotInS S 1) (indNotInS S 2) := by
  have hexp : (fun γ C => b0F γ C * b0F γ C) =
      fun γ C => (((C 1).card : ℝ) ^ 2 + ((C 2).card : ℝ) ^ 2) -
        2 * (((C 1).card : ℝ) * ((C 2).card : ℝ)) := by
    funext γ C; unfold b0F; ring
  rw [hexp, expectCondS_sub, expectCondS_add, expectCondS_const_mul,
    ec_one S 1 (fun _ A => (A.card : ℝ) ^ 2), ec_one S 2 (fun _ A => (A.card : ℝ) ^ 2),
    ec_two S (by decide : (1 : Fin 8) ≠ 2) (fun _ A => (A.card : ℝ)) (fun _ A => (A.card : ℝ)),
    (sp_card_pow_8_2 S 1).2.1, (sp_card_pow_8_2 S 2).2.1, sp_card_8_2 S 1, sp_card_8_2 S 2]
  unfold M00; ring

lemma ec_b0_b1 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b1F γ C) =
      M01 (indNotInS S 1) (indNotInS S 2) := by
  have hexp : (fun γ C => b0F γ C * b1F γ C) =
      fun γ C => (((C 1).card : ℝ) ^ 3 + ((C 2).card : ℝ) ^ 3) -
        (((C 1).card : ℝ) * ((C 2).card : ℝ) ^ 2 + ((C 1).card : ℝ) ^ 2 * ((C 2).card : ℝ)) := by
    funext γ C; unfold b0F b1F; ring
  rw [hexp, expectCondS_sub, expectCondS_add, expectCondS_add,
    ec_one S 1 (fun _ A => (A.card : ℝ) ^ 3), ec_one S 2 (fun _ A => (A.card : ℝ) ^ 3),
    ec_two S (by decide : (1 : Fin 8) ≠ 2) (fun _ A => (A.card : ℝ)) (fun _ A => (A.card : ℝ) ^ 2),
    ec_two S (by decide : (1 : Fin 8) ≠ 2) (fun _ A => (A.card : ℝ) ^ 2) (fun _ A => (A.card : ℝ)),
    (sp_card_pow_8_2 S 1).2.2.1, (sp_card_pow_8_2 S 2).2.2.1,
    (sp_card_pow_8_2 S 1).2.1, (sp_card_pow_8_2 S 2).2.1,
    sp_card_8_2 S 1, sp_card_8_2 S 2]
  unfold M01; ring

lemma ec_b1_b1 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * b1F γ C) =
      M11 (indNotInS S 1) (indNotInS S 2) := by
  have hexp : (fun γ C => b1F γ C * b1F γ C) =
      fun γ C => (((C 1).card : ℝ) ^ 4 + ((C 2).card : ℝ) ^ 4) -
        2 * (((C 1).card : ℝ) ^ 2 * ((C 2).card : ℝ) ^ 2) := by
    funext γ C; unfold b1F; ring
  rw [hexp, expectCondS_sub, expectCondS_add, expectCondS_const_mul,
    ec_one S 1 (fun _ A => (A.card : ℝ) ^ 4), ec_one S 2 (fun _ A => (A.card : ℝ) ^ 4),
    ec_two S (by decide : (1 : Fin 8) ≠ 2) (fun _ A => (A.card : ℝ) ^ 2) (fun _ A => (A.card : ℝ) ^ 2),
    (sp_card_pow_8_2 S 1).2.2.2, (sp_card_pow_8_2 S 2).2.2.2,
    (sp_card_pow_8_2 S 1).2.1, (sp_card_pow_8_2 S 2).2.1]
  unfold M11; ring

/-- Express any function of `(γ 1, C 1, γ 2, C 2)` as a finite linear combination of product indicators. -/
private lemma fun2_eq_sum_ind (G : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ)
    (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) :
    G (γ 1) (C 1) (γ 2) (C 2) =
      ∑ p : (Fin 8 × Finset (Fin 8)) × (Fin 8 × Finset (Fin 8)),
        G p.1.1 p.1.2 p.2.1 p.2.2 *
          ((if γ 1 = p.1.1 ∧ C 1 = p.1.2 then (1 : ℝ) else 0) *
           (if γ 2 = p.2.1 ∧ C 2 = p.2.2 then (1 : ℝ) else 0)) := by
  have h : ∀ p : (Fin 8 × Finset (Fin 8)) × (Fin 8 × Finset (Fin 8)),
      G p.1.1 p.1.2 p.2.1 p.2.2 *
        ((if γ 1 = p.1.1 ∧ C 1 = p.1.2 then (1 : ℝ) else 0) *
         (if γ 2 = p.2.1 ∧ C 2 = p.2.2 then (1 : ℝ) else 0)) =
      if p = ((γ 1, C 1), (γ 2, C 2)) then G p.1.1 p.1.2 p.2.1 p.2.2 else 0 := by
    rintro ⟨⟨g₁, A₁⟩, ⟨g₂, A₂⟩⟩
    by_cases h1 : γ 1 = g₁
    · by_cases h2 : C 1 = A₁
      · by_cases h3 : γ 2 = g₂
        · by_cases h4 : C 2 = A₂
          · subst h1 h2 h3 h4; simp
          · simp [h1, h2, h3, h4, Ne.symm h4]
        · simp [h1, h2, h3, Ne.symm h3]
      · simp [h1, h2, Ne.symm h2]
    · simp [h1, Ne.symm h1]
  simp_rw [h]
  rw [Finset.sum_ite_eq']
  simp

/-- Factoring an independent single-path observable `f (γ k) (C k)` (`k ∉ {1, 2}`) out of `G (γ 1, C 1, γ 2, C 2)`. -/
private lemma ec_indep_one (S : Finset (Fin 8)) {k : Fin 8} (hk1 : k ≠ 1) (hk2 : k ≠ 2)
    (G : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ)
    (f : Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * f (γ k) (C k)) =
      singlePathExpect (piCheb 8 2) (decide (k ∈ S)) f *
      expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
  have hL : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
      G (γ 1) (C 1) (γ 2) (C 2) * f (γ k) (C k)) =
      fun γ C => ∑ p : (Fin 8 × Finset (Fin 8)) × (Fin 8 × Finset (Fin 8)),
        G p.1.1 p.1.2 p.2.1 p.2.2 *
          ((if γ 1 = p.1.1 ∧ C 1 = p.1.2 then (1 : ℝ) else 0) *
           (if γ 2 = p.2.1 ∧ C 2 = p.2.2 then (1 : ℝ) else 0) * f (γ k) (C k)) := by
    funext γ C
    rw [fun2_eq_sum_ind G γ C, Finset.sum_mul]
    exact Finset.sum_congr rfl fun p _ => by ring
  have hR : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) => G (γ 1) (C 1) (γ 2) (C 2)) =
      fun γ C => ∑ p : (Fin 8 × Finset (Fin 8)) × (Fin 8 × Finset (Fin 8)),
        G p.1.1 p.1.2 p.2.1 p.2.2 *
          ((if γ 1 = p.1.1 ∧ C 1 = p.1.2 then (1 : ℝ) else 0) *
           (if γ 2 = p.2.1 ∧ C 2 = p.2.2 then (1 : ℝ) else 0)) := by
    funext γ C; exact fun2_eq_sum_ind G γ C
  rw [hL, hR, expectCondS_sum, expectCondS_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [expectCondS_const_mul, expectCondS_const_mul,
    ec_three S (by decide : (1 : Fin 8) ≠ 2) hk1.symm hk2.symm
      (fun g A => if g = p.1.1 ∧ A = p.1.2 then (1 : ℝ) else 0)
      (fun g A => if g = p.2.1 ∧ A = p.2.2 then (1 : ℝ) else 0) f,
    ec_two S (by decide : (1 : Fin 8) ≠ 2)
      (fun g A => if g = p.1.1 ∧ A = p.1.2 then (1 : ℝ) else 0)
      (fun g A => if g = p.2.1 ∧ A = p.2.2 then (1 : ℝ) else 0)]
  ring

/-- Factoring two independent observables `f₁ (γ k) (C k) * f₂ (γ l) (C l)` (`k, l ∉ {1, 2}, k ≠ l`) out of `G`. -/
private lemma ec_indep_two (S : Finset (Fin 8)) {k l : Fin 8}
    (hk1 : k ≠ 1) (hk2 : k ≠ 2) (hl1 : l ≠ 1) (hl2 : l ≠ 2) (hkl : k ≠ l)
    (G : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ)
    (f₁ f₂ : Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S
      (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * (f₁ (γ k) (C k) * f₂ (γ l) (C l))) =
      (singlePathExpect (piCheb 8 2) (decide (k ∈ S)) f₁ *
       singlePathExpect (piCheb 8 2) (decide (l ∈ S)) f₂) *
      expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
  have hL : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
      G (γ 1) (C 1) (γ 2) (C 2) * (f₁ (γ k) (C k) * f₂ (γ l) (C l))) =
      fun γ C => ∑ p : (Fin 8 × Finset (Fin 8)) × (Fin 8 × Finset (Fin 8)),
        G p.1.1 p.1.2 p.2.1 p.2.2 *
          ((if γ 1 = p.1.1 ∧ C 1 = p.1.2 then (1 : ℝ) else 0) *
           (if γ 2 = p.2.1 ∧ C 2 = p.2.2 then (1 : ℝ) else 0) *
           f₁ (γ k) (C k) * f₂ (γ l) (C l)) := by
    funext γ C
    rw [fun2_eq_sum_ind G γ C, Finset.sum_mul]
    exact Finset.sum_congr rfl fun p _ => by ring
  have hR : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) => G (γ 1) (C 1) (γ 2) (C 2)) =
      fun γ C => ∑ p : (Fin 8 × Finset (Fin 8)) × (Fin 8 × Finset (Fin 8)),
        G p.1.1 p.1.2 p.2.1 p.2.2 *
          ((if γ 1 = p.1.1 ∧ C 1 = p.1.2 then (1 : ℝ) else 0) *
           (if γ 2 = p.2.1 ∧ C 2 = p.2.2 then (1 : ℝ) else 0)) := by
    funext γ C; exact fun2_eq_sum_ind G γ C
  rw [hL, hR, expectCondS_sum, expectCondS_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [expectCondS_const_mul, expectCondS_const_mul,
    ec_four S (by decide : (1 : Fin 8) ≠ 2) hk1.symm hl1.symm hk2.symm hl2.symm hkl
      (fun g A => if g = p.1.1 ∧ A = p.1.2 then (1 : ℝ) else 0)
      (fun g A => if g = p.2.1 ∧ A = p.2.2 then (1 : ℝ) else 0) f₁ f₂,
    ec_two S (by decide : (1 : Fin 8) ≠ 2)
      (fun g A => if g = p.1.1 ∧ A = p.1.2 then (1 : ℝ) else 0)
      (fun g A => if g = p.2.1 ∧ A = p.2.2 then (1 : ℝ) else 0)]
  ring

/-- Helper: `𝔼[1[γ i ∈ C j]] = I_j * (2 / 7)` for any distinct `i ≠ j`. -/
private lemma ec_mem_other (S : Finset (Fin 8)) {i j : Fin 8} (hij : i ≠ j) :
    expectCondS (piCheb 8 2) S (fun γ C => if γ i ∈ C j then (1 : ℝ) else 0) =
      indNotInS S j * (2 / 7) := by
  have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) => if γ i ∈ C j then (1 : ℝ) else 0) =
      fun γ C => ∑ α : Fin 8, (if γ i = α then (1 : ℝ) else 0) * if α ∈ C j then 1 else 0 := by
    funext γ C; exact mem_eq_sum_eq_mul_mem _ _
  rw [hre, expectCondS_sum]
  have ht : ∀ α : Fin 8,
      expectCondS (piCheb 8 2) S (fun γ C =>
        (if γ i = α then (1 : ℝ) else 0) * if α ∈ C j then 1 else 0) =
      indNotInS S j * (1 / 28) := by
    intro α
    rw [ec_two S hij (fun g _ => if g = α then 1 else 0) (fun _ A => if α ∈ A then 1 else 0),
      sp_eq_8_2 S i α, sp_mem_8_2 S j α]; ring
  simp_rw [ht]; rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring

/-- Factoring an independent background factor `|C k|` (`k ∈ bgCols`) out of any `(γ₁, C₁, γ₂, C₂)` function! -/
lemma ec_mul_bg (S : Finset (Fin 8)) (k : Fin 8) (hk : k ∈ bgCols)
    (G : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S
      (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * ((C k).card : ℝ)) =
      (indNotInS S k * (16 / 7)) *
      expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
  have hk1 : k ≠ 1 := by fin_cases k <;> simp [bgCols] at hk ⊢
  have hk2 : k ≠ 2 := by fin_cases k <;> simp [bgCols] at hk ⊢
  rw [ec_indep_one S hk1 hk2 G (fun _ A => (A.card : ℝ)), sp_card_8_2 S k]

/-- Factoring a pair of background paths `|C k| * |C l|` (`k, l ∈ bgCols`) out of `G (γ 1, C 1, γ 2, C 2)`. -/
lemma ec_mul_bg_sq (S : Finset (Fin 8))
    (G : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S
      (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * (∑ k ∈ bgCols, ((C k).card : ℝ)) ^ 2) =
      (bgCount S * (64 / 7) + bgCount S * (bgCount S - 1) * (16 / 7) ^ 2) *
      expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
  have hsq : ∀ C : Fin 8 → Finset (Fin 8),
      (∑ k ∈ bgCols, ((C k).card : ℝ)) ^ 2 =
      ∑ k ∈ bgCols, ((C k).card : ℝ) ^ 2 +
      ∑ k ∈ bgCols, ∑ l ∈ bgCols.erase k, ((C k).card : ℝ) * ((C l).card : ℝ) := by
    intro C
    rw [sq, Finset.sum_mul]
    have hsplit : ∀ k ∈ bgCols,
        ((C k).card : ℝ) * ∑ l ∈ bgCols, ((C l).card : ℝ) =
        ((C k).card : ℝ) ^ 2 + ∑ l ∈ bgCols.erase k, ((C k).card : ℝ) * ((C l).card : ℝ) := by
      intro k hk
      rw [Finset.mul_sum, ← Finset.add_sum_erase _ _ hk, sq]
    rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
  simp_rw [hsq, mul_add, Finset.mul_sum]
  rw [expectCondS_add, expectCondS_sum, expectCondS_sum]
  have hdiag : ∀ k ∈ bgCols,
      expectCondS (piCheb 8 2) S
        (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * ((C k).card : ℝ) ^ 2) =
      (indNotInS S k * (64 / 7)) *
      expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
    intro k hk
    have hk1 : k ≠ 1 := by fin_cases k <;> simp [bgCols] at hk ⊢
    have hk2 : k ≠ 2 := by fin_cases k <;> simp [bgCols] at hk ⊢
    rw [ec_indep_one S hk1 hk2 G (fun _ A => (A.card : ℝ) ^ 2), (sp_card_pow_8_2 S k).2.1]
  have hoff : ∀ k ∈ bgCols, ∀ l ∈ bgCols.erase k,
      expectCondS (piCheb 8 2) S
        (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * (((C k).card : ℝ) * ((C l).card : ℝ))) =
      (indNotInS S k * indNotInS S l * (16 / 7) ^ 2) *
      expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
    intro k hk l hl
    have hlk : l ≠ k := (Finset.mem_erase.mp hl).1
    have hlbg : l ∈ bgCols := (Finset.mem_erase.mp hl).2
    have hk1 : k ≠ 1 := by fin_cases k <;> simp [bgCols] at hk ⊢
    have hk2 : k ≠ 2 := by fin_cases k <;> simp [bgCols] at hk ⊢
    have hl1 : l ≠ 1 := by fin_cases l <;> simp [bgCols] at hlbg ⊢
    have hl2 : l ≠ 2 := by fin_cases l <;> simp [bgCols] at hlbg ⊢
    rw [ec_indep_two S hk1 hk2 hl1 hl2 hlk.symm G (fun _ A => (A.card : ℝ)) (fun _ A => (A.card : ℝ)),
      sp_card_8_2 S k, sp_card_8_2 S l]
    ring
  rw [Finset.sum_congr rfl hdiag]
  have hoff_sum :
      ∑ k ∈ bgCols, expectCondS (piCheb 8 2) S
        (fun γ C => ∑ l ∈ bgCols.erase k, G (γ 1) (C 1) (γ 2) (C 2) * (((C k).card : ℝ) * ((C l).card : ℝ))) =
      (∑ k ∈ bgCols, ∑ l ∈ bgCols.erase k, indNotInS S k * indNotInS S l) * (16 / 7) ^ 2 *
        expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
    have hinner : ∀ k ∈ bgCols,
        expectCondS (piCheb 8 2) S
          (fun γ C => ∑ l ∈ bgCols.erase k,
            G (γ 1) (C 1) (γ 2) (C 2) * (((C k).card : ℝ) * ((C l).card : ℝ))) =
        (∑ l ∈ bgCols.erase k, indNotInS S k * indNotInS S l) * (16 / 7) ^ 2 *
          expectCondS (piCheb 8 2) S (fun γ C => G (γ 1) (C 1) (γ 2) (C 2)) := by
      intro k hk
      rw [expectCondS_sum, Finset.sum_congr rfl (hoff k hk), ← Finset.sum_mul, ← Finset.sum_mul]
    rw [Finset.sum_congr rfl hinner, ← Finset.sum_mul, ← Finset.sum_mul]
  rw [hoff_sum, ← Finset.sum_mul, ← Finset.sum_mul]
  have hbg_off : ∑ k ∈ bgCols, ∑ l ∈ bgCols.erase k, indNotInS S k * indNotInS S l =
      bgCount S * (bgCount S - 1) := by
    have hsqI : bgCount S * bgCount S =
        ∑ k ∈ bgCols, indNotInS S k * indNotInS S k +
        ∑ k ∈ bgCols, ∑ l ∈ bgCols.erase k, indNotInS S k * indNotInS S l := by
      unfold bgCount
      rw [Finset.sum_mul]
      have hsp : ∀ k ∈ bgCols,
          indNotInS S k * ∑ l ∈ bgCols, indNotInS S l =
          indNotInS S k * indNotInS S k + ∑ l ∈ bgCols.erase k, indNotInS S k * indNotInS S l := by
        intro k hk; rw [Finset.mul_sum, ← Finset.add_sum_erase _ _ hk]
      rw [Finset.sum_congr rfl hsp, Finset.sum_add_distrib]
    have hdiagI : ∑ k ∈ bgCols, indNotInS S k * indNotInS S k = bgCount S := by
      unfold bgCount
      exact Finset.sum_congr rfl fun k _ => indNotInS_sq S k
    rw [hdiagI] at hsqI
    linarith
  rw [hbg_off]
  change (bgCount S * (64 / 7)) * _ + _ = _
  ring

lemma ec_b0_b2 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b2F γ C) =
      M02 (indNotInS S 1) (indNotInS S 2) (bgCount S) := by
  have h : (fun γ C => b0F γ C * b2F γ C) =
      fun γ C => ∑ k ∈ bgCols, (b0F γ C * b0F γ C) * ((C k).card : ℝ) := by
    funext γ C; unfold b0F b2F; rw [← Finset.mul_sum]; ring
  rw [h, expectCondS_sum]
  have hterm : ∀ k ∈ bgCols,
      expectCondS (piCheb 8 2) S (fun γ C => (b0F γ C * b0F γ C) * ((C k).card : ℝ)) =
      (indNotInS S k * (16 / 7)) * M00 (indNotInS S 1) (indNotInS S 2) := by
    intro k hk
    rw [← ec_b0_b0 S]
    exact ec_mul_bg S k hk (fun _ A₁ _ A₂ => ((A₁.card : ℝ) - (A₂.card : ℝ)) * ((A₁.card : ℝ) - (A₂.card : ℝ)))
  rw [Finset.sum_congr rfl hterm, ← Finset.sum_mul, ← Finset.sum_mul]
  rfl

lemma ec_b1_b2 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * b2F γ C) =
      M12 (indNotInS S 1) (indNotInS S 2) (bgCount S) := by
  have h : (fun γ C => b1F γ C * b2F γ C) =
      fun γ C => ∑ k ∈ bgCols, (b0F γ C * b1F γ C) * ((C k).card : ℝ) := by
    funext γ C; unfold b0F b1F b2F; rw [← Finset.mul_sum]; ring
  rw [h, expectCondS_sum]
  have hterm : ∀ k ∈ bgCols,
      expectCondS (piCheb 8 2) S (fun γ C => (b0F γ C * b1F γ C) * ((C k).card : ℝ)) =
      (indNotInS S k * (16 / 7)) * M01 (indNotInS S 1) (indNotInS S 2) := by
    intro k hk
    rw [← ec_b0_b1 S]
    exact ec_mul_bg S k hk (fun _ A₁ _ A₂ => ((A₁.card : ℝ) - (A₂.card : ℝ)) * ((A₁.card : ℝ) ^ 2 - (A₂.card : ℝ) ^ 2))
  rw [Finset.sum_congr rfl hterm, ← Finset.sum_mul, ← Finset.sum_mul]
  rfl

lemma ec_b2_b2 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b2F γ C * b2F γ C) =
      M22 (indNotInS S 1) (indNotInS S 2) (bgCount S) := by
  have h : (fun γ C => b2F γ C * b2F γ C) =
      fun γ C => (((C 1).card : ℝ) - ((C 2).card : ℝ)) * (((C 1).card : ℝ) - ((C 2).card : ℝ)) *
        (∑ k ∈ bgCols, ((C k).card : ℝ)) ^ 2 := by
    funext γ C; unfold b2F; ring
  rw [h, ec_mul_bg_sq S (fun _ A₁ _ A₂ => ((A₁.card : ℝ) - (A₂.card : ℝ)) * ((A₁.card : ℝ) - (A₂.card : ℝ)))]
  change _ * expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b0F γ C) = _
  rw [ec_b0_b0 S]
  rfl

/-- Helper: `𝔼[G(C₁, C₂) * Y_i]` for an outside path `i ∉ {1, 2}` equals `(1/8) * 𝔼[G(C₁, C₂) * (|C₁| - |C₂|)]`! -/
lemma ec_mul_Y_outside (S : Finset (Fin 8)) {i : Fin 8} (hi1 : i ≠ 1) (hi2 : i ≠ 2)
    (G : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ) :
    expectCondS (piCheb 8 2) S
      (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * YTerm i γ C) =
      (1 / 8 : ℝ) * expectCondS (piCheb 8 2) S
        (fun γ C => G (γ 1) (C 1) (γ 2) (C 2) * (((C 1).card : ℝ) - ((C 2).card : ℝ))) := by
  have hY : ∀ γ C, YTerm i γ C =
      ∑ α : Fin 8, (if γ i = α then (1 : ℝ) else 0) *
        ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) := by
    intro γ C
    unfold YTerm
    rw [mem_eq_sum_eq_mul_mem (γ i) (C 1), mem_eq_sum_eq_mul_mem (γ i) (C 2), ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun α _ => by ring
  have hdiff : ∀ C : Fin 8 → Finset (Fin 8),
      ((C 1).card : ℝ) - ((C 2).card : ℝ) =
      ∑ α : Fin 8, ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) := by
    intro C; rw [Finset.sum_sub_distrib]; simp
  simp_rw [hY, hdiff, Finset.mul_sum, expectCondS_sum]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun α _ => ?_
  let H : Fin 8 → Finset (Fin 8) → Fin 8 → Finset (Fin 8) → ℝ :=
    fun g₁ A₁ g₂ A₂ => G g₁ A₁ g₂ A₂ * ((if α ∈ A₁ then (1 : ℝ) else 0) - (if α ∈ A₂ then (1 : ℝ) else 0))
  have hcomm : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) => G (γ 1) (C 1) (γ 2) (C 2) *
      ((if γ i = α then (1 : ℝ) else 0) * ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)))) =
      fun γ C => H (γ 1) (C 1) (γ 2) (C 2) * (if γ i = α then (1 : ℝ) else 0) := by
    funext γ C; simp only [H]; ring
  rw [hcomm, ec_indep_one S hi1 hi2 H (fun g _ => if g = α then (1 : ℝ) else 0), sp_eq_8_2 S i α]

/-- Helper: `𝔼[(|C₁| - |C₂|) * Y_1]` and `𝔼[(|C₁| - |C₂|) * Y_2]` combined. -/
lemma ec_b0_Y1_add_Y2 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 1 γ C) +
    expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 2 γ C) =
      (1 / 8) * M00 (indNotInS S 1) (indNotInS S 2) +
      (indNotInS S 1 + indNotInS S 2 - 2 * indNotInS S 1 * indNotInS S 2) * (16 / 7) := by
  have h1 : expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 1 γ C) =
      indNotInS S 1 * (16 / 7) - indNotInS S 1 * indNotInS S 2 * (16 / 7) -
      indNotInS S 1 * indNotInS S 2 * (32 / 49) + indNotInS S 2 * (8 / 7) := by
    have hsp : (fun γ C => b0F γ C * YTerm 1 γ C) =
        fun γ C => (b0F γ C * if γ 1 ∈ C 1 then 1 else 0) -
          (((C 1).card : ℝ) * (if γ 1 ∈ C 2 then 1 else 0) -
           ((C 2).card : ℝ) * (if γ 1 ∈ C 2 then 1 else 0)) := by
      funext γ C; unfold b0F YTerm; ring
    rw [hsp, expectCondS_sub, expectCondS_sub, expectCondS_replace_mem_self S 1]
    have hb0 : expectCondS (piCheb 8 2) S b0F =
        indNotInS S 1 * (16 / 7) - indNotInS S 2 * (16 / 7) := by
      unfold b0F
      rw [expectCondS_sub, ec_one S 1 (fun _ A => (A.card : ℝ)),
        ec_one S 2 (fun _ A => (A.card : ℝ)), sp_card_8_2 S 1, sp_card_8_2 S 2]
    have hc1 : expectCondS (piCheb 8 2) S (fun γ C => ((C 1).card : ℝ) * if γ 1 ∈ C 2 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 * (32 / 49) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 1).card : ℝ) * if γ 1 ∈ C 2 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            ((if γ 1 = α then (1 : ℝ) else 0) * ((C 1).card : ℝ)) *
              (if α ∈ C 2 then (1 : ℝ) else 0) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            ((if γ 1 = α then (1 : ℝ) else 0) * ((C 1).card : ℝ)) *
              (if α ∈ C 2 then (1 : ℝ) else 0)) =
          indNotInS S 1 * indNotInS S 2 * (4 / 49) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ))
          (fun _ A => if α ∈ A then (1 : ℝ) else 0),
          sp_eq_mul_card_8_2 S 1 α, sp_mem_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    have hc2 : expectCondS (piCheb 8 2) S (fun γ C => ((C 2).card : ℝ) * if γ 1 ∈ C 2 then 1 else 0) =
        indNotInS S 2 * (8 / 7) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 2).card : ℝ) * if γ 1 ∈ C 2 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            (if γ 1 = α then (1 : ℝ) else 0) *
              (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (if γ 1 = α then (1 : ℝ) else 0) *
              (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0)) =
          indNotInS S 2 * (1 / 7) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun g _ => if g = α then (1 : ℝ) else 0)
          (fun _ A => (A.card : ℝ) * if α ∈ A then (1 : ℝ) else 0),
          sp_eq_8_2 S 1 α, sp_card_mul_mem_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    rw [hb0, hc1, hc2]
    have := indNotInS_sq S 1
    nlinarith
  have h2 : expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 2 γ C) =
      indNotInS S 2 * (16 / 7) - indNotInS S 1 * indNotInS S 2 * (16 / 7) -
      indNotInS S 1 * indNotInS S 2 * (32 / 49) + indNotInS S 1 * (8 / 7) := by
    have hsp : (fun γ C => b0F γ C * YTerm 2 γ C) =
        fun γ C => (((C 1).card : ℝ) * (if γ 2 ∈ C 1 then 1 else 0) -
          ((C 2).card : ℝ) * (if γ 2 ∈ C 1 then 1 else 0)) -
          (b0F γ C * if γ 2 ∈ C 2 then 1 else 0) := by
      funext γ C; unfold b0F YTerm; ring
    rw [hsp, expectCondS_sub, expectCondS_sub, expectCondS_replace_mem_self S 2]
    have hb0 : expectCondS (piCheb 8 2) S b0F =
        indNotInS S 1 * (16 / 7) - indNotInS S 2 * (16 / 7) := by
      unfold b0F
      rw [expectCondS_sub, ec_one S 1 (fun _ A => (A.card : ℝ)),
        ec_one S 2 (fun _ A => (A.card : ℝ)), sp_card_8_2 S 1, sp_card_8_2 S 2]
    have hc1 : expectCondS (piCheb 8 2) S (fun γ C => ((C 1).card : ℝ) * if γ 2 ∈ C 1 then 1 else 0) =
        indNotInS S 1 * (8 / 7) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 1).card : ℝ) * if γ 2 ∈ C 1 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            (((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) *
              (if γ 2 = α then (1 : ℝ) else 0) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) *
              (if γ 2 = α then (1 : ℝ) else 0)) =
          indNotInS S 1 * (1 / 7) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun _ A => (A.card : ℝ) * if α ∈ A then (1 : ℝ) else 0)
          (fun g _ => if g = α then (1 : ℝ) else 0),
          sp_card_mul_mem_8_2 S 1 α, sp_eq_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    have hc2 : expectCondS (piCheb 8 2) S (fun γ C => ((C 2).card : ℝ) * if γ 2 ∈ C 1 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 * (32 / 49) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 2).card : ℝ) * if γ 2 ∈ C 1 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            (if α ∈ C 1 then (1 : ℝ) else 0) *
              ((if γ 2 = α then (1 : ℝ) else 0) * ((C 2).card : ℝ)) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (if α ∈ C 1 then (1 : ℝ) else 0) *
              ((if γ 2 = α then (1 : ℝ) else 0) * ((C 2).card : ℝ))) =
          indNotInS S 1 * indNotInS S 2 * (4 / 49) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun _ A => if α ∈ A then (1 : ℝ) else 0)
          (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ)),
          sp_mem_8_2 S 1 α, sp_eq_mul_card_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    rw [hb0, hc1, hc2]
    have := indNotInS_sq S 2
    nlinarith
  rw [h1, h2]
  unfold M00; ring

lemma ec_b0_b3 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b3F γ C) =
      M03 (indNotInS S 1) (indNotInS S 2) := by
  have h : (fun γ C => b0F γ C * b3F γ C) =
      fun γ C => ∑ i : Fin 8, b0F γ C * YTerm i γ C := by
    funext γ C; unfold b3F; rw [Finset.mul_sum]
  rw [h, expectCondS_sum, Fin.sum_univ_eight]
  have hout : ∀ i : Fin 8, i ≠ 1 → i ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm i γ C) =
      (1 / 8) * M00 (indNotInS S 1) (indNotInS S 2) := by
    intro i hi1 hi2
    have hY := ec_mul_Y_outside S hi1 hi2 (fun _ A₁ _ A₂ => (A₁.card : ℝ) - (A₂.card : ℝ))
    change expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm i γ C) =
      (1 / 8 : ℝ) * expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b0F γ C) at hY
    rw [hY, ec_b0_b0 S]
  rw [hout 0 (by decide) (by decide), hout 3 (by decide) (by decide),
    hout 4 (by decide) (by decide), hout 5 (by decide) (by decide),
    hout 6 (by decide) (by decide), hout 7 (by decide) (by decide)]
  have h12 := ec_b0_Y1_add_Y2 S
  unfold M03
  linarith

lemma ec_b1_b3 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * b3F γ C) =
      M13 (indNotInS S 1) (indNotInS S 2) := by
  have h : (fun γ C => b1F γ C * b3F γ C) =
      fun γ C => ∑ i : Fin 8, b1F γ C * YTerm i γ C := by
    funext γ C; unfold b3F; rw [Finset.mul_sum]
  rw [h, expectCondS_sum, Fin.sum_univ_eight]
  have hout : ∀ i : Fin 8, i ≠ 1 → i ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * YTerm i γ C) =
      (1 / 8) * M01 (indNotInS S 1) (indNotInS S 2) := by
    intro i hi1 hi2
    have hY := ec_mul_Y_outside S hi1 hi2 (fun _ A₁ _ A₂ => (A₁.card : ℝ) ^ 2 - (A₂.card : ℝ) ^ 2)
    change expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * YTerm i γ C) = _ at hY
    rw [hY]
    have hcomm : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
        (((C 1).card : ℝ) ^ 2 - ((C 2).card : ℝ) ^ 2) *
        (((C 1).card : ℝ) - ((C 2).card : ℝ))) = fun γ C => b0F γ C * b1F γ C := by
      funext γ C; unfold b0F b1F; ring
    rw [hcomm, ec_b0_b1 S]
  rw [hout 0 (by decide) (by decide), hout 3 (by decide) (by decide),
    hout 4 (by decide) (by decide), hout 5 (by decide) (by decide),
    hout 6 (by decide) (by decide), hout 7 (by decide) (by decide)]
  -- Compute `i = 1` and `i = 2` directly
  have h1 : expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * YTerm 1 γ C) =
      indNotInS S 1 * (64 / 7) - indNotInS S 1 * indNotInS S 2 * (64 / 7) -
      indNotInS S 1 * indNotInS S 2 * (128 / 49) + indNotInS S 2 * (44 / 7) := by
    have hsp : (fun γ C => b1F γ C * YTerm 1 γ C) =
        fun γ C => (b1F γ C * if γ 1 ∈ C 1 then 1 else 0) -
          (((C 1).card : ℝ) ^ 2 * (if γ 1 ∈ C 2 then 1 else 0) -
           ((C 2).card : ℝ) ^ 2 * (if γ 1 ∈ C 2 then 1 else 0)) := by
      funext γ C; unfold b1F YTerm; ring
    rw [hsp, expectCondS_sub, expectCondS_sub, expectCondS_replace_mem_self S 1]
    have hb1 : expectCondS (piCheb 8 2) S b1F =
        indNotInS S 1 * (64 / 7) - indNotInS S 2 * (64 / 7) := by
      unfold b1F
      rw [expectCondS_sub, ec_one S 1 (fun _ A => (A.card : ℝ) ^ 2),
        ec_one S 2 (fun _ A => (A.card : ℝ) ^ 2),
        (sp_card_pow_8_2 S 1).2.1, (sp_card_pow_8_2 S 2).2.1]
    have hc1 : expectCondS (piCheb 8 2) S (fun γ C => ((C 1).card : ℝ) ^ 2 * if γ 1 ∈ C 2 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 * (128 / 49) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 1).card : ℝ) ^ 2 * if γ 1 ∈ C 2 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            ((if γ 1 = α then (1 : ℝ) else 0) * ((C 1).card : ℝ) ^ 2) *
              (if α ∈ C 2 then (1 : ℝ) else 0) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            ((if γ 1 = α then (1 : ℝ) else 0) * ((C 1).card : ℝ) ^ 2) *
              (if α ∈ C 2 then (1 : ℝ) else 0)) =
          indNotInS S 1 * indNotInS S 2 * (16 / 49) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ) ^ 2)
          (fun _ A => if α ∈ A then (1 : ℝ) else 0),
          sp_eq_mul_card_sq_8_2 S 1 α, sp_mem_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    have hc2 : expectCondS (piCheb 8 2) S (fun γ C => ((C 2).card : ℝ) ^ 2 * if γ 1 ∈ C 2 then 1 else 0) =
        indNotInS S 2 * (44 / 7) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 2).card : ℝ) ^ 2 * if γ 1 ∈ C 2 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            (if γ 1 = α then (1 : ℝ) else 0) *
              (((C 2).card : ℝ) ^ 2 * if α ∈ C 2 then (1 : ℝ) else 0) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (if γ 1 = α then (1 : ℝ) else 0) *
              (((C 2).card : ℝ) ^ 2 * if α ∈ C 2 then (1 : ℝ) else 0)) =
          indNotInS S 2 * (11 / 14) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun g _ => if g = α then (1 : ℝ) else 0)
          (fun _ A => (A.card : ℝ) ^ 2 * if α ∈ A then (1 : ℝ) else 0),
          sp_eq_8_2 S 1 α, sp_card_sq_mul_mem_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    rw [hb1, hc1, hc2]
    have := indNotInS_sq S 1
    nlinarith
  have h2 : expectCondS (piCheb 8 2) S (fun γ C => b1F γ C * YTerm 2 γ C) =
      indNotInS S 2 * (64 / 7) - indNotInS S 1 * indNotInS S 2 * (64 / 7) -
      indNotInS S 1 * indNotInS S 2 * (128 / 49) + indNotInS S 1 * (44 / 7) := by
    have hsp : (fun γ C => b1F γ C * YTerm 2 γ C) =
        fun γ C => (((C 1).card : ℝ) ^ 2 * (if γ 2 ∈ C 1 then 1 else 0) -
          ((C 2).card : ℝ) ^ 2 * (if γ 2 ∈ C 1 then 1 else 0)) -
          (b1F γ C * if γ 2 ∈ C 2 then 1 else 0) := by
      funext γ C; unfold b1F YTerm; ring
    rw [hsp, expectCondS_sub, expectCondS_sub, expectCondS_replace_mem_self S 2]
    have hb1 : expectCondS (piCheb 8 2) S b1F =
        indNotInS S 1 * (64 / 7) - indNotInS S 2 * (64 / 7) := by
      unfold b1F
      rw [expectCondS_sub, ec_one S 1 (fun _ A => (A.card : ℝ) ^ 2),
        ec_one S 2 (fun _ A => (A.card : ℝ) ^ 2),
        (sp_card_pow_8_2 S 1).2.1, (sp_card_pow_8_2 S 2).2.1]
    have hc1 : expectCondS (piCheb 8 2) S (fun γ C => ((C 1).card : ℝ) ^ 2 * if γ 2 ∈ C 1 then 1 else 0) =
        indNotInS S 1 * (44 / 7) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 1).card : ℝ) ^ 2 * if γ 2 ∈ C 1 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            (((C 1).card : ℝ) ^ 2 * if α ∈ C 1 then (1 : ℝ) else 0) *
              (if γ 2 = α then (1 : ℝ) else 0) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (((C 1).card : ℝ) ^ 2 * if α ∈ C 1 then (1 : ℝ) else 0) *
              (if γ 2 = α then (1 : ℝ) else 0)) =
          indNotInS S 1 * (11 / 14) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun _ A => (A.card : ℝ) ^ 2 * if α ∈ A then (1 : ℝ) else 0)
          (fun g _ => if g = α then (1 : ℝ) else 0),
          sp_card_sq_mul_mem_8_2 S 1 α, sp_eq_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    have hc2 : expectCondS (piCheb 8 2) S (fun γ C => ((C 2).card : ℝ) ^ 2 * if γ 2 ∈ C 1 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 * (128 / 49) := by
      have hre : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) =>
          ((C 2).card : ℝ) ^ 2 * if γ 2 ∈ C 1 then 1 else 0) =
          fun γ C => ∑ α : Fin 8,
            (if α ∈ C 1 then (1 : ℝ) else 0) *
              ((if γ 2 = α then (1 : ℝ) else 0) * ((C 2).card : ℝ) ^ 2) := by
        funext γ C; rw [mem_eq_sum_eq_mul_mem, Finset.mul_sum]
        exact Finset.sum_congr rfl fun α _ => by ring
      rw [hre, expectCondS_sum]
      have hterm : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (if α ∈ C 1 then (1 : ℝ) else 0) *
              ((if γ 2 = α then (1 : ℝ) else 0) * ((C 2).card : ℝ) ^ 2)) =
          indNotInS S 1 * indNotInS S 2 * (16 / 49) := by
        intro α
        rw [ec_two S (by decide : (1 : Fin 8) ≠ 2)
          (fun _ A => if α ∈ A then (1 : ℝ) else 0)
          (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ) ^ 2),
          sp_mem_8_2 S 1 α, sp_eq_mul_card_sq_8_2 S 2 α]
        ring
      simp_rw [hterm]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    rw [hb1, hc1, hc2]
    have := indNotInS_sq S 2
    nlinarith
  rw [h1, h2]
  unfold M13 M01
  ring

lemma ec_b2_b3 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b2F γ C * b3F γ C) =
      M23 (indNotInS S 1) (indNotInS S 2) (bgCount S) := by
  have h : (fun γ C => b2F γ C * b3F γ C) =
      fun γ C => ∑ k ∈ bgCols, ∑ i : Fin 8, (b0F γ C * YTerm i γ C) * ((C k).card : ℝ) := by
    funext γ C; unfold b0F b2F b3F
    rw [Finset.mul_sum]
    have h1 : ∀ i : Fin 8,
        (((C 1).card : ℝ) - ((C 2).card : ℝ)) * (∑ k ∈ bgCols, ((C k).card : ℝ)) * YTerm i γ C =
        ∑ k ∈ bgCols, ((((C 1).card : ℝ) - ((C 2).card : ℝ)) * YTerm i γ C) * ((C k).card : ℝ) := by
      intro i
      rw [Finset.mul_sum, Finset.sum_mul]
      exact Finset.sum_congr rfl fun k _ => by ring
    simp_rw [h1]
    exact Finset.sum_comm
  rw [h, expectCondS_sum]
  have hk_term : ∀ k ∈ bgCols,
      expectCondS (piCheb 8 2) S (fun γ C => ∑ i : Fin 8, (b0F γ C * YTerm i γ C) * ((C k).card : ℝ)) =
      (indNotInS S k * (16 / 7)) * M03 (indNotInS S 1) (indNotInS S 2) := by
    intro k hk
    have hk1 : k ≠ 1 := by fin_cases k <;> simp [bgCols] at hk ⊢
    have hk2 : k ≠ 2 := by fin_cases k <;> simp [bgCols] at hk ⊢
    rw [expectCondS_sum, ← ec_b0_b3 S]
    have hsum_rhs : expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * b3F γ C) =
        ∑ i : Fin 8, expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm i γ C) := by
      have : (fun γ C => b0F γ C * b3F γ C) = fun γ C => ∑ i : Fin 8, b0F γ C * YTerm i γ C := by
        funext γ C; unfold b3F; rw [Finset.mul_sum]
      rw [this, expectCondS_sum]
    rw [hsum_rhs, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hi1 : i = 1
    · subst hi1
      exact ec_mul_bg S k hk (fun g₁ A₁ _ A₂ => ((A₁.card : ℝ) - (A₂.card : ℝ)) *
        ((if g₁ ∈ A₁ then (1 : ℝ) else 0) - (if g₁ ∈ A₂ then (1 : ℝ) else 0)))
    · by_cases hi2 : i = 2
      · subst hi2
        exact ec_mul_bg S k hk (fun _ A₁ g₂ A₂ => ((A₁.card : ℝ) - (A₂.card : ℝ)) *
          ((if g₂ ∈ A₁ then (1 : ℝ) else 0) - (if g₂ ∈ A₂ then (1 : ℝ) else 0)))
      · -- `i ∉ {1, 2}`: handle `i = k` and `i ≠ k` uniformly via `mem_eq_sum_eq_mul_mem`!
        have hYout := ec_mul_Y_outside S hi1 hi2 (fun _ A₁ _ A₂ => (A₁.card : ℝ) - (A₂.card : ℝ))
        change expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm i γ C) = _ at hYout
        rw [hYout]
        have hY : ∀ γ C, (b0F γ C * YTerm i γ C) * ((C k).card : ℝ) =
            ∑ α : Fin 8,
              (b0F γ C * ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0))) *
                ((if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ)) := by
          intro γ C
          unfold YTerm
          rw [mem_eq_sum_eq_mul_mem (γ i) (C 1), mem_eq_sum_eq_mul_mem (γ i) (C 2),
            ← Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_mul]
          exact Finset.sum_congr rfl fun α _ => by ring
        have hdiff : ∀ C : Fin 8 → Finset (Fin 8),
            ((C 1).card : ℝ) - ((C 2).card : ℝ) =
            ∑ α : Fin 8, ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) := by
          intro C; rw [Finset.sum_sub_distrib]; simp
        have hrhs : expectCondS (piCheb 8 2) S
            (fun γ C => (((C 1).card : ℝ) - ((C 2).card : ℝ)) * (((C 1).card : ℝ) - ((C 2).card : ℝ))) =
            ∑ α : Fin 8, expectCondS (piCheb 8 2) S (fun γ C =>
              b0F γ C * ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0))) := by
          rw [← expectCondS_sum]
          refine congrArg (expectCondS (piCheb 8 2) S) ?_
          funext γ C; unfold b0F; rw [hdiff C, Finset.mul_sum]
        rw [hrhs, ← mul_assoc, Finset.mul_sum]
        simp_rw [hY, expectCondS_sum]
        refine Finset.sum_congr rfl fun α _ => ?_
        have hsplit : ∀ (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)),
            b0F γ C * ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) =
            (((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) -
            (((C 1).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) -
            (((C 2).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) +
            (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) := by
          intro γ C; unfold b0F; ring
        simp_rw [hsplit]
        by_cases hik : i = k
        · subst hik
          have h12 : (1 : Fin 8) ≠ 2 := by decide
          -- All 4 terms factor over `{1, 2, i}` using `sp_eq_mul_card_8_2`!
          have hL : expectCondS (piCheb 8 2) S (fun γ C =>
              ((((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) -
               (((C 1).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) -
               (((C 2).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) +
               (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0)) *
                ((if γ i = α then (1 : ℝ) else 0) * ((C i).card : ℝ))) =
              (indNotInS S i * (2 / 7)) *
              (indNotInS S 1 * (8 / 7) - indNotInS S 1 * (16 / 7) * (indNotInS S 2 * (2 / 7)) -
               indNotInS S 2 * (16 / 7) * (indNotInS S 1 * (2 / 7)) + indNotInS S 2 * (8 / 7)) := by
            simp_rw [add_mul, sub_mul]
            rw [expectCondS_add, expectCondS_sub, expectCondS_sub,
              ec_two S (Ne.symm hi1) (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0)
                (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ)),
              ec_three S h12 (Ne.symm hi1) (Ne.symm hi2) (fun _ A => (A.card : ℝ))
                (fun _ A => if α ∈ A then 1 else 0)
                (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ)),
              ec_three S h12.symm (Ne.symm hi2) (Ne.symm hi1) (fun _ A => (A.card : ℝ))
                (fun _ A => if α ∈ A then 1 else 0)
                (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ)),
              ec_two S (Ne.symm hi2) (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0)
                (fun g A => (if g = α then (1 : ℝ) else 0) * (A.card : ℝ)),
              sp_card_mul_mem_8_2 S 1 α, sp_card_mul_mem_8_2 S 2 α,
              sp_card_8_2 S 1, sp_card_8_2 S 2, sp_mem_8_2 S 1 α, sp_mem_8_2 S 2 α,
              sp_eq_mul_card_8_2 S i α]
            ring
          have hR : expectCondS (piCheb 8 2) S (fun γ C =>
              (((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) -
              (((C 1).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) -
              (((C 2).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) +
              (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0)) =
              indNotInS S 1 * (8 / 7) - indNotInS S 1 * (16 / 7) * (indNotInS S 2 * (2 / 7)) -
              indNotInS S 2 * (16 / 7) * (indNotInS S 1 * (2 / 7)) + indNotInS S 2 * (8 / 7) := by
            rw [expectCondS_add, expectCondS_sub, expectCondS_sub,
              ec_one S 1 (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0),
              ec_two S h12 (fun _ A => (A.card : ℝ)) (fun _ A => if α ∈ A then 1 else 0),
              ec_two S h12.symm (fun _ A => (A.card : ℝ)) (fun _ A => if α ∈ A then 1 else 0),
              ec_one S 2 (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0),
              sp_card_mul_mem_8_2 S 1 α, sp_card_mul_mem_8_2 S 2 α,
              sp_card_8_2 S 1, sp_card_8_2 S 2, sp_mem_8_2 S 1 α, sp_mem_8_2 S 2 α]
          rw [hL, hR]; ring
        · have h12 : (1 : Fin 8) ≠ 2 := by decide
          -- `i ≠ k`, factor over `{1, 2, i, k}`!
          have hL : expectCondS (piCheb 8 2) S (fun γ C =>
              ((((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) -
               (((C 1).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) -
               (((C 2).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) +
               (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0)) *
                ((if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ))) =
              (indNotInS S k * (2 / 7)) *
              (indNotInS S 1 * (8 / 7) - indNotInS S 1 * (16 / 7) * (indNotInS S 2 * (2 / 7)) -
               indNotInS S 2 * (16 / 7) * (indNotInS S 1 * (2 / 7)) + indNotInS S 2 * (8 / 7)) := by
            have hrw : ∀ (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)),
                ((((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) -
                 (((C 1).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) -
                 (((C 2).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) +
                 (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0)) *
                  ((if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ)) =
                (((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) * (if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ) -
                (((C 1).card : ℝ) * (if α ∈ C 2 then (1 : ℝ) else 0) * (if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ)) -
                (((C 2).card : ℝ) * (if α ∈ C 1 then (1 : ℝ) else 0) * (if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ)) +
                (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) * (if γ i = α then (1 : ℝ) else 0) * ((C k).card : ℝ) := by
              intro γ C; ring
            simp_rw [hrw]
            rw [expectCondS_add, expectCondS_sub, expectCondS_sub,
              ec_three S (Ne.symm hi1) hk1.symm hik (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0)
                (fun g _ => if g = α then 1 else 0) (fun _ A => (A.card : ℝ)),
              ec_four S h12 (Ne.symm hi1) hk1.symm (Ne.symm hi2) hk2.symm hik (fun _ A => (A.card : ℝ))
                (fun _ A => if α ∈ A then 1 else 0) (fun g _ => if g = α then 1 else 0) (fun _ A => (A.card : ℝ)),
              ec_four S h12.symm (Ne.symm hi2) hk2.symm (Ne.symm hi1) hk1.symm hik (fun _ A => (A.card : ℝ))
                (fun _ A => if α ∈ A then 1 else 0) (fun g _ => if g = α then 1 else 0) (fun _ A => (A.card : ℝ)),
              ec_three S (Ne.symm hi2) hk2.symm hik (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0)
                (fun g _ => if g = α then 1 else 0) (fun _ A => (A.card : ℝ)),
              sp_card_mul_mem_8_2 S 1 α, sp_card_mul_mem_8_2 S 2 α,
              sp_card_8_2 S 1, sp_card_8_2 S 2, sp_mem_8_2 S 1 α, sp_mem_8_2 S 2 α,
              sp_eq_8_2 S i α, sp_card_8_2 S k]
            ring
          have hR : expectCondS (piCheb 8 2) S (fun γ C =>
              (((C 1).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) -
              (((C 1).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0) -
              (((C 2).card : ℝ) * if α ∈ C 1 then (1 : ℝ) else 0) +
              (((C 2).card : ℝ) * if α ∈ C 2 then (1 : ℝ) else 0)) =
              indNotInS S 1 * (8 / 7) - indNotInS S 1 * (16 / 7) * (indNotInS S 2 * (2 / 7)) -
              indNotInS S 2 * (16 / 7) * (indNotInS S 1 * (2 / 7)) + indNotInS S 2 * (8 / 7) := by
            rw [expectCondS_add, expectCondS_sub, expectCondS_sub,
              ec_one S 1 (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0),
              ec_two S h12 (fun _ A => (A.card : ℝ)) (fun _ A => if α ∈ A then 1 else 0),
              ec_two S h12.symm (fun _ A => (A.card : ℝ)) (fun _ A => if α ∈ A then 1 else 0),
              ec_one S 2 (fun _ A => (A.card : ℝ) * if α ∈ A then 1 else 0),
              sp_card_mul_mem_8_2 S 1 α, sp_card_mul_mem_8_2 S 2 α,
              sp_card_8_2 S 1, sp_card_8_2 S 2, sp_mem_8_2 S 1 α, sp_mem_8_2 S 2 α]
          rw [hL, hR]; ring
  rw [Finset.sum_congr rfl hk_term, ← Finset.sum_mul, ← Finset.sum_mul]
  rfl

lemma ec_b3_b3 (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => b3F γ C * b3F γ C) =
      M33 (indNotInS S 1) (indNotInS S 2) := by
  have h12 : (1 : Fin 8) ≠ 2 := by decide
  have hexp : (fun γ C => b3F γ C * b3F γ C) =
      fun γ C => ∑ i : Fin 8, ∑ j : Fin 8, YTerm i γ C * YTerm j γ C := by
    funext γ C; unfold b3F; rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => Finset.mul_sum _ _ _
  rw [hexp, expectCondS_sum]
  simp_rw [expectCondS_sum]
  -- Case 1: `i = j ∉ {1, 2}`
  have hdiag_out : ∀ i : Fin 8, i ≠ 1 → i ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => YTerm i γ C * YTerm i γ C) =
      (indNotInS S 1 + indNotInS S 2) * (16 / 7) / 8 -
        2 * indNotInS S 1 * indNotInS S 2 * (16 / 7) ^ 2 / 64 := by
    intro i hi1 hi2
    have hsq : ∀ γ C, YTerm i γ C * YTerm i γ C =
        (if γ i ∈ C 1 then (1 : ℝ) else 0) + (if γ i ∈ C 2 then (1 : ℝ) else 0) -
        2 * ((if γ i ∈ C 1 then (1 : ℝ) else 0) * (if γ i ∈ C 2 then (1 : ℝ) else 0)) := by
      intro γ C; unfold YTerm; split_ifs <;> norm_num
    simp_rw [hsq]
    rw [expectCondS_sub, expectCondS_add, expectCondS_const_mul]
    have hm1 := ec_mem_other S hi1
    have hm2 := ec_mem_other S hi2
    have hboth : expectCondS (piCheb 8 2) S (fun γ C =>
        (if γ i ∈ C 1 then (1 : ℝ) else 0) * if γ i ∈ C 2 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 * (4 / 49) := by
      have hre : ∀ (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)),
          (if γ i ∈ C 1 then (1 : ℝ) else 0) * (if γ i ∈ C 2 then (1 : ℝ) else 0) =
          ∑ α : Fin 8, (if γ i = α then (1 : ℝ) else 0) * (if α ∈ C 1 then (1 : ℝ) else 0) *
            (if α ∈ C 2 then (1 : ℝ) else 0) := by
        intro γ C
        have : ∀ α : Fin 8,
            (if γ i = α then (1 : ℝ) else 0) * (if α ∈ C 1 then (1 : ℝ) else 0) *
              (if α ∈ C 2 then (1 : ℝ) else 0) =
            if α = γ i then (if α ∈ C 1 then (1 : ℝ) else 0) * (if α ∈ C 2 then (1 : ℝ) else 0) else 0 := by
          intro α
          by_cases h : α = γ i
          · subst h; simp
          · simp [h, Ne.symm h]
        simp_rw [this]
        rw [Finset.sum_ite_eq']
        simp
      simp_rw [hre, expectCondS_sum]
      have ht : ∀ α : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            (if γ i = α then (1 : ℝ) else 0) * (if α ∈ C 1 then (1 : ℝ) else 0) *
              (if α ∈ C 2 then (1 : ℝ) else 0)) =
          indNotInS S 1 * indNotInS S 2 * (1 / 98) := by
        intro α
        rw [ec_three S hi1 hi2 h12 (fun g _ => if g = α then 1 else 0)
          (fun _ A => if α ∈ A then 1 else 0) (fun _ A => if α ∈ A then 1 else 0),
          sp_eq_8_2 S i α, sp_mem_8_2 S 1 α, sp_mem_8_2 S 2 α]; ring
      simp_rw [ht]; rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    rw [hm1, hm2, hboth]; ring
  -- Case 2: `i ≠ j`, both `∉ {1, 2}`
  have hoff_out : ∀ i j : Fin 8, i ≠ 1 → i ≠ 2 → j ≠ 1 → j ≠ 2 → i ≠ j →
      expectCondS (piCheb 8 2) S (fun γ C => YTerm i γ C * YTerm j γ C) =
      M00 (indNotInS S 1) (indNotInS S 2) / 64 := by
    intro i j hi1 hi2 hj1 hj2 hij
    have hY : ∀ (p : Fin 8) γ C, YTerm p γ C =
        ∑ α : Fin 8, (if γ p = α then (1 : ℝ) else 0) *
          ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) := by
      intro p γ C; unfold YTerm
      rw [mem_eq_sum_eq_mul_mem (γ p) (C 1), mem_eq_sum_eq_mul_mem (γ p) (C 2), ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun α _ => by ring
    have hre : ∀ γ C, YTerm i γ C * YTerm j γ C =
        ∑ α : Fin 8, ∑ β : Fin 8,
          ((if α ∈ C 1 then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0) *
             (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0) -
           (if α ∈ C 1 then (1 : ℝ) else 0) * (if β ∈ C 2 then (1 : ℝ) else 0) *
             (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0) -
           (if α ∈ C 2 then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0) *
             (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0) +
           (if α ∈ C 2 then (1 : ℝ) else 0) * (if β ∈ C 2 then (1 : ℝ) else 0) *
             (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0)) := by
      intro γ C
      rw [hY i γ C, hY j γ C, Finset.sum_mul]
      refine Finset.sum_congr rfl fun α _ => ?_
      rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun β _ => by ring
    simp_rw [hre, expectCondS_sum]
    have hinner : ∀ α β : Fin 8,
        expectCondS (piCheb 8 2) S (fun γ C =>
          (if α ∈ C 1 then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0) *
            (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0) -
          (if α ∈ C 1 then (1 : ℝ) else 0) * (if β ∈ C 2 then (1 : ℝ) else 0) *
            (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0) -
          (if α ∈ C 2 then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0) *
            (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0) +
          (if α ∈ C 2 then (1 : ℝ) else 0) * (if β ∈ C 2 then (1 : ℝ) else 0) *
            (if γ i = α then (1 : ℝ) else 0) * (if γ j = β then (1 : ℝ) else 0)) =
        (1 / 64 : ℝ) * expectCondS (piCheb 8 2) S (fun γ C =>
          ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) *
          ((if β ∈ C 1 then (1 : ℝ) else 0) - (if β ∈ C 2 then (1 : ℝ) else 0))) := by
      intro α β
      have h1 : ∀ (C : Fin 8 → Finset (Fin 8)),
          ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) *
          ((if β ∈ C 1 then (1 : ℝ) else 0) - (if β ∈ C 2 then (1 : ℝ) else 0)) =
          ((if α ∈ C 1 then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0)) -
          ((if α ∈ C 1 then (1 : ℝ) else 0) * (if β ∈ C 2 then (1 : ℝ) else 0)) -
          ((if α ∈ C 2 then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0)) +
          ((if α ∈ C 2 then (1 : ℝ) else 0) * (if β ∈ C 2 then (1 : ℝ) else 0)) := by
        intro C; ring
      simp_rw [h1]
      rw [expectCondS_add, expectCondS_sub, expectCondS_sub,
        expectCondS_add, expectCondS_sub, expectCondS_sub]
      rw [ec_three S hi1.symm hj1.symm hij
          (fun _ A => (if α ∈ A then (1 : ℝ) else 0) * (if β ∈ A then (1 : ℝ) else 0))
          (fun g _ => if g = α then 1 else 0) (fun g _ => if g = β then 1 else 0),
        ec_four S h12 hi1.symm hj1.symm hi2.symm hj2.symm hij
          (fun _ A => if α ∈ A then 1 else 0) (fun _ A => if β ∈ A then 1 else 0)
          (fun g _ => if g = α then 1 else 0) (fun g _ => if g = β then 1 else 0),
        ec_four S h12.symm hi2.symm hj2.symm hi1.symm hj1.symm hij
          (fun _ A => if α ∈ A then 1 else 0) (fun _ A => if β ∈ A then 1 else 0)
          (fun g _ => if g = α then 1 else 0) (fun g _ => if g = β then 1 else 0),
        ec_three S hi2.symm hj2.symm hij
          (fun _ A => (if α ∈ A then (1 : ℝ) else 0) * (if β ∈ A then (1 : ℝ) else 0))
          (fun g _ => if g = α then 1 else 0) (fun g _ => if g = β then 1 else 0),
        ec_one S 1 (fun _ A => (if α ∈ A then (1 : ℝ) else 0) * (if β ∈ A then (1 : ℝ) else 0)),
        ec_two S h12 (fun _ A => if α ∈ A then 1 else 0) (fun _ A => if β ∈ A then 1 else 0),
        ec_two S h12.symm (fun _ A => if α ∈ A then 1 else 0) (fun _ A => if β ∈ A then 1 else 0),
        ec_one S 2 (fun _ A => (if α ∈ A then (1 : ℝ) else 0) * (if β ∈ A then (1 : ℝ) else 0)),
        sp_eq_8_2 S i α, sp_eq_8_2 S j β]
      ring
    simp_rw [hinner, ← Finset.mul_sum]
    simp_rw [← expectCondS_sum]
    have hsum_ab : (fun (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)) => ∑ α : Fin 8, ∑ β : Fin 8,
        ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) *
        ((if β ∈ C 1 then (1 : ℝ) else 0) - (if β ∈ C 2 then (1 : ℝ) else 0))) =
        fun γ C => b0F γ C * b0F γ C := by
      funext γ C; unfold b0F
      have hd : ∀ (p : Fin 8), ∑ α : Fin 8, (if α ∈ C p then (1 : ℝ) else 0) = ((C p).card : ℝ) :=
        fun p => by simp
      have hsub : ∑ α : Fin 8, ((if α ∈ C 1 then (1 : ℝ) else 0) - (if α ∈ C 2 then (1 : ℝ) else 0)) =
          ((C 1).card : ℝ) - ((C 2).card : ℝ) := by
        rw [Finset.sum_sub_distrib, hd 1, hd 2]
      rw [← hsub, Finset.sum_mul]
      exact Finset.sum_congr rfl fun α _ => (Finset.mul_sum _ _ _).symm
    rw [hsum_ab, ec_b0_b0 S]; ring
  -- Case 3: `i = j = 1` and `i = j = 2`
  have h11 : expectCondS (piCheb 8 2) S (fun γ C => YTerm 1 γ C * YTerm 1 γ C) =
      indNotInS S 1 + (1 - 2 * indNotInS S 1) * indNotInS S 2 * (16 / 7) / 8 := by
    have hsq : ∀ γ C, YTerm 1 γ C * YTerm 1 γ C =
        (if γ 1 ∈ C 1 then (1 : ℝ) else 0) + (if γ 1 ∈ C 2 then (1 : ℝ) else 0) -
        2 * ((if γ 1 ∈ C 2 then (1 : ℝ) else 0) * (if γ 1 ∈ C 1 then (1 : ℝ) else 0)) := by
      intro γ C; unfold YTerm; split_ifs <;> norm_num
    simp_rw [hsq]
    rw [expectCondS_sub, expectCondS_add, expectCondS_const_mul,
      expectCondS_replace_mem_self S 1 (fun γ C => if γ 1 ∈ C 2 then (1 : ℝ) else 0)]
    have h1self : expectCondS (piCheb 8 2) S (fun γ C => if γ 1 ∈ C 1 then (1 : ℝ) else 0) =
        indNotInS S 1 := by
      rw [ec_one S 1 (fun g A => if g ∈ A then 1 else 0),
        singlePathExpect_mem_self (by omega) _ sum_piCheb_8_2]
      unfold indNotInS; by_cases h : (1 : Fin 8) ∈ S <;> simp [h]
    have h1in2 := ec_mem_other S h12
    rw [h1self, h1in2]; ring
  have h22 : expectCondS (piCheb 8 2) S (fun γ C => YTerm 2 γ C * YTerm 2 γ C) =
      indNotInS S 2 + (1 - 2 * indNotInS S 2) * indNotInS S 1 * (16 / 7) / 8 := by
    have hsq : ∀ γ C, YTerm 2 γ C * YTerm 2 γ C =
        (if γ 2 ∈ C 1 then (1 : ℝ) else 0) + (if γ 2 ∈ C 2 then (1 : ℝ) else 0) -
        2 * ((if γ 2 ∈ C 1 then (1 : ℝ) else 0) * (if γ 2 ∈ C 2 then (1 : ℝ) else 0)) := by
      intro γ C; unfold YTerm; split_ifs <;> norm_num
    simp_rw [hsq]
    rw [expectCondS_sub, expectCondS_add, expectCondS_const_mul,
      expectCondS_replace_mem_self S 2 (fun γ C => if γ 2 ∈ C 1 then (1 : ℝ) else 0)]
    have h2self : expectCondS (piCheb 8 2) S (fun γ C => if γ 2 ∈ C 2 then (1 : ℝ) else 0) =
        indNotInS S 2 := by
      rw [ec_one S 2 (fun g A => if g ∈ A then 1 else 0),
        singlePathExpect_mem_self (by omega) _ sum_piCheb_8_2]
      unfold indNotInS; by_cases h : (2 : Fin 8) ∈ S <;> simp [h]
    have h2in1 := ec_mem_other S h12.symm
    rw [h2self, h2in1]; ring
  -- Case 4: `i ∈ {1, 2}, j ∉ {1, 2}` (and swapped)
  have h1out : ∀ j : Fin 8, j ≠ 1 → j ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => YTerm 1 γ C * YTerm j γ C) =
      (1 / 8) * expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 1 γ C) := by
    intro j hj1 hj2
    have hY := ec_mul_Y_outside S hj1 hj2 (fun g₁ A₁ _ A₂ =>
      (if g₁ ∈ A₁ then (1 : ℝ) else 0) - (if g₁ ∈ A₂ then (1 : ℝ) else 0))
    change expectCondS (piCheb 8 2) S (fun γ C => YTerm 1 γ C * YTerm j γ C) = _ at hY
    rw [hY]
    refine congrArg ((1 / 8 : ℝ) * ·) (congrArg (expectCondS (piCheb 8 2) S) ?_)
    funext γ C; unfold b0F YTerm; ring
  have h2out : ∀ j : Fin 8, j ≠ 1 → j ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => YTerm 2 γ C * YTerm j γ C) =
      (1 / 8) * expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 2 γ C) := by
    intro j hj1 hj2
    have hY := ec_mul_Y_outside S hj1 hj2 (fun _ A₁ g₂ A₂ =>
      (if g₂ ∈ A₁ then (1 : ℝ) else 0) - (if g₂ ∈ A₂ then (1 : ℝ) else 0))
    change expectCondS (piCheb 8 2) S (fun γ C => YTerm 2 γ C * YTerm j γ C) = _ at hY
    rw [hY]
    refine congrArg ((1 / 8 : ℝ) * ·) (congrArg (expectCondS (piCheb 8 2) S) ?_)
    funext γ C; unfold b0F YTerm; ring
  have hout1 : ∀ i : Fin 8, i ≠ 1 → i ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => YTerm i γ C * YTerm 1 γ C) =
      (1 / 8) * expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 1 γ C) := by
    intro i hi1 hi2
    have : (fun γ C => YTerm i γ C * YTerm 1 γ C) = fun γ C => YTerm 1 γ C * YTerm i γ C := by
      funext γ C; ring
    rw [this, h1out i hi1 hi2]
  have hout2 : ∀ i : Fin 8, i ≠ 1 → i ≠ 2 →
      expectCondS (piCheb 8 2) S (fun γ C => YTerm i γ C * YTerm 2 γ C) =
      (1 / 8) * expectCondS (piCheb 8 2) S (fun γ C => b0F γ C * YTerm 2 γ C) := by
    intro i hi1 hi2
    have : (fun γ C => YTerm i γ C * YTerm 2 γ C) = fun γ C => YTerm 2 γ C * YTerm i γ C := by
      funext γ C; ring
    rw [this, h2out i hi1 hi2]
  -- Case 5: `(1, 2)` and `(2, 1)`
  have h12_cross : expectCondS (piCheb 8 2) S (fun γ C => YTerm 1 γ C * YTerm 2 γ C) =
      (indNotInS S 1 + indNotInS S 2) * (16 / 7) / 8 - indNotInS S 1 * indNotInS S 2 -
      indNotInS S 1 * indNotInS S 2 * (1 / 8 + ((16 / 7) - 1) ^ 2 / 56) := by
    have hsp : ∀ γ C, YTerm 1 γ C * YTerm 2 γ C =
        ((if γ 2 ∈ C 1 then (1 : ℝ) else 0) * (if γ 1 ∈ C 1 then (1 : ℝ) else 0)) -
        ((if γ 1 ∈ C 1 then (1 : ℝ) else 0) * (if γ 2 ∈ C 2 then (1 : ℝ) else 0)) -
        ((if γ 1 ∈ C 2 then (1 : ℝ) else 0) * (if γ 2 ∈ C 1 then (1 : ℝ) else 0)) +
        ((if γ 1 ∈ C 2 then (1 : ℝ) else 0) * (if γ 2 ∈ C 2 then (1 : ℝ) else 0)) := by
      intro γ C; unfold YTerm; ring
    simp_rw [hsp]
    rw [expectCondS_add, expectCondS_sub, expectCondS_sub,
      expectCondS_replace_mem_self S 1 (fun γ C => if γ 2 ∈ C 1 then (1 : ℝ) else 0),
      expectCondS_replace_mem_self S 2 (fun γ C => if γ 1 ∈ C 2 then (1 : ℝ) else 0)]
    have h12_self : expectCondS (piCheb 8 2) S
        (fun γ C => (if γ 1 ∈ C 1 then (1 : ℝ) else 0) * if γ 2 ∈ C 2 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 := by
      rw [ec_two S h12 (fun g A => if g ∈ A then 1 else 0) (fun g A => if g ∈ A then 1 else 0),
        singlePathExpect_mem_self (by omega) _ sum_piCheb_8_2,
        singlePathExpect_mem_self (by omega) _ sum_piCheb_8_2]
      unfold indNotInS; by_cases h1 : (1 : Fin 8) ∈ S <;> by_cases h2 : (2 : Fin 8) ∈ S <;> simp [h1, h2]
    have h2in1 := ec_mem_other S h12.symm
    have h1in2 := ec_mem_other S h12
    have hcross_both : expectCondS (piCheb 8 2) S
        (fun γ C => (if γ 1 ∈ C 2 then (1 : ℝ) else 0) * if γ 2 ∈ C 1 then 1 else 0) =
        indNotInS S 1 * indNotInS S 2 * (1 / 8 + ((16 / 7) - 1) ^ 2 / 56) := by
      have hre : ∀ (γ : Fin 8 → Fin 8) (C : Fin 8 → Finset (Fin 8)),
          (if γ 1 ∈ C 2 then (1 : ℝ) else 0) * (if γ 2 ∈ C 1 then (1 : ℝ) else 0) =
          ∑ α : Fin 8, ∑ β : Fin 8,
            ((if γ 1 = α then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0)) *
            ((if γ 2 = β then (1 : ℝ) else 0) * (if α ∈ C 2 then (1 : ℝ) else 0)) := by
        intro γ C
        rw [mem_eq_sum_eq_mul_mem (γ 1) (C 2), mem_eq_sum_eq_mul_mem (γ 2) (C 1), Finset.sum_mul]
        refine Finset.sum_congr rfl fun α _ => ?_
        rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun β _ => by ring
      simp_rw [hre, expectCondS_sum]
      have ht : ∀ α β : Fin 8,
          expectCondS (piCheb 8 2) S (fun γ C =>
            ((if γ 1 = α then (1 : ℝ) else 0) * (if β ∈ C 1 then (1 : ℝ) else 0)) *
            ((if γ 2 = β then (1 : ℝ) else 0) * (if α ∈ C 2 then (1 : ℝ) else 0))) =
          if α = β then indNotInS S 1 * indNotInS S 2 * (1 / 64)
          else indNotInS S 1 * indNotInS S 2 * (81 / 153664) := by
        intro α β
        rw [ec_two S h12
          (fun g A => (if g = α then (1 : ℝ) else 0) * if β ∈ A then 1 else 0)
          (fun g A => (if g = β then (1 : ℝ) else 0) * if α ∈ A then 1 else 0),
          sp_eq_mul_mem_8_2 S 1 α β, sp_eq_mul_mem_8_2 S 2 β α]
        by_cases hab : α = β
        · simp [hab]; ring
        · have hba : β ≠ α := Ne.symm hab
          simp [hab, hba]; ring
      simp_rw [ht]
      have hsum_β : ∀ α : Fin 8,
          ∑ β : Fin 8, (if α = β then indNotInS S 1 * indNotInS S 2 * (1 / 64)
            else indNotInS S 1 * indNotInS S 2 * (81 / 153664)) =
          indNotInS S 1 * indNotInS S 2 * (1 / 64 + 7 * (81 / 153664)) := by
        intro α
        rw [← Finset.add_sum_erase _ _ (Finset.mem_univ α)]
        simp only [↓reduceIte]
        have he : ∑ β ∈ Finset.univ.erase α,
            (if α = β then indNotInS S 1 * indNotInS S 2 * (1 / 64)
              else indNotInS S 1 * indNotInS S 2 * (81 / 153664)) =
            7 * (indNotInS S 1 * indNotInS S 2 * (81 / 153664)) := by
          have hc : ∀ β ∈ Finset.univ.erase α,
              (if α = β then indNotInS S 1 * indNotInS S 2 * (1 / 64)
                else indNotInS S 1 * indNotInS S 2 * (81 / 153664)) =
              indNotInS S 1 * indNotInS S 2 * (81 / 153664) := by
            intro β hβ; simp [(Finset.mem_erase.mp hβ).1.symm]
          rw [Finset.sum_congr rfl hc, Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ α),
            Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; norm_num
        rw [he]; ring
      simp_rw [hsum_β]
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    rw [h12_self, h2in1, h1in2, hcross_both]
    have hsq1 := indNotInS_sq S 1
    have hsq2 := indNotInS_sq S 2
    nlinarith
  have h21_cross : expectCondS (piCheb 8 2) S (fun γ C => YTerm 2 γ C * YTerm 1 γ C) =
      expectCondS (piCheb 8 2) S (fun γ C => YTerm 1 γ C * YTerm 2 γ C) := by
    refine congrArg (expectCondS (piCheb 8 2) S) ?_; funext γ C; ring
  -- Expand the 8 × 8 sum cleanly!
  rw [Fin.sum_univ_eight]
  simp only [Fin.sum_univ_eight]
  simp only [hdiag_out 0 (by decide) (by decide), hdiag_out 3 (by decide) (by decide),
    hdiag_out 4 (by decide) (by decide), hdiag_out 5 (by decide) (by decide),
    hdiag_out 6 (by decide) (by decide), hdiag_out 7 (by decide) (by decide),
    h11, h22, h21_cross, h12_cross]
  simp only [h1out 0 (by decide) (by decide), h1out 3 (by decide) (by decide),
    h1out 4 (by decide) (by decide), h1out 5 (by decide) (by decide),
    h1out 6 (by decide) (by decide), h1out 7 (by decide) (by decide),
    h2out 0 (by decide) (by decide), h2out 3 (by decide) (by decide),
    h2out 4 (by decide) (by decide), h2out 5 (by decide) (by decide),
    h2out 6 (by decide) (by decide), h2out 7 (by decide) (by decide),
    hout1 0 (by decide) (by decide), hout1 3 (by decide) (by decide),
    hout1 4 (by decide) (by decide), hout1 5 (by decide) (by decide),
    hout1 6 (by decide) (by decide), hout1 7 (by decide) (by decide),
    hout2 0 (by decide) (by decide), hout2 3 (by decide) (by decide),
    hout2 4 (by decide) (by decide), hout2 5 (by decide) (by decide),
    hout2 6 (by decide) (by decide), hout2 7 (by decide) (by decide)]
  simp only [
    hoff_out 0 3 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 0 4 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 0 5 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 0 6 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 0 7 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 3 0 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 3 4 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 3 5 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 3 6 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 3 7 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 4 0 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 4 3 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 4 5 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 4 6 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 4 7 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 5 0 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 5 3 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 5 4 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 5 6 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 5 7 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 6 0 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 6 3 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 6 4 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 6 5 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 6 7 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 7 0 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 7 3 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 7 4 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 7 5 (by decide) (by decide) (by decide) (by decide) (by decide),
    hoff_out 7 6 (by decide) (by decide) (by decide) (by decide) (by decide)]
  have hb012 := ec_b0_Y1_add_Y2 S
  unfold M33
  linarith

/-- **Lemma 2 (Complete Conditional Second Moment of `witnessP`):**
For every subset `S ⊆ Fin 8`, `𝔼[p^2 | S] = condWitnessSq (I₁(S)) (I₂(S)) (bgCount S)`. -/
lemma lemma2_cond_witness_sq (S : Finset (Fin 8)) :
    expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
      condWitnessSq (indNotInS S 1) (indNotInS S 2) (bgCount S) := by
  have hexp : (fun γ C => (witnessPF γ C) ^ 2) = fun γ C =>
      49 * (b0F γ C * b0F γ C) + 9 * (b1F γ C * b1F γ C) +
      (b2F γ C * b2F γ C) + 49 * (b3F γ C * b3F γ C) -
      42 * (b0F γ C * b1F γ C) + 14 * (b0F γ C * b2F γ C) +
      98 * (b0F γ C * b3F γ C) - 6 * (b1F γ C * b2F γ C) -
      42 * (b1F γ C * b3F γ C) + 14 * (b2F γ C * b3F γ C) := by
    funext γ C; unfold witnessPF; ring
  rw [hexp]
  simp only [expectCondS_add, expectCondS_sub, expectCondS_const_mul,
    ec_b0_b0, ec_b1_b1, ec_b2_b2, ec_b3_b3, ec_b0_b1, ec_b0_b2, ec_b0_b3,
    ec_b1_b2, ec_b1_b3, ec_b2_b3]
  rfl

/-! ## Section 4: Lemma 3, Exact `D_k` / `μ` Evaluations, and `¬ ConjectureStatement` -/

lemma bgCount_eq_of_validS {k : ℕ} {S : Finset (Fin 8)} (hS : S ∈ ValidS 8 k (by omega)) :
    bgCount S = (8 - (k : ℝ)) - indNotInS S 1 - indNotInS S 2 := by
  rcases (Finset.mem_filter.mp hS).2 with ⟨h0S, hcardS⟩
  change (0 : Fin 8) ∈ S at h0S
  have htot : ∑ i : Fin 8, indNotInS S i = 8 - (k : ℝ) := by
    have h1 : ∑ i : Fin 8, (if i ∈ S then (1 : ℝ) else 0) = (k : ℝ) := by
      simp [hcardS]
    have h2 : ∑ i : Fin 8, (indNotInS S i + if i ∈ S then (1 : ℝ) else 0) = 8 := by
      have : ∀ i : Fin 8, indNotInS S i + (if i ∈ S then (1 : ℝ) else 0) = 1 := by
        intro i; unfold indNotInS; split_ifs <;> norm_num
      simp_rw [this]; norm_num
    rw [Finset.sum_add_distrib, h1] at h2
    linarith
  have hbg : bgCount S = ∑ i : Fin 8, indNotInS S i - indNotInS S 0 - indNotInS S 1 - indNotInS S 2 := by
    unfold bgCount bgCols
    rw [Fin.sum_univ_eight]
    have h5 : ∑ i ∈ ({3, 4, 5, 6, 7} : Finset (Fin 8)), indNotInS S i =
        indNotInS S 3 + indNotInS S 4 + indNotInS S 5 + indNotInS S 6 + indNotInS S 7 := by
      simp [Finset.sum_insert, Finset.sum_singleton]; ring
    rw [h5]; ring
  have h0 : indNotInS S 0 = 0 := by unfold indNotInS; simp [h0S]
  rw [hbg, htot, h0]; ring

lemma card_validS_8 (k : ℕ) (hk : 1 ≤ k) :
    (ValidS 8 k (by omega)).card = Nat.choose 7 (k - 1) := by
  have hbij : (ValidS 8 k (by omega)).card =
      (Finset.powersetCard (k - 1) ((Finset.univ : Finset (Fin 8)).erase 0)).card := by
    symm
    refine Finset.card_bij (fun T _ => insert 0 T) ?_ ?_ ?_
    · intro T hT
      rcases Finset.mem_powersetCard.mp hT with ⟨hsub, hcard⟩
      have h0T : (0 : Fin 8) ∉ T := fun h => (Finset.mem_erase.mp (hsub h)).1 rfl
      refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.mem_insert_self _ _, ?_⟩
      rw [Finset.card_insert_of_notMem h0T, hcard]; omega
    · intro T₁ hT₁ T₂ hT₂ heq
      have h0₁ : (0 : Fin 8) ∉ T₁ := fun h => (Finset.mem_erase.mp ((Finset.mem_powersetCard.mp hT₁).1 h)).1 rfl
      have h0₂ : (0 : Fin 8) ∉ T₂ := fun h => (Finset.mem_erase.mp ((Finset.mem_powersetCard.mp hT₂).1 h)).1 rfl
      have := congrArg (fun S => S.erase 0) heq
      simpa [Finset.erase_insert h0₁, Finset.erase_insert h0₂] using this
    · intro S hS
      rcases (Finset.mem_filter.mp hS).2 with ⟨h0S, hcard⟩
      change (0 : Fin 8) ∈ S at h0S
      refine ⟨S.erase 0, Finset.mem_powersetCard.mpr ⟨?_, ?_⟩, Finset.insert_erase h0S⟩
      · intro x hx; exact Finset.mem_erase.mpr ⟨(Finset.mem_erase.mp hx).1, Finset.mem_univ _⟩
      · rw [Finset.card_erase_of_mem h0S, hcard]
  rw [hbij, Finset.card_powersetCard, Finset.card_erase_of_mem (Finset.mem_univ _),
    Finset.card_univ, Fintype.card_fin]

/-- Exact counts of `S ∈ ValidS 8 k` for each of the four `(1 ∈ S, 2 ∈ S)` cases. -/
lemma card_validS_cases (k : ℕ) (hk : 1 ≤ k) :
    ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∈ S ∧ (2 : Fin 8) ∈ S).card =
      (if 3 ≤ k then Nat.choose 5 (k - 3) else 0) ∧
    ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∉ S ∧ (2 : Fin 8) ∈ S).card =
      (if 2 ≤ k then Nat.choose 5 (k - 2) else 0) ∧
    ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∈ S ∧ (2 : Fin 8) ∉ S).card =
      (if 2 ≤ k then Nat.choose 5 (k - 2) else 0) ∧
    ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∉ S ∧ (2 : Fin 8) ∉ S).card =
      Nat.choose 5 (k - 1) := by
  have hbg_card : bgCols.card = 5 := by decide
  have h0bg : (0 : Fin 8) ∉ bgCols := by decide
  have h1bg : (1 : Fin 8) ∉ bgCols := by decide
  have h2bg : (2 : Fin 8) ∉ bgCols := by decide
  have hmem_bg : ∀ x : Fin 8, x ≠ 0 → x ≠ 1 → x ≠ 2 → x ∈ bgCols := by
    intro x; fin_cases x <;> decide
  refine ⟨?_, ?_, ?_, ?_⟩
  · split_ifs with hk3
    · have hbij : ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∈ S ∧ (2 : Fin 8) ∈ S).card =
          (Finset.powersetCard (k - 3) bgCols).card := by
        symm
        refine Finset.card_bij (fun T _ => insert 0 (insert 1 (insert 2 T))) ?_ ?_ ?_
        · intro T hT
          rcases Finset.mem_powersetCard.mp hT with ⟨hsub, hcard⟩
          have h0 : (0 : Fin 8) ∉ T := fun h => h0bg (hsub h)
          have h1 : (1 : Fin 8) ∉ T := fun h => h1bg (hsub h)
          have h2 : (2 : Fin 8) ∉ T := fun h => h2bg (hsub h)
          refine Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp, ?_⟩, by simp, by simp⟩
          rw [Finset.card_insert_of_notMem (by simp [h0]), Finset.card_insert_of_notMem (by simp [h1]),
            Finset.card_insert_of_notMem h2, hcard]; omega
        · intro T₁ hT₁ T₂ hT₂ heq
          have h0₁ : (0 : Fin 8) ∉ T₁ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h1₁ : (1 : Fin 8) ∉ T₁ := fun h => h1bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h2₁ : (2 : Fin 8) ∉ T₁ := fun h => h2bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h0₂ : (0 : Fin 8) ∉ T₂ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          have h1₂ : (1 : Fin 8) ∉ T₂ := fun h => h1bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          have h2₂ : (2 : Fin 8) ∉ T₂ := fun h => h2bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          ext x
          have hx := congrArg (fun S => x ∈ S) heq
          simp only [Finset.mem_insert] at hx
          by_cases h0 : x = 0
          · subst h0; simp [h0₁, h0₂]
          · by_cases h1 : x = 1
            · subst h1; simp [h1₁, h1₂]
            · by_cases h2 : x = 2
              · subst h2; simp [h2₁, h2₂]
              · simpa [h0, h1, h2] using hx
        · intro S hS
          rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
          rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
          change (0 : Fin 8) ∈ S at h0S
          refine ⟨((S.erase 0).erase 1).erase 2, Finset.mem_powersetCard.mpr ⟨?_, ?_⟩, ?_⟩
          · intro x hx
            simp only [Finset.mem_erase] at hx
            exact hmem_bg x hx.2.2.1 hx.2.1 hx.1
          · rw [Finset.card_erase_of_mem (by simp [h2S]), Finset.card_erase_of_mem (by simp [h1S]),
              Finset.card_erase_of_mem h0S, hcard]; omega
          · ext x; simp only [Finset.mem_insert, Finset.mem_erase]
            by_cases h0 : x = 0
            · subst h0; simp [h0S]
            · by_cases h1 : x = 1
              · subst h1; simp [h1S]
              · by_cases h2 : x = 2
                · subst h2; simp [h2S]
                · simp [h0, h1, h2]
      rw [hbij, Finset.card_powersetCard, hbg_card]
    · rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro S hV ⟨h1S, h2S⟩
      rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
      change (0 : Fin 8) ∈ S at h0S
      have hsub : ({0, 1, 2} : Finset (Fin 8)) ⊆ S := by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl | rfl <;> assumption
      have h3 : ({0, 1, 2} : Finset (Fin 8)).card = 3 := by decide
      have := Finset.card_le_card hsub
      omega
  · split_ifs with hk2
    · have hbij : ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∉ S ∧ (2 : Fin 8) ∈ S).card =
          (Finset.powersetCard (k - 2) bgCols).card := by
        symm
        refine Finset.card_bij (fun T _ => insert 0 (insert 2 T)) ?_ ?_ ?_
        · intro T hT
          rcases Finset.mem_powersetCard.mp hT with ⟨hsub, hcard⟩
          have h0 : (0 : Fin 8) ∉ T := fun h => h0bg (hsub h)
          have h1 : (1 : Fin 8) ∉ T := fun h => h1bg (hsub h)
          have h2 : (2 : Fin 8) ∉ T := fun h => h2bg (hsub h)
          refine Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp, ?_⟩,
            by simp [h1], by simp⟩
          rw [Finset.card_insert_of_notMem (by simp [h0]), Finset.card_insert_of_notMem h2, hcard]; omega
        · intro T₁ hT₁ T₂ hT₂ heq
          have h0₁ : (0 : Fin 8) ∉ T₁ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h2₁ : (2 : Fin 8) ∉ T₁ := fun h => h2bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h0₂ : (0 : Fin 8) ∉ T₂ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          have h2₂ : (2 : Fin 8) ∉ T₂ := fun h => h2bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          ext x
          have hx := congrArg (fun S => x ∈ S) heq
          simp only [Finset.mem_insert] at hx
          by_cases h0 : x = 0
          · subst h0; simp [h0₁, h0₂]
          · by_cases h2 : x = 2
            · subst h2; simp [h2₁, h2₂]
            · simpa [h0, h2] using hx
        · intro S hS
          rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
          rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
          change (0 : Fin 8) ∈ S at h0S
          refine ⟨(S.erase 0).erase 2, Finset.mem_powersetCard.mpr ⟨?_, ?_⟩, ?_⟩
          · intro x hx
            simp only [Finset.mem_erase] at hx
            exact hmem_bg x hx.2.1 (fun h => h1S (h ▸ hx.2.2)) hx.1
          · rw [Finset.card_erase_of_mem (by simp [h2S]), Finset.card_erase_of_mem h0S, hcard]; omega
          · ext x; simp only [Finset.mem_insert, Finset.mem_erase]
            by_cases h0 : x = 0
            · subst h0; simp [h0S]
            · by_cases h2 : x = 2
              · subst h2; simp [h2S]
              · simp [h0, h2]
      rw [hbij, Finset.card_powersetCard, hbg_card]
    · rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro S hV ⟨_, h2S⟩
      rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
      change (0 : Fin 8) ∈ S at h0S
      have hsub : ({0, 2} : Finset (Fin 8)) ⊆ S := by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> assumption
      have h2 : ({0, 2} : Finset (Fin 8)).card = 2 := by decide
      have := Finset.card_le_card hsub
      omega
  · split_ifs with hk2
    · have hbij : ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∈ S ∧ (2 : Fin 8) ∉ S).card =
          (Finset.powersetCard (k - 2) bgCols).card := by
        symm
        refine Finset.card_bij (fun T _ => insert 0 (insert 1 T)) ?_ ?_ ?_
        · intro T hT
          rcases Finset.mem_powersetCard.mp hT with ⟨hsub, hcard⟩
          have h0 : (0 : Fin 8) ∉ T := fun h => h0bg (hsub h)
          have h1 : (1 : Fin 8) ∉ T := fun h => h1bg (hsub h)
          have h2 : (2 : Fin 8) ∉ T := fun h => h2bg (hsub h)
          refine Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp, ?_⟩,
            by simp, by simp [h2]⟩
          rw [Finset.card_insert_of_notMem (by simp [h0]), Finset.card_insert_of_notMem h1, hcard]; omega
        · intro T₁ hT₁ T₂ hT₂ heq
          have h0₁ : (0 : Fin 8) ∉ T₁ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h1₁ : (1 : Fin 8) ∉ T₁ := fun h => h1bg ((Finset.mem_powersetCard.mp hT₁).1 h)
          have h0₂ : (0 : Fin 8) ∉ T₂ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          have h1₂ : (1 : Fin 8) ∉ T₂ := fun h => h1bg ((Finset.mem_powersetCard.mp hT₂).1 h)
          ext x
          have hx := congrArg (fun S => x ∈ S) heq
          simp only [Finset.mem_insert] at hx
          by_cases h0 : x = 0
          · subst h0; simp [h0₁, h0₂]
          · by_cases h1 : x = 1
            · subst h1; simp [h1₁, h1₂]
            · simpa [h0, h1] using hx
        · intro S hS
          rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
          rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
          change (0 : Fin 8) ∈ S at h0S
          refine ⟨(S.erase 0).erase 1, Finset.mem_powersetCard.mpr ⟨?_, ?_⟩, ?_⟩
          · intro x hx
            simp only [Finset.mem_erase] at hx
            exact hmem_bg x hx.2.1 hx.1 (fun h => h2S (h ▸ hx.2.2))
          · rw [Finset.card_erase_of_mem (by simp [h1S]), Finset.card_erase_of_mem h0S, hcard]; omega
          · ext x; simp only [Finset.mem_insert, Finset.mem_erase]
            by_cases h0 : x = 0
            · subst h0; simp [h0S]
            · by_cases h1 : x = 1
              · subst h1; simp [h1S]
              · simp [h0, h1]
      rw [hbij, Finset.card_powersetCard, hbg_card]
    · rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro S hV ⟨h1S, _⟩
      rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
      change (0 : Fin 8) ∈ S at h0S
      have hsub : ({0, 1} : Finset (Fin 8)) ⊆ S := by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> assumption
      have h2 : ({0, 1} : Finset (Fin 8)).card = 2 := by decide
      have := Finset.card_le_card hsub
      omega
  · have hbij : ((ValidS 8 k (by omega)).filter fun S => (1 : Fin 8) ∉ S ∧ (2 : Fin 8) ∉ S).card =
        (Finset.powersetCard (k - 1) bgCols).card := by
      symm
      refine Finset.card_bij (fun T _ => insert 0 T) ?_ ?_ ?_
      · intro T hT
        rcases Finset.mem_powersetCard.mp hT with ⟨hsub, hcard⟩
        have h0 : (0 : Fin 8) ∉ T := fun h => h0bg (hsub h)
        have h1 : (1 : Fin 8) ∉ T := fun h => h1bg (hsub h)
        have h2 : (2 : Fin 8) ∉ T := fun h => h2bg (hsub h)
        refine Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp, ?_⟩,
          by simp [h1], by simp [h2]⟩
        rw [Finset.card_insert_of_notMem h0, hcard]; omega
      · intro T₁ hT₁ T₂ hT₂ heq
        have h0₁ : (0 : Fin 8) ∉ T₁ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₁).1 h)
        have h0₂ : (0 : Fin 8) ∉ T₂ := fun h => h0bg ((Finset.mem_powersetCard.mp hT₂).1 h)
        have := congrArg (fun S => S.erase 0) heq
        simpa [Finset.erase_insert h0₁, Finset.erase_insert h0₂] using this
      · intro S hS
        rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
        rcases (Finset.mem_filter.mp hV).2 with ⟨h0S, hcard⟩
        change (0 : Fin 8) ∈ S at h0S
        refine ⟨S.erase 0, Finset.mem_powersetCard.mpr ⟨?_, ?_⟩, Finset.insert_erase h0S⟩
        · intro x hx
          rcases Finset.mem_erase.mp hx with ⟨hx0, hxS⟩
          exact hmem_bg x hx0 (fun h => h1S (h ▸ hxS)) (fun h => h2S (h ▸ hxS))
        · rw [Finset.card_erase_of_mem h0S, hcard]
    rw [hbij, Finset.card_powersetCard, hbg_card]

/-- Exact formula for `𝔼_{D_k(π_{8,2})}[p^2]` for any `1 ≤ k ≤ 6` via partitioning `ValidS 8 k`
by `(1 ∈ S, 2 ∈ S)`. -/
lemma expectDk_witnessP_sq_formula (k : ℕ) (hk : 1 ≤ k) :
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) k (fun x => (witnessP x) ^ 2) =
      (((Nat.choose 7 (k - 1) : ℕ) : ℝ)⁻¹) *
        (((if 3 ≤ k then (Nat.choose 5 (k - 3) : ℕ) else 0) : ℝ) * condWitnessSq 0 0 (8 - (k : ℝ)) +
         ((if 2 ≤ k then (Nat.choose 5 (k - 2) : ℕ) else 0) : ℝ) * condWitnessSq 1 0 (7 - (k : ℝ)) +
         ((if 2 ≤ k then (Nat.choose 5 (k - 2) : ℕ) else 0) : ℝ) * condWitnessSq 0 1 (7 - (k : ℝ)) +
         ((Nat.choose 5 (k - 1) : ℕ) : ℝ) * condWitnessSq 1 1 (6 - (k : ℝ))) := by
  rw [expectDk_of_indep (by omega) (piCheb 8 2) k (fun x => (witnessP x) ^ 2)
    (fun γ C => (witnessPF γ C) ^ 2) (fun perms eInt γ C => by rw [lemma1_witness_on_mkAssign])]
  rw [card_validS_8 k hk]
  congr 1
  let V := ValidS 8 k (by omega)
  let V00 := V.filter fun S => (1 : Fin 8) ∈ S ∧ (2 : Fin 8) ∈ S
  let V10 := V.filter fun S => (1 : Fin 8) ∉ S ∧ (2 : Fin 8) ∈ S
  let V01 := V.filter fun S => (1 : Fin 8) ∈ S ∧ (2 : Fin 8) ∉ S
  let V11 := V.filter fun S => (1 : Fin 8) ∉ S ∧ (2 : Fin 8) ∉ S
  have hpart : V = ((V00 ∪ V10) ∪ V01) ∪ V11 := by
    ext S
    simp only [Finset.mem_union, Finset.mem_filter, V00, V10, V01, V11]
    by_cases h1 : (1 : Fin 8) ∈ S <;> by_cases h2 : (2 : Fin 8) ∈ S <;> simp [h1, h2]
  have hd1 : Disjoint V00 V10 := by
    rw [Finset.disjoint_left]; intro S h1 h2
    exact (Finset.mem_filter.mp h2).2.1 (Finset.mem_filter.mp h1).2.1
  have hd2 : Disjoint (V00 ∪ V10) V01 := by
    rw [Finset.disjoint_left]; intro S h1 h2
    rcases Finset.mem_union.mp h1 with h | h
    · exact (Finset.mem_filter.mp h2).2.2 (Finset.mem_filter.mp h).2.2
    · exact (Finset.mem_filter.mp h2).2.2 (Finset.mem_filter.mp h).2.2
  have hd3 : Disjoint ((V00 ∪ V10) ∪ V01) V11 := by
    rw [Finset.disjoint_left]; intro S h1 h2
    rcases Finset.mem_union.mp h1 with h | h
    · rcases Finset.mem_union.mp h with ha | hb
      · exact (Finset.mem_filter.mp h2).2.1 (Finset.mem_filter.mp ha).2.1
      · exact (Finset.mem_filter.mp h2).2.2 (Finset.mem_filter.mp hb).2.2
    · exact (Finset.mem_filter.mp h2).2.1 (Finset.mem_filter.mp h).2.1
  change ∑ S ∈ V, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) = _
  rw [hpart, Finset.sum_union hd3, Finset.sum_union hd2, Finset.sum_union hd1]
  have hs00 : ∑ S ∈ V00, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
      (V00.card : ℝ) * condWitnessSq 0 0 (8 - (k : ℝ)) := by
    have hc : ∀ S ∈ V00, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
        condWitnessSq 0 0 (8 - (k : ℝ)) := by
      intro S hS
      rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
      rw [lemma2_cond_witness_sq, bgCount_eq_of_validS hV]
      have hi1 : indNotInS S 1 = 0 := by unfold indNotInS; simp [h1S]
      have hi2 : indNotInS S 2 = 0 := by unfold indNotInS; simp [h2S]
      rw [hi1, hi2]; congr 1; ring
    rw [Finset.sum_congr rfl hc, Finset.sum_const, nsmul_eq_mul]
  have hs10 : ∑ S ∈ V10, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
      (V10.card : ℝ) * condWitnessSq 1 0 (7 - (k : ℝ)) := by
    have hc : ∀ S ∈ V10, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
        condWitnessSq 1 0 (7 - (k : ℝ)) := by
      intro S hS
      rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
      rw [lemma2_cond_witness_sq, bgCount_eq_of_validS hV]
      have hi1 : indNotInS S 1 = 1 := by unfold indNotInS; simp [h1S]
      have hi2 : indNotInS S 2 = 0 := by unfold indNotInS; simp [h2S]
      rw [hi1, hi2]; congr 1; ring
    rw [Finset.sum_congr rfl hc, Finset.sum_const, nsmul_eq_mul]
  have hs01 : ∑ S ∈ V01, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
      (V01.card : ℝ) * condWitnessSq 0 1 (7 - (k : ℝ)) := by
    have hc : ∀ S ∈ V01, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
        condWitnessSq 0 1 (7 - (k : ℝ)) := by
      intro S hS
      rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
      rw [lemma2_cond_witness_sq, bgCount_eq_of_validS hV]
      have hi1 : indNotInS S 1 = 0 := by unfold indNotInS; simp [h1S]
      have hi2 : indNotInS S 2 = 1 := by unfold indNotInS; simp [h2S]
      rw [hi1, hi2]; congr 1; ring
    rw [Finset.sum_congr rfl hc, Finset.sum_const, nsmul_eq_mul]
  have hs11 : ∑ S ∈ V11, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
      (V11.card : ℝ) * condWitnessSq 1 1 (6 - (k : ℝ)) := by
    have hc : ∀ S ∈ V11, expectCondS (piCheb 8 2) S (fun γ C => (witnessPF γ C) ^ 2) =
        condWitnessSq 1 1 (6 - (k : ℝ)) := by
      intro S hS
      rcases Finset.mem_filter.mp hS with ⟨hV, h1S, h2S⟩
      rw [lemma2_cond_witness_sq, bgCount_eq_of_validS hV]
      have hi1 : indNotInS S 1 = 1 := by unfold indNotInS; simp [h1S]
      have hi2 : indNotInS S 2 = 1 := by unfold indNotInS; simp [h2S]
      rw [hi1, hi2]; congr 1; ring
    rw [Finset.sum_congr rfl hc, Finset.sum_const, nsmul_eq_mul]
  obtain ⟨hc00, hc10, hc01, hc11⟩ := card_validS_cases k hk
  rw [hs00, hs10, hs01, hs11, hc00, hc10, hc01, hc11]
  split_ifs <;> simp

/-- **Lemma 3 (Part 1 — Exact Per-`k` Expectations Under `D_k(π_{8,2})`):**
Every true distribution `D_k(π_{8,2})` (`k = 1..6`) gives an exact strictly positive value for
`𝔼_{D_k(π_{8,2})}[p^2]`, matching `COUNTEREXAMPLE.md` bit-for-bit. -/
theorem lemma3_expectDk_values :
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) 1 (fun x => (witnessP x) ^ 2) = 1555194 / 2401 ∧
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) 2 (fun x => (witnessP x) ^ 2) = 15197516 / 16807 ∧
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) 3 (fun x => (witnessP x) ^ 2) = 45834710 / 50421 ∧
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) 4 (fun x => (witnessP x) ^ 2) = 13017800 / 16807 ∧
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) 5 (fun x => (witnessP x) ^ 2) = 1397314 / 2401 ∧
    expectDk (by omega : 1 ≤ 8) (piCheb 8 2) 6 (fun x => (witnessP x) ^ 2) = 392396 / 1029 := by
  have hc7 : Nat.choose 7 0 = 1 ∧ Nat.choose 7 1 = 7 ∧ Nat.choose 7 2 = 21 ∧
      Nat.choose 7 3 = 35 ∧ Nat.choose 7 4 = 35 ∧ Nat.choose 7 5 = 21 := by decide
  have hc5 : Nat.choose 5 0 = 1 ∧ Nat.choose 5 1 = 5 ∧ Nat.choose 5 2 = 10 ∧
      Nat.choose 5 3 = 10 ∧ Nat.choose 5 4 = 5 ∧ Nat.choose 5 5 = 1 := by decide
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [expectDk_witnessP_sq_formula 1 (by omega)]
    simp only [condWitnessSq, M02, M12, M22, M23, M33, M03, M13, M00, M01, M11, hc7, hc5]
    norm_num
  · rw [expectDk_witnessP_sq_formula 2 (by omega)]
    simp only [condWitnessSq, M02, M12, M22, M23, M33, M03, M13, M00, M01, M11, hc7, hc5]
    norm_num
  · rw [expectDk_witnessP_sq_formula 3 (by omega)]
    simp only [condWitnessSq, M02, M12, M22, M23, M33, M03, M13, M00, M01, M11, hc7, hc5]
    norm_num
  · rw [expectDk_witnessP_sq_formula 4 (by omega)]
    simp only [condWitnessSq, M02, M12, M22, M23, M33, M03, M13, M00, M01, M11, hc7, hc5]
    norm_num
  · rw [expectDk_witnessP_sq_formula 5 (by omega)]
    simp only [condWitnessSq, M02, M12, M22, M23, M33, M03, M13, M00, M01, M11, hc7, hc5]
    norm_num
  · rw [expectDk_witnessP_sq_formula 6 (by omega)]
    simp only [condWitnessSq, M02, M12, M22, M23, M33, M03, M13, M00, M01, M11, hc7, hc5]
    norm_num

/-- **Lemma 3 (Part 2 — Exact Negative Lagrange Pseudoexpectation):**
At `t = 2, n = 8, d = 4`, `𝔼_{μ(π_{8,2})}[p^2] = -29488 / 7203 < 0`. -/
theorem concrete_refutation_t2_n8 :
    witnessP ∈ BlockDegLe 8 2 ∧
    expectMu (by omega : 1 ≤ 8) (2 * 2) (piCheb 8 2) (fun x => (witnessP x) ^ 2) = -29488 / 7203 ∧
    expectMu (by omega : 1 ≤ 8) (2 * 2) (piCheb 8 2) (fun x => (witnessP x) ^ 2) < 0 := by
  obtain ⟨hd1, hd2, hd3, hd4, hd5, hd6⟩ := lemma3_expectDk_values
  have hIcc : Finset.Icc 1 (2 * 2 + 2) = {1, 2, 3, 4, 5, 6} := by decide
  have hc6 : Nat.choose 6 1 = 6 ∧ Nat.choose 6 2 = 15 ∧ Nat.choose 6 3 = 20 ∧
      Nat.choose 6 4 = 15 ∧ Nat.choose 6 5 = 6 ∧ Nat.choose 6 6 = 1 := by decide
  have heq : expectMu (by omega : 1 ≤ 8) (2 * 2) (piCheb 8 2) (fun x => (witnessP x) ^ 2) =
      -29488 / 7203 := by
    unfold expectMu
    rw [hIcc]
    simp only [Finset.sum_insert, Finset.mem_insert, Finset.mem_singleton, Finset.sum_singleton,
      Nat.reduceEqDiff, or_self, not_false_eq_true, hd1, hd2, hd3, hd4, hd5, hd6,
      lagrangeWeight, Nat.reduceMul, Nat.reduceAdd, hc6]
    norm_num
  exact ⟨witnessP_mem_blockDegLe, heq, by rw [heq]; norm_num⟩

/-- **Exact Negation of `ConjectureStatement` (`proof-complexity-cpls-cheb-psd-r1`):**
Disproves the conjecture verbatim at `(t, n) = (2, 8)` (`n = t^2 + 4 = 8`). -/
theorem not_conjecture_proof_complexity_cpls_cheb_psd_r1 : ¬ ConjectureStatement := by
  intro hconj
  have hnn : (0 : ℝ) ≤ -29488 / 7203 := by
    rw [← concrete_refutation_t2_n8.2.1]
    exact hconj 2 8 (by omega) (by omega) witnessP concrete_refutation_t2_n8.1
  norm_num at hnn

end ProofComplexityCplsChebPsdR1
