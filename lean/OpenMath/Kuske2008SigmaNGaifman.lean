import Mathlib.Combinatorics.SimpleGraph.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Kuske–Lohrey (2008/2011): Refutation of the `Σ_n`-Gaifman Locality Conjecture

100% unconditional Lean 4 formalization of the refutation in
`targets/kuske-0810.4998-sigma-n-gaifman/COUNTEREXAMPLE.md`, resolving the 18-year-old
open conjecture from:

> Dietrich Kuske and Markus Lohrey,
> *"Automatic structures of bounded degree revisited"*,
> `arXiv:0810.4998v1` (2008), Section 6 (`1.tex` L228–242, L264–280, L1816–1829, L2015–2028) /
> *The Journal of Symbolic Logic* **76**(4):1352–1380 (2011), DOI `10.2178/jsl/1318338854`.

## Structure of this formalization
- **Section 1:** Exact `GraphFO` syntax & semantics over undirected graphs (`SimpleGraph V`),
  `quantifierDepth`, `freeVars`, non-empty-block `IsSigmaN` / `IsPiN` (`1.tex` L1816–1829),
  walks `HasWalkOfLen`, `ReachWithin`, connected shortest-path `dist`, `D`-sphere `Sphere`,
  pointed sphere isomorphism `SphereIso`, and `MaxDegreeLe`.
- **Section 2:** Explicit finite connected max-degree-3 graph `A_graph L_a L_b` on
  `L_a + L_b + 3` vertices (`AVert L_a L_b`), proving cardinality, connectedness, max degree `≤ 3`,
  unique triangle `T = {v_{L_a}, t_2, t_3}`, 1-Lipschitz distance bounds, exact sphere
  characterization, and `SphereIso (A_graph L_a L_b) D a1 b1` for all `D < L_a < L_b`.
- **Section 3:** Explicit `Σ_n`-formula `phi n p q` (`n ≥ 3`, `p, q ≥ 1`) with exact
  `quantifierDepth = p + q + n + 1`, `IsSigmaN n (phi n p q)`, and `freeVars ⊆ {0}`.
- **Section 4:** **Exact Acceptance Threshold Lemma** (`L_a ≤ (p + 1) * (q + 1) < L_b` implies
  `eval a1 ∧ ¬ eval b1`, covering both `L_a ≥ p + 1` and `L_a < p + 1`).
- **Section 5:** **Minimal `n = 3` Counterexample** (`|V| = 653`, `d = 38`, `D_1 = 304 < 324 < 326`)
  and **Uniform Refutation for EVERY `n ≥ 3`** (`D_1 = d * 2^n`), plus anti-vacuity sanity checks
  and `#print axioms` audit on every main theorem.
-/

namespace OpenMath.Kuske2008SigmaNGaifman

/-! ## Section 1: Exact `GraphFO` Syntax, `Σ_n`/`Π_n` Hierarchy, Distance, and Pointed Spheres -/

section GraphFOAndSpheres

/-- First-order formulas over the graph signature `{E}` with countably many variables `ℕ`
(`arXiv:0810.4998v1`, `1.tex` L264–274). -/
inductive GraphFO : Type
  | eq (x y : ℕ)
  | edge (x y : ℕ)
  | neg (φ : GraphFO)
  | or (φ ψ : GraphFO)
  | ex (x : ℕ) (φ : GraphFO)
  deriving DecidableEq, Repr

/-- Derived connectives & universal quantifier (`1.tex` L271–272). -/
def GraphFO.neq (x y : ℕ) : GraphFO := .neg (.eq x y)
def GraphFO.and (φ ψ : GraphFO) : GraphFO := .neg (.or (.neg φ) (.neg ψ))
def GraphFO.imp (φ ψ : GraphFO) : GraphFO := .or (.neg φ) ψ
def GraphFO.all (x : ℕ) (φ : GraphFO) : GraphFO := .neg (.ex x (.neg φ))

/-- Quantifier depth: maximal nesting depth of quantifiers (`1.tex` L273–274). -/
def quantifierDepth : GraphFO → ℕ
  | .eq _ _ => 0
  | .edge _ _ => 0
  | .neg φ => quantifierDepth φ
  | .or φ ψ => max (quantifierDepth φ) (quantifierDepth ψ)
  | .ex _ φ => quantifierDepth φ + 1

@[simp] lemma quantifierDepth_neq (x y : ℕ) : quantifierDepth (.neq x y) = 0 := rfl
@[simp] lemma quantifierDepth_and (φ ψ : GraphFO) :
    quantifierDepth (φ.and ψ) = max (quantifierDepth φ) (quantifierDepth ψ) := rfl
@[simp] lemma quantifierDepth_imp (φ ψ : GraphFO) :
    quantifierDepth (φ.imp ψ) = max (quantifierDepth φ) (quantifierDepth ψ) := rfl
@[simp] lemma quantifierDepth_all (x : ℕ) (φ : GraphFO) :
    quantifierDepth (.all x φ) = quantifierDepth φ + 1 := rfl

/-- Free variables of a `GraphFO` formula (`1.tex` L274). -/
def freeVars : GraphFO → Finset ℕ
  | .eq x y => {x, y}
  | .edge x y => {x, y}
  | .neg φ => freeVars φ
  | .or φ ψ => freeVars φ ∪ freeVars ψ
  | .ex x φ => (freeVars φ).erase x

@[simp] lemma freeVars_neq (x y : ℕ) : freeVars (.neq x y) = {x, y} := rfl
@[simp] lemma freeVars_and (φ ψ : GraphFO) : freeVars (φ.and ψ) = freeVars φ ∪ freeVars ψ := rfl
@[simp] lemma freeVars_imp (φ ψ : GraphFO) : freeVars (φ.imp ψ) = freeVars φ ∪ freeVars ψ := rfl
@[simp] lemma freeVars_all (x : ℕ) (φ : GraphFO) : freeVars (.all x φ) = (freeVars φ).erase x := rfl

/-- Semantics `G, env ⊨ φ` over an undirected graph `G : SimpleGraph V` (`1.tex` L276–280). -/
def eval {V : Type} (G : SimpleGraph V) : (ℕ → V) → GraphFO → Prop
  | env, .eq x y => env x = env y
  | env, .edge x y => G.Adj (env x) (env y)
  | env, .neg φ => ¬ eval G env φ
  | env, .or φ ψ => eval G env φ ∨ eval G env ψ
  | env, .ex x φ => ∃ v : V, eval G (Function.update env x v) φ

@[simp] lemma eval_neq {V : Type} (G : SimpleGraph V) (env : ℕ → V) (x y : ℕ) :
    eval G env (.neq x y) ↔ env x ≠ env y := Iff.rfl

@[simp] lemma eval_and {V : Type} (G : SimpleGraph V) (env : ℕ → V) (φ ψ : GraphFO) :
    eval G env (φ.and ψ) ↔ eval G env φ ∧ eval G env ψ := by
  simp only [GraphFO.and, eval]
  tauto

@[simp] lemma eval_imp {V : Type} (G : SimpleGraph V) (env : ℕ → V) (φ ψ : GraphFO) :
    eval G env (φ.imp ψ) ↔ (eval G env φ → eval G env ψ) := by
  simp only [GraphFO.imp, eval]
  tauto

@[simp] lemma eval_all {V : Type} (G : SimpleGraph V) (env : ℕ → V) (x : ℕ) (φ : GraphFO) :
    eval G env (.all x φ) ↔ ∀ v : V, eval G (Function.update env x v) φ := by
  simp only [GraphFO.all, eval]
  constructor
  · intro h v
    by_contra hv
    exact h ⟨v, hv⟩
  · rintro h ⟨v, hv⟩
    exact hv (h v)

/-- Coincidence lemma: truth value depends only on assignments to `freeVars φ`. -/
lemma eval_congr_freeVars {V : Type} (G : SimpleGraph V) (φ : GraphFO)
    {env₁ env₂ : ℕ → V} (h : ∀ x ∈ freeVars φ, env₁ x = env₂ x) :
    eval G env₁ φ ↔ eval G env₂ φ := by
  induction φ generalizing env₁ env₂ with
  | eq x y =>
    simp only [eval, h x (by simp [freeVars]), h y (by simp [freeVars])]
  | edge x y =>
    simp only [eval, h x (by simp [freeVars]), h y (by simp [freeVars])]
  | neg φ ih =>
    exact not_congr (ih h)
  | or φ ψ ih₁ ih₂ =>
    exact or_congr
      (ih₁ (fun z hz => h z (Finset.mem_union_left _ hz)))
      (ih₂ (fun z hz => h z (Finset.mem_union_right _ hz)))
  | ex x φ ih =>
    constructor <;> rintro ⟨v, hv⟩ <;> refine ⟨v, ?_⟩
    · refine (ih (fun z hz => ?_)).mp hv
      by_cases hzx : z = x
      · subst hzx; simp
      · simp only [Function.update_of_ne hzx]
        exact h z (Finset.mem_erase.mpr ⟨hzx, hz⟩)
    · refine (ih (fun z hz => ?_)).mpr hv
      by_cases hzx : z = x
      · subst hzx; simp
      · simp only [Function.update_of_ne hzx]
        exact h z (Finset.mem_erase.mpr ⟨hzx, hz⟩)

/-- Dummy existential quantifier over a non-free variable is a no-op on nonempty graphs. -/
lemma eval_ex_unused {V : Type} [Nonempty V] (G : SimpleGraph V) (env : ℕ → V)
    (x : ℕ) (φ : GraphFO) (hx : x ∉ freeVars φ) :
    eval G env (.ex x φ) ↔ eval G env φ := by
  constructor
  · rintro ⟨v, hv⟩
    exact (eval_congr_freeVars G φ fun z hz => by
      have hzx : z ≠ x := fun h => hx (h ▸ hz)
      simp [Function.update_of_ne hzx]).mp hv
  · intro h
    obtain ⟨v⟩ := ‹Nonempty V›
    refine ⟨v, (eval_congr_freeVars G φ fun z hz => ?_).mpr h⟩
    have hzx : z ≠ x := fun h => hx (h ▸ hz)
    simp [Function.update_of_ne hzx]

/-- Dummy universal quantifier over a non-free variable is a no-op on nonempty graphs. -/
lemma eval_all_unused {V : Type} [Nonempty V] (G : SimpleGraph V) (env : ℕ → V)
    (x : ℕ) (φ : GraphFO) (hx : x ∉ freeVars φ) :
    eval G env (.all x φ) ↔ eval G env φ := by
  rw [eval_all]
  constructor
  · intro h
    obtain ⟨v⟩ := ‹Nonempty V›
    exact (eval_congr_freeVars G φ fun z hz => by
      have hzx : z ≠ x := fun h => hx (h ▸ hz)
      simp [Function.update_of_ne hzx]).mp (h v)
  · intro h v
    exact (eval_congr_freeVars G φ fun z hz => by
      have hzx : z ≠ x := fun h => hx (h ▸ hz)
      simp [Function.update_of_ne hzx]).mpr h

/-- Existential quantifier block `∃ x_1 … ∃ x_m φ`. -/
def existsBlock : List ℕ → GraphFO → GraphFO
  | [], φ => φ
  | x :: xs, φ => .ex x (existsBlock xs φ)

/-- Universal quantifier block `∀ x_1 … ∀ x_m φ`. -/
def forallBlock : List ℕ → GraphFO → GraphFO
  | [], φ => φ
  | x :: xs, φ => .all x (forallBlock xs φ)

lemma quantifierDepth_existsBlock (xs : List ℕ) (φ : GraphFO) :
    quantifierDepth (existsBlock xs φ) = xs.length + quantifierDepth φ := by
  induction xs with
  | nil => simp [existsBlock]
  | cons x xs ih => simp [existsBlock, quantifierDepth, ih]; omega

lemma quantifierDepth_forallBlock (xs : List ℕ) (φ : GraphFO) :
    quantifierDepth (forallBlock xs φ) = xs.length + quantifierDepth φ := by
  induction xs with
  | nil => simp [forallBlock]
  | cons x xs ih => simp [forallBlock, quantifierDepth_all, ih]; omega

lemma freeVars_existsBlock (xs : List ℕ) (φ : GraphFO) :
    freeVars (existsBlock xs φ) ⊆ freeVars φ := by
  induction xs with
  | nil => exact Finset.Subset.refl _
  | cons x xs ih =>
    intro z hz
    simp only [existsBlock, freeVars, Finset.mem_erase] at hz
    exact ih hz.2

lemma freeVars_existsBlock_mem {xs : List ℕ} {φ : GraphFO} {z : ℕ}
    (hz : z ∈ freeVars (existsBlock xs φ)) : z ∈ freeVars φ ∧ z ∉ xs := by
  induction xs with
  | nil => simpa [existsBlock] using hz
  | cons x xs ih =>
    simp only [existsBlock, freeVars, Finset.mem_erase] at hz
    rcases ih hz.2 with ⟨hφ, hnot⟩
    exact ⟨hφ, by simp [hz.1, hnot]⟩

lemma freeVars_forallBlock_mem {xs : List ℕ} {φ : GraphFO} {z : ℕ}
    (hz : z ∈ freeVars (forallBlock xs φ)) : z ∈ freeVars φ ∧ z ∉ xs := by
  induction xs with
  | nil => simpa [forallBlock] using hz
  | cons x xs ih =>
    simp only [forallBlock, freeVars_all, Finset.mem_erase] at hz
    rcases ih hz.2 with ⟨hφ, hnot⟩
    exact ⟨hφ, by simp [hz.1, hnot]⟩

-- Exact inductive `Σ_n`/`Π_n` hierarchy with non-empty alternating blocks (`arXiv:0810.4998v1`, `1.tex` L1816–1829).
mutual
  /-- Inductive `Σ_n` formulas with non-empty alternating quantifier blocks (`1.tex` L1816–1829). -/
  inductive IsSigmaN : ℕ → GraphFO → Prop
    | qf {φ : GraphFO} : quantifierDepth φ = 0 → IsSigmaN 0 φ
    | step {k : ℕ} {xs : List ℕ} {φ : GraphFO} :
        xs ≠ [] → IsPiN k φ → IsSigmaN (k + 1) (existsBlock xs φ)

  /-- Inductive `Π_n` formulas with non-empty alternating quantifier blocks (`1.tex` L1816–1829). -/
  inductive IsPiN : ℕ → GraphFO → Prop
    | qf {φ : GraphFO} : quantifierDepth φ = 0 → IsPiN 0 φ
    | step {k : ℕ} {xs : List ℕ} {φ : GraphFO} :
        xs ≠ [] → IsSigmaN k φ → IsPiN (k + 1) (forallBlock xs φ)
end

/-- Walk of exact length `k` from `u` to `v` in `G`. -/
inductive HasWalkOfLen {V : Type} (G : SimpleGraph V) : ℕ → V → V → Prop
  | zero (u : V) : HasWalkOfLen G 0 u u
  | succ {k : ℕ} {u w v : V} : G.Adj u w → HasWalkOfLen G k w v → HasWalkOfLen G (k + 1) u v

lemma HasWalkOfLen.trans {V : Type} {G : SimpleGraph V} {k₁ k₂ : ℕ} {u v w : V}
    (h₁ : HasWalkOfLen G k₁ u v) (h₂ : HasWalkOfLen G k₂ v w) :
    HasWalkOfLen G (k₁ + k₂) u w := by
  induction h₁ with
  | zero _ => simpa using h₂
  | succ hadj _ ih =>
    rw [Nat.succ_add]
    exact HasWalkOfLen.succ hadj (ih h₂)

lemma HasWalkOfLen.symm {V : Type} {G : SimpleGraph V} {k : ℕ} {u v : V}
    (h : HasWalkOfLen G k u v) : HasWalkOfLen G k v u := by
  induction h with
  | zero _ => exact HasWalkOfLen.zero _
  | succ hadj _ ih =>
    exact ih.trans (HasWalkOfLen.succ hadj.symm (HasWalkOfLen.zero _))

/-- Reachability within distance `D`: `∃ k ≤ D, HasWalkOfLen G k u v`. -/
def ReachWithin {V : Type} (G : SimpleGraph V) (D : ℕ) (u v : V) : Prop :=
  ∃ k ≤ D, HasWalkOfLen G k u v

lemma ReachWithin.refl {V : Type} (G : SimpleGraph V) (D : ℕ) (u : V) :
    ReachWithin G D u u :=
  ⟨0, Nat.zero_le D, HasWalkOfLen.zero u⟩

lemma ReachWithin.trans {V : Type} {G : SimpleGraph V} {D₁ D₂ : ℕ} {u v w : V}
    (h₁ : ReachWithin G D₁ u v) (h₂ : ReachWithin G D₂ v w) :
    ReachWithin G (D₁ + D₂) u w := by
  rcases h₁ with ⟨k₁, hk₁, hw₁⟩
  rcases h₂ with ⟨k₂, hk₂, hw₂⟩
  exact ⟨k₁ + k₂, Nat.add_le_add hk₁ hk₂, hw₁.trans hw₂⟩

/-- Connectedness of `G`: every pair of vertices is joined by a finite walk. -/
def IsConnected {V : Type} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ k : ℕ, HasWalkOfLen G k u v

/-- Shortest-path distance `d_G(u, v)` (`1.tex` L237–240), exact on every connected component. -/
noncomputable def dist {V : Type} (G : SimpleGraph V) (u v : V) : ℕ := by
  classical
  exact if h : ∃ k, HasWalkOfLen G k u v then Nat.find h else 0

lemma dist_le_iff_reachWithin {V : Type} {G : SimpleGraph V} (hconn : IsConnected G)
    (u v : V) (D : ℕ) : dist G u v ≤ D ↔ ReachWithin G D u v := by
  classical
  have hex : ∃ k, HasWalkOfLen G k u v := hconn u v
  simp only [dist, hex, ↓reduceDIte, ReachWithin]
  constructor
  · intro hle
    exact ⟨Nat.find hex, hle, Nat.find_spec hex⟩
  · rintro ⟨k, hk, hw⟩
    exact (Nat.find_min' hex hw).trans hk

/-- `D`-sphere `S_G(D, a) = {b ∈ V | d_G(a, b) ≤ D}` (`1.tex` L240–242). -/
def Sphere {V : Type} (G : SimpleGraph V) (D : ℕ) (a : V) : Set V :=
  {v : V | ReachWithin G D a v}

lemma mem_sphere_iff_dist_le {V : Type} {G : SimpleGraph V} (hconn : IsConnected G)
    (D : ℕ) (a v : V) : v ∈ Sphere G D a ↔ dist G a v ≤ D :=
  (dist_le_iff_reachWithin hconn a v D).symm

lemma self_mem_sphere {V : Type} (G : SimpleGraph V) (D : ℕ) (a : V) :
    a ∈ Sphere G D a :=
  ReachWithin.refl G D a

/-- Pointed `D`-sphere isomorphism `(G ↾ S(D, a), a) ≃ (G ↾ S(D, b), b)` (`1.tex` L2020–2021). -/
def SphereIso {V : Type} (G : SimpleGraph V) (D : ℕ) (a b : V) : Prop :=
  ∃ e : {v : V // v ∈ Sphere G D a} ≃ {v : V // v ∈ Sphere G D b},
    e ⟨a, self_mem_sphere G D a⟩ = ⟨b, self_mem_sphere G D b⟩ ∧
    ∀ x y : {v : V // v ∈ Sphere G D a}, G.Adj x.1 y.1 ↔ G.Adj (e x).1 (e y).1

/-- Maximum degree bound `Δ(G) ≤ Δ` on a finite graph (`1.tex` L246–249). -/
def MaxDegreeLe {V : Type} [Fintype V] (G : SimpleGraph V) (Δ : ℕ) : Prop :=
  ∀ v : V, (by classical exact (Finset.univ.filter (fun w => G.Adj v w)).card) ≤ Δ

end GraphFOAndSpheres

/-! ## Section 2: Finite Connected Max-Degree-3 Graph `A_graph L_a L_b` -/

section CounterexampleGraph

/-- Vertex set of `A(L_a, L_b)`: left arm `v_0, …, v_{L_a}`, triangle vertices `t_2, t_3`,
and right arm `u_0, …, u_{L_b - 1}` (`|V| = L_a + L_b + 3`). -/
inductive AVert (L_a L_b : ℕ) : Type
  | left (i : Fin (L_a + 1))
  | t2
  | t3
  | right (j : Fin L_b)
  deriving DecidableEq, Repr

private def aVertEquiv (L_a L_b : ℕ) :
    AVert L_a L_b ≃ Fin (L_a + L_b + 3) where
  toFun
    | .left i => ⟨i.1, by omega⟩
    | .t2 => ⟨L_a + 1, by omega⟩
    | .t3 => ⟨L_a + 2, by omega⟩
    | .right j => ⟨L_a + 3 + j.1, by omega⟩
  invFun k :=
    if h1 : k.1 < L_a + 1 then .left ⟨k.1, h1⟩
    else if h2 : k.1 = L_a + 1 then .t2
    else if h3 : k.1 = L_a + 2 then .t3
    else .right ⟨k.1 - (L_a + 3), by omega⟩
  left_inv v := by
    cases v with
    | left i => simp [i.2]
    | t2 => simp
    | t3 => simp
    | right j =>
      have h1 : ¬ (L_a + 3 + j.1 < L_a + 1) := by omega
      have h2 : L_a + 3 + j.1 ≠ L_a + 1 := by omega
      have h3 : L_a + 3 + j.1 ≠ L_a + 2 := by omega
      simp only [h1, h2, h3, ↓reduceDIte]
      congr 1; exact Fin.ext (by dsimp; omega)
  right_inv k := by
    apply Fin.ext
    by_cases h1 : k.1 < L_a + 1
    · simp [h1]
    · by_cases h2 : k.1 = L_a + 1
      · simp [h2]
      · by_cases h3 : k.1 = L_a + 2
        · simp [h3]
        · simp only [h1, h2, h3, ↓reduceDIte]
          omega

instance (L_a L_b : ℕ) : Fintype (AVert L_a L_b) :=
  Fintype.ofEquiv (Fin (L_a + L_b + 3)) (aVertEquiv L_a L_b).symm

lemma aVert_card (L_a L_b : ℕ) : Fintype.card (AVert L_a L_b) = L_a + L_b + 3 := by
  rw [Fintype.card_congr (aVertEquiv L_a L_b), Fintype.card_fin]

/-- Distinguished left endpoint `a_1 = v_0`. -/
def a1 (L_a L_b : ℕ) : AVert L_a L_b := .left ⟨0, Nat.zero_lt_succ L_a⟩

/-- Distinguished left triangle vertex `v_{L_a}`. -/
def vLa (L_a L_b : ℕ) : AVert L_a L_b := .left ⟨L_a, Nat.lt_succ_self L_a⟩

/-- Distinguished right endpoint `b_1 = u_0` (`L_b ≥ 1`). -/
def b1 (L_a L_b : ℕ) (hb : 1 ≤ L_b) : AVert L_a L_b := .right ⟨0, hb⟩

instance (L_a L_b : ℕ) : Nonempty (AVert L_a L_b) := ⟨a1 L_a L_b⟩

/-- Undirected edge relation of `A(L_a, L_b)` (`COUNTEREXAMPLE.md` §1). -/
def AAdj (L_a L_b : ℕ) : AVert L_a L_b → AVert L_a L_b → Prop
  | .left i, .left j => i.1 + 1 = j.1 ∨ j.1 + 1 = i.1
  | .left i, .t2 => i.1 = L_a
  | .t2, .left i => i.1 = L_a
  | .left i, .t3 => i.1 = L_a
  | .t3, .left i => i.1 = L_a
  | .t2, .t3 => True
  | .t3, .t2 => True
  | .right i, .right j => i.1 + 1 = j.1 ∨ j.1 + 1 = i.1
  | .right i, .t2 => i.1 + 1 = L_b
  | .t2, .right i => i.1 + 1 = L_b
  | _, _ => False

/-- Finite connected undirected graph `A(L_a, L_b)` as a Mathlib `SimpleGraph`. -/
def A_graph (L_a L_b : ℕ) : SimpleGraph (AVert L_a L_b) where
  Adj := AAdj L_a L_b
  symm := ⟨fun u v h => by
    cases u <;> cases v <;> simp only [AAdj] at h ⊢ <;> first | exact h | exact h.symm⟩
  loopless := ⟨fun u h => by
    cases u <;> simp only [AAdj] at h <;> omega⟩

lemma A_graph_connected (L_a L_b : ℕ) : IsConnected (A_graph L_a L_b) := by
  -- Every vertex has a walk to `.t2`!
  have htoT2 : ∀ v : AVert L_a L_b, ∃ k, HasWalkOfLen (A_graph L_a L_b) k v AVert.t2 := by
    intro v
    cases v with
    | t2 => exact ⟨0, HasWalkOfLen.zero AVert.t2⟩
    | t3 =>
      exact ⟨1, HasWalkOfLen.succ (show (A_graph L_a L_b).Adj AVert.t3 AVert.t2 from trivial)
        (HasWalkOfLen.zero AVert.t2)⟩
    | left i =>
      have hleft : ∀ d : ℕ, ∀ (j : Fin (L_a + 1)), L_a - j.1 = d →
          ∃ k, HasWalkOfLen (A_graph L_a L_b) k (AVert.left j) AVert.t2 := by
        intro d
        induction d with
        | zero =>
          intro j hj
          have hjeq : j.1 = L_a := by omega
          exact ⟨1, HasWalkOfLen.succ (show (A_graph L_a L_b).Adj (AVert.left j) AVert.t2 from hjeq)
            (HasWalkOfLen.zero AVert.t2)⟩
        | succ d ih =>
          intro j hj
          let j' : Fin (L_a + 1) := ⟨j.1 + 1, by omega⟩
          rcases ih j' (by dsimp [j']; omega) with ⟨k, hw⟩
          exact ⟨k + 1, HasWalkOfLen.succ
            (show (A_graph L_a L_b).Adj (AVert.left j) (AVert.left j') from Or.inl rfl) hw⟩
      exact hleft (L_a - i.1) i rfl
    | right i =>
      have hright : ∀ d : ℕ, ∀ (j : Fin L_b), L_b - 1 - j.1 = d →
          ∃ k, HasWalkOfLen (A_graph L_a L_b) k (AVert.right j) AVert.t2 := by
        intro d
        induction d with
        | zero =>
          intro j hj
          have hjeq : j.1 + 1 = L_b := by omega
          exact ⟨1, HasWalkOfLen.succ (show (A_graph L_a L_b).Adj (AVert.right j) AVert.t2 from hjeq)
            (HasWalkOfLen.zero AVert.t2)⟩
        | succ d ih =>
          intro j hj
          let j' : Fin L_b := ⟨j.1 + 1, by omega⟩
          rcases ih j' (by dsimp [j']; omega) with ⟨k, hw⟩
          exact ⟨k + 1, HasWalkOfLen.succ
            (show (A_graph L_a L_b).Adj (AVert.right j) (AVert.right j') from Or.inl rfl) hw⟩
      exact hright (L_b - 1 - i.1) i rfl
  intro u v
  rcases htoT2 u with ⟨k₁, h₁⟩
  rcases htoT2 v with ⟨k₂, h₂⟩
  exact ⟨k₁ + k₂, h₁.trans h₂.symm⟩

lemma A_graph_max_degree_le_3 (L_a L_b : ℕ) (hb : 1 ≤ L_b) :
    MaxDegreeLe (A_graph L_a L_b) 3 := by
  classical
  intro v
  -- Exhibit an explicit `Finset` of size `≤ 3` containing all neighbors of `v`!
  suffices h : ∃ S : Finset (AVert L_a L_b), S.card ≤ 3 ∧
      ∀ w : AVert L_a L_b, (A_graph L_a L_b).Adj v w → w ∈ S by
    rcases h with ⟨S, hScard, hSsub⟩
    calc (Finset.univ.filter (fun w => (A_graph L_a L_b).Adj v w)).card
        ≤ S.card := Finset.card_le_card (fun w hw => hSsub w (Finset.mem_filter.mp hw).2)
      _ ≤ 3 := hScard
  cases v with
  | t2 =>
    refine ⟨{vLa L_a L_b, .t3, .right ⟨L_b - 1, by omega⟩}, ?_, ?_⟩
    · calc ({vLa L_a L_b, .t3, .right ⟨L_b - 1, by omega⟩} : Finset (AVert L_a L_b)).card
          ≤ ({.t3, .right ⟨L_b - 1, by omega⟩} : Finset (AVert L_a L_b)).card + 1 := Finset.card_insert_le _ _
        _ ≤ 2 + 1 := Nat.add_le_add_right Finset.card_le_two 1
        _ = 3 := rfl
    · intro w hw
      cases w with
      | left i =>
        have hi : i.1 = L_a := hw
        have heq : AVert.left i = vLa L_a L_b := by unfold vLa; congr 1; exact Fin.ext hi
        simp [heq]
      | t2 => exact False.elim hw
      | t3 => simp
      | right j =>
        have hj : j.1 + 1 = L_b := hw
        have heq : j = ⟨L_b - 1, by omega⟩ := Fin.ext (by dsimp; omega)
        simp [heq]
  | t3 =>
    refine ⟨{vLa L_a L_b, .t2}, Finset.card_le_two.trans (by decide), ?_⟩
    intro w hw
    cases w with
    | left i =>
      have hi : i.1 = L_a := hw
      have heq : AVert.left i = vLa L_a L_b := by unfold vLa; congr 1; exact Fin.ext hi
      simp [heq]
    | t2 => simp
    | t3 => exact False.elim hw
    | right _ => exact False.elim hw
  | left i =>
    by_cases htop : i.1 = L_a
    · refine ⟨{.left ⟨i.1 - 1, by omega⟩, .t2, .t3}, ?_, ?_⟩
      · calc ({.left ⟨i.1 - 1, by omega⟩, .t2, .t3} : Finset (AVert L_a L_b)).card
            ≤ ({.t2, .t3} : Finset (AVert L_a L_b)).card + 1 := Finset.card_insert_le _ _
          _ ≤ 2 + 1 := Nat.add_le_add_right Finset.card_le_two 1
          _ = 3 := rfl
      · intro w hw
        cases w with
        | left j =>
          rcases hw with h1 | h2
          · omega
          · have heq : j = ⟨i.1 - 1, by omega⟩ := Fin.ext (by dsimp; omega)
            simp [heq]
        | t2 => simp
        | t3 => simp
        | right _ => exact False.elim hw
    · refine ⟨{.left ⟨i.1 - 1, by omega⟩, .left ⟨i.1 + 1, by omega⟩}, Finset.card_le_two.trans (by decide), ?_⟩
      intro w hw
      cases w with
      | left j =>
        rcases hw with h1 | h2
        · have heq : j = ⟨i.1 + 1, by omega⟩ := Fin.ext (by dsimp; omega)
          simp [heq]
        · have heq : j = ⟨i.1 - 1, by omega⟩ := Fin.ext (by dsimp; omega)
          simp [heq]
      | t2 => exact absurd hw htop
      | t3 => exact absurd hw htop
      | right _ => exact False.elim hw
  | right i =>
    by_cases htop : i.1 + 1 = L_b
    · refine ⟨{.right ⟨i.1 - 1, by omega⟩, .t2}, Finset.card_le_two.trans (by decide), ?_⟩
      intro w hw
      cases w with
      | left _ => exact False.elim hw
      | t2 => simp
      | t3 => exact False.elim hw
      | right j =>
        rcases hw with h1 | h2
        · omega
        · have heq : j = ⟨i.1 - 1, by omega⟩ := Fin.ext (by dsimp; omega)
          simp [heq]
    · refine ⟨{.right ⟨i.1 - 1, by omega⟩, .right ⟨i.1 + 1, by omega⟩}, Finset.card_le_two.trans (by decide), ?_⟩
      intro w hw
      cases w with
      | left _ => exact False.elim hw
      | t2 => exact absurd hw htop
      | t3 => exact False.elim hw
      | right j =>
        rcases hw with h1 | h2
        · have heq : j = ⟨i.1 + 1, by omega⟩ := Fin.ext (by dsimp; omega)
          simp [heq]
        · have heq : j = ⟨i.1 - 1, by omega⟩ := Fin.ext (by dsimp; omega)
          simp [heq]

/-- Unique triangle property: every triangle in `A(L_a, L_b)` lies inside `{v_{L_a}, t_2, t_3}`. -/
lemma A_graph_unique_triangle {L_a L_b : ℕ} {x y z : AVert L_a L_b}
    (hxy : (A_graph L_a L_b).Adj x y)
    (hyz : (A_graph L_a L_b).Adj y z)
    (hzx : (A_graph L_a L_b).Adj z x) :
    x = vLa L_a L_b ∨ x = .t2 ∨ x = .t3 := by
  cases x with
  | t2 => exact Or.inr (Or.inl rfl)
  | t3 => exact Or.inr (Or.inr rfl)
  | left i =>
    left
    unfold vLa
    congr 1
    apply Fin.ext
    cases y with
    | t2 => exact hxy
    | t3 => exact hxy
    | right _ => exact False.elim hxy
    | left j =>
      cases z with
      | t2 => exact hzx
      | t3 => exact hzx
      | right _ => exact False.elim hyz
      | left k =>
        simp only [A_graph, AAdj] at hxy hyz hzx
        omega
  | right i =>
    exfalso
    cases y with
    | left _ => exact False.elim hxy
    | t3 => exact False.elim hxy
    | t2 =>
      cases z with
      | left _ => exact False.elim hzx
      | t2 => exact False.elim hyz
      | t3 => exact False.elim hzx
      | right k =>
        simp only [A_graph, AAdj] at hxy hyz hzx
        omega
    | right j =>
      cases z with
      | left _ => exact False.elim hyz
      | t3 => exact False.elim hyz
      | t2 =>
        simp only [A_graph, AAdj] at hxy hyz hzx
        omega
      | right k =>
        simp only [A_graph, AAdj] at hxy hyz hzx
        omega

-- 1-Lipschitz potentials from `a_1` and `b_1` for instant exact distance & sphere bounds!
private def potA {L_a L_b : ℕ} : AVert L_a L_b → ℕ
  | .left i => i.1
  | .t2 => L_a + 1
  | .t3 => L_a + 1
  | .right j => L_a + 1 + (L_b - j.1)

private lemma potA_adj_le {L_a L_b : ℕ} {u w : AVert L_a L_b}
    (h : (A_graph L_a L_b).Adj u w) : potA w ≤ potA u + 1 := by
  cases u with
  | left i =>
    cases w with
    | left j => simp only [A_graph, AAdj] at h; simp only [potA]; omega
    | t2 => simp only [A_graph, AAdj] at h; simp only [potA]; omega
    | t3 => simp only [A_graph, AAdj] at h; simp only [potA]; omega
    | right _ => exact False.elim h
  | t2 =>
    cases w with
    | left i => simp only [A_graph, AAdj] at h; simp only [potA]; omega
    | t2 => exact False.elim h
    | t3 => simp only [potA]; omega
    | right j => simp only [A_graph, AAdj] at h; simp only [potA]; omega
  | t3 =>
    cases w with
    | left i => simp only [A_graph, AAdj] at h; simp only [potA]; omega
    | t2 => simp only [potA]; omega
    | t3 => exact False.elim h
    | right _ => exact False.elim h
  | right i =>
    cases w with
    | left _ => exact False.elim h
    | t2 => simp only [A_graph, AAdj] at h; simp only [potA]; omega
    | t3 => exact False.elim h
    | right j =>
      have hi := i.2; have hj := j.2
      simp only [A_graph, AAdj] at h; simp only [potA]; omega

private lemma potA_walk_le {L_a L_b k : ℕ} {u v : AVert L_a L_b}
    (hw : HasWalkOfLen (A_graph L_a L_b) k u v) : potA v ≤ potA u + k := by
  induction hw with
  | zero _ => omega
  | succ hadj _ ih =>
    have hstep := potA_adj_le hadj
    omega

private def potB {L_a L_b : ℕ} : AVert L_a L_b → ℕ
  | .right j => j.1
  | .t2 => L_b
  | .t3 => L_b + 1
  | .left i => L_b + 1 + (L_a - i.1)

private lemma potB_adj_le {L_a L_b : ℕ} {u w : AVert L_a L_b}
    (h : (A_graph L_a L_b).Adj u w) : potB w ≤ potB u + 1 := by
  cases u with
  | right i =>
    cases w with
    | right j => simp only [A_graph, AAdj] at h; simp only [potB]; omega
    | t2 => simp only [A_graph, AAdj] at h; simp only [potB]; omega
    | t3 => exact False.elim h
    | left _ => exact False.elim h
  | t2 =>
    cases w with
    | right j => simp only [A_graph, AAdj] at h; simp only [potB]; omega
    | t2 => exact False.elim h
    | t3 => simp only [potB]; omega
    | left i => simp only [A_graph, AAdj] at h; simp only [potB]; omega
  | t3 =>
    cases w with
    | right _ => exact False.elim h
    | t2 => simp only [potB]; omega
    | t3 => exact False.elim h
    | left i => simp only [A_graph, AAdj] at h; simp only [potB]; omega
  | left i =>
    cases w with
    | right _ => exact False.elim h
    | t2 => simp only [A_graph, AAdj] at h; simp only [potB]; omega
    | t3 => simp only [A_graph, AAdj] at h; simp only [potB]; omega
    | left j =>
      have hi := i.2; have hj := j.2
      simp only [A_graph, AAdj] at h; simp only [potB]; omega

private lemma potB_walk_le {L_a L_b k : ℕ} {u v : AVert L_a L_b}
    (hw : HasWalkOfLen (A_graph L_a L_b) k u v) : potB v ≤ potB u + k := by
  induction hw with
  | zero _ => omega
  | succ hadj _ ih =>
    have hstep := potB_adj_le hadj
    omega

/-- Every walk from `b_1` to any triangle vertex in `A(L_a, L_b)` has length `≥ L_b`. -/
lemma A_graph_b1_to_triangle_ge {L_a L_b k : ℕ} (hb : 1 ≤ L_b) {t : AVert L_a L_b}
    (ht : t = vLa L_a L_b ∨ t = .t2 ∨ t = .t3)
    (hw : HasWalkOfLen (A_graph L_a L_b) k (b1 L_a L_b hb) t) : L_b ≤ k := by
  have hle := potB_walk_le hw
  have hb0 : potB (b1 L_a L_b hb) = 0 := rfl
  rw [hb0, zero_add] at hle
  rcases ht with rfl | rfl | rfl
  · simp only [vLa, potB] at hle; omega
  · simp only [potB] at hle; omega
  · simp only [potB] at hle; omega

private lemma walk_left_arm (L_a L_b : ℕ) (i : ℕ) (hi : i ≤ L_a) :
    HasWalkOfLen (A_graph L_a L_b) i (a1 L_a L_b) (.left ⟨i, by omega⟩) := by
  induction i with
  | zero => exact HasWalkOfLen.zero (a1 L_a L_b)
  | succ r ih =>
    have h1 := ih (by omega)
    have hstep : HasWalkOfLen (A_graph L_a L_b) 1 (.left ⟨r, by omega⟩) (.left ⟨r + 1, by omega⟩) :=
      HasWalkOfLen.succ
        (show (A_graph L_a L_b).Adj (.left ⟨r, by omega⟩) (.left ⟨r + 1, by omega⟩) from Or.inl rfl)
        (HasWalkOfLen.zero _)
    exact h1.trans hstep

private lemma walk_right_arm (L_a L_b : ℕ) (hb : 1 ≤ L_b) (j : ℕ) (hj : j < L_b) :
    HasWalkOfLen (A_graph L_a L_b) j (b1 L_a L_b hb) (.right ⟨j, hj⟩) := by
  induction j with
  | zero => exact HasWalkOfLen.zero (b1 L_a L_b hb)
  | succ r ih =>
    have h1 := ih (by omega)
    have hstep : HasWalkOfLen (A_graph L_a L_b) 1 (.right ⟨r, by omega⟩) (.right ⟨r + 1, hj⟩) :=
      HasWalkOfLen.succ
        (show (A_graph L_a L_b).Adj (.right ⟨r, by omega⟩) (.right ⟨r + 1, hj⟩) from Or.inl rfl)
        (HasWalkOfLen.zero _)
    exact h1.trans hstep

lemma mem_sphere_a1_iff {L_a L_b D : ℕ} (hD : D < L_a) (v : AVert L_a L_b) :
    v ∈ Sphere (A_graph L_a L_b) D (a1 L_a L_b) ↔
      ∃ i : Fin (L_a + 1), v = .left i ∧ i.1 ≤ D := by
  constructor
  · rintro ⟨k, hk, hw⟩
    have hle := potA_walk_le hw
    have ha0 : potA (a1 L_a L_b) = 0 := rfl
    rw [ha0, zero_add] at hle
    cases v with
    | left i => exact ⟨i, rfl, by simp only [potA] at hle; omega⟩
    | t2 => simp only [potA] at hle; omega
    | t3 => simp only [potA] at hle; omega
    | right j => simp only [potA] at hle; omega
  · rintro ⟨i, rfl, hi⟩
    exact ⟨i.1, hi, walk_left_arm L_a L_b i.1 (by omega)⟩

lemma mem_sphere_b1_iff {L_a L_b D : ℕ} (hb : 1 ≤ L_b) (hD : D < L_b) (v : AVert L_a L_b) :
    v ∈ Sphere (A_graph L_a L_b) D (b1 L_a L_b hb) ↔
      ∃ j : Fin L_b, v = .right j ∧ j.1 ≤ D := by
  constructor
  · rintro ⟨k, hk, hw⟩
    have hle := potB_walk_le hw
    have hb0 : potB (b1 L_a L_b hb) = 0 := rfl
    rw [hb0, zero_add] at hle
    cases v with
    | right j => exact ⟨j, rfl, by simp only [potB] at hle; omega⟩
    | t2 => simp only [potB] at hle; omega
    | t3 => simp only [potB] at hle; omega
    | left i => simp only [potB] at hle; omega
  · rintro ⟨j, rfl, hj⟩
    exact ⟨j.1, hj, walk_right_arm L_a L_b hb j.1 j.2⟩

/-- **Pointed Sphere Isomorphism (`COUNTEREXAMPLE.md` §1):**
For every `D < L_a < L_b`, `(A(L_a, L_b) ↾ S(D, a_1), a_1) ≃ (A(L_a, L_b) ↾ S(D, b_1), b_1)`. -/
theorem A_graph_sphere_iso {L_a L_b D : ℕ} (hb : 1 ≤ L_b) (hDa : D < L_a) (hab : L_a < L_b) :
    SphereIso (A_graph L_a L_b) D (a1 L_a L_b) (b1 L_a L_b hb) := by
  have hDb : D < L_b := lt_trans hDa hab
  let htoFun : {v : AVert L_a L_b // v ∈ Sphere (A_graph L_a L_b) D (a1 L_a L_b)} →
      {v : AVert L_a L_b // v ∈ Sphere (A_graph L_a L_b) D (b1 L_a L_b hb)} :=
    fun ⟨v, hv⟩ =>
      match v, hv with
      | .left i, hv =>
        have hi : i.1 ≤ D := by
          rcases (mem_sphere_a1_iff hDa (.left i)).mp hv with ⟨i', hEq, hi'⟩
          cases hEq; exact hi'
        ⟨.right ⟨i.1, by omega⟩, (mem_sphere_b1_iff hb hDb _).mpr ⟨⟨i.1, by omega⟩, rfl, hi⟩⟩
      | .t2, hv =>
        False.elim (by rcases (mem_sphere_a1_iff hDa .t2).mp hv with ⟨_, hEq, _⟩; cases hEq)
      | .t3, hv =>
        False.elim (by rcases (mem_sphere_a1_iff hDa .t3).mp hv with ⟨_, hEq, _⟩; cases hEq)
      | .right j, hv =>
        False.elim (by rcases (mem_sphere_a1_iff hDa (.right j)).mp hv with ⟨_, hEq, _⟩; cases hEq)
  let hinvFun : {v : AVert L_a L_b // v ∈ Sphere (A_graph L_a L_b) D (b1 L_a L_b hb)} →
      {v : AVert L_a L_b // v ∈ Sphere (A_graph L_a L_b) D (a1 L_a L_b)} :=
    fun ⟨v, hv⟩ =>
      match v, hv with
      | .right j, hv =>
        have hj : j.1 ≤ D := by
          rcases (mem_sphere_b1_iff hb hDb (.right j)).mp hv with ⟨j', hEq, hj'⟩
          cases hEq; exact hj'
        ⟨.left ⟨j.1, by omega⟩, (mem_sphere_a1_iff hDa _).mpr ⟨⟨j.1, by omega⟩, rfl, hj⟩⟩
      | .left i, hv =>
        False.elim (by rcases (mem_sphere_b1_iff hb hDb (.left i)).mp hv with ⟨_, hEq, _⟩; cases hEq)
      | .t2, hv =>
        False.elim (by rcases (mem_sphere_b1_iff hb hDb .t2).mp hv with ⟨_, hEq, _⟩; cases hEq)
      | .t3, hv =>
        False.elim (by rcases (mem_sphere_b1_iff hb hDb .t3).mp hv with ⟨_, hEq, _⟩; cases hEq)
  let e : {v : AVert L_a L_b // v ∈ Sphere (A_graph L_a L_b) D (a1 L_a L_b)} ≃
          {v : AVert L_a L_b // v ∈ Sphere (A_graph L_a L_b) D (b1 L_a L_b hb)} :=
    { toFun := htoFun
      invFun := hinvFun
      left_inv := fun ⟨v, hv⟩ => by
        rcases (mem_sphere_a1_iff hDa v).mp hv with ⟨i, rfl, hi⟩
        rfl
      right_inv := fun ⟨v, hv⟩ => by
        rcases (mem_sphere_b1_iff hb hDb v).mp hv with ⟨j, rfl, hj⟩
        rfl }
  refine ⟨e, ?_, ?_⟩
  · rfl
  · intro ⟨x, hx⟩ ⟨y, hy⟩
    rcases (mem_sphere_a1_iff hDa x).mp hx with ⟨i, rfl, hi⟩
    rcases (mem_sphere_a1_iff hDa y).mp hy with ⟨j, rfl, hj⟩
    rfl

end CounterexampleGraph

/-! ## Section 3: Explicit `Σ_n`-Formula `phi n p q` (`n ≥ 3`, `d = p + q + n + 1`) -/

section FormulaConstruction

-- Pairwise-distinct variable indices:
-- `0` = free `x_1`, `1..p` = `y_1..y_p`, `p+1..p+3` = `t_1, t_2, t_3`,
-- `p+4` = `u`, `p+5..p+q+4` = `w_1..w_q`, `p+q+5` = `z_bot`, `≥ p+q+6` = outer dummies.
private def yVar (p i : ℕ) : ℕ :=
  if i = 0 then 0 else if i ≤ p then i else p + 1

private def t1Var (p : ℕ) : ℕ := p + 1
private def t2Var (p : ℕ) : ℕ := p + 2
private def t3Var (p : ℕ) : ℕ := p + 3
private def uVar (p : ℕ) : ℕ := p + 4
private def wVar (p k : ℕ) : ℕ := p + 5 + k
private def zBotVar (p q : ℕ) : ℕ := p + q + 5

/-- Quantifier-free triangle check `tri(t_1, t_2, t_3)`. -/
def triFormula (t1 t2 t3 : ℕ) : GraphFO :=
  (((GraphFO.edge t1 t2).and (.edge t2 t3)).and (.edge t3 t1)).and
    (((GraphFO.neq t1 t2).and (.neq t2 t3)).and (.neq t3 t1))

/-- Exact `r`-edge path check `E(u, w_1) ∧ E(w_1, w_2) ∧ … ∧ E(w_{r-1}, z)` (`r ≥ 2`). -/
def pathExact (u z wStart : ℕ) : ℕ → GraphFO
  | 0 => .eq u z
  | 1 => .edge u z
  | 2 => (GraphFO.edge u wStart).and (.edge wStart z)
  | r + 3 =>
    let rec chain (k : ℕ) : GraphFO :=
      match k with
      | 0 => .edge u wStart
      | m + 1 => (chain m).and (.edge (wStart + m) (wStart + m + 1))
    (chain (r + 1)).and (.edge (wStart + r + 1) z)

/-- Quantifier-free path-reachability predicate `path_{≤ q+1}(u, z; w_1, …, w_q)` (`COUNTEREXAMPLE.md` §2). -/
def pathLe (u z wStart : ℕ) : ℕ → GraphFO
  | 0 => (GraphFO.eq u z).or (.edge u z)
  | q + 1 => (pathLe u z wStart q).or (pathExact u z wStart (q + 2))

/-- Big conjunction `⋀_{i=0}^{k} f i`. -/
def conjRange (f : ℕ → GraphFO) : ℕ → GraphFO
  | 0 => f 0
  | k + 1 => (conjRange f k).and (f (k + 1))

/-- Quantifier-free matrix `ψ_{p,q}` (`COUNTEREXAMPLE.md` §2). -/
def psiMatrix (p q : ℕ) : GraphFO :=
  (triFormula (t1Var p) (t2Var p) (t3Var p)).and
    (conjRange (fun i =>
      (GraphFO.eq (uVar p) (yVar p i)).imp (pathLe (uVar p) (yVar p (i + 1)) (p + 5) q)) p)

/-- Helper: list `[start, start + 1, …, start + len - 1]`. -/
private def varRange (start len : ℕ) : List ℕ :=
  (List.range len).map (fun k => start + k)

private lemma varRange_length (start len : ℕ) : (varRange start len).length = len := by
  simp [varRange]

private lemma varRange_ne_nil {start len : ℕ} (hlen : 1 ≤ len) : varRange start len ≠ [] := by
  intro h
  have h0 := congrArg List.length h
  rw [varRange_length, List.length_nil] at h0
  omega

/-- Wrap a formula in `r` alternating dummy pairs `∃ α_1 ∀ β_1 … ∃ α_r ∀ β_r` using fresh variables `≥ base`. -/
def wrapDummyPairs (base : ℕ) : ℕ → GraphFO → GraphFO
  | 0, φ => φ
  | r + 1, φ =>
    existsBlock [base + 2 * r] (forallBlock [base + 2 * r + 1] (wrapDummyPairs base r φ))

/-- Explicit `Σ_n`-formula `φ_{n,p,q}(x_1)` for `n ≥ 3`, `p, q ≥ 1` (`COUNTEREXAMPLE.md` §2). -/
def phi (n p q : ℕ) : GraphFO :=
  let yBlock := varRange 1 p ++ [t1Var p, t2Var p, t3Var p]
  let wBlock := varRange (p + 5) q
  let base := p + q + 6
  if n % 2 = 1 then
    let r := (n - 3) / 2
    wrapDummyPairs base r
      (existsBlock yBlock (forallBlock [uVar p] (existsBlock wBlock (psiMatrix p q))))
  else
    let r := (n - 4) / 2
    wrapDummyPairs base r
      (existsBlock yBlock (forallBlock [uVar p] (existsBlock wBlock
        (forallBlock [zBotVar p q] (psiMatrix p q)))))

-- Quantifier depth = 0 for all matrix building blocks.
private lemma quantifierDepth_pathExact_chain (u wStart k : ℕ) :
    quantifierDepth (pathExact.chain u wStart k) = 0 := by
  induction k with
  | zero => rfl
  | succ m ih => simp [pathExact.chain, quantifierDepth, ih]

private lemma quantifierDepth_pathExact (u z wStart r : ℕ) :
    quantifierDepth (pathExact u z wStart r) = 0 := by
  match r with
  | 0 => rfl
  | 1 => rfl
  | 2 => rfl
  | m + 3 => simp [pathExact, quantifierDepth, quantifierDepth_pathExact_chain]

private lemma quantifierDepth_pathLe (u z wStart q : ℕ) :
    quantifierDepth (pathLe u z wStart q) = 0 := by
  induction q with
  | zero => rfl
  | succ m ih => simp [pathLe, quantifierDepth, ih, quantifierDepth_pathExact]

private lemma quantifierDepth_conjRange (f : ℕ → GraphFO) (k : ℕ)
    (hf : ∀ i ≤ k, quantifierDepth (f i) = 0) :
    quantifierDepth (conjRange f k) = 0 := by
  induction k with
  | zero => exact hf 0 le_rfl
  | succ m ih =>
    simp [conjRange, ih (fun i hi => hf i (by omega)), hf (m + 1) le_rfl]

lemma quantifierDepth_psiMatrix (p q : ℕ) : quantifierDepth (psiMatrix p q) = 0 := by
  unfold psiMatrix
  rw [quantifierDepth_and]
  have htri : quantifierDepth (triFormula (t1Var p) (t2Var p) (t3Var p)) = 0 := rfl
  have hconj : quantifierDepth (conjRange (fun i =>
      (GraphFO.eq (uVar p) (yVar p i)).imp (pathLe (uVar p) (yVar p (i + 1)) (p + 5) q)) p) = 0 :=
    quantifierDepth_conjRange _ p (fun i _ => by simp [quantifierDepth, quantifierDepth_pathLe])
  rw [htri, hconj]; rfl

private lemma quantifierDepth_wrapDummyPairs (base r : ℕ) (φ : GraphFO) :
    quantifierDepth (wrapDummyPairs base r φ) = 2 * r + quantifierDepth φ := by
  induction r with
  | zero => simp [wrapDummyPairs]
  | succ m ih =>
    simp only [wrapDummyPairs, quantifierDepth_existsBlock, quantifierDepth_forallBlock,
      List.length_singleton, ih]
    omega

/-- Exact quantifier depth of `phi n p q`: `d = p + q + n + 1` for every `n ≥ 3`. -/
theorem phi_quantifierDepth (n p q : ℕ) (hn : 3 ≤ n) :
    quantifierDepth (phi n p q) = p + q + n + 1 := by
  unfold phi
  split_ifs with hodd
  · rw [quantifierDepth_wrapDummyPairs, quantifierDepth_existsBlock, quantifierDepth_forallBlock,
      quantifierDepth_existsBlock, quantifierDepth_psiMatrix]
    simp only [List.length_append, varRange_length, List.length_cons, List.length_nil]
    omega
  · rw [quantifierDepth_wrapDummyPairs, quantifierDepth_existsBlock, quantifierDepth_forallBlock,
      quantifierDepth_existsBlock, quantifierDepth_forallBlock, quantifierDepth_psiMatrix]
    simp only [List.length_append, varRange_length, List.length_cons, List.length_nil]
    omega

private lemma isSigmaN_wrapDummyPairs (base r k : ℕ) (φ : GraphFO) (hφ : IsSigmaN k φ) :
    IsSigmaN (k + 2 * r) (wrapDummyPairs base r φ) := by
  induction r with
  | zero => simpa [wrapDummyPairs] using hφ
  | succ m ih =>
    unfold wrapDummyPairs
    have hpi : IsPiN (k + 2 * m + 1) (forallBlock [base + 2 * m + 1] (wrapDummyPairs base m φ)) :=
      IsPiN.step (by simp) ih
    have hsig : IsSigmaN (k + 2 * m + 2)
        (existsBlock [base + 2 * m] (forallBlock [base + 2 * m + 1] (wrapDummyPairs base m φ))) :=
      IsSigmaN.step (by simp) hpi
    have heq : k + 2 * (m + 1) = k + 2 * m + 2 := by omega
    rwa [heq]

/-- Exact `Σ_n` membership of `phi n p q` for every `n ≥ 3` and `q ≥ 1`. -/
theorem phi_isSigmaN (n p q : ℕ) (hn : 3 ≤ n) (hq : 1 ≤ q) :
    IsSigmaN n (phi n p q) := by
  unfold phi
  have hwne : varRange (p + 5) q ≠ [] := varRange_ne_nil hq
  have hyne : varRange 1 p ++ [t1Var p, t2Var p, t3Var p] ≠ [] := by simp
  split_ifs with hodd
  · have h0 : IsPiN 0 (psiMatrix p q) := IsPiN.qf (quantifierDepth_psiMatrix p q)
    have h1 : IsSigmaN 1 (existsBlock (varRange (p + 5) q) (psiMatrix p q)) :=
      IsSigmaN.step hwne h0
    have h2 : IsPiN 2 (forallBlock [uVar p] (existsBlock (varRange (p + 5) q) (psiMatrix p q))) :=
      IsPiN.step (by simp) h1
    have h3 : IsSigmaN 3 (existsBlock (varRange 1 p ++ [t1Var p, t2Var p, t3Var p])
        (forallBlock [uVar p] (existsBlock (varRange (p + 5) q) (psiMatrix p q)))) :=
      IsSigmaN.step hyne h2
    have hwrap := isSigmaN_wrapDummyPairs (p + q + 6) ((n - 3) / 2) 3 _ h3
    have hn_eq : 3 + 2 * ((n - 3) / 2) = n := by omega
    rwa [hn_eq] at hwrap
  · have h0 : IsSigmaN 0 (psiMatrix p q) := IsSigmaN.qf (quantifierDepth_psiMatrix p q)
    have h1 : IsPiN 1 (forallBlock [zBotVar p q] (psiMatrix p q)) := IsPiN.step (by simp) h0
    have h2 : IsSigmaN 2 (existsBlock (varRange (p + 5) q) (forallBlock [zBotVar p q] (psiMatrix p q))) :=
      IsSigmaN.step hwne h1
    have h3 : IsPiN 3 (forallBlock [uVar p] (existsBlock (varRange (p + 5) q)
        (forallBlock [zBotVar p q] (psiMatrix p q)))) :=
      IsPiN.step (by simp) h2
    have h4 : IsSigmaN 4 (existsBlock (varRange 1 p ++ [t1Var p, t2Var p, t3Var p])
        (forallBlock [uVar p] (existsBlock (varRange (p + 5) q)
          (forallBlock [zBotVar p q] (psiMatrix p q))))) :=
      IsSigmaN.step hyne h3
    have hwrap := isSigmaN_wrapDummyPairs (p + q + 6) ((n - 4) / 2) 4 _ h4
    have hn_eq : 4 + 2 * ((n - 4) / 2) = n := by omega
    rwa [hn_eq] at hwrap

-- Free variables of `psiMatrix p q` are all `≤ p + q + 4`, and `freeVars (phi n p q) ⊆ {0}`!
private lemma freeVars_pathExact_chain_le (u wStart k v : ℕ)
    (hv : v ∈ freeVars (pathExact.chain u wStart k)) :
    v = u ∨ (wStart ≤ v ∧ v ≤ wStart + k) := by
  induction k with
  | zero =>
    simp only [pathExact.chain, freeVars, Finset.mem_insert, Finset.mem_singleton] at hv
    rcases hv with rfl | rfl
    · exact Or.inl rfl
    · exact Or.inr ⟨le_rfl, le_rfl⟩
  | succ m ih =>
    simp only [pathExact.chain, freeVars_and, Finset.mem_union, freeVars,
      Finset.mem_insert, Finset.mem_singleton] at hv
    rcases hv with h1 | (rfl | rfl)
    · rcases ih h1 with rfl | ⟨hlo, hhi⟩
      · exact Or.inl rfl
      · exact Or.inr ⟨hlo, by omega⟩
    · exact Or.inr ⟨by omega, by omega⟩
    · exact Or.inr ⟨by omega, by omega⟩

private lemma freeVars_pathExact_le (u z wStart r v : ℕ)
    (hv : v ∈ freeVars (pathExact u z wStart r)) :
    v = u ∨ v = z ∨ (2 ≤ r ∧ wStart ≤ v ∧ v + 2 ≤ wStart + r) := by
  match r with
  | 0 =>
    simp only [pathExact, freeVars, Finset.mem_insert, Finset.mem_singleton] at hv
    rcases hv with rfl | rfl; exact Or.inl rfl; exact Or.inr (Or.inl rfl)
  | 1 =>
    simp only [pathExact, freeVars, Finset.mem_insert, Finset.mem_singleton] at hv
    rcases hv with rfl | rfl; exact Or.inl rfl; exact Or.inr (Or.inl rfl)
  | 2 =>
    simp only [pathExact, freeVars_and, Finset.mem_union, freeVars, Finset.mem_insert,
      Finset.mem_singleton] at hv
    rcases hv with (rfl | rfl) | (rfl | rfl)
    · exact Or.inl rfl
    · exact Or.inr (Or.inr ⟨le_rfl, le_rfl, le_rfl⟩)
    · exact Or.inr (Or.inr ⟨le_rfl, le_rfl, le_rfl⟩)
    · exact Or.inr (Or.inl rfl)
  | m + 3 =>
    simp only [pathExact, freeVars_and, Finset.mem_union, freeVars, Finset.mem_insert,
      Finset.mem_singleton] at hv
    rcases hv with h1 | (rfl | rfl)
    · rcases freeVars_pathExact_chain_le u wStart (m + 1) v h1 with rfl | ⟨hlo, hhi⟩
      · exact Or.inl rfl
      · exact Or.inr (Or.inr ⟨by omega, hlo, by omega⟩)
    · exact Or.inr (Or.inr ⟨by omega, by omega, by omega⟩)
    · exact Or.inr (Or.inl rfl)

private lemma freeVars_pathLe_le (u z wStart q v : ℕ)
    (hv : v ∈ freeVars (pathLe u z wStart q)) :
    v = u ∨ v = z ∨ (wStart ≤ v ∧ v < wStart + q) := by
  induction q with
  | zero =>
    simp only [pathLe, freeVars, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton] at hv
    rcases hv with (rfl | rfl) | (rfl | rfl)
    · exact Or.inl rfl
    · exact Or.inr (Or.inl rfl)
    · exact Or.inl rfl
    · exact Or.inr (Or.inl rfl)
  | succ m ih =>
    simp only [pathLe, freeVars, Finset.mem_union] at hv
    rcases hv with h1 | h2
    · rcases ih h1 with rfl | rfl | ⟨hlo, hhi⟩
      · exact Or.inl rfl
      · exact Or.inr (Or.inl rfl)
      · exact Or.inr (Or.inr ⟨hlo, by omega⟩)
    · rcases freeVars_pathExact_le u z wStart (m + 2) v h2 with rfl | rfl | ⟨_, hlo, hhi⟩
      · exact Or.inl rfl
      · exact Or.inr (Or.inl rfl)
      · exact Or.inr (Or.inr ⟨hlo, by omega⟩)

private lemma freeVars_conjRange_mem {f : ℕ → GraphFO} {k v : ℕ}
    (hv : v ∈ freeVars (conjRange f k)) : ∃ i ≤ k, v ∈ freeVars (f i) := by
  induction k with
  | zero => exact ⟨0, le_rfl, hv⟩
  | succ m ih =>
    simp only [conjRange, freeVars_and, Finset.mem_union] at hv
    rcases hv with h1 | h2
    · rcases ih h1 with ⟨i, hi, hfv⟩
      exact ⟨i, by omega, hfv⟩
    · exact ⟨m + 1, le_rfl, h2⟩

private lemma freeVars_psiMatrix_le (p q v : ℕ) (hv : v ∈ freeVars (psiMatrix p q)) :
    v ≤ p + q + 4 := by
  unfold psiMatrix at hv
  simp only [freeVars_and, Finset.mem_union] at hv
  rcases hv with htri | hconj
  · unfold triFormula at htri
    simp only [freeVars_and, freeVars_neq, freeVars, Finset.mem_union,
      Finset.mem_insert, Finset.mem_singleton, t1Var, t2Var, t3Var] at htri
    omega
  · rcases freeVars_conjRange_mem hconj with ⟨i, _, hi⟩
    simp only [freeVars_imp, freeVars, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton] at hi
    rcases hi with (rfl | rfl) | hpath
    · unfold uVar; omega
    · unfold yVar; split_ifs <;> omega
    · rcases freeVars_pathLe_le _ _ _ _ _ hpath with rfl | rfl | ⟨_, hhi⟩
      · unfold uVar; omega
      · unfold yVar; split_ifs <;> omega
      · omega

private lemma freeVars_wrapDummyPairs_sub (base r : ℕ) (φ : GraphFO) :
    freeVars (wrapDummyPairs base r φ) ⊆ freeVars φ := by
  induction r with
  | zero => exact Finset.Subset.refl _
  | succ m ih =>
    intro z hz
    unfold wrapDummyPairs at hz
    rcases freeVars_existsBlock_mem hz with ⟨h1, _⟩
    rcases freeVars_forallBlock_mem h1 with ⟨h2, _⟩
    exact ih h2

/-- `phi n p q` has at most the single free variable `x_1 = 0` (`1.tex` L2023). -/
theorem phi_freeVars_subset_zero (n p q : ℕ) :
    ∀ v ∈ freeVars (phi n p q), v = 0 := by
  intro v hv
  unfold phi at hv
  split_ifs at hv with hodd
  · have h1 := freeVars_wrapDummyPairs_sub _ _ _ hv
    rcases freeVars_existsBlock_mem h1 with ⟨h2, hnotY⟩
    rcases freeVars_forallBlock_mem h2 with ⟨h3, hnotU⟩
    rcases freeVars_existsBlock_mem h3 with ⟨h4, hnotW⟩
    have hle := freeVars_psiMatrix_le p q v h4
    by_contra hne0
    by_cases hvp : v ≤ p
    · apply hnotY
      apply List.mem_append_left
      exact List.mem_map.mpr ⟨v - 1, List.mem_range.mpr (by omega), by omega⟩
    · by_cases hvt : v ≤ p + 3
      · apply hnotY
        apply List.mem_append_right
        simp only [t1Var, t2Var, t3Var, List.mem_cons, List.not_mem_nil, or_false]
        omega
      · by_cases hvu : v = p + 4
        · apply hnotU; simp [uVar, hvu]
        · apply hnotW
          exact List.mem_map.mpr ⟨v - (p + 5), List.mem_range.mpr (by omega), by omega⟩
  · have h1 := freeVars_wrapDummyPairs_sub _ _ _ hv
    rcases freeVars_existsBlock_mem h1 with ⟨h2, hnotY⟩
    rcases freeVars_forallBlock_mem h2 with ⟨h3, hnotU⟩
    rcases freeVars_existsBlock_mem h3 with ⟨h4, hnotW⟩
    rcases freeVars_forallBlock_mem h4 with ⟨h5, _⟩
    have hle := freeVars_psiMatrix_le p q v h5
    by_contra hne0
    by_cases hvp : v ≤ p
    · apply hnotY
      apply List.mem_append_left
      exact List.mem_map.mpr ⟨v - 1, List.mem_range.mpr (by omega), by omega⟩
    · by_cases hvt : v ≤ p + 3
      · apply hnotY
        apply List.mem_append_right
        simp only [t1Var, t2Var, t3Var, List.mem_cons, List.not_mem_nil, or_false]
        omega
      · by_cases hvu : v = p + 4
        · apply hnotU; simp [uVar, hvu]
        · apply hnotW
          exact List.mem_map.mpr ⟨v - (p + 5), List.mem_range.mpr (by omega), by omega⟩

end FormulaConstruction

/-! ## Section 4: Exact Acceptance Threshold Lemma on `A(L_a, L_b)` -/

section AcceptanceThreshold

-- Semantics helpers for `conjRange`, `existsBlock`, `wrapDummyPairs`, and `pathLe`.
private lemma eval_conjRange {V : Type} (G : SimpleGraph V) (env : ℕ → V)
    (f : ℕ → GraphFO) (k : ℕ) :
    eval G env (conjRange f k) ↔ ∀ i ≤ k, eval G env (f i) := by
  induction k with
  | zero =>
    simp [conjRange]
  | succ m ih =>
    rw [conjRange, eval_and, ih]
    constructor
    · rintro ⟨h1, h2⟩ i hi
      by_cases him : i ≤ m
      · exact h1 i him
      · have heq : i = m + 1 := by omega
        subst heq; exact h2
    · intro h
      exact ⟨fun i hi => h i (by omega), h (m + 1) le_rfl⟩

private lemma eval_wrapDummyPairs_iff {V : Type} [Nonempty V] (G : SimpleGraph V)
    (env : ℕ → V) (base r : ℕ) (φ : GraphFO) (hfresh : ∀ v ∈ freeVars φ, v < base) :
    eval G env (wrapDummyPairs base r φ) ↔ eval G env φ := by
  induction r generalizing env with
  | zero => rfl
  | succ m ih =>
    simp only [wrapDummyPairs, existsBlock, forallBlock]
    have hnot1 : base + 2 * m ∉ freeVars (.all (base + 2 * m + 1) (wrapDummyPairs base m φ)) := by
      intro hmem
      simp only [freeVars_all, Finset.mem_erase] at hmem
      have := hfresh _ (freeVars_wrapDummyPairs_sub base m φ hmem.2)
      omega
    have hnot2 : base + 2 * m + 1 ∉ freeVars (wrapDummyPairs base m φ) := by
      intro hmem
      have := hfresh _ (freeVars_wrapDummyPairs_sub base m φ hmem)
      omega
    rw [eval_ex_unused G env _ _ hnot1, eval_all_unused G env _ _ hnot2, ih]

private lemma eval_pathExact_chain_imp_walk {V : Type} (G : SimpleGraph V) (env : ℕ → V)
    (u wStart k : ℕ) (h : eval G env (pathExact.chain u wStart k)) :
    HasWalkOfLen G (k + 1) (env u) (env (wStart + k)) := by
  induction k with
  | zero =>
    simp only [pathExact.chain, eval, add_zero] at h ⊢
    exact HasWalkOfLen.succ h (HasWalkOfLen.zero _)
  | succ m ih =>
    simp only [pathExact.chain, eval_and, eval] at h
    have h1 := ih h.1
    have hstep : HasWalkOfLen G 1 (env (wStart + m)) (env (wStart + (m + 1))) :=
      HasWalkOfLen.succ (by simpa [Nat.add_assoc] using h.2) (HasWalkOfLen.zero _)
    exact h1.trans hstep

private lemma eval_pathExact_imp_walk {V : Type} (G : SimpleGraph V) (env : ℕ → V)
    (u z wStart r : ℕ) (h : eval G env (pathExact u z wStart r)) :
    HasWalkOfLen G r (env u) (env z) := by
  match r with
  | 0 =>
    simp only [pathExact, eval] at h
    rw [h]; exact HasWalkOfLen.zero _
  | 1 =>
    simp only [pathExact, eval] at h
    exact HasWalkOfLen.succ h (HasWalkOfLen.zero _)
  | 2 =>
    simp only [pathExact, eval_and, eval] at h
    exact HasWalkOfLen.succ h.1 (HasWalkOfLen.succ h.2 (HasWalkOfLen.zero _))
  | m + 3 =>
    simp only [pathExact, eval_and, eval] at h
    have h1 := eval_pathExact_chain_imp_walk G env u wStart (m + 1) h.1
    have hstep : HasWalkOfLen G 1 (env (wStart + (m + 1))) (env z) :=
      HasWalkOfLen.succ (by simpa [Nat.add_assoc] using h.2) (HasWalkOfLen.zero _)
    exact h1.trans hstep

/-- Soundness of `pathLe`: if `pathLe u z wStart q` holds, then `ReachWithin G (q + 1) (env u) (env z)`. -/
private lemma eval_pathLe_imp_reachWithin {V : Type} (G : SimpleGraph V) (env : ℕ → V)
    (u z wStart q : ℕ) (h : eval G env (pathLe u z wStart q)) :
    ReachWithin G (q + 1) (env u) (env z) := by
  induction q with
  | zero =>
    simp only [pathLe, eval] at h
    rcases h with heq | hadj
    · rw [heq]; exact ReachWithin.refl G 1 _
    · exact ⟨1, le_rfl, HasWalkOfLen.succ hadj (HasWalkOfLen.zero _)⟩
  | succ m ih =>
    simp only [pathLe, eval] at h
    rcases h with h1 | h2
    · rcases ih h1 with ⟨k, hk, hw⟩
      exact ⟨k, by omega, hw⟩
    · exact ⟨m + 2, le_rfl, eval_pathExact_imp_walk G env u z wStart (m + 2) h2⟩

-- Completeness of `pathLe` along the left arm of `A(L_a, L_b)`!
private lemma eval_pathExact_chain_of_adj {V : Type} (G : SimpleGraph V) (env : ℕ → V)
    (u wStart k : ℕ)
    (h0 : G.Adj (env u) (env wStart))
    (hsteps : ∀ m < k, G.Adj (env (wStart + m)) (env (wStart + m + 1))) :
    eval G env (pathExact.chain u wStart k) := by
  induction k with
  | zero => exact h0
  | succ m ih =>
    simp only [pathExact.chain, eval_and, eval]
    exact ⟨ih (fun j hj => hsteps j (by omega)), hsteps m (Nat.lt_succ_self m)⟩

private lemma eval_pathLe_of_r {V : Type} (G : SimpleGraph V) (env : ℕ → V)
    (u z wStart q r : ℕ) (hr : r ≤ q + 1) (h : eval G env (pathExact u z wStart r)) :
    eval G env (pathLe u z wStart q) := by
  induction q with
  | zero =>
    have hr01 : r = 0 ∨ r = 1 := by omega
    rcases hr01 with rfl | rfl
    · exact Or.inl h
    · exact Or.inr h
  | succ m ih =>
    by_cases hrm : r ≤ m + 1
    · exact Or.inl (ih hrm)
    · have hreq : r = m + 2 := by omega
      subst hreq
      exact Or.inr h

-- Updating a `varRange` block in an environment!
private def updateRange {V : Type} (start : ℕ) (val : ℕ → V) : ℕ → (ℕ → V) → (ℕ → V)
  | 0, env => env
  | len + 1, env => Function.update (updateRange start val len env) (start + len) (val len)

private lemma updateRange_apply {V : Type} (start : ℕ) (val : ℕ → V) (len : ℕ) (env : ℕ → V) (x : ℕ) :
    updateRange start val len env x =
      if start ≤ x ∧ x < start + len then val (x - start) else env x := by
  induction len with
  | zero => simp [updateRange]
  | succ m ih =>
    unfold updateRange
    by_cases hx : x = start + m
    · subst hx
      simp [Function.update_self]
    · rw [Function.update_of_ne hx, ih]
      by_cases h1 : start ≤ x ∧ x < start + m
      · have h2 : start ≤ x ∧ x < start + (m + 1) := ⟨h1.1, by omega⟩
        simp [h1, h2]
      · have h2 : ¬ (start ≤ x ∧ x < start + (m + 1)) := by omega
        simp [h1, h2]

-- Existential block introduction for `varRange start len`:
private lemma eval_existsBlock_varRange_intro {V : Type} (G : SimpleGraph V)
    (start len : ℕ) (val : ℕ → V) (env : ℕ → V) (φ : GraphFO)
    (h : eval G (updateRange start val len env) φ) :
    eval G env (existsBlock (varRange start len) φ) := by
  induction len generalizing start val env with
  | zero => simpa [varRange, existsBlock, updateRange] using h
  | succ m ih =>
    have hmap : varRange start (m + 1) = start :: varRange (start + 1) m := by
      unfold varRange
      rw [List.range_succ_eq_map, List.map_cons, List.map_map]
      simp only [add_zero]
      congr 1
      apply List.map_congr_left
      intro k _
      simp only [Function.comp_apply]
      omega
    rw [hmap, existsBlock, eval]
    refine ⟨val 0, ?_⟩
    apply ih (start + 1) (fun k => val (k + 1)) (Function.update env start (val 0))
    refine (eval_congr_freeVars G φ fun x _ => ?_).mp h
    rw [updateRange_apply, updateRange_apply]
    by_cases hx0 : x = start
    · rw [hx0]
      have h1 : start ≤ start ∧ start < start + (m + 1) := ⟨le_rfl, by omega⟩
      simp [h1]
    · by_cases hx : start + 1 ≤ x ∧ x < start + 1 + m
      · have h1 : start ≤ x ∧ x < start + (m + 1) := ⟨by omega, by omega⟩
        have hsub : x - start = (x - (start + 1)) + 1 := by omega
        simp [h1, hx, hsub]
      · have h1 : ¬ (start ≤ x ∧ x < start + (m + 1)) := by omega
        simp [h1, hx, Function.update_of_ne hx0]

-- Existential block elimination for `existsBlock xs`: yields an updated environment agreeing outside `xs`!
private lemma eval_existsBlock_elim {V : Type} (G : SimpleGraph V)
    (xs : List ℕ) (env : ℕ → V) (φ : GraphFO)
    (h : eval G env (existsBlock xs φ)) :
    ∃ env' : ℕ → V, (∀ z, z ∉ xs → env' z = env z) ∧ eval G env' φ := by
  induction xs generalizing env with
  | nil => exact ⟨env, fun _ _ => rfl, h⟩
  | cons x xs ih =>
    rcases h with ⟨v, hv⟩
    rcases ih (Function.update env x v) hv with ⟨env', hagree, heval⟩
    refine ⟨env', fun z hz => ?_, heval⟩
    simp only [List.mem_cons, not_or] at hz
    rw [hagree z hz.2, Function.update_of_ne hz.1]

/-- **Exact Acceptance Threshold Lemma (`COUNTEREXAMPLE.md` §2):**
For EVERY `n ≥ 3`, `p, q ≥ 1`, and `1 ≤ L_a ≤ (p + 1) * (q + 1) < L_b`:
1. `A(L_a, L_b) ⊨ phi n p q` at `x_1 = a_1`, and
2. `A(L_a, L_b) ⊭ phi n p q` at `x_1 = b_1`.
Handles BOTH regimes `L_a ≥ p + 1` (distinct milestones) and `L_a < p + 1` (0/1 steps). -/
theorem acceptance_threshold_lemma (n p q L_a L_b : ℕ)
    (_hn : 3 ≤ n) (hp : 1 ≤ p) (hq : 1 ≤ q) (ha : 1 ≤ L_a)
    (hLa : L_a ≤ (p + 1) * (q + 1)) (hLb : (p + 1) * (q + 1) < L_b) :
    let hb : 1 ≤ L_b := by omega
    eval (A_graph L_a L_b) (fun _ => a1 L_a L_b) (phi n p q) ∧
    ¬ eval (A_graph L_a L_b) (fun _ => b1 L_a L_b hb) (phi n p q) := by
  intro hb
  let G := A_graph L_a L_b
  let yBlock := varRange 1 p ++ [t1Var p, t2Var p, t3Var p]
  let wBlock := varRange (p + 5) q
  let core : GraphFO :=
    existsBlock yBlock (forallBlock [uVar p] (existsBlock wBlock (psiMatrix p q)))
  -- Show `eval G env (phi n p q) ↔ eval G env core` for EVERY `env`!
  have hphi_iff : ∀ env : ℕ → AVert L_a L_b, eval G env (phi n p q) ↔ eval G env core := by
    intro env
    unfold phi
    have hcore_fresh : ∀ v ∈ freeVars core, v < p + q + 6 := by
      intro v hv
      rcases freeVars_existsBlock_mem hv with ⟨h1, _⟩
      rcases freeVars_forallBlock_mem h1 with ⟨h2, _⟩
      rcases freeVars_existsBlock_mem h2 with ⟨h3, _⟩
      have := freeVars_psiMatrix_le p q v h3
      omega
    split_ifs with hodd
    · exact eval_wrapDummyPairs_iff G env (p + q + 6) ((n - 3) / 2) core hcore_fresh
    · let coreEven : GraphFO :=
        existsBlock yBlock (forallBlock [uVar p] (existsBlock wBlock
          (forallBlock [zBotVar p q] (psiMatrix p q))))
      have heven_fresh : ∀ v ∈ freeVars coreEven, v < p + q + 6 := by
        intro v hv
        rcases freeVars_existsBlock_mem hv with ⟨h1, _⟩
        rcases freeVars_forallBlock_mem h1 with ⟨h2, _⟩
        rcases freeVars_existsBlock_mem h2 with ⟨h3, _⟩
        rcases freeVars_forallBlock_mem h3 with ⟨h4, _⟩
        have := freeVars_psiMatrix_le p q v h4
        omega
      rw [eval_wrapDummyPairs_iff G env (p + q + 6) ((n - 4) / 2) coreEven heven_fresh]
      -- Strip inner dummy `forallBlock [zBotVar p q]`!
      have hnotBot : zBotVar p q ∉ freeVars (psiMatrix p q) := by
        intro hmem
        have := freeVars_psiMatrix_le p q _ hmem
        unfold zBotVar at this; omega
      have hstrip_ex : ∀ (xs : List ℕ) (e : ℕ → AVert L_a L_b) (φ₁ φ₂ : GraphFO),
          (∀ e', eval G e' φ₁ ↔ eval G e' φ₂) →
          (eval G e (existsBlock xs φ₁) ↔ eval G e (existsBlock xs φ₂)) := by
        intro xs
        induction xs with
        | nil => intro e φ₁ φ₂ h; exact h e
        | cons x xs ih =>
          intro e φ₁ φ₂ h
          exact exists_congr fun v => ih (Function.update e x v) φ₁ φ₂ h
      have hbot_eq : ∀ e' : ℕ → AVert L_a L_b,
          eval G e' (forallBlock [zBotVar p q] (psiMatrix p q)) ↔ eval G e' (psiMatrix p q) :=
        fun e' => eval_all_unused G e' (zBotVar p q) (psiMatrix p q) hnotBot
      apply hstrip_ex yBlock env
      intro e₁
      simp only [forallBlock, eval_all]
      exact forall_congr' fun u => hstrip_ex wBlock _ _ _ hbot_eq
  rw [hphi_iff, hphi_iff]
  constructor
  · -- **(1) Acceptance at `a_1 = .left 0`:**
    let s : ℕ → ℕ := fun i => (i * L_a) / (p + 1)
    have hs0 : s 0 = 0 := by simp [s]
    have hsTop : s (p + 1) = L_a := by
      dsimp only [s]
      exact Nat.mul_div_cancel_left L_a (Nat.succ_pos p)
    have hs_le : ∀ i ≤ p + 1, s i ≤ L_a := by
      intro i hi
      calc s i ≤ s (p + 1) := Nat.div_le_div_right (Nat.mul_le_mul_right L_a hi)
        _ = L_a := hsTop
    have hs_mono : ∀ i, s i ≤ s (i + 1) := fun i =>
      Nat.div_le_div_right (Nat.mul_le_mul_right L_a (Nat.le_succ i))
    have hs_step : ∀ i, s (i + 1) - s i ≤ q + 1 := by
      intro i
      have hle : (i + 1) * L_a ≤ i * L_a + (p + 1) * (q + 1) := by
        rw [Nat.add_mul, one_mul]; omega
      have hdiv : s (i + 1) ≤ (i * L_a + (p + 1) * (q + 1)) / (p + 1) :=
        Nat.div_le_div_right hle
      rw [Nat.add_mul_div_left _ _ (show 0 < p + 1 by omega)] at hdiv
      have := hs_mono i
      dsimp only [s] at hdiv this ⊢
      omega
    -- Witness assignment for `y_1..y_p`, `t_1 = v_{L_a}`, `t_2`, `t_3`!
    let yVal : ℕ → AVert L_a L_b := fun k =>
      if hk : k + 1 ≤ p + 1 then .left ⟨s (k + 1), by have := hs_le (k + 1) hk; omega⟩
      else a1 L_a L_b
    have hyBlock_split : existsBlock yBlock (forallBlock [uVar p] (existsBlock wBlock (psiMatrix p q))) =
        existsBlock (varRange 1 p)
          (.ex (t1Var p) (.ex (t2Var p) (.ex (t3Var p)
            (forallBlock [uVar p] (existsBlock wBlock (psiMatrix p q)))))) := by
      have happ : ∀ (l₁ l₂ : List ℕ) (φ : GraphFO),
          existsBlock (l₁ ++ l₂) φ = existsBlock l₁ (existsBlock l₂ φ) := by
        intro l₁; induction l₁ with
        | nil => intros; rfl
        | cons x xs ih => intro l₂ φ; simp [existsBlock, ih]
      exact happ (varRange 1 p) [t1Var p, t2Var p, t3Var p] _
    rw [show core = _ from hyBlock_split]
    apply eval_existsBlock_varRange_intro G 1 p yVal (fun _ => a1 L_a L_b)
    refine ⟨vLa L_a L_b, .t2, .t3, ?_⟩
    simp only [forallBlock, eval_all]
    intro u
    let envBase : ℕ → AVert L_a L_b :=
      Function.update
        (Function.update
          (Function.update
            (Function.update
              (updateRange 1 yVal p (fun _ => a1 L_a L_b))
              (t1Var p) (vLa L_a L_b))
            (t2Var p) .t2)
          (t3Var p) .t3)
        (uVar p) u
    -- Compute values of `envBase` on `yVar p i`, `t1Var p`, `t2Var p`, `t3Var p`, `uVar p`!
    have henv_t1 : envBase (t1Var p) = vLa L_a L_b := by
      dsimp only [envBase, t1Var, t2Var, t3Var, uVar]
      rw [Function.update_of_ne (by omega), Function.update_of_ne (by omega),
        Function.update_of_ne (by omega), Function.update_self]
    have henv_t2 : envBase (t2Var p) = .t2 := by
      dsimp only [envBase, t2Var, t3Var, uVar]
      rw [Function.update_of_ne (by omega), Function.update_of_ne (by omega), Function.update_self]
    have henv_t3 : envBase (t3Var p) = .t3 := by
      dsimp only [envBase, t3Var, uVar]
      rw [Function.update_of_ne (by omega), Function.update_self]
    have henv_u : envBase (uVar p) = u := by
      dsimp only [envBase]; rw [Function.update_self]
    have henv_y : ∀ (i : ℕ) (hi : i ≤ p + 1), envBase (yVar p i) = .left ⟨s i, by have := hs_le i hi; omega⟩ := by
      intro i hi
      unfold yVar
      by_cases hi0 : i = 0
      · subst hi0
        simp only [↓reduceIte]
        dsimp only [envBase, t1Var, t2Var, t3Var, uVar]
        rw [Function.update_of_ne (by omega), Function.update_of_ne (by omega),
          Function.update_of_ne (by omega), Function.update_of_ne (by omega), updateRange_apply]
        simp [a1, hs0]
      · by_cases hip : i ≤ p
        · simp only [hi0, ↓reduceIte, hip]
          dsimp only [envBase, t1Var, t2Var, t3Var, uVar]
          rw [Function.update_of_ne (by omega), Function.update_of_ne (by omega),
            Function.update_of_ne (by omega), Function.update_of_ne (by omega), updateRange_apply]
          have hrng : 1 ≤ i ∧ i < 1 + p := ⟨by omega, by omega⟩
          simp only [hrng, and_self, ↓reduceIte, yVal]
          have hsub : i - 1 + 1 = i := by omega
          have hle' : i - 1 + 1 ≤ p + 1 := by omega
          simp only [hle', ↓reduceDIte]
          congr 1; exact Fin.ext (by dsimp; rw [hsub])
        · have hieq : i = p + 1 := by omega
          subst hieq
          simp only [hi0, ↓reduceIte, hip]
          change envBase (t1Var p) = _
          rw [henv_t1]
          unfold vLa
          congr 1; exact Fin.ext hsTop.symm
    -- Split into the two regimes: `p + 1 ≤ L_a` vs `L_a < p + 1`!
    by_cases hge : p + 1 ≤ L_a
    · -- Regime 1 (`L_a ≥ p + 1`): `s` is strictly increasing, so at most one `i ≤ p` has `u = y_i`!
      have hs_strict : ∀ i, s i < s (i + 1) := by
        intro i
        have h1 : i * L_a + (p + 1) * 1 ≤ (i + 1) * L_a := by
          rw [mul_one, Nat.add_mul i 1 L_a, one_mul]; omega
        have h2 := Nat.div_le_div_right (c := p + 1) h1
        rw [Nat.add_mul_div_left _ _ (show 0 < p + 1 by omega)] at h2
        dsimp only [s] at h2 ⊢; omega
      have hs_inj : ∀ i₁ i₂, s i₁ = s i₂ → i₁ = i₂ := by
        intro i₁ i₂ hEq
        by_contra hne
        rcases lt_or_gt_of_ne hne with hlt | hgt
        · have : s i₁ < s i₂ := by
            have hstep : ∀ d, s i₁ < s (i₁ + 1 + d) := by
              intro d; induction d with
              | zero => exact hs_strict i₁
              | succ d ih => exact lt_trans ih (hs_strict _)
            have heq' : i₂ = i₁ + 1 + (i₂ - i₁ - 1) := by omega
            rw [heq']; exact hstep _
          omega
        · have : s i₂ < s i₁ := by
            have hstep : ∀ d, s i₂ < s (i₂ + 1 + d) := by
              intro d; induction d with
              | zero => exact hs_strict i₂
              | succ d ih => exact lt_trans ih (hs_strict _)
            have heq' : i₁ = i₂ + 1 + (i₁ - i₂ - 1) := by omega
            rw [heq']; exact hstep _
          omega
      by_cases hex : ∃ (i : ℕ) (hi : i ≤ p), u = .left ⟨s i, by have := hs_le i (by omega); omega⟩
      · rcases hex with ⟨i₀, hi0_le, hu_eq⟩
        let wVal : ℕ → AVert L_a L_b := fun k =>
          .left ⟨min (s i₀ + k + 1) (s (i₀ + 1)), by have := hs_le (i₀ + 1) (by omega); omega⟩
        apply eval_existsBlock_varRange_intro G (p + 5) q wVal envBase
        set envF := updateRange (p + 5) wVal q envBase
        have henvF_lt : ∀ x < p + 5, envF x = envBase x := fun x hx => by
          dsimp only [envF]; rw [updateRange_apply]
          have hnot : ¬ (p + 5 ≤ x ∧ x < p + 5 + q) := by omega
          simp [hnot]
        unfold psiMatrix
        rw [eval_and, eval_conjRange]
        refine ⟨?_, fun i hi => ?_⟩
        · -- `triFormula` holds on `(vLa, t2, t3)`!
          unfold triFormula
          simp only [eval_and, eval_neq, eval,
            henvF_lt (t1Var p) (by unfold t1Var; omega),
            henvF_lt (t2Var p) (by unfold t2Var; omega),
            henvF_lt (t3Var p) (by unfold t3Var; omega),
            henv_t1, henv_t2, henv_t3]
          refine ⟨⟨⟨show AAdj L_a L_b (vLa L_a L_b) .t2 from rfl,
                    show AAdj L_a L_b .t2 .t3 from trivial⟩,
                   show AAdj L_a L_b .t3 (vLa L_a L_b) from rfl⟩,
                  ⟨⟨by simp [vLa], by simp⟩, by simp [vLa]⟩⟩
        · rw [eval_imp, eval,
            henvF_lt (uVar p) (by unfold uVar; omega),
            henvF_lt (yVar p i) (by unfold yVar; split_ifs <;> omega),
            henv_u, henv_y i (by omega)]
          intro huy
          have hi_eq : i = i₀ := by
            rw [hu_eq] at huy
            have hv := congrArg (fun v : AVert L_a L_b => match v with | .left j => j.1 | _ => 0) huy
            exact hs_inj i i₀ hv.symm
          subst hi_eq
          let r := s (i + 1) - s i
          have hr_pos : 1 ≤ r := by have := hs_strict i; omega
          have hr_le : r ≤ q + 1 := hs_step i
          apply eval_pathLe_of_r G envF (uVar p) (yVar p (i + 1)) (p + 5) q r hr_le
          have huF : envF (uVar p) = .left ⟨s i, by have := hs_le i (by omega); omega⟩ := by
            rw [henvF_lt (uVar p) (by unfold uVar; omega), henv_u, hu_eq]
          have hzF : envF (yVar p (i + 1)) = .left ⟨s (i + 1), by have := hs_le (i + 1) (by omega); omega⟩ := by
            rw [henvF_lt (yVar p (i + 1)) (by unfold yVar; split_ifs <;> omega), henv_y (i + 1) (by omega)]
          have hwF : ∀ k < q, envF (p + 5 + k) = wVal k := fun k hk => by
            dsimp only [envF]; rw [updateRange_apply]
            have hcond : p + 5 ≤ p + 5 + k ∧ p + 5 + k < p + 5 + q := ⟨by omega, by omega⟩
            have hsub : p + 5 + k - (p + 5) = k := by omega
            simp [hcond, hsub]
          match hr_val : r with
          | 0 => omega
          | 1 =>
            simp only [pathExact, eval, huF, hzF]
            exact Or.inl (by dsimp [r] at hr_val ⊢; omega)
          | 2 =>
            simp only [pathExact, eval_and, eval, huF, hzF]
            have hw0 : envF (p + 5) = wVal 0 := by simpa using hwF 0 (by omega)
            rw [hw0]
            have hmin0 : min (s i + 0 + 1) (s (i + 1)) = s i + 1 := by dsimp [r] at hr_val; omega
            constructor
            · exact Or.inl (by dsimp [wVal]; omega)
            · exact Or.inl (by dsimp [wVal]; dsimp [r] at hr_val; omega)
          | m + 3 =>
            simp only [pathExact, eval_and, eval]
            constructor
            · apply eval_pathExact_chain_of_adj G envF (uVar p) (p + 5) (m + 1)
              · rw [huF, show envF (p + 5) = wVal 0 by simpa using hwF 0 (by omega)]
                exact Or.inl (by dsimp [wVal]; dsimp [r] at hr_val; omega)
              · intro j hj
                rw [hwF j (by omega), show p + 5 + j + 1 = p + 5 + (j + 1) by omega, hwF (j + 1) (by omega)]
                exact Or.inl (by dsimp [wVal]; dsimp [r] at hr_val; omega)
            · rw [show p + 5 + m + 1 = p + 5 + (m + 1) by omega, hwF (m + 1) (by omega), hzF]
              exact Or.inl (by dsimp [wVal]; dsimp [r] at hr_val; omega)
      · -- `u` is none of `y_0, …, y_p`: all implications are vacuously true for `wVal := fun _ => a1`!
        apply eval_existsBlock_varRange_intro G (p + 5) q (fun _ => a1 L_a L_b) envBase
        set envF := updateRange (p + 5) (fun _ => a1 L_a L_b) q envBase
        have henvF_lt : ∀ x < p + 5, envF x = envBase x := fun x hx => by
          dsimp only [envF]; rw [updateRange_apply]
          have hnot : ¬ (p + 5 ≤ x ∧ x < p + 5 + q) := by omega
          simp [hnot]
        unfold psiMatrix
        rw [eval_and, eval_conjRange]
        refine ⟨?_, fun i hi => ?_⟩
        · unfold triFormula
          simp only [eval_and, eval_neq, eval,
            henvF_lt (t1Var p) (by unfold t1Var; omega),
            henvF_lt (t2Var p) (by unfold t2Var; omega),
            henvF_lt (t3Var p) (by unfold t3Var; omega),
            henv_t1, henv_t2, henv_t3]
          refine ⟨⟨⟨show AAdj L_a L_b (vLa L_a L_b) .t2 from rfl,
                    show AAdj L_a L_b .t2 .t3 from trivial⟩,
                   show AAdj L_a L_b .t3 (vLa L_a L_b) from rfl⟩,
                  ⟨⟨by simp [vLa], by simp⟩, by simp [vLa]⟩⟩
        · rw [eval_imp, eval,
            henvF_lt (uVar p) (by unfold uVar; omega),
            henvF_lt (yVar p i) (by unfold yVar; split_ifs <;> omega),
            henv_u, henv_y i (by omega)]
          intro huy
          exact absurd ⟨i, hi, huy⟩ hex
    · -- Regime 2 (`L_a < p + 1`): every step `s (i + 1) - s i ∈ {0, 1}`, so `u = y_{i+1} ∨ Adj u y_{i+1}` holds directly!
      have hs_01 : ∀ i, s (i + 1) - s i ≤ 1 := by
        intro i
        have h1 : (i + 1) * L_a ≤ i * L_a + (p + 1) * 1 := by rw [Nat.add_mul, one_mul, mul_one]; omega
        have h2 := Nat.div_le_div_right (c := p + 1) h1
        rw [Nat.add_mul_div_left _ _ (show 0 < p + 1 by omega)] at h2
        dsimp only [s] at h2 ⊢; omega
      apply eval_existsBlock_varRange_intro G (p + 5) q (fun _ => a1 L_a L_b) envBase
      set envF := updateRange (p + 5) (fun _ => a1 L_a L_b) q envBase
      have henvF_lt : ∀ x < p + 5, envF x = envBase x := fun x hx => by
        dsimp only [envF]; rw [updateRange_apply]
        have hnot : ¬ (p + 5 ≤ x ∧ x < p + 5 + q) := by omega
        simp [hnot]
      unfold psiMatrix
      rw [eval_and, eval_conjRange]
      refine ⟨?_, fun i hi => ?_⟩
      · unfold triFormula
        simp only [eval_and, eval_neq, eval,
          henvF_lt (t1Var p) (by unfold t1Var; omega),
          henvF_lt (t2Var p) (by unfold t2Var; omega),
          henvF_lt (t3Var p) (by unfold t3Var; omega),
          henv_t1, henv_t2, henv_t3]
        refine ⟨⟨⟨show AAdj L_a L_b (vLa L_a L_b) .t2 from rfl,
                  show AAdj L_a L_b .t2 .t3 from trivial⟩,
                 show AAdj L_a L_b .t3 (vLa L_a L_b) from rfl⟩,
                ⟨⟨by simp [vLa], by simp⟩, by simp [vLa]⟩⟩
      · rw [eval_imp, eval,
          henvF_lt (uVar p) (by unfold uVar; omega),
          henvF_lt (yVar p i) (by unfold yVar; split_ifs <;> omega),
          henv_u, henv_y i (by omega)]
        intro huy
        have huF : envF (uVar p) = .left ⟨s i, by have := hs_le i (by omega); omega⟩ := by
          rw [henvF_lt (uVar p) (by unfold uVar; omega), henv_u, huy]
        have hzF : envF (yVar p (i + 1)) = .left ⟨s (i + 1), by have := hs_le (i + 1) (by omega); omega⟩ := by
          rw [henvF_lt (yVar p (i + 1)) (by unfold yVar; split_ifs <;> omega), henv_y (i + 1) (by omega)]
        have hstep := hs_01 i
        have hmono := hs_mono i
        by_cases heq : s i = s (i + 1)
        · apply eval_pathLe_of_r G envF (uVar p) (yVar p (i + 1)) (p + 5) q 0 (by omega)
          simp only [pathExact, eval, huF, hzF]
          congr 1; exact Fin.ext heq
        · apply eval_pathLe_of_r G envF (uVar p) (yVar p (i + 1)) (p + 5) q 1 (by omega)
          simp only [pathExact, eval, huF, hzF]
          exact Or.inl (by dsimp; omega)
  · -- **(2) Rejection at `b_1 = .right 0`:**
    intro hcore
    rcases eval_existsBlock_elim G yBlock (fun _ => b1 L_a L_b hb) _ hcore with ⟨envY, hYagree, hallU⟩
    have hx0 : envY 0 = b1 L_a L_b hb := by
      apply hYagree 0
      simp only [yBlock, varRange, t1Var, t2Var, t3Var, List.mem_append, List.mem_map,
        List.mem_range, List.mem_cons, List.not_mem_nil, or_false]
      omega
    simp only [forallBlock, eval_all] at hallU
    -- Helper: instantiate `u := envY (yVar p i)` to get `tri` and `ReachWithin G (q + 1)`!
    have hstep_reach : ∀ i ≤ p,
        (envY (t1Var p) = vLa L_a L_b ∨ envY (t1Var p) = .t2 ∨ envY (t1Var p) = .t3) ∧
        ReachWithin G (q + 1) (envY (yVar p i)) (envY (yVar p (i + 1))) := by
      intro i hi
      have hexW := hallU (envY (yVar p i))
      rcases eval_existsBlock_elim G wBlock _ _ hexW with ⟨envW, hWagree, hpsi⟩
      have hW_lt : ∀ x < p + 4, envW x = envY x := fun x hx => by
        have hnotW : x ∉ wBlock := by
          simp only [wBlock, varRange, List.mem_map, List.mem_range]
          rintro ⟨k, _, rfl⟩; omega
        rw [hWagree x hnotW, Function.update_of_ne (show x ≠ uVar p by unfold uVar; omega)]
      have hWu : envW (uVar p) = envY (yVar p i) := by
        have hnotW : uVar p ∉ wBlock := by
          simp only [wBlock, varRange, uVar, List.mem_map, List.mem_range]
          rintro ⟨k, _, hk⟩; omega
        rw [hWagree (uVar p) hnotW, Function.update_self]
      unfold psiMatrix at hpsi
      rw [eval_and, eval_conjRange] at hpsi
      rcases hpsi with ⟨htri, hconj⟩
      unfold triFormula at htri
      simp only [eval_and, eval_neq, eval,
        hW_lt (t1Var p) (by unfold t1Var; omega),
        hW_lt (t2Var p) (by unfold t2Var; omega),
        hW_lt (t3Var p) (by unfold t3Var; omega)] at htri
      have ht1_mem : envY (t1Var p) = vLa L_a L_b ∨ envY (t1Var p) = .t2 ∨ envY (t1Var p) = .t3 :=
        A_graph_unique_triangle htri.1.1.1 htri.1.1.2 htri.1.2
      have himp := hconj i hi
      rw [eval_imp, eval, hWu, hW_lt (yVar p i) (by unfold yVar; split_ifs <;> omega)] at himp
      have hpath := himp rfl
      have hreach := eval_pathLe_imp_reachWithin G envW (uVar p) (yVar p (i + 1)) (p + 5) q hpath
      rw [hWu, hW_lt (yVar p (i + 1)) (by unfold yVar; split_ifs <;> omega)] at hreach
      exact ⟨ht1_mem, hreach⟩
    have ht1_in_T : envY (t1Var p) = vLa L_a L_b ∨ envY (t1Var p) = .t2 ∨ envY (t1Var p) = .t3 :=
      (hstep_reach 0 (Nat.zero_le p)).1
    -- Chain `ReachWithin G (q + 1)` across `i = 0, …, p`!
    have hchain : ∀ k ≤ p + 1, ReachWithin G (k * (q + 1)) (envY (yVar p 0)) (envY (yVar p k)) := by
      intro k
      induction k with
      | zero => intro _; exact ReachWithin.refl G (0 * (q + 1)) _
      | succ m ih =>
        intro hm
        have h1 := ih (by omega)
        have h2 := (hstep_reach m (by omega)).2
        have h3 := h1.trans h2
        have hmul : m * (q + 1) + (q + 1) = (m + 1) * (q + 1) := by ring
        rwa [hmul] at h3
    have htotal := hchain (p + 1) le_rfl
    have hy0_eq : envY (yVar p 0) = b1 L_a L_b hb := by simp [yVar, hx0]
    have hyp1_eq : envY (yVar p (p + 1)) = envY (t1Var p) := by
      unfold yVar t1Var; simp
    rw [hy0_eq, hyp1_eq] at htotal
    rcases htotal with ⟨k, hk_le, hwalk⟩
    have hLb_le : L_b ≤ k := A_graph_b1_to_triangle_ge hb ht1_in_T hwalk
    omega

end AcceptanceThreshold

/-! ## Section 5: Minimal `n = 3` Witness, Uniform Refutation (`∀ n ≥ 3`), & Anti-Vacuity Checks -/

section MainRefutationsAndAxioms

/-- **Minimal `n = 3` Counterexample (`COUNTEREXAMPLE.md` §3.1):**
Finite connected max-degree-3 graph `A_3 = A(324, 326)` (`|V| = 653`) and `Σ_3`-formula
`phi 3 17 17` of quantifier depth `d = 38`, with `D_1 = 38 * 2^3 = 304 < 324 < 326`:
isomorphic `304`-spheres around `a_1` and `b_1`, yet `A_3 ⊨ phi(a_1)` and `A_3 ⊭ phi(b_1)`. -/
theorem minimal_n3_counterexample :
    let hb : 1 ≤ 326 := by omega
    let G := A_graph 324 326
    let φ := phi 3 17 17
    Fintype.card (AVert 324 326) = 653 ∧
    IsConnected G ∧
    MaxDegreeLe G 3 ∧
    IsSigmaN 3 φ ∧
    quantifierDepth φ = 38 ∧
    (∀ v ∈ freeVars φ, v = 0) ∧
    SphereIso G (38 * 2 ^ 3) (a1 324 326) (b1 324 326 hb) ∧
    eval G (fun _ => a1 324 326) φ ∧
    ¬ eval G (fun _ => b1 324 326 hb) φ := by
  intro hb G φ
  have hacc := acceptance_threshold_lemma 3 17 17 324 326
    le_rfl (by omega) (by omega) (by omega) (by omega) (by omega)
  exact ⟨aVert_card 324 326,
    A_graph_connected 324 326,
    A_graph_max_degree_le_3 324 326 hb,
    phi_isSigmaN 3 17 17 le_rfl (by omega),
    phi_quantifierDepth 3 17 17 le_rfl,
    phi_freeVars_subset_zero 3 17 17,
    A_graph_sphere_iso hb (by omega) (by omega),
    hacc.1, hacc.2⟩

private lemma lt_two_pow_add_three (n : ℕ) : n + 1 < 2 ^ (n + 3) := by
  induction n with
  | zero => decide
  | succ k ih =>
    have hpow : 2 ^ (k + 1 + 3) = 2 * 2 ^ (k + 3) := by
      rw [show k + 1 + 3 = (k + 3) + 1 by omega, pow_succ]; ring
    omega

/-- **Main Theorem (Uniform Refutation for EVERY `n ≥ 3`, `COUNTEREXAMPLE.md` §3.2):**
For EVERY `n ≥ 3`, taking `p = q = 2^(n+2)`, `L_a = (2^(n+2) + 1)^2`, `L_b = L_a + 2`,
and `d = 2^(n+3) + n + 1`, the finite connected max-degree-3 graph `A(L_a, L_b)` and the
`Σ_n`-formula `phi n p q` of quantifier depth `d` satisfy:
- `SphereIso (A_graph L_a L_b) (d * 2^n) a_1 b_1`, yet
- `eval (A_graph L_a L_b) (fun _ => a_1) (phi n p q)` and `¬ eval (A_graph L_a L_b) (fun _ => b_1) (phi n p q)`. -/
theorem uniform_refutation_all_n_ge_3 (n : ℕ) (hn : 3 ≤ n) :
    ∃ (L_a L_b : ℕ) (hb : 1 ≤ L_b) (d : ℕ) (φ : GraphFO),
      IsConnected (A_graph L_a L_b) ∧
      MaxDegreeLe (A_graph L_a L_b) 3 ∧
      IsSigmaN n φ ∧
      quantifierDepth φ = d ∧
      (∀ v ∈ freeVars φ, v = 0) ∧
      SphereIso (A_graph L_a L_b) (d * 2 ^ n) (a1 L_a L_b) (b1 L_a L_b hb) ∧
      eval (A_graph L_a L_b) (fun _ => a1 L_a L_b) φ ∧
      ¬ eval (A_graph L_a L_b) (fun _ => b1 L_a L_b hb) φ := by
  let p := 2 ^ (n + 2)
  let L_a := (p + 1) * (p + 1)
  let L_b := L_a + 2
  let d := p + p + n + 1
  have hp1 : 1 ≤ p := Nat.one_le_pow _ _ (by decide)
  have ha1 : 1 ≤ L_a := by dsimp [L_a]; nlinarith
  have hb1 : 1 ≤ L_b := by dsimp [L_b]; omega
  have hD_lt : d * 2 ^ n < L_a := by
    have hlt : n + 1 < 2 ^ (n + 3) := lt_two_pow_add_three n
    have h2p : p + p = 2 ^ (n + 3) := by
      dsimp [p]; rw [show n + 3 = (n + 2) + 1 by omega, pow_succ]; ring
    have hd_lt : d < 2 * 2 ^ (n + 3) := by dsimp [d]; omega
    have hmul : d * 2 ^ n < (2 * 2 ^ (n + 3)) * 2 ^ n :=
      Nat.mul_lt_mul_of_pos_right hd_lt (Nat.pow_pos (by decide))
    have hpow_eq : (2 * 2 ^ (n + 3)) * 2 ^ n = p * p := by
      dsimp [p]
      calc (2 * 2 ^ (n + 3)) * 2 ^ n
          = 2 ^ (n + 4) * 2 ^ n := by rw [show n + 4 = (n + 3) + 1 by omega, pow_succ]; ring
        _ = 2 ^ ((n + 4) + n) := (pow_add 2 (n + 4) n).symm
        _ = 2 ^ ((n + 2) + (n + 2)) := by congr 1; omega
        _ = 2 ^ (n + 2) * 2 ^ (n + 2) := pow_add 2 (n + 2) (n + 2)
    have hpp_lt : p * p < L_a := by dsimp [L_a]; nlinarith
    omega
  have hacc := acceptance_threshold_lemma n p p L_a L_b hn hp1 hp1 ha1 le_rfl (by dsimp [L_b]; omega)
  refine ⟨L_a, L_b, hb1, d, phi n p p,
    A_graph_connected L_a L_b,
    A_graph_max_degree_le_3 L_a L_b hb1,
    phi_isSigmaN n p p hn hp1,
    phi_quantifierDepth n p p hn,
    phi_freeVars_subset_zero n p p,
    A_graph_sphere_iso hb1 hD_lt (by dsimp [L_b]; omega),
    hacc.1, hacc.2⟩

/-- **Direct Negation of Kuske–Lohrey's Conjecture (`arXiv:0810.4998v1`, `1.tex` L2016–2028):**
For EVERY `n ≥ 3`, the conjecture is false already for `k = 1` free variable on finite connected
undirected graphs of maximum degree `≤ 3`. -/
theorem refute_kuske_lohrey_conjecture (n : ℕ) (hn : 3 ≤ n) :
    ¬ (∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        IsConnected G → MaxDegreeLe G 3 →
        ∀ (a b : V) (d D : ℕ), d * 2 ^ n ≤ D → SphereIso G D a b →
        ∀ (φ : GraphFO), IsSigmaN n φ → quantifierDepth φ ≤ d → (∀ v ∈ freeVars φ, v = 0) →
          (eval G (fun _ => a) φ ↔ eval G (fun _ => b) φ)) := by
  intro hconj
  rcases uniform_refutation_all_n_ge_3 n hn with
    ⟨L_a, L_b, hb, d, φ, hconn, hdeg, hsig, hqd, hfv, hiso, ha, hnb⟩
  have hiff := hconj (AVert L_a L_b) (A_graph L_a L_b) hconn hdeg
    (a1 L_a L_b) (b1 L_a L_b hb) d (d * 2 ^ n) le_rfl hiso φ hsig (le_of_eq hqd) hfv
  exact hnb (hiff.mp ha)

/-- **Anti-Vacuity Sanity Check 1 (`Σ_0` locality holds):**
For EVERY `D ≥ 0` and EVERY quantifier-free (`Σ_0`) formula `φ(x_1)` with `freeVars φ ⊆ {0}`,
pointed `D`-sphere isomorphism genuinely DOES preserve `eval G (fun _ => a) φ ↔ eval G (fun _ => b) φ`. -/
theorem sanity_sigma0_locality_holds {V : Type} (G : SimpleGraph V) (D : ℕ) (a b : V)
    (hiso : SphereIso G D a b) (φ : GraphFO) (hqf : quantifierDepth φ = 0)
    (hfv : ∀ v ∈ freeVars φ, v = 0) :
    eval G (fun _ => a) φ ↔ eval G (fun _ => b) φ := by
  rcases hiso with ⟨e, he0, headj⟩
  induction φ with
  | eq x y =>
    simp [eval]
  | edge x y =>
    have h := headj ⟨a, self_mem_sphere G D a⟩ ⟨a, self_mem_sphere G D a⟩
    rw [he0] at h
    exact h
  | neg φ ih =>
    exact not_congr (ih hqf hfv)
  | or φ ψ ih₁ ih₂ =>
    simp only [quantifierDepth, Nat.max_eq_zero_iff] at hqf
    exact or_congr
      (ih₁ hqf.1 (fun v hv => hfv v (Finset.mem_union_left _ hv)))
      (ih₂ hqf.2 (fun v hv => hfv v (Finset.mem_union_right _ hv)))
  | ex _ _ =>
    simp [quantifierDepth] at hqf

/-- **Anti-Vacuity Sanity Check 2 (Small Regime `L_a < p + 1`):**
Verifies our acceptance threshold lemma also exercises the `L_a < p + 1` branch (`L_a = 2, p = 2, q = 1, L_b = 7`). -/
theorem sanity_small_La_regime :
    eval (A_graph 2 7) (fun _ => a1 2 7) (phi 3 2 1) ∧
    ¬ eval (A_graph 2 7) (fun _ => b1 2 7 (by omega)) (phi 3 2 1) :=
  acceptance_threshold_lemma 3 2 1 2 7 le_rfl (by omega) (by omega) (by omega) (by omega) (by omega)

end MainRefutationsAndAxioms

#print axioms eval_congr_freeVars
#print axioms dist_le_iff_reachWithin
#print axioms aVert_card
#print axioms A_graph_connected
#print axioms A_graph_max_degree_le_3
#print axioms A_graph_unique_triangle
#print axioms A_graph_sphere_iso
#print axioms phi_quantifierDepth
#print axioms phi_isSigmaN
#print axioms phi_freeVars_subset_zero
#print axioms acceptance_threshold_lemma
#print axioms minimal_n3_counterexample
#print axioms uniform_refutation_all_n_ge_3
#print axioms refute_kuske_lohrey_conjecture
#print axioms sanity_sigma0_locality_holds
#print axioms sanity_small_La_regime

end OpenMath.Kuske2008SigmaNGaifman
