import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Int.ModEq
import Mathlib.Tactic

/-!
# Disproof of Gajardo–Moreira (2010): Time-Symmetric 1D Cellular Automata Are Strictly Inside `ker(h_-)` and Not Closed Under Composition

Formalization of `targets/gajardo-moreira-1012.1332-time-symmetric-ca/PROOF.md`, refuting both
**Question Q3** and **Question Q4** of Anahí Gajardo & Andrés Moreira (*Proc. JAC 2010*, pp. 180–190;
`arXiv:1012.1332v1`, §5 `ts.tex:95–97` & §6 `conclusiones.tex:15–20`).

## Main Theorem (`theorem_gajardo_moreira_disproof`)

On alphabet `A = Bool × Bool × Bool` (`|A| = 8`) and full shift `Config = ℤ → A` with left shift
`σ(c)_i = c_{i+1}`, define the radius-1 1D reversible cellular automata:
- `P₁(x, y, z)_i = (x_{i-1}, y_{i+1}, z_i)`
- `P₂(x, y, z)_i = (x_{i-1}, y_i, z_{i+1})`
and their composition `F = P₁ ∘ P₂`, i.e., `F(x, y, z)_i = (x_{i-2}, y_{i+1}, z_{i+1})`.

We prove:
1. **Time-symmetry of `P₁` and `P₂`:** Both are radius-1 1D RCAs factoring as compositions of two
   radius-1 1D CA involutions (`P₁ = G₁ ∘ H₁`, `P₂ = G₂ ∘ H₂`, with `H₁ ∘ P₁ ∘ H₁ = P₁⁻¹`,
   `H₂ ∘ P₂ ∘ H₂ = P₂⁻¹`).
2. **Membership in `ker(h_-)`:** `F = G₁ ∘ H₁ ∘ G₂ ∘ H₂` is a product of four 1D CA involutions,
   so every homomorphism `h : (Config ≃ Config) →* G` into a group with no elements of order 2
   (in particular Kari's `h_- : Aut(A^ℤ) → (ℚ>0, ·)`) maps `F` to `1`.
3. **Failure of weak time-symmetry (refutes Q3 & Q4):** There is **no** shift-commuting bijection
   `H : Config ≃ Config` (continuous or not, involutive or not) satisfying `H ∘ F ∘ H⁻¹ = F⁻¹`,
   because `Fix(σ² ∘ F)` is infinite (injects `ℕ`) while `Fix(σ⁻² ∘ F)` has exact cardinality `64`.
4. **Periodic-space strengthening:** For every `m ≥ 1`, `|Fix(σ² ∘ F) ∩ Fix(σ^{3m})| = 2^(3m + 6) > 64`,
   so no shift-commuting bijection conjugates `F` to `F⁻¹` even restricted to `Fix(σ^{3m})`.
5. **Abstract time-symmetry:** The reflection involution `R(c)_i = c_{-i}` satisfies
   `R ∘ F ∘ R = F⁻¹` (separating abstract from weak time-symmetry on `|A| = 8`).
-/

namespace OpenMath.GajardoMoreira10121332TimeSymmetricCa

/-- Alphabet `A = {0, 1}^3` (`|A| = 8`) and bi-infinite 1D configuration space `A^ℤ`. -/
abbrev Alpha := Bool × Bool × Bool
abbrev Config := ℤ → Alpha

/-- Left shift `σ(c)_i = c_{i+1}` and right shift `σ⁻¹(c)_i = c_{i-1}`. -/
def shift (c : Config) : Config := fun i => c (i + 1)
def shiftInv (c : Config) : Config := fun i => c (i - 1)

def shiftEquiv : Config ≃ Config where
  toFun := shift
  invFun := shiftInv
  left_inv c := by funext i; simp [shift, shiftInv]
  right_inv c := by funext i; simp [shift, shiftInv]

/-- A map `Φ : Config → Config` is a radius-`r` 1D cellular automaton iff it commutes with `σ`
    and `Φ(c)_i` depends only on the window `{c_{i+d} : |d| ≤ r}`. -/
def IsRadiusCA (r : ℕ) (Φ : Config → Config) : Prop :=
  (∀ c, Φ (shift c) = shift (Φ c)) ∧
  (∀ c₁ c₂ : Config, ∀ i : ℤ,
    (∀ d : ℤ, - (r : ℤ) ≤ d → d ≤ r → c₁ (i + d) = c₂ (i + d)) →
    Φ c₁ i = Φ c₂ i)

/-- Radius-1 1D CA involutions `H₁, G₁, H₂, G₂`. -/
def H₁ (c : Config) : Config := fun i => ((c i).2.1, (c i).1, (c i).2.2)
def G₁ (c : Config) : Config := fun i => ((c (i - 1)).2.1, (c (i + 1)).1, (c i).2.2)
def H₂ (c : Config) : Config := fun i => ((c i).2.2, (c i).2.1, (c i).1)
def G₂ (c : Config) : Config := fun i => ((c (i - 1)).2.2, (c i).2.1, (c (i + 1)).1)

/-- Radius-1 1D RCAs `P₁, P₂` and their inverses. -/
def P₁ (c : Config) : Config := fun i => ((c (i - 1)).1, (c (i + 1)).2.1, (c i).2.2)
def P₁Inv (c : Config) : Config := fun i => ((c (i + 1)).1, (c (i - 1)).2.1, (c i).2.2)
def P₂ (c : Config) : Config := fun i => ((c (i - 1)).1, (c i).2.1, (c (i + 1)).2.2)
def P₂Inv (c : Config) : Config := fun i => ((c (i + 1)).1, (c i).2.1, (c (i - 1)).2.2)

/-- Composition `F = P₁ ∘ P₂` (`F(x,y,z)_i = (x_{i-2}, y_{i+1}, z_{i+1})`) and its inverse `F⁻¹`. -/
def F (c : Config) : Config := fun i => ((c (i - 2)).1, (c (i + 1)).2.1, (c (i + 1)).2.2)
def FInv (c : Config) : Config := fun i => ((c (i + 2)).1, (c (i - 1)).2.1, (c (i - 1)).2.2)

/-- Reflection involution `R(c)_i = c_{-i}` (abstract time-symmetry witness). -/
def R (c : Config) : Config := fun i => c (-i)

/-! ## Part 1: Radius-1 CA, Involution, and Factorization Identities -/

lemma isRadiusCA_H₁ : IsRadiusCA 1 H₁ := by
  refine ⟨fun c => by funext i; rfl, fun c₁ c₂ i h => ?_⟩
  have h0 := h 0 (by omega) (by omega)
  simp only [add_zero] at h0
  simp [H₁, h0]

lemma isRadiusCA_G₁ : IsRadiusCA 1 G₁ := by
  refine ⟨fun c => by funext i; simp [G₁, shift], fun c₁ c₂ i h => ?_⟩
  have hm := h (-1) (by omega) (by omega)
  have h0 := h 0 (by omega) (by omega)
  have hp := h 1 (by omega) (by omega)
  simp only [add_zero, ← sub_eq_add_neg] at hm h0 hp
  simp [G₁, hm, h0, hp]

lemma isRadiusCA_H₂ : IsRadiusCA 1 H₂ := by
  refine ⟨fun c => by funext i; rfl, fun c₁ c₂ i h => ?_⟩
  have h0 := h 0 (by omega) (by omega)
  simp only [add_zero] at h0
  simp [H₂, h0]

lemma isRadiusCA_G₂ : IsRadiusCA 1 G₂ := by
  refine ⟨fun c => by funext i; simp [G₂, shift], fun c₁ c₂ i h => ?_⟩
  have hm := h (-1) (by omega) (by omega)
  have h0 := h 0 (by omega) (by omega)
  have hp := h 1 (by omega) (by omega)
  simp only [add_zero, ← sub_eq_add_neg] at hm h0 hp
  simp [G₂, hm, h0, hp]

lemma isRadiusCA_P₁ : IsRadiusCA 1 P₁ := by
  refine ⟨fun c => by funext i; simp [P₁, shift], fun c₁ c₂ i h => ?_⟩
  have hm := h (-1) (by omega) (by omega)
  have h0 := h 0 (by omega) (by omega)
  have hp := h 1 (by omega) (by omega)
  simp only [add_zero, ← sub_eq_add_neg] at hm h0 hp
  simp [P₁, hm, h0, hp]

lemma isRadiusCA_P₂ : IsRadiusCA 1 P₂ := by
  refine ⟨fun c => by funext i; simp [P₂, shift], fun c₁ c₂ i h => ?_⟩
  have hm := h (-1) (by omega) (by omega)
  have h0 := h 0 (by omega) (by omega)
  have hp := h 1 (by omega) (by omega)
  simp only [add_zero, ← sub_eq_add_neg] at hm h0 hp
  simp [P₂, hm, h0, hp]

lemma isRadiusCA_F : IsRadiusCA 2 F := by
  refine ⟨fun c => by funext i; simp [F, shift]; congr 1; ring_nf, fun c₁ c₂ i h => ?_⟩
  have hm2 := h (-2) (by omega) (by omega)
  have hp1 := h 1 (by omega) (by omega)
  simp only [← sub_eq_add_neg] at hm2
  simp [F, hm2, hp1]

lemma H₁_invol (c : Config) : H₁ (H₁ c) = c := by funext i; simp [H₁]
lemma G₁_invol (c : Config) : G₁ (G₁ c) = c := by funext i; simp [G₁]
lemma H₂_invol (c : Config) : H₂ (H₂ c) = c := by funext i; simp [H₂]
lemma G₂_invol (c : Config) : G₂ (G₂ c) = c := by funext i; simp [G₂]

lemma P₁_eq_comp (c : Config) : P₁ c = G₁ (H₁ c) := by funext i; simp [P₁, G₁, H₁]
lemma P₂_eq_comp (c : Config) : P₂ c = G₂ (H₂ c) := by funext i; simp [P₂, G₂, H₂]
lemma P₁_left_inv (c : Config) : P₁Inv (P₁ c) = c := by funext i; simp [P₁Inv, P₁]
lemma P₁_right_inv (c : Config) : P₁ (P₁Inv c) = c := by funext i; simp [P₁Inv, P₁]
lemma P₂_left_inv (c : Config) : P₂Inv (P₂ c) = c := by funext i; simp [P₂Inv, P₂]
lemma P₂_right_inv (c : Config) : P₂ (P₂Inv c) = c := by funext i; simp [P₂Inv, P₂]
lemma H₁_conj_P₁ (c : Config) : H₁ (P₁ (H₁ c)) = P₁Inv c := by funext i; simp [H₁, P₁, P₁Inv]
lemma H₂_conj_P₂ (c : Config) : H₂ (P₂ (H₂ c)) = P₂Inv c := by funext i; simp [H₂, P₂, P₂Inv]

lemma F_eq_comp (c : Config) : F c = P₁ (P₂ c) := by
  funext i; simp [F, P₁, P₂]; congr 1; ring_nf

lemma F_left_inv (c : Config) : FInv (F c) = c := by funext i; simp [FInv, F]
lemma F_right_inv (c : Config) : F (FInv c) = c := by funext i; simp [FInv, F]

/-! ## Part 2: `F ∈ ker(h_-)` (Every Homomorphism Trivial on Involutions Maps `F ↦ 1`) -/

def H₁Equiv : Config ≃ Config := ⟨H₁, H₁, H₁_invol, H₁_invol⟩
def G₁Equiv : Config ≃ Config := ⟨G₁, G₁, G₁_invol, G₁_invol⟩
def H₂Equiv : Config ≃ Config := ⟨H₂, H₂, H₂_invol, H₂_invol⟩
def G₂Equiv : Config ≃ Config := ⟨G₂, G₂, G₂_invol, G₂_invol⟩
def P₁Equiv : Config ≃ Config := ⟨P₁, P₁Inv, P₁_left_inv, P₁_right_inv⟩
def P₂Equiv : Config ≃ Config := ⟨P₂, P₂Inv, P₂_left_inv, P₂_right_inv⟩
def FEquiv : Config ≃ Config := ⟨F, FInv, F_left_inv, F_right_inv⟩

lemma FEquiv_eq_mul :
    FEquiv = G₁Equiv * H₁Equiv * G₂Equiv * H₂Equiv := by
  apply Equiv.ext; intro c
  change F c = G₁ (H₁ (G₂ (H₂ c)))
  rw [F_eq_comp, P₁_eq_comp, P₂_eq_comp]

/-- Any group homomorphism `h : (Config ≃ Config) →* M` into a group `M` whose only square root
    of `1` is `1` (such as Kari's `h_- : Aut(A^ℤ) → (ℚ_{>0}, ·)`) satisfies `h(F) = 1`. -/
theorem F_in_ker_of_no_order2 {M : Type*} [Group M]
    (h : Equiv.Perm Config →* M) (hno2 : ∀ x : M, x * x = 1 → x = 1) :
    h FEquiv = 1 := by
  have hinv : ∀ e : Equiv.Perm Config, e * e = 1 → h e = 1 := by
    intro e he
    apply hno2 (h e)
    rw [← map_mul, he, map_one]
  have hG1 : h G₁Equiv = 1 := hinv G₁Equiv (Equiv.ext fun c => G₁_invol c)
  have hH1 : h H₁Equiv = 1 := hinv H₁Equiv (Equiv.ext fun c => H₁_invol c)
  have hG2 : h G₂Equiv = 1 := hinv G₂Equiv (Equiv.ext fun c => G₂_invol c)
  have hH2 : h H₂Equiv = 1 := hinv H₂Equiv (Equiv.ext fun c => H₂_invol c)
  rw [FEquiv_eq_mul, map_mul, map_mul, map_mul, hG1, hH1, hG2, hH2]
  simp

/-! ## Part 3: `F` Is Not Even Weakly Time-Symmetric (Refutes Q3 and Q4) -/

/-- Fixed-point set `Fix(σ² ∘ F)`. -/
def FixPos : Set Config := { c | shift (shift (F c)) = c }

/-- Fixed-point set `Fix(σ⁻² ∘ F)`. -/
def FixNeg : Set Config := { c | shiftInv (shiftInv (F c)) = c }

lemma mem_FixPos_iff (c : Config) :
    c ∈ FixPos ↔ ∀ i : ℤ, (c (i + 3)).2.1 = (c i).2.1 ∧ (c (i + 3)).2.2 = (c i).2.2 := by
  simp only [FixPos, Set.mem_setOf_eq, funext_iff, shift, F]
  constructor
  · intro h i
    have hi := h i
    have hsub : i + 1 + 1 - 2 = i := by omega
    have hadd : i + 1 + 1 + 1 = i + 3 := by omega
    rw [hsub, hadd] at hi
    exact ⟨congrArg (fun t => t.2.1) hi, congrArg (fun t => t.2.2) hi⟩
  · intro h i
    have hsub : i + 1 + 1 - 2 = i := by omega
    have hadd : i + 1 + 1 + 1 = i + 3 := by omega
    rw [hsub, hadd]
    exact Prod.ext rfl (Prod.ext (h i).1 (h i).2)

lemma mem_FixNeg_iff (c : Config) :
    c ∈ FixNeg ↔
      ∀ i : ℤ, (c (i - 4)).1 = (c i).1 ∧ (c (i - 1)).2.1 = (c i).2.1 ∧ (c (i - 1)).2.2 = (c i).2.2 := by
  simp only [FixNeg, Set.mem_setOf_eq, funext_iff, shiftInv, F]
  constructor
  · intro h i
    have hi := h i
    have hsub4 : i - 1 - 1 - 2 = i - 4 := by omega
    have hsub1 : i - 1 - 1 + 1 = i - 1 := by omega
    rw [hsub4, hsub1] at hi
    rw [← hi]
    exact ⟨rfl, rfl, rfl⟩
  · intro h i
    have hsub4 : i - 1 - 1 - 2 = i - 4 := by omega
    have hsub1 : i - 1 - 1 + 1 = i - 1 := by omega
    rw [hsub4, hsub1]
    exact Prod.ext (h i).1 (Prod.ext (h i).2.1 (h i).2.2)

/-- Helper: periodicity modulo `p > 0` on `ℤ` determines a function from its values on `[0, p)`. -/
lemma periodic_eq_emod {α : Type*} {f : ℤ → α} {p : ℕ}
    (hper : ∀ i : ℤ, f (i - (p : ℤ)) = f i) (i : ℤ) :
    f i = f (i % (p : ℤ)) := by
  have hstep : ∀ k : ℤ, f (i % (p : ℤ) + k * (p : ℤ)) = f (i % (p : ℤ)) := by
    intro k
    induction k using Int.induction_on with
    | zero => simp
    | succ n ih =>
      have h1 : f (i % (p : ℤ) + (↑n + 1) * (p : ℤ) - (p : ℤ)) =
          f (i % (p : ℤ) + (↑n + 1) * (p : ℤ)) := hper _
      rw [← h1]
      have harith : i % (p : ℤ) + (↑n + 1) * (p : ℤ) - (p : ℤ) = i % (p : ℤ) + ↑n * (p : ℤ) := by ring
      rw [harith, ih]
    | pred n ih =>
      have h1 : f (i % (p : ℤ) + (-↑n - 1) * (p : ℤ)) =
          f (i % (p : ℤ) + (-↑n) * (p : ℤ)) := by
        have harith : i % (p : ℤ) + (-↑n - 1) * (p : ℤ) =
            i % (p : ℤ) + (-↑n) * (p : ℤ) - (p : ℤ) := by ring
        rw [harith]; exact hper _
      rw [h1, ih]
  have hdiv : i = i % (p : ℤ) + (i / (p : ℤ)) * (p : ℤ) := by
    have := Int.emod_add_mul_ediv i (p : ℤ)
    linarith
  conv_lhs => rw [hdiv]
  exact hstep (i / (p : ℤ))

/-- Explicit bijection `Fix(σ⁻² ∘ F) ≃ (Fin 4 → Bool) × Bool × Bool` (`|Fix(σ⁻² ∘ F)| = 64`). -/
def fixNegEquiv : FixNeg ≃ (Fin 4 → Bool) × Bool × Bool where
  toFun c := (fun j => (c.1 (j.val : ℤ)).1, (c.1 0).2.1, (c.1 0).2.2)
  invFun t :=
    ⟨fun i => (t.1 ⟨(i % 4).toNat, by omega⟩, t.2.1, t.2.2), by
      rw [mem_FixNeg_iff]
      intro i
      have hmod : (i - 4) % 4 = i % 4 := by omega
      refine ⟨?_, rfl, rfl⟩
      simp only [hmod]⟩
  left_inv c := by
    apply Subtype.ext
    funext i
    have hc := (mem_FixNeg_iff c.1).mp c.2
    have hx : (c.1 i).1 = (c.1 (i % 4)).1 :=
      periodic_eq_emod (f := fun j => (c.1 j).1) (p := 4) (fun j => (hc j).1) i
    have hy : (c.1 i).2.1 = (c.1 0).2.1 := by
      have h := periodic_eq_emod (f := fun j => (c.1 j).2.1) (p := 1) (fun j => (hc j).2.1) i
      simpa using h
    have hz : (c.1 i).2.2 = (c.1 0).2.2 := by
      have h := periodic_eq_emod (f := fun j => (c.1 j).2.2) (p := 1) (fun j => (hc j).2.2) i
      simpa using h
    apply Prod.ext
    · dsimp
      have hcast : ((i % 4).toNat : ℤ) = i % 4 := Int.toNat_of_nonneg (by omega)
      rw [hcast, ← hx]
    · exact Prod.ext hy.symm hz.symm
  right_inv t := by
    rcases t with ⟨x, y, z⟩
    apply Prod.ext
    · funext j; dsimp
      have hmod : ((j.val : ℤ) % 4).toNat = j.val := by have := j.isLt; omega
      simp [hmod]
    · rfl

lemma fixNeg_card : Nat.card FixNeg = 64 := by
  rw [Nat.card_congr fixNegEquiv]
  simp [Nat.card_eq_fintype_card]

lemma fixPos_infinite : Infinite FixPos := by
  refine Infinite.of_injective
    (fun n : ℕ => ⟨fun i => (decide (i = (n : ℤ)), false, false),
      (mem_FixPos_iff _).mpr (fun _ => ⟨rfl, rfl⟩)⟩) ?_
  intro m n hEq
  have hfun := congrArg (fun c : FixPos => (c.1 (m : ℤ)).1) hEq
  simp only [decide_true] at hfun
  have := of_decide_eq_true hfun.symm
  omega

/-- **Theorem Part 3 (Refutes Q3 & Q4):** No shift-commuting bijection `H : Config ≃ Config`
    satisfies `H ∘ F ∘ H⁻¹ = F⁻¹`. -/
theorem not_weakly_time_symmetric (H : Config ≃ Config)
    (hshift : ∀ c, H (shift c) = shift (H c)) :
    ¬ (∀ c, H (F (H.symm c)) = FInv c) := by
  intro hconj
  have hF_shift : ∀ c, F (shift c) = shift (F c) := isRadiusCA_F.1
  have hFInv_shift : ∀ c, FInv (shift c) = shift (FInv c) := fun c => by
    have h := congrArg FInv (hF_shift (FInv c))
    rw [F_right_inv, F_left_inv] at h
    exact h.symm
  have hsi_s : ∀ c, shiftInv (shift c) = c := fun c => by funext i; simp [shiftInv, shift]
  have hs_si : ∀ c, shift (shiftInv c) = c := fun c => by funext i; simp [shiftInv, shift]
  have hmap : ∀ c : Config, c ∈ FixPos ↔ H c ∈ FixNeg := by
    intro c
    have hconj' : H (F c) = FInv (H c) := by
      have := hconj (H c); simpa using this
    constructor
    · intro hc
      change shift (shift (F c)) = c at hc
      change shiftInv (shiftInv (F (H c))) = H c
      have h1 : shift (shift (FInv (H c))) = H c := by
        rw [← hconj', ← hshift, ← hshift, hc]
      have h2 : F (shift (shift (FInv (H c)))) = F (H c) := congrArg F h1
      rw [hF_shift, hF_shift, F_right_inv] at h2
      have h3 := congrArg (fun x => shiftInv (shiftInv x)) h2
      rw [hsi_s, hsi_s] at h3
      exact h3.symm
    · intro hHc
      change shiftInv (shiftInv (F (H c))) = H c at hHc
      change shift (shift (F c)) = c
      have h1 : F (H c) = shift (shift (H c)) := by
        have := congrArg (fun x => shift (shift x)) hHc
        rwa [hs_si, hs_si] at this
      have h2 : H c = FInv (shift (shift (H c))) := by
        have := congrArg FInv h1
        rwa [F_left_inv] at this
      rw [hFInv_shift, hFInv_shift, ← hconj', ← hshift, ← hshift] at h2
      exact H.injective h2.symm
  have hEquiv : FixPos ≃ FixNeg :=
    { toFun := fun c => ⟨H c.1, (hmap c.1).mp c.2⟩
      invFun := fun d => ⟨H.symm d.1, (hmap (H.symm d.1)).mpr (by simp [d.2])⟩
      left_inv := fun c => Subtype.ext (H.symm_apply_apply c.1)
      right_inv := fun d => Subtype.ext (H.apply_symm_apply d.1) }
  have hinf : Infinite FixNeg := (Equiv.infinite_iff hEquiv).mp fixPos_infinite
  have hfin : Finite FixNeg := Finite.of_equiv _ fixNegEquiv.symm
  exact not_finite FixNeg

/-! ## Part 4: Periodic Configuration Strengthening (`Fix(σ^{3m})`) -/

def FixPer (p : ℕ) : Set Config := { c | (shift^[p]) c = c }

lemma shift_iter (p : ℕ) (c : Config) (i : ℤ) : (shift^[p]) c i = c (i + (p : ℤ)) := by
  induction p generalizing c i with
  | zero => simp
  | succ p ih =>
    rw [Function.iterate_succ_apply, ih]
    simp only [shift, Nat.cast_add, Nat.cast_one]
    congr 1; ring

lemma mem_FixPer_iff (p : ℕ) (c : Config) :
    c ∈ FixPer p ↔ ∀ i : ℤ, c (i + (p : ℤ)) = c i := by
  simp [FixPer, funext_iff, shift_iter]

/-- Exact bijection `(FixPos ∩ FixPer (3*m)) ≃ (Fin (3*m) → Bool) × (Fin 3 → Bool) × (Fin 3 → Bool)`. -/
def fixPosPerEquiv (m : ℕ) (hm : 1 ≤ m) :
    (FixPos ∩ FixPer (3 * m) : Set Config) ≃
    (Fin (3 * m) → Bool) × (Fin 3 → Bool) × (Fin 3 → Bool) where
  toFun c :=
    (fun j => (c.1 (j.val : ℤ)).1, fun j => (c.1 (j.val : ℤ)).2.1, fun j => (c.1 (j.val : ℤ)).2.2)
  invFun t :=
    ⟨fun i =>
      (t.1 ⟨(i % ((3 * m : ℕ) : ℤ)).toNat, by
          have hpos : (0 : ℤ) < ((3 * m : ℕ) : ℤ) := by omega
          have hlt : i % ((3 * m : ℕ) : ℤ) < ((3 * m : ℕ) : ℤ) := Int.emod_lt_of_pos i hpos
          have hnn : 0 ≤ i % ((3 * m : ℕ) : ℤ) := Int.emod_nonneg i (ne_of_gt hpos)
          omega⟩,
       t.2.1 ⟨(i % 3).toNat, by omega⟩,
       t.2.2 ⟨(i % 3).toNat, by omega⟩),
     by
       refine ⟨(mem_FixPos_iff _).mpr ?_, (mem_FixPer_iff _ _).mpr ?_⟩
       · intro i
         have hmod3 : (i + 3) % 3 = i % 3 := by omega
         simp [hmod3]
       · intro i
         have hmod3m : (i + 3 * (m : ℤ)) % (3 * (m : ℤ)) = i % (3 * (m : ℤ)) :=
           Int.add_emod_right i (3 * (m : ℤ))
         have hmod3 : (i + 3 * (m : ℤ)) % 3 = i % 3 := by
           rw [show (3 : ℤ) * (m : ℤ) = (m : ℤ) * 3 by ring, Int.add_mul_emod_self_right]
         apply Prod.ext
         · exact congrArg t.1 (Fin.ext (by dsimp; rw [hmod3m]))
         · apply Prod.ext
           · exact congrArg t.2.1 (Fin.ext (by dsimp; rw [hmod3]))
           · exact congrArg t.2.2 (Fin.ext (by dsimp; rw [hmod3]))⟩
  left_inv c := by
    apply Subtype.ext; funext i
    have hpos := (mem_FixPos_iff c.1).mp c.2.1
    have hper := (mem_FixPer_iff (3 * m) c.1).mp c.2.2
    have hx : (c.1 i).1 = (c.1 (i % ((3 * m : ℕ) : ℤ))).1 :=
      periodic_eq_emod (f := fun j => (c.1 j).1) (p := 3 * m)
        (fun j => by have := hper (j - ((3 * m : ℕ) : ℤ)); simp only [sub_add_cancel] at this; exact congrArg Prod.fst this.symm) i
    have hy : (c.1 i).2.1 = (c.1 (i % 3)).2.1 :=
      periodic_eq_emod (f := fun j => (c.1 j).2.1) (p := 3)
        (fun j => by have := (hpos (j - 3)).1; simp only [sub_add_cancel] at this; exact this.symm) i
    have hz : (c.1 i).2.2 = (c.1 (i % 3)).2.2 :=
      periodic_eq_emod (f := fun j => (c.1 j).2.2) (p := 3)
        (fun j => by have := (hpos (j - 3)).2; simp only [sub_add_cancel] at this; exact this.symm) i
    have h3m_pos : (0 : ℤ) < ((3 * m : ℕ) : ℤ) := by omega
    apply Prod.ext
    · change (c.1 (((i % ((3 * m : ℕ) : ℤ)).toNat : ℤ))).1 = (c.1 i).1
      have hcast : ((i % ((3 * m : ℕ) : ℤ)).toNat : ℤ) = i % ((3 * m : ℕ) : ℤ) :=
        Int.toNat_of_nonneg (Int.emod_nonneg i (ne_of_gt h3m_pos))
      rw [hcast, ← hx]
    · apply Prod.ext
      · change (c.1 (((i % 3).toNat : ℤ))).2.1 = (c.1 i).2.1
        have hcast : ((i % 3).toNat : ℤ) = i % 3 := Int.toNat_of_nonneg (by omega)
        rw [hcast, ← hy]
      · change (c.1 (((i % 3).toNat : ℤ))).2.2 = (c.1 i).2.2
        have hcast : ((i % 3).toNat : ℤ) = i % 3 := Int.toNat_of_nonneg (by omega)
        rw [hcast, ← hz]
  right_inv t := by
    rcases t with ⟨x, y, z⟩
    apply Prod.ext
    · funext j; dsimp
      have hmod : ((j.val : ℤ) % (3 * (m : ℤ))).toNat = j.val := by
        rw [Int.emod_eq_of_lt (by omega) (by have := j.isLt; omega)]; simp
      congr 1; exact Fin.ext hmod
    · apply Prod.ext
      · funext j; dsimp
        have hmod : ((j.val : ℤ) % 3).toNat = j.val := by have := j.isLt; omega
        congr 1; exact Fin.ext hmod
      · funext j; dsimp
        have hmod : ((j.val : ℤ) % 3).toNat = j.val := by have := j.isLt; omega
        congr 1; exact Fin.ext hmod

theorem periodic_fix_card (m : ℕ) (hm : 1 ≤ m) :
    Nat.card (FixPos ∩ FixPer (3 * m) : Set Config) = 2 ^ (3 * m + 6) ∧
    Nat.card FixNeg = 64 ∧
    64 < 2 ^ (3 * m + 6) := by
  refine ⟨?_, fixNeg_card, ?_⟩
  · rw [Nat.card_congr (fixPosPerEquiv m hm)]
    simp only [Nat.card_eq_fintype_card, Fintype.card_prod, Fintype.card_pi, Fintype.card_bool,
               Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    ring
  · have h9 : 9 ≤ 3 * m + 6 := by omega
    calc 64 < 2 ^ 9 := by norm_num
      _ ≤ 2 ^ (3 * m + 6) := Nat.pow_le_pow_right (by omega) h9

/-! ## Part 5: Abstract Time-Symmetry Witness `R` -/

lemma R_invol (c : Config) : R (R c) = c := by funext i; simp [R]
lemma R_conj_F (c : Config) : R (F (R c)) = FInv c := by
  funext i
  simp only [R, F, FInv]
  have h1 : -(-i - 2) = i + 2 := by omega
  have h2 : -(-i + 1) = i - 1 := by omega
  rw [h1, h2]

/-- **Complete Main Theorem (`targets/gajardo-moreira-1012.1332-time-symmetric-ca/PROOF.md`):**
    Combines Parts 1–5 refuting Gajardo–Moreira (2010) Questions Q3 & Q4 and separating
    abstract from weak time-symmetry on `|A| = 8`. -/
theorem theorem_gajardo_moreira_disproof :
    (IsRadiusCA 1 P₁ ∧ IsRadiusCA 1 P₂ ∧ IsRadiusCA 2 F) ∧
    (IsRadiusCA 1 H₁ ∧ IsRadiusCA 1 G₁ ∧ IsRadiusCA 1 H₂ ∧ IsRadiusCA 1 G₂) ∧
    (∀ c, H₁ (H₁ c) = c ∧ G₁ (G₁ c) = c ∧ H₂ (H₂ c) = c ∧ G₂ (G₂ c) = c) ∧
    (∀ c, P₁ c = G₁ (H₁ c) ∧ P₂ c = G₂ (H₂ c) ∧ F c = P₁ (P₂ c) ∧
          H₁ (P₁ (H₁ c)) = P₁Inv c ∧ H₂ (P₂ (H₂ c)) = P₂Inv c) ∧
    (∀ (M : Type) [Group M] (h : Equiv.Perm Config →* M),
      (∀ x : M, x * x = 1 → x = 1) → h FEquiv = 1) ∧
    (∀ H : Config ≃ Config, (∀ c, H (shift c) = shift (H c)) →
      ¬ (∀ c, H (F (H.symm c)) = FInv c)) ∧
    (∀ m : ℕ, 1 ≤ m → Nat.card (FixPos ∩ FixPer (3 * m) : Set Config) = 2 ^ (3 * m + 6) ∧
      Nat.card FixNeg = 64) ∧
    (∀ c, R (R c) = c ∧ R (F (R c)) = FInv c) :=
  ⟨⟨isRadiusCA_P₁, isRadiusCA_P₂, isRadiusCA_F⟩,
   ⟨isRadiusCA_H₁, isRadiusCA_G₁, isRadiusCA_H₂, isRadiusCA_G₂⟩,
   fun c => ⟨H₁_invol c, G₁_invol c, H₂_invol c, G₂_invol c⟩,
   fun c => ⟨P₁_eq_comp c, P₂_eq_comp c, F_eq_comp c, H₁_conj_P₁ c, H₂_conj_P₂ c⟩,
   fun _ _ h hno2 => F_in_ker_of_no_order2 h hno2,
   not_weakly_time_symmetric,
   fun m hm => ⟨(periodic_fix_card m hm).1, fixNeg_card⟩,
   fun c => ⟨R_invol c, R_conj_F c⟩⟩

end OpenMath.GajardoMoreira10121332TimeSymmetricCa
