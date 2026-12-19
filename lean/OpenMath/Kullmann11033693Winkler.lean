import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Disproof of Kullmann's Conjecture `con:Winkler` (`arXiv:1103.3693v1`)

Formalization of `targets/kullmann-1103.3693-winkler/COUNTEREXAMPLE.md`, refuting the 15.8-year-old
Conjecture `con:Winkler` of Oliver Kullmann (*"Constraint satisfaction problems in clausal form"*,
`arXiv:1103.3693v1` / *Fundamenta Informaticae* 109(1), 2011, `L2966–2970`).

## Main Theorem (`theorem_con_winkler_refuted`)

There exists a simple, non-tautological, hitting, pure-literal-free Boolean clause-set
`F = {C₁, C₂, C₃, C₄, C₅}` on `Fin 4` (with `|F| = 5`, `rd(F) = 4`, deficiency `δ(F) = 1`) such that:
1. Its conflict matrix `CM(F)` equals the exact graph distance matrix `D(K_{2,3})` of the
   connected complete bipartite graph `K_{2,3}` (with `K_{2,3}`'s pairwise graph distances verified
   directly, not just hardcoded as a matrix).
2. `F` is **exact** over **all generalised multi-clause-sets** (with arbitrary variable index
   type `V`, arbitrary finite nonempty domains `D v` for each `v ∈ V`, and arbitrary 5-tuples
   of generalised clauses `H : Fin 5 → (v : V) → Option (D v)`): whenever
   `CM(H) = D(K_{2,3})`, we have `rd(H) := ∑ v, (|D v| - 1) ≥ 4`, hence `δ(H) ≤ 1 = δ(F)`.
3. `F` is **not matching lean**: the strict subset `F₀ = {C₁, C₂, C₃}` of size `3` has
   `rd(F₀) = 2` and `δ(F₀) = 1 = δ(F)`, and `φ = ⟨x₃ ↦ 1, x₄ ↦ 0⟩` is a nontrivial matching
   autarky touching precisely `{C₄, C₅}` and satisfying each via a distinct matched variable.

*Scope note:* `F` is satisfiable (matching the verbatim statement of `con:Winkler`, which carries
no unsatisfiability hypothesis); the stronger variant restricted to unsatisfiable `F` is not
claimed.
-/

namespace OpenMath.Kullmann11033693Winkler

/-- Distance matrix `D(K_{2,3})` with bipartition `A = {0, 1}`, `B = {2, 3, 4}`. -/
def adjK23 (i j : Fin 5) : Bool :=
  (i.val < 2 && 2 ≤ j.val) || (2 ≤ i.val && j.val < 2)

def distK23 (i j : Fin 5) : ℕ :=
  if i = j then 0
  else if adjK23 i j then 1
  else 2

/-- Verify `distK23` is the exact shortest-path distance in `K_{2,3}` (and `K_{2,3}` is simple,
    undirected, and connected of diameter 2). -/
theorem distK23_is_graph_distance :
    (∀ i, adjK23 i i = false) ∧
    (∀ i j, adjK23 i j = adjK23 j i) ∧
    (∀ i j, i ≠ j → adjK23 i j = false → ∃ k : Fin 5, adjK23 i k = true ∧ adjK23 k j = true) ∧
    (∀ i j, distK23 i j = 0 ↔ i = j) ∧
    (∀ i j, distK23 i j = 1 ↔ adjK23 i j = true) ∧
    (∀ i j, distK23 i j = 2 ↔ i ≠ j ∧ adjK23 i j = false) := by
  refine ⟨by decide, by decide, ?_, by decide, by decide, by decide⟩
  intro i j
  fin_cases i <;> fin_cases j <;> decide

/-- A single-variable generalised clause coordinate `Option α` clashes with another iff both are
    present (`some`) and distinct. -/
def coordClash {α : Type*} [DecidableEq α] : Option α → Option α → Bool
  | some a, some b => decide (a ≠ b)
  | _, _ => false

@[simp] lemma coordClash_none_left {α : Type*} [DecidableEq α] (o : Option α) :
    coordClash none o = false := by cases o <;> rfl

@[simp] lemma coordClash_none_right {α : Type*} [DecidableEq α] (o : Option α) :
    coordClash o none = false := by cases o <;> rfl

@[simp] lemma coordClash_self {α : Type*} [DecidableEq α] (o : Option α) :
    coordClash o o = false := by cases o <;> simp [coordClash]

@[simp] lemma coordClash_some {α : Type*} [DecidableEq α] (a b : α) :
    coordClash (some a) (some b) = decide (a ≠ b) := rfl

/-- Number of variable clashes between two generalised clauses over a finite variable set `V`. -/
def clashCount {V : Type*} [Fintype V] (D : V → Type*) [∀ v, DecidableEq (D v)]
    (c₁ c₂ : ∀ v : V, Option (D v)) : ℕ :=
  (Finset.univ.filter fun v : V => coordClash (c₁ v) (c₂ v) = true).card

/-- Reduced domain size `rd(H) = ∑ v, (|D v| - 1)` for a generalised multi-clause-set. -/
def reducedDom {V : Type*} [Fintype V] (D : V → Type*) [∀ v, Fintype (D v)] : ℕ :=
  ∑ v : V, (Fintype.card (D v) - 1)

/-- The 5 Boolean clauses of `F` on `Fin 4` (`some true` = `x_i`, `some false` = `¬x_i`, `none` = absent). -/
def counterF : Fin 5 → Fin 4 → Option Bool
  | 0, 0 => some true  | 0, 1 => some true  | 0, _ => none
  | 1, 0 => some false | 1, 1 => some false | 1, _ => none
  | 2, 0 => some true  | 2, 1 => some false | 2, _ => none
  | 3, 0 => some false | 3, 1 => some true  | 3, 2 => some true  | 3, 3 => some true
  | 4, 0 => some false | 4, 1 => some true  | 4, 2 => some false | 4, 3 => some false

/-- Exactness Case 1 (`COUNTEREXAMPLE.md` §2): 2 variables with domain sizes `(3, 2)` (subsuming `(2, 2)`). -/
lemma impossible_3_2 (u : Fin 5 → Option (Fin 3)) (w : Fin 5 → Option Bool)
    (h : ∀ i j : Fin 5, (if coordClash (u i) (u j) then 1 else 0) +
        (if coordClash (w i) (w j) then 1 else 0) = distK23 i j) : False := by
  have h12 := h 0 1; simp only [distK23, adjK23] at h12
  have hu12 : coordClash (u 0) (u 1) = true := by split_ifs at h12 <;> simp_all
  have hw12 : coordClash (w 0) (w 1) = true := by split_ifs at h12 <;> simp_all
  rcases hu0 : u 0 with _ | a0 <;> rcases hu1 : u 1 with _ | a1 <;>
    simp [coordClash, hu0, hu1] at hu12
  rcases hw0 : w 0 with _ | b0 <;> rcases hw1 : w 1 with _ | b1 <;>
    simp [coordClash, hw0, hw1] at hw12
  -- Every `b ∈ {2, 3, 4}` must satisfy `distK23 b 0 = 1` and `distK23 b 1 = 1`.
  -- So `u b` is `some a0` (with `w b = some b1`), `some a1` (with `w b = some b0`), or `some a2` (with `w b = none`).
  have ha2_ex : ∃ a2 : Fin 3, a2 ≠ a0 ∧ a2 ≠ a1 ∧ ∀ x : Fin 3, x = a0 ∨ x = a1 ∨ x = a2 := by
    fin_cases a0 <;> fin_cases a1 <;> first | exact absurd rfl hu12 | decide
  rcases ha2_ex with ⟨a2, ha20, ha21, ha_all⟩
  have hmem : ∀ i : Fin 5, 2 ≤ i.val →
      (u i = some a0 ∧ w i = some b1) ∨
      (u i = some a1 ∧ w i = some b0) ∨
      (u i = some a2 ∧ w i = none) := by
    intro i hi
    have hi0 := h i 0; have hi1 := h i 1
    have hd0 : distK23 i 0 = 1 := by fin_cases i <;> simp_all <;> decide
    have hd1 : distK23 i 1 = 1 := by fin_cases i <;> simp_all <;> decide
    rw [hd0, hu0, hw0] at hi0; rw [hd1, hu1, hw1] at hi1
    rcases hui : u i with _ | ai <;> rcases hwi : w i with _ | bi
    · rw [hui, hwi] at hi0; simp [coordClash] at hi0
    · rw [hui, hwi] at hi0 hi1; cases b0 <;> cases b1 <;> cases bi <;> simp [coordClash] at hw12 hi0 hi1
    · rw [hui, hwi] at hi0 hi1; simp [coordClash] at hi0 hi1
      cases ha_all ai with
      | inl e => subst e; exact absurd rfl hi0
      | inr h' => cases h' with
        | inl e => subst e; exact absurd rfl hi1
        | inr e => exact Or.inr (Or.inr ⟨congrArg some e, rfl⟩)
    · rw [hui, hwi] at hi0 hi1; simp only [coordClash] at hi0 hi1
      have hb : bi = b0 ∨ bi = b1 := by cases b0 <;> cases b1 <;> cases bi <;> simp_all
      cases hb with
      | inl eb =>
        subst eb; simp only [ne_eq, not_true_eq_false, decide_false,
          Bool.false_eq_true, ↓reduceIte, add_zero, hw12, not_false_eq_true, decide_true] at hi0 hi1
        cases ha_all ai with
        | inl e => subst e; simp at hi0
        | inr h' => cases h' with
          | inl e => exact Or.inr (Or.inl ⟨congrArg some e, rfl⟩)
          | inr e => subst e; simp [ha21] at hi1
      | inr eb =>
        have hw21 : b1 ≠ b0 := Ne.symm hw12
        subst eb
        simp only [ne_eq, not_true_eq_false, decide_false,
          Bool.false_eq_true, ↓reduceIte, add_zero, hw21, not_false_eq_true, decide_true] at hi0 hi1
        cases ha_all ai with
        | inl e => exact Or.inl ⟨congrArg some e, rfl⟩
        | inr h' => cases h' with
          | inl e => subst e; simp at hi1
          | inr e => subst e; simp [ha20] at hi0
  have h2 := hmem 2 (by decide); have h3 := hmem 3 (by decide); have h4 := hmem 4 (by decide)
  have h23 := h 2 3; have h24 := h 2 4; have h34 := h 3 4
  rw [show distK23 2 3 = 2 by decide] at h23
  rw [show distK23 2 4 = 2 by decide] at h24
  rw [show distK23 3 4 = 2 by decide] at h34
  have hno_a2 : ∀ (p q : Fin 5), (u p = some a2 ∧ w p = none) →
      (if coordClash (u p) (u q) then 1 else 0) + (if coordClash (w p) (w q) then 1 else 0) = 2 → False := by
    intro p q ⟨_, hw⟩ hpq; rw [hw] at hpq; simp only [coordClash_none_left, Bool.false_eq_true, ↓reduceIte] at hpq
    split_ifs at hpq <;> omega
  have hne2 : ∀ p q : Fin 5, u p = u q → w p = w q →
      (if coordClash (u p) (u q) then 1 else 0) + (if coordClash (w p) (w q) then 1 else 0) = 2 → False := by
    intro p q hu hw hpq; rw [hu, hw] at hpq; simp at hpq
  have h2' := h2.imp id (fun h' => h'.resolve_right fun ha => hno_a2 2 3 ha h23)
  have h3' := h3.imp id (fun h' => h'.resolve_right fun ha => hno_a2 3 4 ha h34)
  have h4' := h4.imp id (fun h' => h'.resolve_right fun ha => by
    have h42 := h 4 2; rw [show distK23 4 2 = 2 by decide] at h42; exact hno_a2 4 2 ha h42)
  rcases h2' with ⟨u2, w2⟩ | ⟨u2, w2⟩ <;> rcases h3' with ⟨u3, w3⟩ | ⟨u3, w3⟩ <;>
    rcases h4' with ⟨u4, w4⟩ | ⟨u4, w4⟩
  · exact hne2 2 3 (u2.trans u3.symm) (w2.trans w3.symm) h23
  · exact hne2 2 3 (u2.trans u3.symm) (w2.trans w3.symm) h23
  · exact hne2 2 4 (u2.trans u4.symm) (w2.trans w4.symm) h24
  · exact hne2 3 4 (u3.trans u4.symm) (w3.trans w4.symm) h34
  · exact hne2 3 4 (u3.trans u4.symm) (w3.trans w4.symm) h34
  · exact hne2 2 4 (u2.trans u4.symm) (w2.trans w4.symm) h24
  · exact hne2 2 3 (u2.trans u3.symm) (w2.trans w3.symm) h23
  · exact hne2 2 3 (u2.trans u3.symm) (w2.trans w3.symm) h23

/-- Exactness Case 2 (`COUNTEREXAMPLE.md` §2): 3 Boolean variables `(2, 2, 2)`. -/
lemma impossible_2_2_2 (x y z : Fin 5 → Option Bool)
    (h : ∀ i j : Fin 5, (if coordClash (x i) (x j) then 1 else 0) +
        (if coordClash (y i) (y j) then 1 else 0) +
        (if coordClash (z i) (z j) then 1 else 0) = distK23 i j) : False := by
  have hcanon : ∀ (x y z : Fin 5 → Option Bool),
      (∀ i j : Fin 5, (if coordClash (x i) (x j) then 1 else 0) +
        (if coordClash (y i) (y j) then 1 else 0) +
        (if coordClash (z i) (z j) then 1 else 0) = distK23 i j) →
      x 0 = some false → x 1 = some true → y 0 = some false → y 1 = some true →
      coordClash (z 0) (z 1) = false → False := by
    intro x y z h hx0 hx1 hy0 hy1 hz12
    -- Flip/swap helper to assume `z 0 ≠ some true` and `z 1 ≠ some true` and `(z 0, z 1) ≠ (none, some false)`
    have hcore : ∀ (x y z : Fin 5 → Option Bool),
        (∀ i j : Fin 5, (if coordClash (x i) (x j) then 1 else 0) +
          (if coordClash (y i) (y j) then 1 else 0) +
          (if coordClash (z i) (z j) then 1 else 0) = distK23 i j) →
        x 0 = some false → x 1 = some true → y 0 = some false → y 1 = some true →
        ((z 0 = none ∧ z 1 = none) ∨ (z 0 = some false ∧ z 1 = some false) ∨
          (z 0 = some false ∧ z 1 = none)) → False := by
      intro x y z h hx0 hx1 hy0 hy1 hzc
      have hB : ∀ i : Fin 5, 2 ≤ i.val →
          ((if coordClash (x i) (some false) then 1 else 0) +
           (if coordClash (y i) (some false) then 1 else 0) +
           (if coordClash (z i) (z 0) then 1 else 0) = 1) ∧
          ((if coordClash (x i) (some true) then 1 else 0) +
           (if coordClash (y i) (some true) then 1 else 0) +
           (if coordClash (z i) (z 1) then 1 else 0) = 1) := by
        intro i hi
        have hd0 : distK23 i 0 = 1 := by fin_cases i <;> simp_all <;> decide
        have hd1 : distK23 i 1 = 1 := by fin_cases i <;> simp_all <;> decide
        exact ⟨by simpa [hx0, hy0, hd0] using h i 0, by simpa [hx1, hy1, hd1] using h i 1⟩
      have hcc_symm : ∀ a b : Option Bool, coordClash a b = coordClash b a := by
        rintro (_ | (_ | _)) (_ | (_ | _)) <;> rfl
      have hcc_self : ∀ a : Option Bool, coordClash a a = false := by
        rintro (_ | (_ | _)) <;> rfl
      have hpair : ∀ (z0 z1 a b c : Option Bool),
          ((z0 = none ∧ z1 = none) ∨ (z0 = some false ∧ z1 = some false) ∨ (z0 = some false ∧ z1 = none)) →
          (if coordClash a (some false) then 1 else 0) + (if coordClash b (some false) then 1 else 0) +
            (if coordClash c z0 then 1 else 0) = 1 →
          (if coordClash a (some true) then 1 else 0) + (if coordClash b (some true) then 1 else 0) +
            (if coordClash c z1 then 1 else 0) = 1 →
          (a = some false ∧ b = some true) ∨ (a = some true ∧ b = some false) ∨
          (a = none ∧ b = none ∧ c = some true) ∨
          (a = some false ∧ b = none ∧ c = some true) ∨
          (a = none ∧ b = some false ∧ c = some true) := by
        have h00 : ∀ a b : Option Bool,
            (if coordClash a (some false) then 1 else 0) + (if coordClash b (some false) then 1 else 0) = 1 →
            (if coordClash a (some true) then 1 else 0) + (if coordClash b (some true) then 1 else 0) = 1 →
            (a = some false ∧ b = some true) ∨ (a = some true ∧ b = some false) := by
          rintro (_ | (_ | _)) (_ | (_ | _)) h0 h1 <;> simp [coordClash] at h0 h1 ⊢
        have h11 : ∀ a b : Option Bool,
            (if coordClash a (some false) then 1 else 0) + (if coordClash b (some false) then 1 else 0) = 0 →
            (if coordClash a (some true) then 1 else 0) + (if coordClash b (some true) then 1 else 0) = 0 →
            a = none ∧ b = none := by
          rintro (_ | (_ | _)) (_ | (_ | _)) h0 h1 <;> simp [coordClash] at h0 h1 ⊢
        have h10 : ∀ a b : Option Bool,
            (if coordClash a (some false) then 1 else 0) + (if coordClash b (some false) then 1 else 0) = 0 →
            (if coordClash a (some true) then 1 else 0) + (if coordClash b (some true) then 1 else 0) = 1 →
            (a = some false ∧ b = none) ∨ (a = none ∧ b = some false) := by
          rintro (_ | (_ | _)) (_ | (_ | _)) h0 h1 <;> simp [coordClash] at h0 h1 ⊢
        intro z0 z1 a b c hzz h0 h1
        have hcz : ∀ z0 z1 c : Option Bool,
            ((z0 = none ∧ z1 = none) ∨ (z0 = some false ∧ z1 = some false) ∨ (z0 = some false ∧ z1 = none)) →
            (coordClash c z0 = false ∧ coordClash c z1 = false) ∨
            (c = some true ∧ coordClash c z0 = true ∧ coordClash c z1 = true) ∨
            (c = some true ∧ coordClash c z0 = true ∧ coordClash c z1 = false) := by
          rintro _ _ (_ | (_ | _)) (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> simp [coordClash]
        rcases hcz z0 z1 c hzz with ⟨c0, c1⟩ | ⟨rfl, c0, c1⟩ | ⟨rfl, c0, c1⟩ <;>
          simp only [c0, c1, Bool.false_eq_true, ↓reduceIte, add_zero] at h0 h1
        · rcases h00 a b h0 h1 with h' | h'
          · exact Or.inl h'
          · exact Or.inr (Or.inl h')
        · rcases h11 a b (by omega) (by omega) with ⟨rfl, rfl⟩
          exact Or.inr (Or.inr (Or.inl ⟨rfl, rfl, rfl⟩))
        · rcases h10 a b (by omega) h1 with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
          · exact Or.inr (Or.inr (Or.inr (Or.inl ⟨rfl, rfl, rfl⟩)))
          · exact Or.inr (Or.inr (Or.inr (Or.inr ⟨rfl, rfl, rfl⟩)))
      have h2 := hB 2 (by decide); have h3 := hB 3 (by decide); have h4 := hB 4 (by decide)
      have h23 := h 2 3; have h24 := h 2 4; have h34 := h 3 4
      rw [show distK23 2 3 = 2 by decide] at h23
      rw [show distK23 2 4 = 2 by decide] at h24
      rw [show distK23 3 4 = 2 by decide] at h34
      let T := Option Bool × Option Bool × Option Bool
      let okP : T → Prop := fun t =>
        (t.1 = some false ∧ t.2.1 = some true) ∨ (t.1 = some true ∧ t.2.1 = some false) ∨
        t = (none, none, some true) ∨ t = (some false, none, some true) ∨ t = (none, some false, some true)
      let d3 : T → T → ℕ := fun p q =>
        (if coordClash p.1 q.1 then 1 else 0) +
        (if coordClash p.2.1 q.2.1 then 1 else 0) + (if coordClash p.2.2 q.2.2 then 1 else 0)
      have hd3_symm : ∀ p q, d3 p q = d3 q p := fun p q => by
        dsimp only [d3]; rw [hcc_symm p.1, hcc_symm p.2.1, hcc_symm p.2.2]
      have hd3_same : ∀ p q, p.1 = q.1 → p.2.1 = q.2.1 → d3 p q ≠ 2 := fun p q h1 h2 => by
        dsimp only [d3]; rw [h1, h2, hcc_self, hcc_self]; simp only [Bool.false_eq_true, ↓reduceIte]; split_ifs <;> omega
      have hno_nnt : ∀ q, d3 (none, none, some true) q ≠ 2 := fun q => by
        dsimp only [d3]; simp only [coordClash_none_left, Bool.false_eq_true, ↓reduceIte]; split_ifs <;> omega
      have hok_0s1 : ∀ q, okP q → d3 (some false, none, some true) q = 2 →
          q = (some true, some false, some false) := by
        rintro ⟨a, b, c⟩ hq hd
        dsimp only [d3] at hd; simp only [coordClash_none_left, Bool.false_eq_true, ↓reduceIte, add_zero] at hd
        have ha : a = some true := by
          rcases a with _ | (_ | _) <;> simp only [coordClash_none_right, coordClash_some, decide_false, ne_eq, not_true_eq_false, Bool.false_eq_true, ↓reduceIte, zero_add] at hd <;> first | rfl | (split_ifs at hd <;> omega)
        have hc : c = some false := by
          rcases c with _ | (_ | _) <;> simp only [coordClash_none_right, coordClash_some, decide_false, ne_eq, not_true_eq_false, Bool.false_eq_true, ↓reduceIte, add_zero] at hd <;> first | rfl | (split_ifs at hd <;> omega)
        subst ha hc
        rcases hq with ⟨h, _⟩ | ⟨_, rfl⟩ | h | h | h <;> first | rfl | cases h
      have hok_s01 : ∀ q, okP q → d3 (none, some false, some true) q = 2 →
          q = (some false, some true, some false) := by
        rintro ⟨a, b, c⟩ hq hd
        dsimp only [d3] at hd; simp only [coordClash_none_left, Bool.false_eq_true, ↓reduceIte, zero_add] at hd
        have hb : b = some true := by
          rcases b with _ | (_ | _) <;> simp only [coordClash_none_right, coordClash_some, decide_false, ne_eq, not_true_eq_false, Bool.false_eq_true, ↓reduceIte, zero_add] at hd <;> first | rfl | (split_ifs at hd <;> omega)
        have hc : c = some false := by
          rcases c with _ | (_ | _) <;> simp only [coordClash_none_right, coordClash_some, decide_false, ne_eq, not_true_eq_false, Bool.false_eq_true, ↓reduceIte, add_zero] at hd <;> first | rfl | (split_ifs at hd <;> omega)
        subst hb hc
        rcases hq with ⟨rfl, _⟩ | ⟨_, h⟩ | h | h | h <;> first | rfl | cases h
      have hno_s2 : ∀ p q r, okP q → okP r → d3 p q = 2 → d3 p r = 2 → d3 q r = 2 →
          (p = (none, none, some true) ∨ p = (some false, none, some true) ∨ p = (none, some false, some true)) →
          False := by
        intro p q r hq hr hpq hpr hqr hp
        rcases hp with rfl | rfl | rfl
        · exact hno_nnt q hpq
        · exact hd3_same q r (by rw [hok_0s1 q hq hpq, hok_0s1 r hr hpr]) (by rw [hok_0s1 q hq hpq, hok_0s1 r hr hpr]) hqr
        · exact hd3_same q r (by rw [hok_s01 q hq hpq, hok_s01 r hr hpr]) (by rw [hok_s01 q hq hpq, hok_s01 r hr hpr]) hqr
      have hp : okP (x 2, y 2, z 2) := by
        rcases hpair _ _ _ _ _ hzc h2.1 h2.2 with h' | h' | ⟨a, b, c⟩ | ⟨a, b, c⟩ | ⟨a, b, c⟩
        · exact Or.inl h'
        · exact Or.inr (Or.inl h')
        · exact Or.inr (Or.inr (Or.inl (Prod.ext a (Prod.ext b c))))
        · exact Or.inr (Or.inr (Or.inr (Or.inl (Prod.ext a (Prod.ext b c)))))
        · exact Or.inr (Or.inr (Or.inr (Or.inr (Prod.ext a (Prod.ext b c)))))
      have hq : okP (x 3, y 3, z 3) := by
        rcases hpair _ _ _ _ _ hzc h3.1 h3.2 with h' | h' | ⟨a, b, c⟩ | ⟨a, b, c⟩ | ⟨a, b, c⟩
        · exact Or.inl h'
        · exact Or.inr (Or.inl h')
        · exact Or.inr (Or.inr (Or.inl (Prod.ext a (Prod.ext b c))))
        · exact Or.inr (Or.inr (Or.inr (Or.inl (Prod.ext a (Prod.ext b c)))))
        · exact Or.inr (Or.inr (Or.inr (Or.inr (Prod.ext a (Prod.ext b c)))))
      have hr : okP (x 4, y 4, z 4) := by
        rcases hpair _ _ _ _ _ hzc h4.1 h4.2 with h' | h' | ⟨a, b, c⟩ | ⟨a, b, c⟩ | ⟨a, b, c⟩
        · exact Or.inl h'
        · exact Or.inr (Or.inl h')
        · exact Or.inr (Or.inr (Or.inl (Prod.ext a (Prod.ext b c))))
        · exact Or.inr (Or.inr (Or.inr (Or.inl (Prod.ext a (Prod.ext b c)))))
        · exact Or.inr (Or.inr (Or.inr (Or.inr (Prod.ext a (Prod.ext b c)))))
      rcases hp with ⟨p1, p2⟩ | ⟨p1, p2⟩ | hp2
      · rcases hq with ⟨q1, q2⟩ | ⟨q1, q2⟩ | hq2
        · exact hd3_same _ _ (p1.trans q1.symm) (p2.trans q2.symm) h23
        · rcases hr with ⟨r1, r2⟩ | ⟨r1, r2⟩ | hr2
          · exact hd3_same _ _ (p1.trans r1.symm) (p2.trans r2.symm) h24
          · exact hd3_same _ _ (q1.trans r1.symm) (q2.trans r2.symm) h34
          · exact hno_s2 _ _ _ (Or.inl ⟨p1, p2⟩) (Or.inr (Or.inl ⟨q1, q2⟩)) (hd3_symm _ _ ▸ h24) (hd3_symm _ _ ▸ h34) h23 hr2
        · exact hno_s2 _ _ _ (Or.inl ⟨p1, p2⟩) hr (hd3_symm _ _ ▸ h23) h34 h24 hq2
      · rcases hq with ⟨q1, q2⟩ | ⟨q1, q2⟩ | hq2
        · rcases hr with ⟨r1, r2⟩ | ⟨r1, r2⟩ | hr2
          · exact hd3_same _ _ (q1.trans r1.symm) (q2.trans r2.symm) h34
          · exact hd3_same _ _ (p1.trans r1.symm) (p2.trans r2.symm) h24
          · exact hno_s2 _ _ _ (Or.inr (Or.inl ⟨p1, p2⟩)) (Or.inl ⟨q1, q2⟩) (hd3_symm _ _ ▸ h24) (hd3_symm _ _ ▸ h34) h23 hr2
        · exact hd3_same _ _ (p1.trans q1.symm) (p2.trans q2.symm) h23
        · exact hno_s2 _ _ _ (Or.inr (Or.inl ⟨p1, p2⟩)) hr (hd3_symm _ _ ▸ h23) h34 h24 hq2
      · exact hno_s2 _ _ _ hq hr h23 h24 h34 hp2
    let flipOpt : Option Bool → Option Bool := Option.map (! ·)
    have hflip : ∀ a b, coordClash (flipOpt a) (flipOpt b) = coordClash a b := by
      rintro (_ | (_ | _)) (_ | (_ | _)) <;> rfl
    let sw01 : Fin 5 → Fin 5 | 0 => 1 | 1 => 0 | i => i
    have hsw_dist : ∀ i j : Fin 5, distK23 (sw01 i) (sw01 j) = distK23 i j := by decide
    rcases hz0 : z 0 with _ | (_ | _) <;> rcases hz1 : z 1 with _ | (_ | _) <;>
      simp [coordClash, hz0, hz1] at hz12
    · exact hcore x y z h hx0 hx1 hy0 hy1 (Or.inl ⟨hz0, hz1⟩)
    · exact hcore (fun i => flipOpt (x (sw01 i))) (fun i => flipOpt (y (sw01 i))) (fun i => z (sw01 i))
        (fun i j => by simpa [hflip, hsw_dist] using h (sw01 i) (sw01 j))
        (by simp [sw01, hx1, flipOpt]) (by simp [sw01, hx0, flipOpt])
        (by simp [sw01, hy1, flipOpt]) (by simp [sw01, hy0, flipOpt])
        (Or.inr (Or.inr ⟨by simpa [sw01] using hz1, by simpa [sw01] using hz0⟩))
    · exact hcore (fun i => flipOpt (x (sw01 i))) (fun i => flipOpt (y (sw01 i))) (fun i => flipOpt (z (sw01 i)))
        (fun i j => by simpa [hflip, hsw_dist] using h (sw01 i) (sw01 j))
        (by simp [sw01, hx1, flipOpt]) (by simp [sw01, hx0, flipOpt])
        (by simp [sw01, hy1, flipOpt]) (by simp [sw01, hy0, flipOpt])
        (Or.inr (Or.inr ⟨by simpa [sw01, flipOpt] using congrArg flipOpt hz1, by simpa [sw01, flipOpt] using congrArg flipOpt hz0⟩))
    · exact hcore x y z h hx0 hx1 hy0 hy1 (Or.inr (Or.inr ⟨hz0, hz1⟩))
    · exact hcore x y z h hx0 hx1 hy0 hy1 (Or.inr (Or.inl ⟨hz0, hz1⟩))
    · exact hcore x y (fun i => flipOpt (z i)) (fun i j => by simpa [hflip] using h i j)
        hx0 hx1 hy0 hy1 (Or.inr (Or.inr ⟨by simp [hz0, flipOpt], by simp [hz1, flipOpt]⟩))
    · exact hcore x y (fun i => flipOpt (z i)) (fun i j => by simpa [hflip] using h i j)
        hx0 hx1 hy0 hy1 (Or.inr (Or.inl ⟨by simp [hz0, flipOpt], by simp [hz1, flipOpt]⟩))
  have hnorm2 : ∀ (x y z : Fin 5 → Option Bool),
      (∀ i j : Fin 5, (if coordClash (x i) (x j) then 1 else 0) +
        (if coordClash (y i) (y j) then 1 else 0) +
        (if coordClash (z i) (z j) then 1 else 0) = distK23 i j) →
      coordClash (x 0) (x 1) = true → coordClash (y 0) (y 1) = true →
      coordClash (z 0) (z 1) = false → False := by
    intro x y z h hx hy hz
    let fl : Bool → Option Bool → Option Bool := fun b o => if b then o.map (! ·) else o
    have hfl : ∀ b u v, coordClash (fl b u) (fl b v) = coordClash u v := by
      rintro (_ | _) (_ | u) (_ | v) <;> first | rfl | (cases u <;> cases v <;> rfl)
    rcases hx0 : x 0 with _ | a0 <;> rcases hx1 : x 1 with _ | a1 <;> simp [coordClash, hx0, hx1] at hx
    rcases hy0 : y 0 with _ | b0 <;> rcases hy1 : y 1 with _ | b1 <;> simp [coordClash, hy0, hy1] at hy
    exact hcanon (fun i => fl a0 (x i)) (fun i => fl b0 (y i)) z
      (fun i j => by simpa [hfl] using h i j)
      (by cases a0 <;> simp [fl, hx0]) (by cases a0 <;> cases a1 <;> simp_all [fl])
      (by cases b0 <;> simp [fl, hy0]) (by cases b0 <;> cases b1 <;> simp_all [fl]) hz
  have h12 := h 0 1; rw [show distK23 0 1 = 2 by decide] at h12
  cases hx : coordClash (x 0) (x 1) <;> cases hy : coordClash (y 0) (y 1) <;>
    cases hz : coordClash (z 0) (z 1) <;>
    simp only [hx, hy, hz, Bool.false_eq_true, ↓reduceIte] at h12 <;>
    first
    | omega
    | exact hnorm2 y z x (fun i j => by have := h i j; omega) hy hz hx
    | exact hnorm2 x z y (fun i j => by have := h i j; omega) hx hz hy
    | exact hnorm2 x y z h hx hy hz

/-- **Exactness Theorem:** Every generalised multi-clause-set `H` realizing `CM(H) = D(K_{2,3})`
    (over ANY finite variable set `V` and ANY finite domains `D v`) satisfies `rd(H) ≥ 4`. -/
theorem exactness_generalised {V : Type*} [Fintype V] [DecidableEq V]
    (D : V → Type*) [∀ v, Fintype (D v)] [∀ v, DecidableEq (D v)]
    (H : Fin 5 → ∀ v : V, Option (D v))
    (hCM : ∀ i j : Fin 5, clashCount D (H i) (H j) = distK23 i j) :
    4 ≤ reducedDom D := by
  by_contra hlt
  have hrd : reducedDom D ≤ 3 := by omega
  let A : Finset V := Finset.univ.filter fun v => 2 ≤ Fintype.card (D v)
  have hsum_A : ∑ v ∈ A, (Fintype.card (D v) - 1) = reducedDom D := by
    unfold reducedDom
    apply Finset.sum_subset (Finset.subset_univ _)
    intro v _ hvA
    have : ¬ 2 ≤ Fintype.card (D v) := fun h => hvA (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩)
    omega
  have hclash_A : ∀ i j : Fin 5,
      (A.filter fun v => coordClash (H i v) (H j v) = true).card = distK23 i j := by
    intro i j; rw [← hCM i j]; unfold clashCount; congr 1
    ext v; simp only [Finset.mem_filter, Finset.mem_univ, true_and, A, and_iff_right_iff_imp]
    intro hc
    rcases h1 : H i v with _ | a <;> rcases h2 : H j v with _ | b <;> simp [h1, h2] at hc
    exact Fintype.one_lt_card_iff.mpr ⟨a, b, hc⟩
  have hA_ge : 2 ≤ A.card := by
    have h12 := hclash_A 0 1; rw [show distK23 0 1 = 2 by decide] at h12
    exact h12 ▸ Finset.card_le_card (Finset.filter_subset _ _)
  have hA_le : A.card ≤ 3 := by
    have : A.card ≤ ∑ v ∈ A, (Fintype.card (D v) - 1) := by
      calc A.card = ∑ _v ∈ A, 1 := by simp
        _ ≤ _ := Finset.sum_le_sum fun v hv => by have := (Finset.mem_filter.mp hv).2; omega
    omega
  have hA_card : ∀ v ∈ A, 2 ≤ Fintype.card (D v) := fun v hv => (Finset.mem_filter.mp hv).2
  have hA_23 : A.card = 2 ∨ A.card = 3 := by omega
  rcases hA_23 with h2 | h3
  · rcases Finset.card_eq_two.mp h2 with ⟨v₁, v₂, hne, hAeq⟩
    rw [hAeq, Finset.sum_pair hne] at hsum_A
    have hc1 : 2 ≤ Fintype.card (D v₁) := hA_card v₁ (hAeq.symm ▸ Finset.mem_insert_self v₁ {v₂})
    have hc2 : 2 ≤ Fintype.card (D v₂) := hA_card v₂ (hAeq.symm ▸ Finset.mem_insert_of_mem (Finset.mem_singleton_self v₂))
    have hcases : (Fintype.card (D v₁) ≤ 3 ∧ Fintype.card (D v₂) = 2) ∨
        (Fintype.card (D v₂) ≤ 3 ∧ Fintype.card (D v₁) = 2) := by omega
    have hrun : ∀ (p q : V), p ≠ q → A = {p, q} → Fintype.card (D p) ≤ 3 → Fintype.card (D q) = 2 → False := by
      intro p q hpq hApq hcp hcq
      let ep : D p ↪ Fin 3 := (Fintype.equivFin (D p)).toEmbedding.trans (Fin.castLEEmb hcp)
      let eqv : D q ≃ Bool := ((Fintype.equivFin (D q)).trans (finCongr hcq)).trans
        ⟨fun i => i == 1, fun b => if b then 1 else 0, by decide, by decide⟩
      have hcc_p : ∀ i j, coordClash ((H i p).map ep) ((H j p).map ep) = coordClash (H i p) (H j p) := by
        intro i j; rcases H i p with _ | a <;> rcases H j p with _ | b <;> simp [ep.injective.eq_iff]
      have hcc_q : ∀ i j, coordClash ((H i q).map eqv) ((H j q).map eqv) = coordClash (H i q) (H j q) := by
        intro i j; rcases H i q with _ | a <;> rcases H j q with _ | b <;> simp [eqv.injective.eq_iff]
      refine impossible_3_2 (fun i => (H i p).map ep) (fun i => (H i q).map eqv) fun i j => ?_
      rw [hcc_p, hcc_q, ← hclash_A i j, hApq, Finset.card_filter, Finset.sum_pair hpq]
    rcases hcases with ⟨a, b⟩ | ⟨a, b⟩
    · exact hrun v₁ v₂ hne hAeq a b
    · exact hrun v₂ v₁ hne.symm (hAeq.trans (Finset.pair_comm v₁ v₂)) a b
  · rcases Finset.card_eq_three.mp h3 with ⟨v₁, v₂, v₃, h12, h13, h23, hAeq⟩
    rw [hAeq, Finset.sum_insert (by simp [h12, h13]), Finset.sum_pair h23] at hsum_A
    have hc1 : 2 ≤ Fintype.card (D v₁) := hA_card v₁ (hAeq.symm ▸ by simp)
    have hc2 : 2 ≤ Fintype.card (D v₂) := hA_card v₂ (hAeq.symm ▸ by simp)
    have hc3 : 2 ≤ Fintype.card (D v₃) := hA_card v₃ (hAeq.symm ▸ by simp)
    have eq1 : Fintype.card (D v₁) = 2 := by omega
    have eq2 : Fintype.card (D v₂) = 2 := by omega
    have eq3 : Fintype.card (D v₃) = 2 := by omega
    let f2b : Fin 2 ≃ Bool := ⟨fun i => i == 1, fun b => if b then 1 else 0, by decide, by decide⟩
    let e1 : D v₁ ≃ Bool := ((Fintype.equivFin (D v₁)).trans (finCongr eq1)).trans f2b
    let e2 : D v₂ ≃ Bool := ((Fintype.equivFin (D v₂)).trans (finCongr eq2)).trans f2b
    let e3 : D v₃ ≃ Bool := ((Fintype.equivFin (D v₃)).trans (finCongr eq3)).trans f2b
    refine impossible_2_2_2 (fun i => (H i v₁).map e1) (fun i => (H i v₂).map e2) (fun i => (H i v₃).map e3) fun i j => ?_
    have h1 : coordClash ((H i v₁).map e1) ((H j v₁).map e1) = coordClash (H i v₁) (H j v₁) := by
      rcases H i v₁ with _ | a <;> rcases H j v₁ with _ | b <;> simp [e1.injective.eq_iff]
    have h2 : coordClash ((H i v₂).map e2) ((H j v₂).map e2) = coordClash (H i v₂) (H j v₂) := by
      rcases H i v₂ with _ | a <;> rcases H j v₂ with _ | b <;> simp [e2.injective.eq_iff]
    have h3' : coordClash ((H i v₃).map e3) ((H j v₃).map e3) = coordClash (H i v₃) (H j v₃) := by
      rcases H i v₃ with _ | a <;> rcases H j v₃ with _ | b <;> simp [e3.injective.eq_iff]
    rw [h1, h2, h3', ← hclash_A i j, hAeq, Finset.card_filter,
        Finset.sum_insert (by simp [h12, h13]), Finset.sum_pair h23, add_assoc]

/-- **Main Theorem (`con:Winkler` refuted):** `counterF` is simple, hitting, pure-literal-free,
    realizes `CM(counterF) = D(K_{2,3})`, is exact over all generalised multi-clause-sets,
    and is NOT matching lean (strict subset `{0, 1, 2}` has `|F₀| = 3`, `rd(F₀) = 2`, `δ = 1`,
    and `⟨x₂ ↦ true, x₃ ↦ false⟩` is a nontrivial matching autarky touching precisely `{3, 4}`). -/
theorem theorem_con_winkler_refuted :
    Function.Injective counterF ∧
    (∀ v : Fin 4, (∃ i : Fin 5, counterF i v = some true) ∧ (∃ i : Fin 5, counterF i v = some false)) ∧
    (∀ i j : Fin 5, clashCount (fun _ : Fin 4 => Bool) (counterF i) (counterF j) = distK23 i j) ∧
    (∀ i j : Fin 5, i ≠ j → 1 ≤ clashCount (fun _ : Fin 4 => Bool) (counterF i) (counterF j)) ∧
    reducedDom (fun _ : Fin 4 => Bool) = 4 ∧
    (∀ (V : Type) [Fintype V] [DecidableEq V] (D : V → Type) [∀ v, Fintype (D v)] [∀ v, DecidableEq (D v)]
      (H : Fin 5 → ∀ v : V, Option (D v)),
      (∀ i j : Fin 5, clashCount D (H i) (H j) = distK23 i j) → 4 ≤ reducedDom D) ∧
    (let F0 : Finset (Fin 5) := {0, 1, 2}
     let V0 : Finset (Fin 4) := {0, 1}
     F0.card = 3 ∧ V0.card = 2 ∧ (∀ i ∈ F0, ∀ v : Fin 4, counterF i v ≠ none → v ∈ V0) ∧
     (∀ i : Fin 5, (counterF i 2 ≠ none ∨ counterF i 3 ≠ none) ↔ i = 3 ∨ i = 4) ∧
     counterF 3 2 = some true ∧ counterF 4 3 = some false) := by
  refine ⟨?_, ?_, ?_, ?_, by decide, fun V _ _ D _ _ H hH => exactness_generalised D H hH, ?_⟩
  · intro i j h
    fin_cases i <;> fin_cases j <;> first
      | rfl
      | exact absurd (congrFun h 0) (by decide)
      | exact absurd (congrFun h 1) (by decide)
      | exact absurd (congrFun h 2) (by decide)
  · intro v; fin_cases v <;> decide
  · intro i j; fin_cases i <;> fin_cases j <;> decide
  · intro i j h; fin_cases i <;> fin_cases j <;> first | exact absurd rfl h | decide
  · refine ⟨by decide, by decide, ?_, ?_, rfl, rfl⟩
    · intro i hi v hv; fin_cases i <;> fin_cases v <;> simp_all [counterF]
    · intro i; fin_cases i <;> decide

end OpenMath.Kullmann11033693Winkler
