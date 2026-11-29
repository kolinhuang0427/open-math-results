import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Monotone
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Push
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.IntervalCases

/-!
# Unconditional Proof of Valiant's (1992) Conjecture 1 via Strictly Upper Triangular Submatrices

This file provides a complete, self-contained, axiom-free Lean 4 formalization of the proof in
`targets/valiant-1992-depth3-cyclic-shifts/PROOF.md`, unconditionally settling **Conjecture 1** of:

- **Leslie G. Valiant (1992)**, *"Why is Boolean Complexity Theory Difficult?"*, in
  *Boolean Function Complexity* (M. S. Paterson, ed.), LMS Lecture Note Series Vol. 169,
  Cambridge University Press, pp. 84–94 (`doi:10.1017/CBO9780511526633.008`), Conjecture 1.
- **Søren Riis (2007)**, *"Information flows, graphs and their guessing numbers"*,
  *Electron. J. Combin.* 14(1), #R44 (`doi:10.37236/962`), §§7–8, pp. 8–10.
- **Peyman Afshani, Casper Benjamin Freksen, Lior Kamma, and Kasper Green Larsen (2019)**,
  *"Lower Bounds for Multiplication via Network Coding"*, `arXiv:1902.10935v1`, `con:v1`.

## Main Results Formalized

1. **Exact Formal Model (`§1`):**
   - Bipartite graphs `BipartiteGraph n`, neighborhoods, degrees, edge count, transpose.
   - Permuted digraph `G^π` (Riis 2007 §8), loop-free acyclic induced subdigraphs, directed cycles.
   - Public-broadcast protocols (`BroadcastProtocol`), Valiant common-node circuits
     (`CommonNodeCircuit`), and Riis guessing strategies (`GuessingStrategy` & `winningInputs`).
   - Strictly upper triangular zero-submatrices (`HasZeroUpperTri`).
2. **Core Structural Lemmas (`§2`):**
   - `lemma1_upperTri_implies_bounds`: a `k × k` strictly upper triangular zero-submatrix yields
     a permutation `π` such that over EVERY finite alphabet `A` with `|A| = s ≥ 2`:
     (1) `G^π` contains a loop-free acyclic induced subdigraph of size `k` (no directed cycles),
     (2) every public-broadcast protocol realizing `π` uses `w ≥ s ^ k` messages and every
         common-node circuit computing `π` uses `m ≥ k` common nodes,
     (3) every guessing strategy for `G^π` succeeds on at most `s ^ (n - k)` inputs (i.e.,
         success probability `≤ s ^ (-k)`, guessing number `≤ n - k`).
   - `lemma2_ordering_excess`: reverse-greedy ordering–excess characterization.
   - `lemma3_transpose_duality`: transpose symmetry of `HasZeroUpperTri`.
3. **Self-Contained Concentration (`§3`):**
   - `lemma4_hoeffding`: Hoeffding's lemma for finite-valued zero-mean bounded random variables.
   - `lemma5_mcdiarmid`: McDiarmid's bounded-differences inequality on uniform product spaces.
4. **Master Probabilistic Lemma & Calculus Bound (`§4`):**
   - `lemma6_random_bucket_ordering`: unified random `M`-bucket ordering with high-degree trimming
     (covering both Case (A) bounded `Y`-degree and Case (B) arbitrary degree).
   - `lemma7_max_fd`: exact global maximum `γ_d = (d - 1) * d ^ (-d / (d - 1))` of
     `f_d(p) = 1 - (1 - p)^d - p` on `[0, 1]`, plus rational bounds `γ_3 < 77 / 200` and
     `γ_4 < 189 / 400`.
5. **Main Theorems (`§5`):**
   - `theorem1_valiant_conj1`: **Valiant (1992) Conjecture 1** — for every `n ≥ 2223` and every
     bipartite graph with `Δ(Y) ≤ 3` or `Δ(X) ≤ 3`, there exists `π` with `k > n / 2` achieving
     all three lower bounds over every alphabet `s ≥ 2` (in particular, no circuit with `≤ n / 2`
     common nodes computes `π`).
   - `theorem2_degree4`: extension to `Δ(Y) ≤ 4` or `Δ(X) ≤ 4` (`n ≥ 94815`).
   - `theorem3_sparse_3n`: arbitrary-degree sparse graphs with `|E| ≤ 3n` (`n ≥ 590000`).
   - `theorem4_general_average_degree`: general average degree `d ≥ 2`, asymptotic rate
     `α_d = 1 - (d - 1) * d ^ (-d / (d - 1))` (giving `(1 - 2 / (3√3) - δ) n` for `d = 3`).
   - `small_n_counterexamples`: explicit degree-`≤ 3` bipartite graphs for every `n ∈ {1..6}`
     that realize ALL `n!` permutations with `≤ n / 2` Boolean common bits.
-/

namespace OpenMath.Valiant1992Depth3Permutations

open scoped BigOperators
open Classical

/-! ## §1. Formal Model (Valiant 1992 / Riis 2007 / AFKL 2019) -/

/-- A bipartite graph `Γ = (X, Y, E)` with `|X| = |Y| = n`. -/
structure BipartiteGraph (n : ℕ) where
  adj : Fin n → Fin n → Prop

namespace BipartiteGraph

/-- Transpose `Γᵀ = (Y, X, Eᵀ)` with `(y, x) ∈ Eᵀ ↔ (x, y) ∈ E`. -/
def transpose {n : ℕ} (G : BipartiteGraph n) : BipartiteGraph n where
  adj y x := G.adj x y

/-- Direct input neighborhood `N_Γ(y) ⊆ X` of output `y ∈ Y`. -/
noncomputable def nbhdY {n : ℕ} (G : BipartiteGraph n) (y : Fin n) : Finset (Fin n) :=
  Finset.univ.filter fun x => G.adj x y

/-- Direct output neighborhood `N_Γ(x) ⊆ Y` of input `x ∈ X`. -/
noncomputable def nbhdX {n : ℕ} (G : BipartiteGraph n) (x : Fin n) : Finset (Fin n) :=
  Finset.univ.filter fun y => G.adj x y

noncomputable def degY {n : ℕ} (G : BipartiteGraph n) (y : Fin n) : ℕ :=
  (G.nbhdY y).card

noncomputable def degX {n : ℕ} (G : BipartiteGraph n) (x : Fin n) : ℕ :=
  (G.nbhdX x).card

/-- Total number of edges `|E(Γ)|`. -/
noncomputable def edgeCount {n : ℕ} (G : BipartiteGraph n) : ℕ :=
  ∑ y : Fin n, G.degY y

lemma mem_nbhdY {n : ℕ} (G : BipartiteGraph n) {x y : Fin n} :
    x ∈ G.nbhdY y ↔ G.adj x y := by
  simp [nbhdY]

lemma mem_nbhdX {n : ℕ} (G : BipartiteGraph n) {x y : Fin n} :
    y ∈ G.nbhdX x ↔ G.adj x y := by
  simp [nbhdX]

lemma edgeCount_eq_sum_degX {n : ℕ} (G : BipartiteGraph n) :
    G.edgeCount = ∑ x : Fin n, G.degX x := by
  unfold edgeCount degY degX nbhdY nbhdX
  simp_rw [Finset.card_filter]
  exact Finset.sum_comm

/-- Bounded `Y`-degree `Δ(Y) ≤ d`. -/
def MaxDegY {n : ℕ} (G : BipartiteGraph n) (d : ℕ) : Prop :=
  ∀ y : Fin n, G.degY y ≤ d

/-- Bounded `X`-degree `Δ(X) ≤ d`. -/
def MaxDegX {n : ℕ} (G : BipartiteGraph n) (d : ℕ) : Prop :=
  ∀ x : Fin n, G.degX x ≤ d

/-- Bounded maximum degree `Δ(Γ) ≤ d`. -/
def MaxDeg {n : ℕ} (G : BipartiteGraph n) (d : ℕ) : Prop :=
  G.MaxDegX d ∧ G.MaxDegY d

lemma edgeCount_le_of_maxDegY {n d : ℕ} {G : BipartiteGraph n} (h : G.MaxDegY d) :
    G.edgeCount ≤ d * n := by
  calc G.edgeCount = ∑ y : Fin n, G.degY y := rfl
    _ ≤ ∑ _y : Fin n, d := Finset.sum_le_sum fun y _ => h y
    _ = d * n := by simp [mul_comm]

lemma transpose_maxDegY_iff {n d : ℕ} (G : BipartiteGraph n) :
    G.transpose.MaxDegY d ↔ G.MaxDegX d := Iff.rfl

/-- Permuted digraph `G^π` (Riis 2007 §8, p. 10): `(u, v) ∈ E^π ↔ (u, π⁻¹(v)) ∈ E`.
Equivalently `(i, π(j)) ∈ E^π ↔ (i, j) ∈ E`. -/
def permEdge {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n)) (u v : Fin n) : Prop :=
  G.adj u (π.symm v)

lemma permEdge_apply {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n)) (i j : Fin n) :
    G.permEdge π i (π j) ↔ G.adj i j := by
  simp [permEdge]

/-- `G^π` contains a loop-free acyclic induced subdigraph of size `k`, witnessed by a
topological ordering `a : Fin k ↪ Fin n` whose arcs inside `range a` are strictly forward. -/
def HasAcyclicSubdigraph {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n)) (k : ℕ) : Prop :=
  ∃ a : Fin k ↪ Fin n, ∀ r q : Fin k, q ≤ r → ¬ G.permEdge π (a r) (a q)

/-- Every induced subdigraph with a strictly forward ordering is loop-free and has no directed cycles. -/
lemma no_directed_cycle_of_acyclic {n k : ℕ} {G : BipartiteGraph n} {π : Equiv.Perm (Fin n)}
    {a : Fin k ↪ Fin n} (hord : ∀ r q : Fin k, q ≤ r → ¬ G.permEdge π (a r) (a q)) :
    (∀ r : Fin k, ¬ G.permEdge π (a r) (a r)) ∧
    ∀ (m : ℕ) (hm : 0 < m) (c : Fin m → Fin k),
      ¬ ∀ i : Fin m, G.permEdge π (a (c i)) (a (c ⟨(i.val + 1) % m, Nat.mod_lt _ hm⟩)) := by
  refine ⟨fun r => hord r r le_rfl, fun m hm c hcyc => ?_⟩
  have hne : (Finset.univ : Finset (Fin m)).Nonempty := ⟨⟨0, hm⟩, Finset.mem_univ _⟩
  obtain ⟨i₀, _, hmax⟩ := Finset.exists_max_image Finset.univ (fun i => (c i).val) hne
  let i₁ : Fin m := ⟨(i₀.val + 1) % m, Nat.mod_lt _ hm⟩
  have hle : c i₁ ≤ c i₀ := hmax i₁ (Finset.mem_univ _)
  exact hord (c i₀) (c i₁) hle (hcyc i₀)

/-- Strictly upper triangular `k × k` zero-submatrix of `Γ`:
distinct `a₁, …, a_k ∈ X` and distinct `b₁, …, b_k ∈ Y` with `(a_r, b_q) ∉ E` for all `q ≤ r`. -/
def HasZeroUpperTri {n : ℕ} (G : BipartiteGraph n) (k : ℕ) : Prop :=
  ∃ (a b : Fin k ↪ Fin n), ∀ r q : Fin k, q ≤ r → ¬ G.adj (a r) (b q)

end BipartiteGraph

/-- A public-broadcast protocol realizing permutation `π` over alphabet `A` with `w` messages
(`PROOF.md` §2). -/
structure BroadcastProtocol {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n))
    (A : Type) (w : ℕ) where
  encode : (Fin n → A) → Fin w
  decode : ∀ y : Fin n, Fin w → ({x : Fin n // G.adj x y} → A) → A
  correct : ∀ (x : Fin n → A) (y : Fin n),
    decode y (encode x) (fun v => x v.val) = x (π y)

/-- A Valiant (1992) / AFKL (2019) depth-3 circuit with underlying bipartite topology `G` and
`m` arbitrary common nodes `f₁, …, f_m` (allowing arbitrary gates and arbitrary internal DAG
connections among `f₁, …, f_m`, since any such DAG evaluates to functions `Fin n → A`). -/
structure CommonNodeCircuit {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n))
    (A : Type) (m : ℕ) where
  common : Fin m → (Fin n → A) → A
  output : ∀ y : Fin n, (Fin m → A) → ({x : Fin n // G.adj x y} → A) → A
  correct : ∀ (x : Fin n → A) (y : Fin n),
    output y (fun i => common i x) (fun v => x v.val) = x (π y)

/-- Any `m`-common-node circuit over finite alphabet `A` induces a public-broadcast protocol with
`|A| ^ m` messages. -/
noncomputable def CommonNodeCircuit.toBroadcast {n m : ℕ} {G : BipartiteGraph n}
    {π : Equiv.Perm (Fin n)} {A : Type} [Fintype A]
    (C : CommonNodeCircuit G π A m) :
    BroadcastProtocol G π A ((Fintype.card A) ^ m) :=
  let e : (Fin m → A) ≃ Fin ((Fintype.card A) ^ m) :=
    (Fintype.equivFin (Fin m → A)).trans (Equiv.cast (by simp [Fintype.card_pi]))
  { encode := fun x => e (fun i => C.common i x)
    decode := fun y msg loc => C.output y (e.symm msg) loc
    correct := fun x y => by simp [C.correct] }

/-- A deterministic guessing strategy for Riis's guessing game `Game(G^π, A)` (Riis 2007 §§3–4). -/
structure GuessingStrategy {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n)) (A : Type) where
  guess : ∀ v : Fin n, ({u : Fin n // G.permEdge π u v} → A) → A

/-- Set of all assignments `x ∈ A^n` on which `strat` guesses every coordinate simultaneously. -/
noncomputable def winningInputs {n : ℕ} (G : BipartiteGraph n) (π : Equiv.Perm (Fin n))
    (A : Type) [Fintype A] (strat : GuessingStrategy G π A) : Finset (Fin n → A) :=
  Finset.univ.filter fun x => ∀ v : Fin n, strat.guess v (fun u => x u.val) = x v

/-! ## §2. Core Structural Lemmas (Lemmas 1, 2, 3) -/

/-- Any two `k`-element embeddings `a, b : Fin k ↪ Fin n` extend to a permutation `π` with
`π (b r) = a r` for all `r : Fin k`. -/
lemma exists_perm_extending {n k : ℕ} (a b : Fin k ↪ Fin n) :
    ∃ π : Equiv.Perm (Fin n), ∀ r : Fin k, π (b r) = a r := by
  let S_Y : Finset (Fin n) := Finset.univ.map b
  let S_X : Finset (Fin n) := Finset.univ.map a
  have hcard : Fintype.card {y : Fin n // y ∉ S_Y} = Fintype.card {x : Fin n // x ∉ S_X} := by
    rw [Fintype.card_subtype_compl, Fintype.card_subtype_compl]
    have hY : Fintype.card {y : Fin n // y ∈ S_Y} = k := by
      rw [Fintype.card_coe]; simp [S_Y]
    have hX : Fintype.card {x : Fin n // x ∈ S_X} = k := by
      rw [Fintype.card_coe]; simp [S_X]
    rw [hY, hX]
  let eRest : {y : Fin n // y ∉ S_Y} ≃ {x : Fin n // x ∉ S_X} := Fintype.equivOfCardEq hcard
  have hto : ∀ y : Fin n, y ∈ S_Y → ∃ r : Fin k, b r = y := by
    intro y hy; simpa [S_Y] using hy
  have hinv : ∀ x : Fin n, x ∈ S_X → ∃ r : Fin k, a r = x := by
    intro x hx; simpa [S_X] using hx
  let toF : Fin n → Fin n := fun y =>
    if hy : y ∈ S_Y then a (Classical.choose (hto y hy)) else (eRest ⟨y, hy⟩).val
  let invF : Fin n → Fin n := fun x =>
    if hx : x ∈ S_X then b (Classical.choose (hinv x hx)) else (eRest.symm ⟨x, hx⟩).val
  have hleft : Function.LeftInverse invF toF := by
    intro y
    dsimp only [toF, invF]
    by_cases hy : y ∈ S_Y
    · simp only [hy, ↓reduceDIte]
      split_ifs with hx
      · have hbr : b (Classical.choose (hto y hy)) = y := Classical.choose_spec (hto y hy)
        have har' : a (Classical.choose (hinv _ hx)) = a (Classical.choose (hto y hy)) :=
          Classical.choose_spec (hinv _ hx)
        rw [a.injective har', hbr]
      · exfalso; exact hx (by simp [S_X])
    · simp only [hy, ↓reduceDIte]
      have hx : (eRest ⟨y, hy⟩).val ∉ S_X := (eRest ⟨y, hy⟩).property
      simp only [hx, ↓reduceDIte]
      have : eRest.symm ⟨(eRest ⟨y, hy⟩).val, hx⟩ = ⟨y, hy⟩ :=
        eRest.symm_apply_apply ⟨y, hy⟩
      exact congrArg Subtype.val this
  have hright : Function.RightInverse invF toF := by
    intro x
    dsimp only [toF, invF]
    by_cases hx : x ∈ S_X
    · simp only [hx, ↓reduceDIte]
      split_ifs with hy
      · have har : a (Classical.choose (hinv x hx)) = x := Classical.choose_spec (hinv x hx)
        have hbr' : b (Classical.choose (hto _ hy)) = b (Classical.choose (hinv x hx)) :=
          Classical.choose_spec (hto _ hy)
        rw [b.injective hbr', har]
      · exfalso; exact hy (by simp [S_Y])
    · simp only [hx, ↓reduceDIte]
      have hy : (eRest.symm ⟨x, hx⟩).val ∉ S_Y := (eRest.symm ⟨x, hx⟩).property
      simp only [hy, ↓reduceDIte]
      have : eRest ⟨(eRest.symm ⟨x, hx⟩).val, hy⟩ = ⟨x, hx⟩ :=
        eRest.apply_symm_apply ⟨x, hx⟩
      exact congrArg Subtype.val this
  refine ⟨⟨toF, invF, hleft, hright⟩, fun r => ?_⟩
  have hmem : b r ∈ S_Y := by simp [S_Y]
  change (if hy : b r ∈ S_Y then a (Classical.choose (hto (b r) hy)) else _) = a r
  simp only [hmem, ↓reduceDIte]
  have heq : b (Classical.choose (hto (b r) hmem)) = b r := Classical.choose_spec (hto (b r) hmem)
  rw [b.injective heq]

/-- **Lemma 1 (Strictly Upper Triangular Zero-Submatrix ⇒ Lower Bounds, `PROOF.md` §3):**
If `Γ` has a `k × k` strictly upper triangular zero-submatrix, then there exists a permutation `π`
such that for EVERY finite alphabet `A` with `|A| = s ≥ 2`:
1. `G^π` has a loop-free acyclic induced subdigraph of size `k` (hence `mas(G^π) ≥ k`);
2. Every public-broadcast protocol realizing `π` over `A` uses `w ≥ s ^ k` messages (so
   `b(G^π, s) ≥ k`), and every `m`-common-node circuit computing `π` satisfies `m ≥ k`;
3. Every guessing strategy for `Game(G^π, A)` succeeds on at most `s ^ (n - k)` inputs (so
   `Pr[win] ≤ s ^ (-k)` and `k_guess(G^π, s) ≤ n - k`). -/
theorem lemma1_upperTri_implies_bounds {n k : ℕ} {G : BipartiteGraph n}
    (htri : G.HasZeroUpperTri k) :
    ∃ π : Equiv.Perm (Fin n),
      G.HasAcyclicSubdigraph π k ∧
      ∀ (A : Type) [Fintype A], 2 ≤ Fintype.card A →
        (∀ (w : ℕ), BroadcastProtocol G π A w → (Fintype.card A) ^ k ≤ w) ∧
        (∀ (m : ℕ), CommonNodeCircuit G π A m → k ≤ m) ∧
        (∀ strat : GuessingStrategy G π A,
          (winningInputs G π A strat).card ≤ (Fintype.card A) ^ (n - k)) := by
  rcases htri with ⟨a, b, hzero⟩
  obtain ⟨π, hπ⟩ := exists_perm_extending a b
  have hacyc : ∀ r q : Fin k, q ≤ r → ¬ G.permEdge π (a r) (a q) := by
    intro r q hqr hedge
    rw [← hπ q, G.permEdge_apply] at hedge
    exact hzero r q hqr hedge
  refine ⟨π, ⟨a, hacyc⟩, fun A _ hs => ?_⟩
  have hneA : Nonempty A := Fintype.card_pos_iff.mp (by omega)
  let a0 : A := Classical.arbitrary A
  let S : Finset (Fin n) := Finset.univ.map a
  -- Part (2a): Broadcast protocol lower bound `s^k ≤ w`
  have hbc : ∀ (w : ℕ), BroadcastProtocol G π A w → (Fintype.card A) ^ k ≤ w := by
    intro w P
    let embed : (Fin k → A) → (Fin n → A) := fun z v =>
      if hv : v ∈ S then
        z (Classical.choose (show ∃ r : Fin k, a r = v by simpa [S] using hv))
      else a0
    have hembed_a : ∀ (z : Fin k → A) (r : Fin k), embed z (a r) = z r := by
      intro z r
      have hmem : a r ∈ S := by simp [S]
      simp only [embed, hmem, ↓reduceDIte]
      have hex : ∃ r' : Fin k, a r' = a r := ⟨r, rfl⟩
      have hspec : a (Classical.choose hex) = a r := Classical.choose_spec hex
      rw [a.injective hspec]
    have hembed_out : ∀ (z : Fin k → A) (v : Fin n), v ∉ S → embed z v = a0 := by
      intro z v hv; simp [embed, hv]
    have hinj : Function.Injective (fun z : Fin k → A => P.encode (embed z)) := by
      intro z₁ z₂ henc
      dsimp only at henc
      funext q
      suffices h : ∀ m (hm : m < k), z₁ ⟨m, hm⟩ = z₂ ⟨m, hm⟩ from h q.val q.isLt
      intro m
      induction m using Nat.strong_induction_on with
      | ind m ih =>
        intro hm
        let q' : Fin k := ⟨m, hm⟩
        have hloc : (fun v : {x : Fin n // G.adj x (b q')} => embed z₁ v.val) =
            (fun v : {x : Fin n // G.adj x (b q')} => embed z₂ v.val) := by
          funext ⟨v, hv⟩
          by_cases hmem : v ∈ S
          · obtain ⟨r, _, rfl⟩ : ∃ r ∈ (Finset.univ : Finset (Fin k)), a r = v := by
              simpa [S] using hmem
            have hrq : r.val < m := by
              by_contra hge
              push Not at hge
              exact hzero r q' hge hv
            rw [hembed_a, hembed_a]
            exact ih r.val hrq r.isLt
          · rw [hembed_out z₁ v hmem, hembed_out z₂ v hmem]
        have h1 := P.correct (embed z₁) (b q')
        have h2 := P.correct (embed z₂) (b q')
        rw [hπ q', hembed_a] at h1 h2
        rw [← h1, ← h2, henc, hloc]
    have hcard_le := Fintype.card_le_of_injective _ hinj
    simpa [Fintype.card_pi] using hcard_le
  -- Part (2b): Common-node circuit lower bound `k ≤ m`
  have hcirc : ∀ (m : ℕ), CommonNodeCircuit G π A m → k ≤ m := by
    intro m C
    have hpow := hbc ((Fintype.card A) ^ m) C.toBroadcast
    exact (Nat.pow_le_pow_iff_right (by omega : 1 < Fintype.card A)).mp hpow
  -- Part (3): Guessing game bound `|winningInputs| ≤ s^(n - k)`
  have hguess : ∀ strat : GuessingStrategy G π A,
      (winningInputs G π A strat).card ≤ (Fintype.card A) ^ (n - k) := by
    intro strat
    let proj : (Fin n → A) → ({v : Fin n // v ∉ S} → A) := fun x v => x v.val
    have hinj : Set.InjOn proj (winningInputs G π A strat : Set (Fin n → A)) := by
      intro x₁ hx₁ x₂ hx₂ hproj
      have hw₁ : ∀ v : Fin n, strat.guess v (fun u => x₁ u.val) = x₁ v :=
        (Finset.mem_filter.mp hx₁).2
      have hw₂ : ∀ v : Fin n, strat.guess v (fun u => x₂ u.val) = x₂ v :=
        (Finset.mem_filter.mp hx₂).2
      have hout : ∀ v : Fin n, v ∉ S → x₁ v = x₂ v := fun v hv =>
        congrFun hproj ⟨v, hv⟩
      have hin : ∀ q : Fin k, x₁ (a q) = x₂ (a q) := by
        intro q
        suffices h : ∀ m (hm : m < k), x₁ (a ⟨m, hm⟩) = x₂ (a ⟨m, hm⟩) from h q.val q.isLt
        intro m
        induction m using Nat.strong_induction_on with
        | ind m ih =>
          intro hm
          let q' : Fin k := ⟨m, hm⟩
          have hloc : (fun u : {u : Fin n // G.permEdge π u (a q')} => x₁ u.val) =
              (fun u : {u : Fin n // G.permEdge π u (a q')} => x₂ u.val) := by
            funext ⟨u, hu⟩
            by_cases hmem : u ∈ S
            · obtain ⟨r, _, rfl⟩ : ∃ r ∈ (Finset.univ : Finset (Fin k)), a r = u := by
                simpa [S] using hmem
              have hrq : r.val < m := by
                by_contra hge
                push Not at hge
                exact hacyc r q' hge hu
              exact ih r.val hrq r.isLt
            · exact hout u hmem
          rw [← hw₁ (a q'), ← hw₂ (a q'), hloc]
      funext v
      by_cases hmem : v ∈ S
      · obtain ⟨r, _, rfl⟩ : ∃ r ∈ (Finset.univ : Finset (Fin k)), a r = v := by
          simpa [S] using hmem
        exact hin r
      · exact hout v hmem
    have hcard_out : Fintype.card {v : Fin n // v ∉ S} = n - k := by
      rw [Fintype.card_subtype_compl, Fintype.card_fin]
      have hS : Fintype.card {v : Fin n // v ∈ S} = k := by rw [Fintype.card_coe]; simp [S]
      rw [hS]
    calc (winningInputs G π A strat).card
        = ((winningInputs G π A strat).image proj).card :=
          (Finset.card_image_of_injOn hinj).symm
      _ ≤ Fintype.card ({v : Fin n // v ∉ S} → A) := Finset.card_le_univ _
      _ = (Fintype.card A) ^ (n - k) := by
          simp [Fintype.card_pi, hcard_out]
  exact ⟨hbc, hcirc, hguess⟩

/-- Prefix neighborhood union `U_r = ⋃_{q ≤ r} N_Γ(b_q)` (0-indexed) for an ordering `b` of `Y`. -/
noncomputable def prefixNbhd {n : ℕ} (G : BipartiteGraph n) (b : Equiv.Perm (Fin n)) (r : ℕ) :
    Finset (Fin n) :=
  (Finset.univ.filter fun q : Fin n => q.val ≤ r).biUnion fun q => G.nbhdY (b q)

/-- **Lemma 2 (Ordering–Excess Characterization, `PROOF.md` §3):**
Given any ordering `b` of `Y` and `k ≤ n` such that every prefix `r < n` satisfies
`|U_r| + k ≤ n + r` (equivalently `|U_t| - t ≤ n - 1 - k` for all 1-indexed `t ∈ {1..n}`),
`Γ` contains a `k × k` strictly upper triangular zero-submatrix. -/
theorem lemma2_ordering_excess {n k : ℕ} {G : BipartiteGraph n} (b : Equiv.Perm (Fin n))
    (hk : k ≤ n) (hexcess : ∀ r : Fin n, (prefixNbhd G b r.val).card + k ≤ n + r.val) :
    G.HasZeroUpperTri k := by
  -- Build `f : Fin m ↪ Fin n` inductively for `m = 0, 1, ..., k` avoiding `U_{k - 1 - i}`
  have hbuild : ∀ m : ℕ, m ≤ k →
      ∃ f : Fin m ↪ Fin n, ∀ i : Fin m, f i ∉ prefixNbhd G b (k - 1 - i.val) := by
    intro m hm
    induction m with
    | zero =>
      exact ⟨⟨Fin.elim0, fun i => i.elim0⟩, fun i => i.elim0⟩
    | succ m ih =>
      obtain ⟨f, hf⟩ := ih (by omega)
      let r : Fin n := ⟨k - 1 - m, by omega⟩
      let forbidden : Finset (Fin n) := prefixNbhd G b r.val ∪ Finset.univ.map f
      have hforb_lt : forbidden.card < n := by
        have hle := Finset.card_union_le (prefixNbhd G b r.val) (Finset.univ.map f)
        have hmap : (Finset.univ.map f).card = m := by simp
        have hxr := hexcess r
        dsimp only [forbidden, r] at hle hxr ⊢
        omega
      have hne : (Finset.univ \ forbidden).Nonempty := by
        rw [Finset.nonempty_iff_ne_empty]
        intro hemp
        have hsub : (Finset.univ : Finset (Fin n)) ⊆ forbidden :=
          Finset.sdiff_eq_empty_iff_subset.mp hemp
        have hle := Finset.card_le_card hsub
        simp at hle
        omega
      obtain ⟨x, hx⟩ := hne
      have hx_not : x ∉ forbidden := (Finset.mem_sdiff.mp hx).2
      have hx_U : x ∉ prefixNbhd G b (k - 1 - m) := fun h => hx_not (Finset.mem_union_left _ h)
      have hx_f : ∀ i : Fin m, f i ≠ x := fun i h =>
        hx_not (Finset.mem_union_right _ (Finset.mem_map.mpr ⟨i, Finset.mem_univ _, h⟩))
      let f' : Fin (m + 1) → Fin n := fun i =>
        if hi : i.val < m then f ⟨i.val, hi⟩ else x
      have hf'_inj : Function.Injective f' := by
        intro i₁ i₂ heq
        dsimp only [f'] at heq
        by_cases h₁ : i₁.val < m <;> by_cases h₂ : i₂.val < m
        · simp only [h₁, h₂, ↓reduceDIte] at heq
          have hfin : (⟨i₁.val, h₁⟩ : Fin m) = ⟨i₂.val, h₂⟩ := f.injective heq
          exact Fin.ext (congrArg (Fin.val : Fin m → ℕ) hfin)
        · simp only [h₁, h₂, ↓reduceDIte] at heq
          exact False.elim (hx_f ⟨i₁.val, h₁⟩ heq)
        · simp only [h₁, h₂, ↓reduceDIte] at heq
          exact False.elim (hx_f ⟨i₂.val, h₂⟩ heq.symm)
        · exact Fin.ext (by omega)
      refine ⟨⟨f', hf'_inj⟩, fun i => ?_⟩
      change f' i ∉ prefixNbhd G b (k - 1 - i.val)
      dsimp only [f']
      split_ifs with hi
      · exact hf ⟨i.val, hi⟩
      · have him : i.val = m := by omega
        rw [him]; exact hx_U
  obtain ⟨f, hf⟩ := hbuild k le_rfl
  let a : Fin k ↪ Fin n :=
    ⟨fun i => f ⟨k - 1 - i.val, by omega⟩, fun i₁ i₂ h => by
      have := congrArg Fin.val (f.injective h)
      dsimp only at this
      exact Fin.ext (by omega)⟩
  let bEmb : Fin k ↪ Fin n :=
    ⟨fun i => b ⟨i.val, by omega⟩, fun i₁ i₂ h => by
      have := congrArg Fin.val (b.injective h)
      dsimp only at this
      exact Fin.ext this⟩
  refine ⟨a, bEmb, fun r q hqr hadj => ?_⟩
  have ha_not : a r ∉ prefixNbhd G b r.val := by
    have hidx : k - 1 - (k - 1 - r.val) = r.val := by omega
    have := hf ⟨k - 1 - r.val, by omega⟩
    rw [hidx] at this
    exact this
  apply ha_not
  refine Finset.mem_biUnion.mpr ⟨⟨q.val, by omega⟩, ?_, ?_⟩
  · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, hqr⟩
  · exact (G.mem_nbhdY).mpr hadj

/-- **Lemma 3 (Transpose Duality, `PROOF.md` §3):**
`Γ` has a `k × k` strictly upper triangular zero-submatrix iff `Γᵀ` does. -/
theorem lemma3_transpose_duality {n k : ℕ} (G : BipartiteGraph n) :
    G.HasZeroUpperTri k ↔ G.transpose.HasZeroUpperTri k := by
  have hdir : ∀ H : BipartiteGraph n, H.HasZeroUpperTri k → H.transpose.HasZeroUpperTri k := by
    rintro H ⟨a, b, hzero⟩
    let rev : Fin k ↪ Fin k :=
      ⟨fun i => ⟨k - 1 - i.val, by omega⟩, fun i₁ i₂ h => by
        have := congrArg Fin.val h; dsimp only at this; exact Fin.ext (by omega)⟩
    refine ⟨rev.trans b, rev.trans a, fun r q hqr => ?_⟩
    have hle : rev r ≤ rev q := by
      change k - 1 - r.val ≤ k - 1 - q.val; omega
    exact hzero (rev q) (rev r) hle
  exact ⟨hdir G, hdir G.transpose⟩

/-! ## §3. Self-Contained Hoeffding's Lemma and McDiarmid's Inequality (Lemmas 4–5) -/

/-- Elementary analytic core of Hoeffding's lemma: for every `p ∈ [0, 1]` and `u ∈ ℝ`,
`-p * u + log (1 - p + p * exp u) ≤ u ^ 2 / 8`. -/
lemma hoeffding_cgf_bound {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (u : ℝ) :
    -p * u + Real.log (1 - p + p * Real.exp u) ≤ u ^ 2 / 8 := by
  have hden_pos : ∀ x : ℝ, 0 < 1 - p + p * Real.exp x := by
    intro x
    have hexp : 0 < Real.exp x := Real.exp_pos x
    rcases eq_or_lt_of_le hp0 with rfl | hpos
    · norm_num
    · nlinarith
  let g : ℝ → ℝ := fun x => x ^ 2 / 8 - (-p * x + Real.log (1 - p + p * Real.exp x))
  let g' : ℝ → ℝ := fun x => x / 4 + p - p * Real.exp x / (1 - p + p * Real.exp x)
  have hg_deriv : ∀ x : ℝ, HasDerivAt g (g' x) x := by
    intro x
    have h1 : HasDerivAt (fun t => t ^ 2 / 8) (x / 4) x := by
      have := (hasDerivAt_pow 2 x).div_const (8 : ℝ)
      convert this using 1; ring
    have h2 : HasDerivAt (fun t => -p * t) (-p) x := by
      simpa using (hasDerivAt_id x).const_mul (-p)
    have h3 : HasDerivAt (fun t => 1 - p + p * Real.exp t) (p * Real.exp x) x := by
      simpa using ((Real.hasDerivAt_exp x).const_mul p).const_add (1 - p)
    have h4 : HasDerivAt (fun t => Real.log (1 - p + p * Real.exp t))
        (p * Real.exp x / (1 - p + p * Real.exp x)) x :=
      h3.log (ne_of_gt (hden_pos x))
    convert h1.sub (h2.add h4) using 1; ring
  have hg'_deriv : ∀ x : ℝ, HasDerivAt g'
      (1 / 4 - p * (1 - p) * Real.exp x / (1 - p + p * Real.exp x) ^ 2) x := by
    intro x
    have h1 : HasDerivAt (fun t => t / 4 + p) (1 / 4) x := by
      simpa using ((hasDerivAt_id x).div_const (4 : ℝ)).add_const p
    have hnum : HasDerivAt (fun t => p * Real.exp t) (p * Real.exp x) x :=
      (Real.hasDerivAt_exp x).const_mul p
    have hden : HasDerivAt (fun t => 1 - p + p * Real.exp t) (p * Real.exp x) x := by
      simpa using hnum.const_add (1 - p)
    have hq := hnum.div hden (ne_of_gt (hden_pos x))
    convert h1.sub hq using 1
    have hdne : 1 - p + p * Real.exp x ≠ 0 := ne_of_gt (hden_pos x)
    field_simp [hdne]
    ring
  have hg'_nonneg_deriv : ∀ x : ℝ, 0 ≤ deriv g' x := by
    intro x
    rw [(hg'_deriv x).deriv]
    have hdpos : 0 < 1 - p + p * Real.exp x := hden_pos x
    have hid : 1 / 4 - p * (1 - p) * Real.exp x / (1 - p + p * Real.exp x) ^ 2 =
        ((1 - p - p * Real.exp x) / (2 * (1 - p + p * Real.exp x))) ^ 2 := by
      have hdne : 1 - p + p * Real.exp x ≠ 0 := ne_of_gt hdpos
      field_simp [hdne]
      ring
    rw [hid]
    exact sq_nonneg _
  have hg'_mono : Monotone g' :=
    monotone_of_deriv_nonneg (fun x => (hg'_deriv x).differentiableAt) hg'_nonneg_deriv
  have hg'_zero : g' 0 = 0 := by simp [g']
  have hg_zero : g 0 = 0 := by simp [g]
  have hgu : 0 ≤ g u := by
    rcases le_total 0 u with hu | hu
    · have hmono : MonotoneOn g (Set.Ici 0) :=
        monotoneOn_of_deriv_nonneg (convex_Ici 0)
          (fun x _ => (hg_deriv x).continuousAt.continuousWithinAt)
          (fun x _ => (hg_deriv x).differentiableAt.differentiableWithinAt)
          (fun x hx => by
            rw [(hg_deriv x).deriv]
            have hx0 : (0 : ℝ) ≤ x := le_of_lt (by simpa [interior_Ici] using hx)
            simpa [hg'_zero] using hg'_mono hx0)
      simpa [hg_zero] using hmono (Set.mem_Ici.mpr le_rfl) hu hu
    · have hanti : AntitoneOn g (Set.Iic 0) :=
        antitoneOn_of_deriv_nonpos (convex_Iic 0)
          (fun x _ => (hg_deriv x).continuousAt.continuousWithinAt)
          (fun x _ => (hg_deriv x).differentiableAt.differentiableWithinAt)
          (fun x hx => by
            rw [(hg_deriv x).deriv]
            have hx0 : x ≤ (0 : ℝ) := le_of_lt (by simpa [interior_Iic] using hx)
            simpa [hg'_zero] using hg'_mono hx0)
      simpa [hg_zero] using hanti hu (Set.mem_Iic.mpr le_rfl) hu
  dsimp only [g] at hgu
  linarith

/-- **Lemma 4 (Hoeffding's Lemma, `PROOF.md` §4):**
For any finite probability distribution `(Ω, p)` and any zero-mean random variable `Z : Ω → ℝ`
taking values in `[a, b]` with `c = b - a`, every `s ∈ ℝ` satisfies
`∑ ω, p ω * exp (s * Z ω) ≤ exp (s ^ 2 * c ^ 2 / 8)`. -/
theorem lemma4_hoeffding {Ω : Type*} [Fintype Ω] (p Z : Ω → ℝ) (a b s : ℝ)
    (hp0 : ∀ ω, 0 ≤ p ω) (hp1 : ∑ ω, p ω = 1)
    (hmean : ∑ ω, p ω * Z ω = 0)
    (hlo : ∀ ω, a ≤ Z ω) (hhi : ∀ ω, Z ω ≤ b) :
    ∑ ω, p ω * Real.exp (s * Z ω) ≤ Real.exp (s ^ 2 * (b - a) ^ 2 / 8) := by
  have ha0 : a ≤ 0 := by
    have : a = ∑ ω, p ω * a := by rw [← Finset.sum_mul, hp1, one_mul]
    rw [this, ← hmean]
    exact Finset.sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left (hlo ω) (hp0 ω)
  have h0b : 0 ≤ b := by
    have : b = ∑ ω, p ω * b := by rw [← Finset.sum_mul, hp1, one_mul]
    rw [this, ← hmean]
    exact Finset.sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left (hhi ω) (hp0 ω)
  set c := b - a
  rcases eq_or_lt_of_le (show 0 ≤ c by linarith) with hc0 | hcpos
  · have hZ0 : ∀ ω, Z ω = 0 := fun ω => by have := hlo ω; have := hhi ω; linarith
    simp [hZ0, ← hc0, hp1]
  · -- Convexity of `exp` on `[s * a, s * b]`
    have hpt : ∀ ω, Real.exp (s * Z ω) ≤
        ((b - Z ω) / c) * Real.exp (s * a) + ((Z ω - a) / c) * Real.exp (s * b) := by
      intro ω
      have hw1 : 0 ≤ (b - Z ω) / c := div_nonneg (by linarith [hhi ω]) (le_of_lt hcpos)
      have hw2 : 0 ≤ (Z ω - a) / c := div_nonneg (by linarith [hlo ω]) (le_of_lt hcpos)
      have hwsum : (b - Z ω) / c + (Z ω - a) / c = 1 := by
        have hcne : c ≠ 0 := ne_of_gt hcpos
        field_simp [hcne]; dsimp only [c]; ring
      have harg : (b - Z ω) / c * (s * a) + (Z ω - a) / c * (s * b) = s * Z ω := by
        have hcne : c ≠ 0 := ne_of_gt hcpos
        field_simp [hcne]; dsimp only [c]; ring
      have hconv := convexOn_exp.2 (Set.mem_univ (s * a)) (Set.mem_univ (s * b)) hw1 hw2 hwsum
      simpa [smul_eq_mul, harg] using hconv
    have hsum : ∑ ω, p ω * Real.exp (s * Z ω) ≤
        (b / c) * Real.exp (s * a) + (-a / c) * Real.exp (s * b) := by
      calc ∑ ω, p ω * Real.exp (s * Z ω)
          ≤ ∑ ω, p ω * (((b - Z ω) / c) * Real.exp (s * a) + ((Z ω - a) / c) * Real.exp (s * b)) :=
            Finset.sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left (hpt ω) (hp0 ω)
        _ = (b / c) * Real.exp (s * a) * (∑ ω, p ω) - (1 / c) * Real.exp (s * a) * (∑ ω, p ω * Z ω) +
            (1 / c) * Real.exp (s * b) * (∑ ω, p ω * Z ω) + (-a / c) * Real.exp (s * b) * (∑ ω, p ω) := by
            simp_rw [Finset.mul_sum]
            rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun ω _ => ?_
            have hcne : c ≠ 0 := ne_of_gt hcpos
            field_simp [hcne]; ring
        _ = (b / c) * Real.exp (s * a) + (-a / c) * Real.exp (s * b) := by
            rw [hp1, hmean]; ring
    let q : ℝ := -a / c
    have hq0 : 0 ≤ q := div_nonneg (by linarith) (le_of_lt hcpos)
    have hq1 : q ≤ 1 := by
      have : -a ≤ c := by dsimp only [c]; linarith
      exact (div_le_one hcpos).mpr this
    have h1q : 1 - q = b / c := by
      have hba : b - a ≠ 0 := ne_of_gt hcpos
      dsimp only [q, c]; field_simp [hba]; ring
    have hpos_term : 0 < 1 - q + q * Real.exp (s * c) := by
      rcases eq_or_lt_of_le hq0 with hqeq | hqpos
      · rw [← hqeq]; norm_num
      · have := Real.exp_pos (s * c); nlinarith
    have hfactor : (b / c) * Real.exp (s * a) + (-a / c) * Real.exp (s * b) =
        Real.exp (-q * (s * c) + Real.log (1 - q + q * Real.exp (s * c))) := by
      rw [Real.exp_add, Real.exp_log hpos_term, h1q]
      have hqsc : -q * (s * c) = s * a := by
        have hcne : c ≠ 0 := ne_of_gt hcpos
        dsimp only [q]; field_simp [hcne]
      rw [hqsc, mul_add, ← mul_assoc, mul_comm (Real.exp (s * a)) q, mul_assoc, ← Real.exp_add]
      have hab : s * a + s * c = s * b := by dsimp only [c]; ring
      rw [hab]; dsimp only [q]; ring
    calc ∑ ω, p ω * Real.exp (s * Z ω)
        ≤ Real.exp (-q * (s * c) + Real.log (1 - q + q * Real.exp (s * c))) := by
          rw [← hfactor]; exact hsum
      _ ≤ Real.exp ((s * c) ^ 2 / 8) := Real.exp_le_exp.mpr (hoeffding_cgf_bound hq0 hq1 (s * c))
      _ = Real.exp (s ^ 2 * c ^ 2 / 8) := by congr 1; ring

/-- Uniform expectation on `Fin m → Ω`. -/
noncomputable def unifExp {Ω : Type*} [Fintype Ω] {m : ℕ} (f : (Fin m → Ω) → ℝ) : ℝ :=
  (∑ r : Fin m → Ω, f r) / ((Fintype.card Ω : ℝ) ^ m)

/-- Inductive MGF bound for McDiarmid's inequality on uniform product spaces `Fin m → Ω`. -/
lemma mcdiarmid_mgf {Ω : Type*} [Fintype Ω] [Nonempty Ω] :
    ∀ (m : ℕ) (f : (Fin m → Ω) → ℝ) (c : Fin m → ℝ) (_hc : ∀ i, 0 ≤ c i)
      (_hdiff : ∀ (i : Fin m) (r : Fin m → Ω) (ω' : Ω), |f r - f (Function.update r i ω')| ≤ c i)
      (s : ℝ),
      unifExp (fun r => Real.exp (s * (f r - unifExp f))) ≤
        Real.exp (s ^ 2 * (∑ i : Fin m, c i ^ 2) / 8)
  | 0, f, c, _, _, s => by
    simp [unifExp]
  | m + 1, f, c, hc, hdiff, s => by
    have hcard_pos : (0 : ℝ) < (Fintype.card Ω : ℝ) :=
      Nat.cast_pos.mpr Fintype.card_pos
    have hcard_ne : (Fintype.card Ω : ℝ) ≠ 0 := ne_of_gt hcard_pos
    let eSplit : Ω × (Fin m → Ω) ≃ (Fin (m + 1) → Ω) :=
      { toFun := fun p => Fin.cons p.1 p.2
        invFun := fun r => (r 0, fun i => r i.succ)
        left_inv := fun ⟨ω, r'⟩ => by
          ext
          · simp
          · simp
        right_inv := fun r => by
          funext i
          refine Fin.cases ?_ ?_ i <;> simp }
    let g : (Fin m → Ω) → ℝ := fun r' => (∑ ω : Ω, f (Fin.cons ω r')) / (Fintype.card Ω : ℝ)
    -- Step 1: `unifExp f = unifExp g`
    have hEf : unifExp f = unifExp g := by
      unfold unifExp
      rw [← Fintype.sum_equiv eSplit _ _ (fun _ => rfl), Fintype.sum_prod_type_right]
      rw [pow_succ', ← div_div]
      congr 1
      rw [Finset.sum_div]
      rfl
    -- Step 2: `g` has bounded differences `c ∘ Fin.succ`
    have hg_diff : ∀ (i : Fin m) (r' : Fin m → Ω) (ω' : Ω),
        |g r' - g (Function.update r' i ω')| ≤ c i.succ := by
      intro i r' ω'
      have hsub : g r' - g (Function.update r' i ω') =
          (∑ ω : Ω, (f (Fin.cons ω r') - f (Fin.cons ω (Function.update r' i ω')))) /
            (Fintype.card Ω : ℝ) := by
        simp only [g, ← sub_div, Finset.sum_sub_distrib]
      rw [hsub, abs_div, abs_of_pos hcard_pos]
      rw [div_le_iff₀ hcard_pos]
      calc |∑ ω : Ω, (f (Fin.cons ω r') - f (Fin.cons ω (Function.update r' i ω')))|
          ≤ ∑ ω : Ω, |f (Fin.cons ω r') - f (Fin.cons ω (Function.update r' i ω'))| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ _ω : Ω, c i.succ := by
            refine Finset.sum_le_sum fun ω _ => ?_
            have hupd : (Fin.cons ω (Function.update r' i ω') : Fin (m + 1) → Ω) =
                Function.update (Fin.cons ω r' : Fin (m + 1) → Ω) i.succ ω' := by
              funext j
              refine Fin.cases ?_ (fun k => ?_) j
              · simp [(Fin.succ_ne_zero i).symm]
              · by_cases hk : k = i
                · subst hk; simp
                · simp [Function.update_of_ne hk, Function.update_of_ne (Fin.succ_inj.ne.mpr hk)]
            rw [hupd]
            exact hdiff i.succ (Fin.cons ω r') ω'
        _ = c i.succ * (Fintype.card Ω : ℝ) := by simp [mul_comm]
    -- Step 3: For each `r'`, apply Hoeffding's lemma to `Z ω = f (Fin.cons ω r') - g r'`
    have hinner : ∀ r' : Fin m → Ω,
        (∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - g r'))) / (Fintype.card Ω : ℝ) ≤
          Real.exp (s ^ 2 * c 0 ^ 2 / 8) := by
      intro r'
      let Z : Ω → ℝ := fun ω => f (Fin.cons ω r') - g r'
      let p : Ω → ℝ := fun _ => 1 / (Fintype.card Ω : ℝ)
      have hne : (Finset.univ : Finset Ω).Nonempty := Finset.univ_nonempty
      obtain ⟨ω_min, _, hmin⟩ := Finset.exists_min_image Finset.univ Z hne
      obtain ⟨ω_max, _, hmax⟩ := Finset.exists_max_image Finset.univ Z hne
      have hp0 : ∀ ω, 0 ≤ p ω := fun _ => div_nonneg zero_le_one (le_of_lt hcard_pos)
      have hp1 : ∑ ω : Ω, p ω = 1 := by
        simp [p, hcard_ne]
      have hmean : ∑ ω : Ω, p ω * Z ω = 0 := by
        simp only [p, Z, one_div, ← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const,
          Finset.card_univ, nsmul_eq_mul, g]
        field_simp [hcard_ne]
        ring
      have hhoeff := lemma4_hoeffding p Z (Z ω_min) (Z ω_max) s hp0 hp1 hmean
        (fun ω => hmin ω (Finset.mem_univ _)) (fun ω => hmax ω (Finset.mem_univ _))
      have hspan : Z ω_max - Z ω_min ≤ c 0 := by
        have hupd : (Fin.cons ω_min r' : Fin (m + 1) → Ω) =
            Function.update (Fin.cons ω_max r' : Fin (m + 1) → Ω) 0 ω_min := by
          funext j
          refine Fin.cases ?_ (fun k => ?_) j
          · simp
          · simp [Fin.succ_ne_zero]
        have hbd := hdiff 0 (Fin.cons ω_max r') ω_min
        rw [← hupd] at hbd
        have hsub : Z ω_max - Z ω_min = f (Fin.cons ω_max r') - f (Fin.cons ω_min r') := by
          simp [Z]
        rw [hsub]
        exact le_trans (le_abs_self _) hbd
      have hspan_nn : 0 ≤ Z ω_max - Z ω_min := sub_nonneg.mpr (hmin ω_max (Finset.mem_univ _))
      have hsq : (Z ω_max - Z ω_min) ^ 2 ≤ c 0 ^ 2 := by nlinarith
      have hrew : (∑ ω : Ω, Real.exp (s * Z ω)) / (Fintype.card Ω : ℝ) =
          ∑ ω : Ω, p ω * Real.exp (s * Z ω) := by
        simp [p, ← Finset.mul_sum, div_eq_inv_mul]
      rw [hrew]
      refine le_trans hhoeff (Real.exp_le_exp.mpr ?_)
      have hs2 : 0 ≤ s ^ 2 := sq_nonneg s
      nlinarith
    -- Step 4: Combine via induction hypothesis on `g`
    have hIH := mcdiarmid_mgf m g (fun i => c i.succ) (fun i => hc i.succ) hg_diff s
    have hsplit_exp : unifExp (fun r => Real.exp (s * (f r - unifExp f))) =
        unifExp (fun r' => Real.exp (s * (g r' - unifExp g)) *
          ((∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - g r'))) / (Fintype.card Ω : ℝ))) := by
      rw [hEf]
      unfold unifExp
      rw [← Fintype.sum_equiv eSplit _ _ (fun _ => rfl), Fintype.sum_prod_type_right]
      simp only [eSplit, Equiv.coe_fn_mk]
      have hfact : ∀ r' : Fin m → Ω,
          (∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - unifExp g))) =
          Real.exp (s * (g r' - unifExp g)) *
            ∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - g r')) := by
        intro r'
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun ω _ => ?_
        rw [← Real.exp_add]; congr 1; ring
      change (∑ r' : Fin m → Ω, ∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - unifExp g))) /
          (Fintype.card Ω : ℝ) ^ (m + 1) =
        (∑ r' : Fin m → Ω, Real.exp (s * (g r' - unifExp g)) *
          ((∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - g r'))) / (Fintype.card Ω : ℝ))) /
          (Fintype.card Ω : ℝ) ^ m
      simp_rw [hfact]
      rw [pow_succ', ← div_div]
      congr 1
      rw [Finset.sum_div]
      refine Finset.sum_congr rfl fun r' _ => mul_div_assoc _ _ _
    rw [hsplit_exp]
    have hle1 : unifExp (fun r' => Real.exp (s * (g r' - unifExp g)) *
        ((∑ ω : Ω, Real.exp (s * (f (Fin.cons ω r') - g r'))) / (Fintype.card Ω : ℝ))) ≤
        unifExp (fun r' => Real.exp (s * (g r' - unifExp g))) *
          Real.exp (s ^ 2 * c 0 ^ 2 / 8) := by
      unfold unifExp
      dsimp only
      rw [div_mul_eq_mul_div, Finset.sum_mul]
      refine div_le_div_of_nonneg_right ?_ (pow_nonneg (le_of_lt hcard_pos) m)
      exact Finset.sum_le_sum fun r' _ =>
        mul_le_mul_of_nonneg_left (hinner r') (le_of_lt (Real.exp_pos _))
    refine le_trans hle1 ?_
    calc unifExp (fun r' => Real.exp (s * (g r' - unifExp g))) * Real.exp (s ^ 2 * c 0 ^ 2 / 8)
        ≤ Real.exp (s ^ 2 * (∑ i : Fin m, c i.succ ^ 2) / 8) * Real.exp (s ^ 2 * c 0 ^ 2 / 8) :=
          mul_le_mul_of_nonneg_right hIH (le_of_lt (Real.exp_pos _))
      _ = Real.exp (s ^ 2 * (∑ i : Fin (m + 1), c i ^ 2) / 8) := by
          rw [← Real.exp_add, Fin.sum_univ_succ]; congr 1; ring

/-- **Lemma 5 (McDiarmid's Bounded-Differences Inequality, `PROOF.md` §4):**
For uniform independent variables `R : Fin m → Ω` (`[Fintype Ω] [Nonempty Ω]`) and `f` with
bounded differences `c_i ≥ 0` satisfying `∑ c_i^2 ≤ C'` (`C' > 0`), for every `t > 0`:
`Pr[f(R) - E[f(R)] ≥ t] ≤ exp (-2 * t ^ 2 / C')`. -/
theorem lemma5_mcdiarmid {Ω : Type*} [Fintype Ω] [Nonempty Ω] {m : ℕ}
    (f : (Fin m → Ω) → ℝ) (c : Fin m → ℝ) (hc : ∀ i, 0 ≤ c i)
    (hdiff : ∀ (i : Fin m) (r : Fin m → Ω) (ω' : Ω), |f r - f (Function.update r i ω')| ≤ c i)
    {C' t : ℝ} (hC' : 0 < C') (hsum_c : ∑ i : Fin m, c i ^ 2 ≤ C') (ht : 0 < t) :
    ((Finset.univ.filter fun r : Fin m → Ω => t ≤ f r - unifExp f).card : ℝ) /
      ((Fintype.card Ω : ℝ) ^ m) ≤ Real.exp (-2 * t ^ 2 / C') := by
  let s : ℝ := 4 * t / C'
  have hs_pos : 0 < s := by positivity
  have hcard_pow_pos : (0 : ℝ) < (Fintype.card Ω : ℝ) ^ m :=
    pow_pos (Nat.cast_pos.mpr Fintype.card_pos) m
  let bad := Finset.univ.filter fun r : Fin m → Ω => t ≤ f r - unifExp f
  have hmarkov : Real.exp (s * t) * ((bad.card : ℝ) / ((Fintype.card Ω : ℝ) ^ m)) ≤
      unifExp (fun r => Real.exp (s * (f r - unifExp f))) := by
    unfold unifExp
    rw [mul_div_assoc']
    refine div_le_div_of_nonneg_right ?_ (le_of_lt hcard_pow_pos)
    calc Real.exp (s * t) * (bad.card : ℝ)
        = ∑ _r ∈ bad, Real.exp (s * t) := by simp [mul_comm]
      _ ≤ ∑ r ∈ bad, Real.exp (s * (f r - unifExp f)) := by
          refine Finset.sum_le_sum fun r hr => Real.exp_le_exp.mpr ?_
          have hge : t ≤ f r - unifExp f := (Finset.mem_filter.mp hr).2
          exact mul_le_mul_of_nonneg_left hge (le_of_lt hs_pos)
      _ ≤ ∑ r : Fin m → Ω, Real.exp (s * (f r - unifExp f)) :=
          Finset.sum_le_univ_sum_of_nonneg fun r => le_of_lt (Real.exp_pos _)
  have hmgf := mcdiarmid_mgf m f c hc hdiff s
  have hmgf' : Real.exp (s ^ 2 * (∑ i : Fin m, c i ^ 2) / 8) ≤ Real.exp (s ^ 2 * C' / 8) := by
    refine Real.exp_le_exp.mpr ?_
    have hs2 : 0 ≤ s ^ 2 := sq_nonneg s
    nlinarith
  have hcomb : Real.exp (s * t) * ((bad.card : ℝ) / ((Fintype.card Ω : ℝ) ^ m)) ≤
      Real.exp (s ^ 2 * C' / 8) :=
    le_trans hmarkov (le_trans hmgf hmgf')
  have hopt : Real.exp (-s * t) * Real.exp (s ^ 2 * C' / 8) = Real.exp (-2 * t ^ 2 / C') := by
    rw [← Real.exp_add]
    congr 1
    dsimp only [s]
    have hCne : C' ≠ 0 := ne_of_gt hC'
    field_simp [hCne]; ring
  calc ((bad.card : ℝ) / ((Fintype.card Ω : ℝ) ^ m))
      = Real.exp (-s * t) * (Real.exp (s * t) * ((bad.card : ℝ) / ((Fintype.card Ω : ℝ) ^ m))) := by
        rw [← mul_assoc, ← Real.exp_add, show -s * t + s * t = 0 by ring, Real.exp_zero, one_mul]
    _ ≤ Real.exp (-s * t) * Real.exp (s ^ 2 * C' / 8) :=
        mul_le_mul_of_nonneg_left hcomb (le_of_lt (Real.exp_pos _))
    _ = Real.exp (-2 * t ^ 2 / C') := hopt

/-! ## §4. Master Probabilistic Lemma (Lemma 6) and Calculus Bound (Lemma 7) -/

/-- Sorting permutation on `Fin n` making any key function `key : Fin n → ℕ` non-decreasing. -/
lemma exists_perm_monotone {n : ℕ} (key : Fin n → ℕ) :
    ∃ b : Equiv.Perm (Fin n), ∀ i j : Fin n, i ≤ j → key (b i) ≤ key (b j) := by
  let lt : Fin n → Fin n → Prop := fun y₁ y₂ =>
    key y₁ < key y₂ ∨ (key y₁ = key y₂ ∧ y₁.val < y₂.val)
  have hlt_irrefl : ∀ y, ¬ lt y y := fun y h => by rcases h with h | ⟨_, h⟩ <;> omega
  have hlt_trans : ∀ {a b c}, lt a b → lt b c → lt a c := by
    intro a b c h1 h2
    rcases h1 with h1 | ⟨h1e, h1v⟩ <;> rcases h2 with h2 | ⟨h2e, h2v⟩
    · exact Or.inl (by omega)
    · exact Or.inl (by omega)
    · exact Or.inl (by omega)
    · exact Or.inr ⟨by omega, by omega⟩
  have hlt_trich : ∀ {y₁ y₂ : Fin n}, y₁ ≠ y₂ → lt y₁ y₂ ∨ lt y₂ y₁ := by
    intro y₁ y₂ hne
    have hval : y₁.val ≠ y₂.val := fun h => hne (Fin.ext h)
    by_cases hk : key y₁ < key y₂
    · exact Or.inl (Or.inl hk)
    · by_cases hk2 : key y₂ < key y₁
      · exact Or.inr (Or.inl hk2)
      · by_cases hv : y₁.val < y₂.val
        · exact Or.inl (Or.inr ⟨by omega, hv⟩)
        · exact Or.inr (Or.inr ⟨by omega, by omega⟩)
  let rank : Fin n → ℕ := fun y => (Finset.univ.filter fun y' => lt y' y).card
  have hrank_lt : ∀ y : Fin n, rank y < n := by
    intro y
    have hss : (Finset.univ.filter fun y' => lt y' y) ⊂ Finset.univ := by
      rw [Finset.ssubset_iff_of_subset (Finset.subset_univ _)]
      exact ⟨y, Finset.mem_univ y, by simp [hlt_irrefl y]⟩
    simpa [rank] using Finset.card_lt_card hss
  let rankFin : Fin n → Fin n := fun y => ⟨rank y, hrank_lt y⟩
  have hrank_mono : ∀ {y₁ y₂}, lt y₁ y₂ → rank y₁ < rank y₂ := by
    intro y₁ y₂ hlt
    have hsub : (Finset.univ.filter fun y' => lt y' y₁) ⊆
        (Finset.univ.filter fun y' => lt y' y₂) := fun y' hy' => by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hy' ⊢
      exact hlt_trans hy' hlt
    have hss : (Finset.univ.filter fun y' => lt y' y₁) ⊂
        (Finset.univ.filter fun y' => lt y' y₂) := by
      rw [Finset.ssubset_iff_of_subset hsub]
      exact ⟨y₁, by simp [hlt], by simp [hlt_irrefl y₁]⟩
    exact Finset.card_lt_card hss
  have hrank_inj : Function.Injective rankFin := by
    intro y₁ y₂ heq
    by_contra hne
    have hval : rank y₁ = rank y₂ := congrArg Fin.val heq
    rcases hlt_trich hne with h | h
    · have := hrank_mono h; omega
    · have := hrank_mono h; omega
  let e : Equiv.Perm (Fin n) := Equiv.ofBijective rankFin (Finite.injective_iff_bijective.mp hrank_inj)
  refine ⟨e.symm, fun i j hij => ?_⟩
  by_contra hgt
  push Not at hgt
  have hlt : lt (e.symm j) (e.symm i) := Or.inl hgt
  have hrm : rank (e.symm j) < rank (e.symm i) := hrank_mono hlt
  have hei : (e (e.symm i)).val = i.val := by simp
  have hej : (e (e.symm j)).val = j.val := by simp
  change rank (e.symm i) = i.val at hei
  change rank (e.symm j) = j.val at hej
  have hijv : i.val ≤ j.val := hij
  omega

/-- Counting assignments `r : Fin m → Fin M` satisfying `∀ i ∈ S, j ≤ (r i).val`. -/
lemma card_pi_ge_on_subset {m M : ℕ} (S : Finset (Fin m)) (j : ℕ) (hj : j ≤ M) :
    (Finset.univ.filter fun r : Fin m → Fin M => ∀ i ∈ S, j ≤ (r i).val).card =
      (M - j) ^ S.card * M ^ (m - S.card) := by
  let A := Finset.univ.filter fun v : Fin M => j ≤ v.val
  have hAcard : Fintype.card {v : Fin M // j ≤ v.val} = M - j := by
    have heq : Fintype.card {v : Fin M // j ≤ v.val} = A.card := by
      rw [Fintype.card_subtype]
    rw [heq]
    let B := Finset.univ.filter fun v : Fin M => v.val < j
    have hdisj : Disjoint A B := by
      rw [Finset.disjoint_left]; intro v hA hB
      simp only [A, B, Finset.mem_filter, Finset.mem_univ, true_and] at hA hB; omega
    have hunion : A ∪ B = Finset.univ := by
      ext v; simp only [A, B, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      omega
    have hBcard : B.card = j := by
      let f : Fin j ↪ Fin M := ⟨fun t => ⟨t.val, by omega⟩, fun t₁ t₂ h => Fin.ext (congrArg (Fin.val : Fin M → ℕ) h)⟩
      have hBeq : B = Finset.univ.map f := by
        ext v; simp only [B, f, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_map]
        constructor
        · intro hv; exact ⟨⟨v.val, hv⟩, Fin.ext rfl⟩
        · rintro ⟨t, rfl⟩; exact t.isLt
      rw [hBeq, Finset.card_map, Finset.card_univ, Fintype.card_fin]
    have htot := Finset.card_union_of_disjoint hdisj
    rw [hunion, Finset.card_univ, Fintype.card_fin, hBcard] at htot
    omega
  let e : {r : Fin m → Fin M // ∀ i ∈ S, j ≤ (r i).val} ≃
      (({i : Fin m // i ∈ S} → {v : Fin M // j ≤ v.val}) × ({i : Fin m // i ∉ S} → Fin M)) :=
    { toFun := fun r =>
        (fun i => ⟨r.val i.val, r.property i.val i.property⟩, fun i => r.val i.val)
      invFun := fun p =>
        ⟨fun i => if hi : i ∈ S then (p.1 ⟨i, hi⟩).val else p.2 ⟨i, hi⟩,
         fun i hi => by simp only [hi, ↓reduceDIte]; exact (p.1 ⟨i, hi⟩).property⟩
      left_inv := fun r => by
        ext i; dsimp only; split_ifs with hi <;> rfl
      right_inv := fun p => by
        ext i
        · simp [i.property]
        · simp [i.property] }
  have hsub : (Finset.univ.filter fun r : Fin m → Fin M => ∀ i ∈ S, j ≤ (r i).val).card =
      Fintype.card {r : Fin m → Fin M // ∀ i ∈ S, j ≤ (r i).val} :=
    (Fintype.card_subtype _).symm
  rw [hsub, Fintype.card_congr e, Fintype.card_prod, Fintype.card_pi, Fintype.card_pi]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin, hAcard]
  have hS1 : Fintype.card {i : Fin m // i ∈ S} = S.card := Fintype.card_coe S
  have hS2 : Fintype.card {i : Fin m // i ∉ S} = m - S.card := by
    rw [Fintype.card_subtype_compl, Fintype.card_fin, hS1]
  rw [hS1, hS2]

/-- Counting assignments `r : Fin m → Fin M` with `(r i).val < t`. -/
lemma card_pi_coord_lt {m M : ℕ} (i : Fin m) (t : ℕ) (ht : t ≤ M) :
    (Finset.univ.filter fun r : Fin m → Fin M => (r i).val < t).card =
      t * M ^ (m - 1) := by
  have htcard : Fintype.card {v : Fin M // v.val < t} = t := by
    rw [Fintype.card_subtype]
    let f : Fin t ↪ Fin M := ⟨fun u => ⟨u.val, by omega⟩, fun u₁ u₂ h => Fin.ext (congrArg (Fin.val : Fin M → ℕ) h)⟩
    have heq : (Finset.univ.filter fun v : Fin M => v.val < t) = Finset.univ.map f := by
      ext v; simp only [f, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_map]
      constructor
      · intro hv; exact ⟨⟨v.val, hv⟩, Fin.ext rfl⟩
      · rintro ⟨u, rfl⟩; exact u.isLt
    rw [heq, Finset.card_map, Finset.card_univ, Fintype.card_fin]
  let e : {r : Fin m → Fin M // (r i).val < t} ≃
      ({v : Fin M // v.val < t} × ({ℓ : Fin m // ℓ ≠ i} → Fin M)) :=
    { toFun := fun r => (⟨r.val i, r.property⟩, fun ℓ => r.val ℓ.val)
      invFun := fun p =>
        ⟨fun ℓ => if h : ℓ = i then p.1.val else p.2 ⟨ℓ, h⟩,
         by simp only [↓reduceDIte]; exact p.1.property⟩
      left_inv := fun r => by
        apply Subtype.ext; funext ℓ; dsimp only; split_ifs with h
        · subst h; rfl
        · rfl
      right_inv := fun p => by
        ext
        · simp
        · rename_i ℓ; simp [ℓ.property] }
  have hsub : (Finset.univ.filter fun r : Fin m → Fin M => (r i).val < t).card =
      Fintype.card {r : Fin m → Fin M // (r i).val < t} :=
    (Fintype.card_subtype _).symm
  rw [hsub, Fintype.card_congr e, Fintype.card_prod, Fintype.card_pi, htcard]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  have hcompl : Fintype.card {ℓ : Fin m // ℓ ≠ i} = m - 1 := by
    rw [Fintype.card_subtype_compl, Fintype.card_fin, Fintype.card_unique]
  rw [hcompl]

/-- **Lemma 6 (Master Random `M`-Bucket Ordering Bound, `PROOF.md` §5):**
Unifies Case (A) (bounded `Y`-degree: set `Ylo = Finset.univ`, `q_max = 0`, `V_var = d^2`)
and Case (B) (arbitrary degree: set `Ylo = {y | degY y ≤ L}`, `q_max = d / (L + 1)`,
`V_var = 1 + d * L`).
Under the union-bound hypothesis `(⋆)`, `Γ` contains a `k × k` strictly upper triangular
zero-submatrix with integer size `k > (1 - θ) * n`. -/
theorem lemma6_random_bucket_ordering {n M : ℕ} (hn : 1 ≤ n) (hM : 2 ≤ M)
    (G : BipartiteGraph n) {d θ qmax Vvar : ℝ}
    (hd : 1 ≤ d) (hE : (G.edgeCount : ℝ) ≤ d * (n : ℝ))
    (hθ0 : 0 < θ) (hθ1 : θ < 1)
    (_hq0 : 0 ≤ qmax) (hqθ : qmax < θ) (hVpos : 0 < Vvar)
    (Ylo : Finset (Fin n))
    (hYhi_card : ((n - Ylo.card : ℕ) : ℝ) ≤ qmax * (n : ℝ))
    (hYlo_var : ∑ y ∈ Ylo, ((max 1 (G.degY y) : ℕ) : ℝ) ^ 2 ≤ Vvar * (n : ℝ))
    (hmu_lt : ∀ j : Fin M,
      1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ d - ((j.val : ℝ) / (M : ℝ)) * (1 - qmax) < θ)
    (hunion :
      (∑ j : Fin M,
        Real.exp (-2 * (θ - (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ d -
          ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
          (if j.val + 1 = M then (1 : ℝ) else Vvar) * (n : ℝ))) < 1) :
    ∃ k : ℕ, (1 - θ) * (n : ℝ) < (k : ℝ) ∧ G.HasZeroUpperTri k := by
  have hn_pos : (0 : ℝ) < (n : ℝ) := Nat.cast_pos.mpr hn
  have hM_pos_nat : 0 < M := by omega
  have hM_pos : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hM_pos_nat
  have hM_ne : (M : ℝ) ≠ 0 := ne_of_gt hM_pos
  have : Nonempty (Fin M) := ⟨⟨0, hM_pos_nat⟩⟩
  let m : ℕ := Ylo.card
  have hm_le : m ≤ n := by
    simpa [m] using Finset.card_le_univ Ylo
  have hm_lb : (1 - qmax) * (n : ℝ) ≤ (m : ℝ) := by
    have hcast : ((n - m : ℕ) : ℝ) = (n : ℝ) - (m : ℝ) := Nat.cast_sub hm_le
    linarith [hYhi_card]
  have hm_pos : 0 < m := by
    have h1 : (0 : ℝ) < (m : ℝ) := by nlinarith
    exact Nat.cast_pos.mp h1
  let eLo' : Fin m ≃ {y : Fin n // y ∈ Ylo} :=
    (Fintype.equivOfCardEq (by simp [m]))
  -- Define `Vset r j` (`j : ℕ`, `0 ≤ j ≤ M`) and `Wset r j` and `D j r`
  let Vset : (Fin m → Fin M) → ℕ → Finset (Fin n) := fun r j =>
    Finset.univ.filter fun y => ∃ hy : y ∈ Ylo, (r (eLo'.symm ⟨y, hy⟩)).val < j
  let Wset : (Fin m → Fin M) → ℕ → Finset (Fin n) := fun r j =>
    (Vset r j).biUnion fun y => G.nbhdY y
  let D : Fin M → (Fin m → Fin M) → ℝ := fun j r =>
    ((Wset r (j.val + 1)).card : ℝ) - ((Vset r j.val).card : ℝ)
  let μ : Fin M → ℝ := fun j =>
    1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ d - ((j.val : ℝ) / (M : ℝ)) * (1 - qmax)
  let Vj : Fin M → ℝ := fun j => if j.val + 1 = M then 1 else Vvar
  -- **Step 2: Upper bound `unifExp (D j) ≤ μ j * n` for every `j : Fin M`**
  have hExp_D : ∀ j : Fin M, unifExp (D j) ≤ μ j * (n : ℝ) := by
    intro j
    -- (a) Exact expectation of `|Vset r j.val|`
    have hExp_V : unifExp (fun r => ((Vset r j.val).card : ℝ)) =
        ((j.val : ℝ) / (M : ℝ)) * (m : ℝ) := by
      have hcard_V : ∀ r : Fin m → Fin M,
          ((Vset r j.val).card : ℝ) =
          ∑ i : Fin m, if (r i).val < j.val then (1 : ℝ) else 0 := by
        intro r
        have hbij : (Vset r j.val).card =
            (Finset.univ.filter fun i : Fin m => (r i).val < j.val).card := by
          refine Finset.card_bij (fun y hy => eLo'.symm ⟨y, (Finset.mem_filter.mp hy).2.choose⟩)
            ?_ ?_ ?_
          · intro y hy
            have h2 := (Finset.mem_filter.mp hy).2
            exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, h2.choose_spec⟩
          · intro y₁ hy₁ y₂ hy₂ heq
            have := eLo'.symm.injective heq
            exact congrArg Subtype.val this
          · intro i hi
            have hi' : (r i).val < j.val := (Finset.mem_filter.mp hi).2
            refine ⟨(eLo' i).val, Finset.mem_filter.mpr ⟨Finset.mem_univ _, ⟨(eLo' i).property, ?_⟩⟩, ?_⟩
            · simpa using hi'
            · simp
        rw [hbij, Finset.card_filter, Nat.cast_sum]
        refine Finset.sum_congr rfl fun i _ => by split_ifs <;> simp
      unfold unifExp
      simp_rw [hcard_V]
      rw [Finset.sum_comm]
      have hcoord : ∀ i : Fin m,
          (∑ r : Fin m → Fin M, if (r i).val < j.val then (1 : ℝ) else 0) =
          (j.val : ℝ) * (M : ℝ) ^ (m - 1) := by
        intro i
        have h1 : (∑ r : Fin m → Fin M, if (r i).val < j.val then (1 : ℝ) else 0) =
            ((Finset.univ.filter fun r : Fin m → Fin M => (r i).val < j.val).card : ℝ) := by
          rw [Finset.card_filter, Nat.cast_sum]
          refine Finset.sum_congr rfl fun r _ => by split_ifs <;> simp
        rw [h1, card_pi_coord_lt i j.val (le_of_lt j.isLt)]
        push_cast; rfl
      simp_rw [hcoord, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      have hpow : (M : ℝ) ^ m = (M : ℝ) * (M : ℝ) ^ (m - 1) := by
        rw [← pow_succ', Nat.sub_add_cancel hm_pos]
      rw [hpow]
      have hpow_ne : (M : ℝ) ^ (m - 1) ≠ 0 := pow_ne_zero _ hM_ne
      field_simp [hM_ne, hpow_ne]
    -- (b) Upper bound on `unifExp (|Wset r (j+1)|)`
    have hExp_W : unifExp (fun r => ((Wset r (j.val + 1)).card : ℝ)) ≤
        (n : ℝ) * (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ d) := by
      by_cases hjM : j.val + 1 = M
      · -- `j + 1 = M`: `1 - (1 - 1)^d = 1`, and `|Wset| ≤ n` deterministically
        have h1 : (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) = 0 := by
          rw [hjM, div_self hM_ne, sub_self]
        rw [h1, Real.zero_rpow (by linarith : d ≠ 0), sub_zero, mul_one]
        unfold unifExp
        have hsum_le : ∑ r : Fin m → Fin M, ((Wset r (j.val + 1)).card : ℝ) ≤
            ∑ _r : Fin m → Fin M, (n : ℝ) := by
          refine Finset.sum_le_sum fun r _ => ?_
          exact_mod_cast (show (Wset r (j.val + 1)).card ≤ n by
            simpa using Finset.card_le_univ (Wset r (j.val + 1)))
        have hcard_pow : (0 : ℝ) < (Fintype.card (Fin M) : ℝ) ^ m := by
          simp only [Fintype.card_fin]; exact pow_pos hM_pos m
        refine (div_le_iff₀ hcard_pow).mpr ?_
        calc ∑ r : Fin m → Fin M, ((Wset r (j.val + 1)).card : ℝ)
            ≤ ∑ _r : Fin m → Fin M, (n : ℝ) := hsum_le
          _ = (n : ℝ) * ((Fintype.card (Fin M) : ℝ) ^ m) := by
              simp [Fintype.card_pi, mul_comm]
      · -- `j + 1 < M`: `1 - p_j ∈ (0, 1)`, exact expectation + discrete Jensen
        have hjlt : j.val + 1 < M := by have := j.isLt; omega
        set pj : ℝ := ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)
        have h1mp_pos : 0 < 1 - pj := by
          dsimp only [pj]
          rw [sub_pos, div_lt_one hM_pos]
          exact_mod_cast hjlt
        have h1mp_lt1 : 1 - pj < 1 := by
          dsimp only [pj]
          have : (0 : ℝ) < ((j.val + 1 : ℕ) : ℝ) / (M : ℝ) := by positivity
          linarith
        let Sx : Fin n → Finset (Fin m) := fun x =>
          Finset.univ.filter fun i => G.adj x (eLo' i).val
        have hW_mem : ∀ (r : Fin m → Fin M) (x : Fin n),
            x ∉ Wset r (j.val + 1) ↔ ∀ i ∈ Sx x, j.val + 1 ≤ (r i).val := by
          intro r x
          simp only [Wset, Finset.mem_biUnion, not_exists, not_and, Vset, Finset.mem_filter,
            Finset.mem_univ, true_and, G.mem_nbhdY, Sx]
          constructor
          · intro h i hadj
            by_contra hlt
            push Not at hlt
            exact h (eLo' i).val ⟨(eLo' i).property, by simpa using hlt⟩ hadj
          · intro h y ⟨hy, hlt⟩ hadj
            have := h (eLo'.symm ⟨y, hy⟩) (by simpa using hadj)
            omega
        have hW_card : ∀ r : Fin m → Fin M,
            ((Wset r (j.val + 1)).card : ℝ) =
            (n : ℝ) - ∑ x : Fin n, if x ∉ Wset r (j.val + 1) then (1 : ℝ) else 0 := by
          intro r
          have h1 : (Wset r (j.val + 1)).card +
              (Finset.univ.filter fun x : Fin n => x ∉ Wset r (j.val + 1)).card = n := by
            have hdisj : Disjoint (Wset r (j.val + 1))
                (Finset.univ.filter fun x : Fin n => x ∉ Wset r (j.val + 1)) := by
              rw [Finset.disjoint_left]; intro x hx hnx
              exact (Finset.mem_filter.mp hnx).2 hx
            have hunion : Wset r (j.val + 1) ∪
                (Finset.univ.filter fun x : Fin n => x ∉ Wset r (j.val + 1)) = Finset.univ := by
              ext x; by_cases hx : x ∈ Wset r (j.val + 1) <;> simp [hx]
            rw [← Finset.card_union_of_disjoint hdisj, hunion, Finset.card_univ, Fintype.card_fin]
          have h2 : ((Finset.univ.filter fun x : Fin n => x ∉ Wset r (j.val + 1)).card : ℝ) =
              ∑ x : Fin n, if x ∉ Wset r (j.val + 1) then (1 : ℝ) else 0 := by
            rw [Finset.card_filter, Nat.cast_sum]
            refine Finset.sum_congr rfl fun x _ => by split_ifs <;> simp
          rw [← h2]
          have h1R : ((Wset r (j.val + 1)).card : ℝ) +
              ((Finset.univ.filter fun x : Fin n => x ∉ Wset r (j.val + 1)).card : ℝ) = (n : ℝ) := by
            exact_mod_cast h1
          linarith
        have hExp_notW : ∀ x : Fin n,
            unifExp (fun r => if x ∉ Wset r (j.val + 1) then (1 : ℝ) else 0) =
            (1 - pj) ^ (Sx x).card := by
          intro x
          unfold unifExp
          have hcnt : (∑ r : Fin m → Fin M, if x ∉ Wset r (j.val + 1) then (1 : ℝ) else 0) =
              ((M - (j.val + 1) : ℕ) : ℝ) ^ (Sx x).card * (M : ℝ) ^ (m - (Sx x).card) := by
            have hfilt : (∑ r : Fin m → Fin M, if x ∉ Wset r (j.val + 1) then (1 : ℝ) else 0) =
                ((Finset.univ.filter fun r : Fin m → Fin M =>
                  ∀ i ∈ Sx x, j.val + 1 ≤ (r i).val).card : ℝ) := by
              rw [Finset.card_filter, Nat.cast_sum]
              refine Finset.sum_congr rfl fun r _ => ?_
              simp only [hW_mem r x]
              split_ifs <;> simp
            rw [hfilt, card_pi_ge_on_subset (Sx x) (j.val + 1) (le_of_lt hjlt)]
            push_cast; rfl
          rw [hcnt, Fintype.card_fin]
          have hSle : (Sx x).card ≤ m := by simpa using Finset.card_le_univ (Sx x)
          have hpow : (M : ℝ) ^ m = (M : ℝ) ^ (Sx x).card * (M : ℝ) ^ (m - (Sx x).card) := by
            rw [← pow_add, Nat.add_sub_of_le hSle]
          rw [hpow, mul_div_mul_right _ _ (pow_ne_zero _ hM_ne), ← div_pow]
          congr 1
          rw [Nat.cast_sub (le_of_lt hjlt)]
          dsimp only [pj]
          field_simp [hM_ne]
        have hExp_W_eq : unifExp (fun r => ((Wset r (j.val + 1)).card : ℝ)) =
            (n : ℝ) - ∑ x : Fin n, (1 - pj) ^ (Sx x).card := by
          unfold unifExp
          simp_rw [hW_card, Finset.sum_sub_distrib, sub_div]
          have hconst : (∑ _r : Fin m → Fin M, (n : ℝ)) / ((Fintype.card (Fin M) : ℝ) ^ m) =
              (n : ℝ) := by
            simp only [Finset.sum_const, Finset.card_univ, Fintype.card_pi, Finset.prod_const,
              Fintype.card_fin, nsmul_eq_mul, Nat.cast_pow]
            exact mul_div_cancel_left₀ (n : ℝ) (pow_ne_zero m hM_ne)
          rw [hconst, Finset.sum_comm, Finset.sum_div]
          congr 1
          refine Finset.sum_congr rfl fun x _ => hExp_notW x
        -- Sum of `deg_lo x` is `≤ G.edgeCount ≤ d * n`
        have hsum_Sx : (∑ x : Fin n, ((Sx x).card : ℝ)) ≤ d * (n : ℝ) := by
          have hnat : ∑ x : Fin n, (Sx x).card ≤ G.edgeCount := by
            rw [G.edgeCount_eq_sum_degX]
            refine Finset.sum_le_sum fun x _ => ?_
            have hinj : Set.InjOn (fun i : Fin m => (eLo' i).val) (Sx x : Set (Fin m)) :=
              fun i₁ _ i₂ _ h => eLo'.injective (Subtype.ext h)
            have hsub : (Sx x).image (fun i : Fin m => (eLo' i).val) ⊆ G.nbhdX x := by
              intro y hy
              rcases Finset.mem_image.mp hy with ⟨i, hi, rfl⟩
              exact (G.mem_nbhdX).mpr (Finset.mem_filter.mp hi).2
            calc (Sx x).card
                = ((Sx x).image (fun i : Fin m => (eLo' i).val)).card :=
                  (Finset.card_image_of_injOn hinj).symm
              _ ≤ (G.nbhdX x).card := Finset.card_le_card hsub
          exact le_trans (by exact_mod_cast hnat) hE
        -- Discrete Jensen via `convexOn_exp.map_sum_le`
        have hjensen : (n : ℝ) * (1 - pj) ^ d ≤ ∑ x : Fin n, (1 - pj) ^ (Sx x).card := by
          have hw0 : ∀ x ∈ (Finset.univ : Finset (Fin n)), (0 : ℝ) ≤ (1 : ℝ) / (n : ℝ) :=
            fun _ _ => div_nonneg zero_le_one (le_of_lt hn_pos)
          have hw1 : ∑ _x ∈ (Finset.univ : Finset (Fin n)), (1 : ℝ) / (n : ℝ) = 1 := by
            simp [mul_inv_cancel₀ (ne_of_gt hn_pos)]
          have hconv := convexOn_exp.map_sum_le hw0 hw1
            (fun x _ => Set.mem_univ (Real.log (1 - pj) * ((Sx x).card : ℝ)))
          have hlhs : ∑ x : Fin n, ((1 : ℝ) / (n : ℝ)) • (Real.log (1 - pj) * ((Sx x).card : ℝ)) =
              Real.log (1 - pj) * ((∑ x : Fin n, ((Sx x).card : ℝ)) / (n : ℝ)) := by
            simp only [smul_eq_mul, one_div]
            rw [← Finset.mul_sum, ← Finset.mul_sum, div_eq_inv_mul]
            ring
          have hrhs : ∑ x : Fin n, ((1 : ℝ) / (n : ℝ)) • Real.exp (Real.log (1 - pj) * ((Sx x).card : ℝ)) =
              (∑ x : Fin n, (1 - pj) ^ (Sx x).card) / (n : ℝ) := by
            simp only [smul_eq_mul, one_div, ← Finset.mul_sum]
            rw [div_eq_inv_mul]
            congr 1
            refine Finset.sum_congr rfl fun x _ => ?_
            rw [← Real.rpow_def_of_pos h1mp_pos, Real.rpow_natCast]
          rw [hlhs, hrhs] at hconv
          have hlog_neg : Real.log (1 - pj) ≤ 0 := Real.log_nonpos (le_of_lt h1mp_pos) (le_of_lt h1mp_lt1)
          have havg_le : (∑ x : Fin n, ((Sx x).card : ℝ)) / (n : ℝ) ≤ d :=
            (div_le_iff₀ hn_pos).mpr hsum_Sx
          have hmono : (1 - pj) ^ d ≤
              Real.exp (Real.log (1 - pj) * ((∑ x : Fin n, ((Sx x).card : ℝ)) / (n : ℝ))) := by
            rw [Real.rpow_def_of_pos h1mp_pos]
            exact Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left havg_le hlog_neg)
          have hdiv := le_trans hmono hconv
          exact (le_div_iff₀ hn_pos).mp hdiv |> fun h => by linarith
        rw [hExp_W_eq]
        linarith
    -- Combine `hExp_W` and `hExp_V`
    have hExp_sub : unifExp (D j) =
        unifExp (fun r => ((Wset r (j.val + 1)).card : ℝ)) -
        unifExp (fun r => ((Vset r j.val).card : ℝ)) := by
      simp only [unifExp, D, Finset.sum_sub_distrib, sub_div]
    rw [hExp_sub, hExp_V]
    have hV_lb : ((j.val : ℝ) / (M : ℝ)) * ((1 - qmax) * (n : ℝ)) ≤
        ((j.val : ℝ) / (M : ℝ)) * (m : ℝ) :=
      mul_le_mul_of_nonneg_left hm_lb (by positivity)
    dsimp only [μ]
    linarith
  -- **Step 3: Exact bounded differences of `D j`**
  have hDiff_D : ∀ (j : Fin M) (i : Fin m) (r : Fin m → Fin M) (v' : Fin M),
      |D j r - D j (Function.update r i v')| ≤
        if j.val + 1 = M then (1 : ℝ) else ((max 1 (G.degY (eLo' i).val) : ℕ) : ℝ) := by
    intro j i r v'
    let y : Fin n := (eLo' i).val
    let V0 : Finset (Fin n) := (Vset r j.val).erase y
    let V1 : Finset (Fin n) := (Vset r (j.val + 1)).erase y
    let W0 : Finset (Fin n) := V1.biUnion fun z => G.nbhdY z
    let δ : ℕ := (G.nbhdY y \ W0).card
    have hδ_le : δ ≤ G.degY y := Finset.card_le_card Finset.sdiff_subset
    -- Express `D j (Function.update r i v)` in terms of `W0, V0, δ` for ANY `v : Fin M`
    have hval : ∀ v : Fin M,
        D j (Function.update r i v) - ((W0.card : ℝ) - (V0.card : ℝ)) =
          if v.val < j.val then (δ : ℝ) - 1
          else if v.val = j.val then (δ : ℝ)
          else 0 := by
      intro v
      let rv := Function.update r i v
      have hV_other : ∀ (t : ℕ) (z : Fin n), z ≠ y → (z ∈ Vset rv t ↔ z ∈ Vset r t) := by
        intro t z hzy
        simp only [Vset, Finset.mem_filter, Finset.mem_univ, true_and]
        constructor <;> rintro ⟨hz, hlt⟩ <;> refine ⟨hz, ?_⟩
        · have hne : eLo'.symm ⟨z, hz⟩ ≠ i := fun h =>
            hzy (congrArg Subtype.val ((eLo'.symm_apply_eq).mp h))
          simpa [rv, Function.update_of_ne hne] using hlt
        · have hne : eLo'.symm ⟨z, hz⟩ ≠ i := fun h =>
            hzy (congrArg Subtype.val ((eLo'.symm_apply_eq).mp h))
          simpa [rv, Function.update_of_ne hne] using hlt
      have hV_self : ∀ t : ℕ, y ∈ Vset rv t ↔ v.val < t := by
        intro t
        simp only [Vset, Finset.mem_filter, Finset.mem_univ, true_and]
        constructor
        · rintro ⟨hy, hlt⟩
          have hsymm : eLo'.symm ⟨y, hy⟩ = i := by
            apply eLo'.injective; ext; simp [y]
          simpa [rv, hsymm] using hlt
        · intro hlt
          refine ⟨(eLo' i).property, ?_⟩
          have hsymm : eLo'.symm ⟨y, (eLo' i).property⟩ = i := by
            apply eLo'.injective; ext; simp [y]
          simpa [rv, hsymm] using hlt
      have hV0_eq : (Vset rv j.val).erase y = V0 := by
        ext z; by_cases hzy : z = y
        · simp [hzy, V0]
        · simp [hzy, V0, hV_other j.val z hzy]
      have hV1_eq : (Vset rv (j.val + 1)).erase y = V1 := by
        ext z; by_cases hzy : z = y
        · simp [hzy, V1]
        · simp [hzy, V1, hV_other (j.val + 1) z hzy]
      have hV0_card : ((Vset rv j.val).card : ℝ) =
          (V0.card : ℝ) + if v.val < j.val then 1 else 0 := by
        rw [← hV0_eq]
        by_cases hmem : y ∈ Vset rv j.val
        · have hlt : v.val < j.val := (hV_self j.val).mp hmem
          simp only [hlt, ↓reduceIte]
          have := Finset.card_erase_add_one hmem
          have hR : (((Vset rv j.val).erase y).card : ℝ) + 1 = ((Vset rv j.val).card : ℝ) := by
            exact_mod_cast this
          linarith
        · have hge : ¬ (v.val < j.val) := fun h => hmem ((hV_self j.val).mpr h)
          simp only [hge, ↓reduceIte, add_zero, Finset.erase_eq_of_notMem hmem]
      have hW_card : ((Wset rv (j.val + 1)).card : ℝ) =
          (W0.card : ℝ) + if v.val < j.val + 1 then (δ : ℝ) else 0 := by
        by_cases hmem : y ∈ Vset rv (j.val + 1)
        · have hlt : v.val < j.val + 1 := (hV_self (j.val + 1)).mp hmem
          simp only [hlt, ↓reduceIte]
          have hVins : Vset rv (j.val + 1) = insert y V1 := by
            rw [← hV1_eq, Finset.insert_erase hmem]
          have hWu : Wset rv (j.val + 1) = W0 ∪ (G.nbhdY y \ W0) := by
            simp only [Wset, hVins, Finset.biUnion_insert, W0]
            ext x; simp only [Finset.mem_union, Finset.mem_sdiff]; tauto
          rw [hWu, Finset.card_union_of_disjoint Finset.disjoint_sdiff]
          push_cast; rfl
        · have hge : ¬ (v.val < j.val + 1) := fun h => hmem ((hV_self (j.val + 1)).mpr h)
          simp only [hge, ↓reduceIte, add_zero]
          have hVeq : Vset rv (j.val + 1) = V1 := by
            rw [← hV1_eq, Finset.erase_eq_of_notMem hmem]
          simp [Wset, W0, hVeq]
      dsimp only [D]
      rw [hW_card, hV0_card]
      split_ifs <;> try omega
      all_goals ring
    have hr_self : Function.update r i (r i) = r := Function.update_eq_self i r
    have h1 := hval (r i)
    rw [hr_self] at h1
    have h2 := hval v'
    have hdiff_eq : D j r - D j (Function.update r i v') =
        (if (r i).val < j.val then (δ : ℝ) - 1 else if (r i).val = j.val then (δ : ℝ) else 0) -
        (if v'.val < j.val then (δ : ℝ) - 1 else if v'.val = j.val then (δ : ℝ) else 0) := by
      linarith
    rw [hdiff_eq]
    have hδ_nn : (0 : ℝ) ≤ (δ : ℝ) := Nat.cast_nonneg δ
    by_cases hjM : j.val + 1 = M
    · -- `j + 1 = M`: both `(r i).val` and `v'.val` are `≤ j.val`!
      simp only [hjM, ↓reduceIte]
      have hrle : (r i).val ≤ j.val := by have := (r i).isLt; omega
      have hvle : v'.val ≤ j.val := by have := v'.isLt; omega
      split_ifs <;> try omega
      all_goals rw [abs_le]; constructor <;> linarith
    · -- `j + 1 < M`: range is `≤ max 1 δ ≤ max 1 (degY y)`
      simp only [hjM, ↓reduceIte]
      have hmax1 : (1 : ℝ) ≤ ((max 1 (G.degY y) : ℕ) : ℝ) := by
        exact_mod_cast le_max_left 1 (G.degY y)
      have hmaxδ : (δ : ℝ) ≤ ((max 1 (G.degY y) : ℕ) : ℝ) := by
        exact_mod_cast le_trans hδ_le (le_max_right 1 (G.degY y))
      split_ifs <;> rw [abs_le] <;> constructor <;> linarith
  -- **Step 4: Apply McDiarmid (Lemma 5) to each `j : Fin M` and union bound**
  let badEvent : Fin M → Finset (Fin m → Fin M) := fun j =>
    Finset.univ.filter fun r => θ * (n : ℝ) ≤ D j r
  have hbad_bound : ∀ j : Fin M,
      ((badEvent j).card : ℝ) / ((M : ℝ) ^ m) ≤
        Real.exp (-2 * (θ - μ j) ^ 2 / Vj j * (n : ℝ)) := by
    intro j
    let cj : Fin m → ℝ := fun i =>
      if j.val + 1 = M then 1 else ((max 1 (G.degY (eLo' i).val) : ℕ) : ℝ)
    have hcj_nn : ∀ i, 0 ≤ cj i := fun i => by dsimp only [cj]; split_ifs <;> positivity
    have hVj_pos : 0 < Vj j := by dsimp only [Vj]; split_ifs <;> linarith
    have hC'_pos : 0 < Vj j * (n : ℝ) := mul_pos hVj_pos hn_pos
    have hsum_c : ∑ i : Fin m, cj i ^ 2 ≤ Vj j * (n : ℝ) := by
      by_cases hjM : j.val + 1 = M
      · simp only [cj, Vj, hjM, ↓reduceIte, one_pow, Finset.sum_const, Finset.card_univ,
          Fintype.card_fin, nsmul_eq_mul, mul_one, one_mul]
        exact_mod_cast hm_le
      · simp only [cj, Vj, hjM, ↓reduceIte]
        have hbij : ∑ i : Fin m, ((max 1 (G.degY (eLo' i).val) : ℕ) : ℝ) ^ 2 =
            ∑ y ∈ Ylo, ((max 1 (G.degY y) : ℕ) : ℝ) ^ 2 := by
          refine Finset.sum_bij (fun i _ => (eLo' i).val) ?_ ?_ ?_ ?_
          · intro i _; exact (eLo' i).property
          · intro i₁ _ i₂ _ h; exact eLo'.injective (Subtype.ext h)
          · intro y hy; exact ⟨eLo'.symm ⟨y, hy⟩, Finset.mem_univ _, by simp⟩
          · intro i _; rfl
        rw [hbij]
        exact hYlo_var
    let tj : ℝ := θ * (n : ℝ) - unifExp (D j)
    have htj_lb : (θ - μ j) * (n : ℝ) ≤ tj := by
      dsimp only [tj]; linarith [hExp_D j]
    have htj_pos : 0 < tj := by
      have : 0 < (θ - μ j) * (n : ℝ) := mul_pos (sub_pos.mpr (hmu_lt j)) hn_pos
      linarith
    have hsub_ev : badEvent j ⊆ Finset.univ.filter (fun r => tj ≤ D j r - unifExp (D j)) := by
      intro r hr
      simp only [badEvent, Finset.mem_filter, Finset.mem_univ, true_and] at hr ⊢
      dsimp only [tj]; linarith
    have hcard_le : ((badEvent j).card : ℝ) ≤
        ((Finset.univ.filter fun r => tj ≤ D j r - unifExp (D j)).card : ℝ) := by
      exact_mod_cast Finset.card_le_card hsub_ev
    have hmc := lemma5_mcdiarmid (D j) cj hcj_nn (hDiff_D j) hC'_pos hsum_c htj_pos
    simp only [Fintype.card_fin] at hmc
    refine le_trans (div_le_div_of_nonneg_right hcard_le (pow_nonneg (le_of_lt hM_pos) m)) ?_
    refine le_trans hmc (Real.exp_le_exp.mpr ?_)
    have ht2 : ((θ - μ j) * (n : ℝ)) ^ 2 ≤ tj ^ 2 := by
      have : 0 ≤ (θ - μ j) * (n : ℝ) := le_of_lt (mul_pos (sub_pos.mpr (hmu_lt j)) hn_pos)
      nlinarith
    have hrew : -2 * ((θ - μ j) * (n : ℝ)) ^ 2 / (Vj j * (n : ℝ)) =
        -2 * (θ - μ j) ^ 2 / Vj j * (n : ℝ) := by
      have hn_ne : (n : ℝ) ≠ 0 := ne_of_gt hn_pos
      have hVne : Vj j ≠ 0 := ne_of_gt hVj_pos
      field_simp [hn_ne, hVne]
    rw [← hrew]
    exact div_le_div_of_nonneg_right (by linarith) (le_of_lt hC'_pos)
  -- Union bound gives a good realization `r₀ : Fin m → Fin M`
  have hex_good : ∃ r₀ : Fin m → Fin M, ∀ j : Fin M, D j r₀ < θ * (n : ℝ) := by
    let allBad : Finset (Fin m → Fin M) := Finset.univ.biUnion badEvent
    have hcard_lt : (allBad.card : ℝ) < (M : ℝ) ^ m := by
      have h1 : (allBad.card : ℝ) ≤ ∑ j : Fin M, ((badEvent j).card : ℝ) := by
        exact_mod_cast Finset.card_biUnion_le
      have hpow_pos : (0 : ℝ) < (M : ℝ) ^ m := pow_pos hM_pos m
      have hdiv_lt : (allBad.card : ℝ) / ((M : ℝ) ^ m) < 1 := by
        calc (allBad.card : ℝ) / ((M : ℝ) ^ m)
            ≤ (∑ j : Fin M, ((badEvent j).card : ℝ)) / ((M : ℝ) ^ m) :=
              div_le_div_of_nonneg_right h1 (le_of_lt hpow_pos)
          _ = ∑ j : Fin M, ((badEvent j).card : ℝ) / ((M : ℝ) ^ m) := Finset.sum_div ..
          _ ≤ ∑ j : Fin M, Real.exp (-2 * (θ - μ j) ^ 2 / Vj j * (n : ℝ)) :=
              Finset.sum_le_sum fun j _ => hbad_bound j
          _ < 1 := hunion
      exact (div_lt_one hpow_pos).mp hdiv_lt
    have hne : (Finset.univ \ allBad).Nonempty := by
      rw [Finset.nonempty_iff_ne_empty]
      intro hemp
      have hsub : (Finset.univ : Finset (Fin m → Fin M)) ⊆ allBad :=
        Finset.sdiff_eq_empty_iff_subset.mp hemp
      have hle : M ^ m ≤ allBad.card := by
        have := Finset.card_le_card hsub
        simpa [Fintype.card_pi] using this
      have hleR : (M : ℝ) ^ m ≤ (allBad.card : ℝ) := by exact_mod_cast hle
      linarith
    obtain ⟨r₀, hr₀⟩ := hne
    have hnot : r₀ ∉ allBad := (Finset.mem_sdiff.mp hr₀).2
    refine ⟨r₀, fun j => ?_⟩
    by_contra hge
    push Not at hge
    exact hnot (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hge⟩⟩)
  -- **Step 1: Deterministic reduction from `r₀` to ordering `b` and Lemma 2**
  obtain ⟨r₀, hr₀⟩ := hex_good
  let key : Fin n → ℕ := fun y =>
    if hy : y ∈ Ylo then (r₀ (eLo'.symm ⟨y, hy⟩)).val else M
  obtain ⟨b, hb_mono⟩ := exists_perm_monotone key
  have hmem_Vset : ∀ (y : Fin n) (j : ℕ), j ≤ M → (y ∈ Vset r₀ j ↔ key y < j) := by
    intro y j hj
    by_cases hy : y ∈ Ylo
    · simp only [Vset, Finset.mem_filter, Finset.mem_univ, true_and, key, hy, ↓reduceDIte]
      exact ⟨fun ⟨_, h⟩ => h, fun h => ⟨trivial, h⟩⟩
    · simp only [Vset, Finset.mem_filter, Finset.mem_univ, true_and, key, hy, ↓reduceDIte]
      exact ⟨fun ⟨h, _⟩ => False.elim h, fun h => by omega⟩
  have hkey_iff_idx : ∀ (i : Fin n) (j : ℕ), j ≤ M →
      (i.val < (Vset r₀ j).card ↔ key (b i) < j) := by
    intro i j hj
    have hcard_eq : (Vset r₀ j).card = (Finset.univ.filter fun q : Fin n => key (b q) < j).card := by
      refine Finset.card_bij (fun y _ => b.symm y) ?_ ?_ ?_
      · intro y hy; exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simpa using (hmem_Vset y j hj).mp hy⟩
      · intro y₁ _ y₂ _ h; exact b.symm.injective h
      · intro q hq; exact ⟨b q, (hmem_Vset (b q) j hj).mpr (Finset.mem_filter.mp hq).2, by simp⟩
    rw [hcard_eq]
    constructor
    · intro hilt
      by_contra hge
      push Not at hge
      have hsub : (Finset.univ.filter fun q : Fin n => key (b q) < j) ⊆
          (Finset.univ.filter fun q : Fin n => q.val < i.val) := by
        intro q hq
        have hqk : key (b q) < j := (Finset.mem_filter.mp hq).2
        refine Finset.mem_filter.mpr ⟨Finset.mem_univ _, ?_⟩
        by_contra hqi
        push Not at hqi
        have := hb_mono i q hqi
        omega
      have hle := Finset.card_le_card hsub
      have hlt_card : (Finset.univ.filter fun q : Fin n => q.val < i.val).card = i.val := by
        let f : Fin i.val ↪ Fin n :=
          ⟨fun u => ⟨u.val, by omega⟩, fun u₁ u₂ h => Fin.ext (congrArg (Fin.val : Fin n → ℕ) h)⟩
        have heq : (Finset.univ.filter fun q : Fin n => q.val < i.val) = Finset.univ.map f := by
          ext q; simp only [f, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_map]
          exact ⟨fun hq => ⟨⟨q.val, hq⟩, Fin.ext rfl⟩, fun ⟨u, hu⟩ => by rw [← hu]; exact u.isLt⟩
        rw [heq, Finset.card_map, Finset.card_univ, Fintype.card_fin]
      omega
    · intro hklt
      have hsub : (Finset.univ.filter fun q : Fin n => q.val ≤ i.val) ⊆
          (Finset.univ.filter fun q : Fin n => key (b q) < j) := by
        intro q hq
        have hqi : q ≤ i := (Finset.mem_filter.mp hq).2
        have := hb_mono q i hqi
        exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by omega⟩
      have hle := Finset.card_le_card hsub
      have hle_card : (Finset.univ.filter fun q : Fin n => q.val ≤ i.val).card = i.val + 1 := by
        let f : Fin (i.val + 1) ↪ Fin n :=
          ⟨fun u => ⟨u.val, by omega⟩, fun u₁ u₂ h => Fin.ext (congrArg (Fin.val : Fin n → ℕ) h)⟩
        have heq : (Finset.univ.filter fun q : Fin n => q.val ≤ i.val) = Finset.univ.map f := by
          ext q; simp only [f, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_map]
          exact ⟨fun hq => ⟨⟨q.val, by omega⟩, Fin.ext rfl⟩,
            fun ⟨u, hu⟩ => by have huv : u.val = q.val := congrArg Fin.val hu; have := u.isLt; omega⟩
        rw [heq, Finset.card_map, Finset.card_univ, Fintype.card_fin]
      omega
  -- Choose `k = ⌊(1 - θ) * n⌋₊ + 1`
  let k : ℕ := Nat.floor ((1 - θ) * (n : ℝ)) + 1
  have hk_gt : (1 - θ) * (n : ℝ) < (k : ℝ) := by
    dsimp only [k]; push_cast; exact Nat.lt_floor_add_one _
  have hk_le_n : k ≤ n := by
    have hlt : (1 - θ) * (n : ℝ) < (n : ℝ) := by nlinarith
    have hfl : Nat.floor ((1 - θ) * (n : ℝ)) < n :=
      (Nat.floor_lt (by nlinarith)).mpr hlt
    dsimp only [k]; omega
  have hθn_le : θ * (n : ℝ) ≤ (n : ℝ) - (k : ℝ) + 1 := by
    have hfl : (Nat.floor ((1 - θ) * (n : ℝ)) : ℝ) ≤ (1 - θ) * (n : ℝ) :=
      Nat.floor_le (by nlinarith)
    dsimp only [k]; push_cast; linarith
  have hexcess : ∀ t : Fin n, (prefixNbhd G b t.val).card + k ≤ n + t.val := by
    intro t
    have hVset_M : (Vset r₀ M).card = m := by
      have heq : Vset r₀ M = Ylo := by
        ext y; simp only [Vset, Finset.mem_filter, Finset.mem_univ, true_and]
        exact ⟨fun ⟨hy, _⟩ => hy, fun hy => ⟨hy, (r₀ _).isLt⟩⟩
      rw [heq]
    have hreal_lt : ((prefixNbhd G b t.val).card : ℝ) < θ * (n : ℝ) + (t.val : ℝ) := by
      by_cases ht : t.val < m
      · have hkey_lt : key (b t) < M := (hkey_iff_idx t M le_rfl).mp (by rw [hVset_M]; exact ht)
        let j : Fin M := ⟨key (b t), hkey_lt⟩
        have hU_sub : prefixNbhd G b t.val ⊆ Wset r₀ (j.val + 1) := by
          intro x hx
          rcases Finset.mem_biUnion.mp hx with ⟨q, hq, hxq⟩
          have hqt : q ≤ t := (Finset.mem_filter.mp hq).2
          have hkq : key (b q) < j.val + 1 := by
            have := hb_mono q t hqt
            dsimp only [j]; omega
          have hbq_V : b q ∈ Vset r₀ (j.val + 1) := (hmem_Vset (b q) (j.val + 1) (by omega)).mpr hkq
          exact Finset.mem_biUnion.mpr ⟨b q, hbq_V, hxq⟩
        have hV_le_t : (Vset r₀ j.val).card ≤ t.val := by
          by_contra hgt
          push Not at hgt
          have hlt := (hkey_iff_idx t j.val (le_of_lt j.isLt)).mp hgt
          dsimp only [j] at hlt; omega
        have hU_le : ((prefixNbhd G b t.val).card : ℝ) ≤ ((Wset r₀ (j.val + 1)).card : ℝ) := by
          exact_mod_cast Finset.card_le_card hU_sub
        have hVt : ((Vset r₀ j.val).card : ℝ) ≤ (t.val : ℝ) := by exact_mod_cast hV_le_t
        have hDlt : D j r₀ < θ * (n : ℝ) := hr₀ j
        dsimp only [D] at hDlt
        linarith
      · have hU_le_n : ((prefixNbhd G b t.val).card : ℝ) ≤ (n : ℝ) := by
          exact_mod_cast (show (prefixNbhd G b t.val).card ≤ n by
            simpa using Finset.card_le_univ (prefixNbhd G b t.val))
        have hmt : (m : ℝ) ≤ (t.val : ℝ) := by exact_mod_cast (show m ≤ t.val by omega)
        have hcast : ((n - m : ℕ) : ℝ) = (n : ℝ) - (m : ℝ) := Nat.cast_sub hm_le
        have hqlt : qmax * (n : ℝ) < θ * (n : ℝ) := mul_lt_mul_of_pos_right hqθ hn_pos
        linarith [hYhi_card]
    have hnat_lt : (prefixNbhd G b t.val).card + k < n + t.val + 1 := by
      have hR : ((prefixNbhd G b t.val).card : ℝ) + (k : ℝ) < (n : ℝ) + (t.val : ℝ) + 1 := by
        linarith
      exact_mod_cast hR
    omega
  exact ⟨k, hk_gt, lemma2_ordering_excess b hk_le_n hexcess⟩

/-- The asymptotic excess constant `γ_d = (d - 1) * d ^ (-d / (d - 1))` (`PROOF.md` Lemma 7). -/
noncomputable def gammaVal (d : ℝ) : ℝ :=
  (d - 1) * d ^ (-d / (d - 1))

/-- **Lemma 7 (Exact Global Maximum of `f_d(p) = 1 - (1 - p)^d - p`, `PROOF.md` §5):**
For every real `d > 1` and `p ∈ [0, 1]`, `1 - (1 - p)^d - p ≤ γ_d = (d - 1) * d ^ (-d / (d - 1))`,
with equality at `p* = 1 - d ^ (-1 / (d - 1)) ∈ (0, 1)`. -/
theorem lemma7_max_fd {d : ℝ} (hd : 1 < d) :
    (∀ p : ℝ, 0 ≤ p → p ≤ 1 → 1 - (1 - p) ^ d - p ≤ gammaVal d) ∧
    (let pStar := 1 - d ^ (-(1 : ℝ) / (d - 1))
     0 < pStar ∧ pStar < 1 ∧ 1 - (1 - pStar) ^ d - pStar = gammaVal d) := by
  have hd_pos : 0 < d := by linarith
  have hdm1_pos : 0 < d - 1 := by linarith
  have hdm1_ne : d - 1 ≠ 0 := ne_of_gt hdm1_pos
  have hd_ne : d ≠ 0 := ne_of_gt hd_pos
  constructor
  · intro p hp0 hp1
    set q := 1 - p
    have hq0 : 0 ≤ q := by linarith
    have hrew : 1 - (1 - p) ^ d - p = q - q ^ d := by dsimp only [q]; ring
    rw [hrew]
    rcases eq_or_lt_of_le hq0 with hqeq | hqpos
    · rw [← hqeq, Real.zero_rpow hd_ne, sub_zero]
      unfold gammaVal; positivity
    · -- Weighted AM–GM via `convexOn_exp` with weights `1 / d` and `(d - 1) / d`
      let w1 : ℝ := 1 / d
      let w2 : ℝ := (d - 1) / d
      have hw1 : 0 ≤ w1 := by positivity
      have hw2 : 0 ≤ w2 := by positivity
      have hwsum : w1 + w2 = 1 := by dsimp only [w1, w2]; field_simp [hd_ne]; ring
      let x1 : ℝ := Real.log (d * q ^ d)
      let x2 : ℝ := Real.log (d ^ (-(1 : ℝ) / (d - 1)))
      have hx1_pos : 0 < d * q ^ d := mul_pos hd_pos (Real.rpow_pos_of_pos hqpos d)
      have hx2_pos : 0 < d ^ (-(1 : ℝ) / (d - 1)) := Real.rpow_pos_of_pos hd_pos _
      have harg : w1 * x1 + w2 * x2 = Real.log q := by
        dsimp only [w1, w2, x1, x2]
        rw [Real.log_mul hd_ne (ne_of_gt (Real.rpow_pos_of_pos hqpos d)),
            Real.log_rpow hqpos, Real.log_rpow hd_pos]
        field_simp [hd_ne, hdm1_ne]
        ring
      have hconv := convexOn_exp.2 (Set.mem_univ x1) (Set.mem_univ x2) hw1 hw2 hwsum
      simp only [smul_eq_mul, harg, Real.exp_log hqpos] at hconv
      dsimp only [x1, x2] at hconv
      rw [Real.exp_log hx1_pos, Real.exp_log hx2_pos] at hconv
      have hterm1 : w1 * (d * q ^ d) = q ^ d := by dsimp only [w1]; field_simp [hd_ne]
      have hterm2 : w2 * d ^ (-(1 : ℝ) / (d - 1)) = gammaVal d := by
        dsimp only [w2, gammaVal]
        rw [div_mul_eq_mul_div, mul_div_assoc]
        congr 1
        rw [div_eq_mul_inv, ← Real.rpow_neg_one d, ← Real.rpow_add hd_pos]
        congr 1
        field_simp [hdm1_ne]; ring
      rw [hterm1, hterm2] at hconv
      linarith
  · dsimp only
    have hpow_pos : 0 < d ^ (-(1 : ℝ) / (d - 1)) := Real.rpow_pos_of_pos hd_pos _
    have hpow_lt1 : d ^ (-(1 : ℝ) / (d - 1)) < 1 := by
      have hneg : -(1 : ℝ) / (d - 1) < 0 := by
        rw [div_lt_iff₀ hdm1_pos]; linarith
      exact Real.rpow_lt_one_of_one_lt_of_neg hd hneg
    refine ⟨by linarith, by linarith, ?_⟩
    rw [show 1 - (1 - d ^ (-(1 : ℝ) / (d - 1))) = d ^ (-(1 : ℝ) / (d - 1)) by ring]
    rw [← Real.rpow_mul (le_of_lt hd_pos)]
    have hexp1 : -(1 : ℝ) / (d - 1) * d = -d / (d - 1) := by ring
    rw [hexp1]
    have hsplit : d ^ (-(1 : ℝ) / (d - 1)) = d * d ^ (-d / (d - 1)) := by
      conv_lhs => rw [show -(1 : ℝ) / (d - 1) = 1 + (-d / (d - 1)) by field_simp [hdm1_ne]; ring]
      rw [Real.rpow_add hd_pos, Real.rpow_one]
    rw [hsplit]
    unfold gammaVal; ring

lemma gammaVal_three_lt : gammaVal 3 < 77 / 200 := by
  have hpos : 0 < gammaVal 3 := by unfold gammaVal; positivity
  have hsq : gammaVal 3 ^ 2 = 4 / 27 := by
    unfold gammaVal
    rw [mul_pow, ← Real.rpow_natCast ((3 : ℝ) ^ (-(3 : ℝ) / (3 - 1))) 2,
        ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 3)]
    have hexp : -(3 : ℝ) / (3 - 1) * (2 : ℕ) = -3 := by norm_num
    rw [hexp, Real.rpow_neg (by norm_num : (0 : ℝ) ≤ 3)]
    norm_num
  nlinarith [sq_nonneg (gammaVal 3 - 77 / 200)]

lemma gammaVal_four_lt : gammaVal 4 < 189 / 400 := by
  have hpos : 0 < gammaVal 4 := by unfold gammaVal; positivity
  have hcube : gammaVal 4 ^ 3 = 27 / 256 := by
    unfold gammaVal
    rw [mul_pow, ← Real.rpow_natCast ((4 : ℝ) ^ (-(4 : ℝ) / (4 - 1))) 3,
        ← Real.rpow_mul (by norm_num : (0 : ℝ) ≤ 4)]
    have hexp : -(4 : ℝ) / (4 - 1) * (3 : ℕ) = -4 := by norm_num
    rw [hexp, Real.rpow_neg (by norm_num : (0 : ℝ) ≤ 4)]
    norm_num
  have hlt : gammaVal 4 ^ 3 < (189 / 400 : ℝ) ^ 3 := by rw [hcube]; norm_num
  by_contra hge
  push Not at hge
  have hge3 : (189 / 400 : ℝ) ^ 3 ≤ gammaVal 4 ^ 3 :=
    pow_le_pow_left₀ (by norm_num) hge 3
  linarith

/-- Elementary rational lower bound `65 / 24 < exp 1` (`PROOF.md` §6). -/
lemma rational_lt_exp_one : (65 / 24 : ℝ) < Real.exp 1 := by
  have hle := Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 1) 6
  have hsum : (∑ i ∈ Finset.range 6, (1 : ℝ) ^ i / (i.factorial : ℝ)) = 163 / 60 := by
    simp [Finset.sum_range_succ, Nat.factorial]
    norm_num
  linarith

/-! ## §5. Main Theorems (Theorems 1, 2, 3, 4 & Small-`n` Counterexamples) -/

/-- **Theorem 1 (Valiant 1992 Conjecture 1 — Unconditional Proof, `PROOF.md` §6):**
For every `n ≥ 2223` and every bipartite graph `Γ` on `n + n` vertices with `Δ(Y) ≤ 3` or
`Δ(X) ≤ 3`, there exist an integer `k > n / 2` (i.e. `n < 2 * k`) and a permutation
`π : Equiv.Perm (Fin n)` such that over EVERY finite alphabet `A` with `|A| = s ≥ 2`:
1. `G^π` contains a loop-free acyclic induced subdigraph of size `k`;
2. Every public-broadcast protocol realizing `π` uses `w ≥ s ^ k` messages, and every
   `m`-common-node circuit computing `π` satisfies `m ≥ k > n / 2`;
3. Every guessing strategy for `Game(G^π, A)` succeeds on at most `s ^ (n - k)` inputs. -/
theorem theorem1_valiant_conj1 {n : ℕ} (hn : 2223 ≤ n) (G : BipartiteGraph n)
    (hdeg : G.MaxDegY 3 ∨ G.MaxDegX 3) :
    ∃ k : ℕ, n < 2 * k ∧
      ∃ π : Equiv.Perm (Fin n),
        G.HasAcyclicSubdigraph π k ∧
        ∀ (A : Type) [Fintype A], 2 ≤ Fintype.card A →
          (∀ w : ℕ, BroadcastProtocol G π A w → (Fintype.card A) ^ k ≤ w) ∧
          (∀ m : ℕ, CommonNodeCircuit G π A m → k ≤ m) ∧
          (∀ strat : GuessingStrategy G π A,
            (winningInputs G π A strat).card ≤ (Fintype.card A) ^ (n - k)) := by
  -- Reduce to `Δ(Y) ≤ 3` via Lemma 3 (transpose duality)
  have htri_of_Y : ∀ H : BipartiteGraph n, H.MaxDegY 3 →
      ∃ k : ℕ, n < 2 * k ∧ H.HasZeroUpperTri k := by
    intro H hY
    have hE : (H.edgeCount : ℝ) ≤ 3 * (n : ℝ) := by
      exact_mod_cast H.edgeCount_le_of_maxDegY hY
    have hYvar : ∑ y ∈ (Finset.univ : Finset (Fin n)),
        ((max 1 (H.degY y) : ℕ) : ℝ) ^ 2 ≤ (9 : ℝ) * (n : ℝ) := by
      calc ∑ y ∈ (Finset.univ : Finset (Fin n)), ((max 1 (H.degY y) : ℕ) : ℝ) ^ 2
          ≤ ∑ _y ∈ (Finset.univ : Finset (Fin n)), (9 : ℝ) := by
            refine Finset.sum_le_sum fun y _ => ?_
            have hle : ((max 1 (H.degY y) : ℕ) : ℝ) ≤ 3 := by
              exact_mod_cast max_le (by omega) (hY y)
            nlinarith [Nat.cast_nonneg (α := ℝ) (max 1 (H.degY y))]
        _ = 9 * (n : ℝ) := by simp [mul_comm]
    have hmu_bd : ∀ j : Fin 40,
        1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (40 : ℝ)) ^ (3 : ℝ) -
          ((j.val : ℝ) / (40 : ℝ)) * (1 - (0 : ℝ)) < 41 / 100 := by
      intro j
      set pj : ℝ := ((j.val + 1 : ℕ) : ℝ) / 40
      have hp0 : 0 ≤ pj := by positivity
      have hp1 : pj ≤ 1 := by
        dsimp only [pj]; rw [div_le_one (by norm_num)]
        exact_mod_cast j.isLt
      have hfd := (lemma7_max_fd (by norm_num : (1 : ℝ) < 3)).1 pj hp0 hp1
      have hgam := gammaVal_three_lt
      have heq : 1 - (1 - pj) ^ (3 : ℝ) - ((j.val : ℝ) / 40) * (1 - 0) =
          (1 - (1 - pj) ^ (3 : ℝ) - pj) + 1 / 40 := by
        dsimp only [pj]; push_cast; ring
      linarith
    have hunion :
        (∑ j : Fin 40,
          Real.exp (-2 * ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (40 : ℝ)) ^ (3 : ℝ) -
              ((j.val : ℝ) / (40 : ℝ)) * (1 - (0 : ℝ)))) ^ 2 /
            (if j.val + 1 = 40 then (1 : ℝ) else 9) * (n : ℝ))) < 1 := by
      have hterm : ∀ j : Fin 40,
          Real.exp (-2 * ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (40 : ℝ)) ^ (3 : ℝ) -
              ((j.val : ℝ) / (40 : ℝ)) * (1 - (0 : ℝ)))) ^ 2 /
            (if j.val + 1 = 40 then (1 : ℝ) else 9) * (n : ℝ)) < Real.exp (-4) := by
        intro j
        apply Real.exp_lt_exp.mpr
        have hgap : (9 / 100 : ℝ) < (1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (40 : ℝ)) ^ (3 : ℝ) -
              ((j.val : ℝ) / (40 : ℝ)) * (1 - (0 : ℝ))) := by
          linarith [hmu_bd j]
        have hgap2 : (81 / 10000 : ℝ) < ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (40 : ℝ)) ^ (3 : ℝ) -
              ((j.val : ℝ) / (40 : ℝ)) * (1 - (0 : ℝ)))) ^ 2 := by nlinarith
        have hnR : (2223 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
        split_ifs
        · nlinarith
        · nlinarith
      have hsum_lt : (∑ j : Fin 40,
          Real.exp (-2 * ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (40 : ℝ)) ^ (3 : ℝ) -
              ((j.val : ℝ) / (40 : ℝ)) * (1 - (0 : ℝ)))) ^ 2 /
            (if j.val + 1 = 40 then (1 : ℝ) else 9) * (n : ℝ))) < 40 * Real.exp (-4) := by
        calc _ < ∑ _j : Fin 40, Real.exp (-4) :=
              Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun j _ => hterm j
          _ = 40 * Real.exp (-4) := by simp
      have hexp4 : (40 : ℝ) * Real.exp (-4) < 1 := by
        have he1 := rational_lt_exp_one
        have he4 : (40 : ℝ) < Real.exp 1 ^ 4 := by
          have hpow : (65 / 24 : ℝ) ^ 4 < Real.exp 1 ^ 4 :=
            pow_lt_pow_left₀ he1 (by norm_num) (by norm_num)
          have h40 : (40 : ℝ) < (65 / 24 : ℝ) ^ 4 := by norm_num
          linarith
        have hrew : Real.exp 1 ^ 4 = Real.exp 4 := by
          rw [← Real.exp_nat_mul]; norm_num
        rw [hrew] at he4
        rw [Real.exp_neg]
        have hpos : 0 < Real.exp 4 := Real.exp_pos 4
        rw [mul_inv_lt_iff₀ hpos]
        linarith
      linarith
    obtain ⟨k, hk_gt, htri⟩ := lemma6_random_bucket_ordering (by omega : 1 ≤ n) (by omega : 2 ≤ 40)
      H (d := 3) (θ := 1 / 2) (qmax := 0) (Vvar := 9)
      (by norm_num) hE (by norm_num) (by norm_num) le_rfl (by norm_num) (by norm_num)
      Finset.univ (by simp) hYvar (fun j => by linarith [hmu_bd j]) hunion
    have hk_nat : n < 2 * k := by
      have : (n : ℝ) < 2 * (k : ℝ) := by linarith
      exact_mod_cast this
    exact ⟨k, hk_nat, htri⟩
  have htri : ∃ k : ℕ, n < 2 * k ∧ G.HasZeroUpperTri k := by
    rcases hdeg with hY | hX
    · exact htri_of_Y G hY
    · obtain ⟨k, hk, ht⟩ := htri_of_Y G.transpose ((G.transpose_maxDegY_iff).mpr hX)
      exact ⟨k, hk, (lemma3_transpose_duality G).mpr ht⟩
  obtain ⟨k, hk, hzero⟩ := htri
  obtain ⟨π, hacyc, hbounds⟩ := lemma1_upperTri_implies_bounds hzero
  exact ⟨k, hk, π, hacyc, fun A _ hs => hbounds A hs⟩

/-- Direct statement of **Valiant (1992) Conjecture 1** for Boolean circuits:
for every `n ≥ 2223` and every bipartite graph `Γ` of maximum degree `≤ 3`, there exists a
permutation `π` that NO Boolean circuit of topology `Γ` with `m ≤ n / 2` common bits computes. -/
theorem valiant_1992_conjecture1_boolean {n : ℕ} (hn : 2223 ≤ n) (G : BipartiteGraph n)
    (hdeg : G.MaxDeg 3) :
    ∃ π : Equiv.Perm (Fin n), ∀ m : ℕ, m ≤ n / 2 → IsEmpty (CommonNodeCircuit G π Bool m) := by
  obtain ⟨k, hk, π, _, hbounds⟩ := theorem1_valiant_conj1 hn G (Or.inl hdeg.2)
  refine ⟨π, fun m hm => ⟨fun C => ?_⟩⟩
  have hkm := (hbounds Bool (by decide)).2.1 m C
  omega

/-- **Theorem 2 (Extension to Degree 4, `PROOF.md` §6):**
For every `n ≥ 94815` and every bipartite graph with `Δ(Y) ≤ 4` or `Δ(X) ≤ 4`, the same
strict `k > n / 2` lower bounds hold over every finite alphabet `s ≥ 2`. -/
theorem theorem2_degree4 {n : ℕ} (hn : 94815 ≤ n) (G : BipartiteGraph n)
    (hdeg : G.MaxDegY 4 ∨ G.MaxDegX 4) :
    ∃ k : ℕ, n < 2 * k ∧
      ∃ π : Equiv.Perm (Fin n),
        G.HasAcyclicSubdigraph π k ∧
        ∀ (A : Type) [Fintype A], 2 ≤ Fintype.card A →
          (∀ w : ℕ, BroadcastProtocol G π A w → (Fintype.card A) ^ k ≤ w) ∧
          (∀ m : ℕ, CommonNodeCircuit G π A m → k ≤ m) ∧
          (∀ strat : GuessingStrategy G π A,
            (winningInputs G π A strat).card ≤ (Fintype.card A) ^ (n - k)) := by
  have htri_of_Y : ∀ H : BipartiteGraph n, H.MaxDegY 4 →
      ∃ k : ℕ, n < 2 * k ∧ H.HasZeroUpperTri k := by
    intro H hY
    have hE : (H.edgeCount : ℝ) ≤ 4 * (n : ℝ) := by
      exact_mod_cast H.edgeCount_le_of_maxDegY hY
    have hYvar : ∑ y ∈ (Finset.univ : Finset (Fin n)),
        ((max 1 (H.degY y) : ℕ) : ℝ) ^ 2 ≤ (16 : ℝ) * (n : ℝ) := by
      calc ∑ y ∈ (Finset.univ : Finset (Fin n)), ((max 1 (H.degY y) : ℕ) : ℝ) ^ 2
          ≤ ∑ _y ∈ (Finset.univ : Finset (Fin n)), (16 : ℝ) := by
            refine Finset.sum_le_sum fun y _ => ?_
            have hle : ((max 1 (H.degY y) : ℕ) : ℝ) ≤ 4 := by
              exact_mod_cast max_le (by omega) (hY y)
            nlinarith [Nat.cast_nonneg (α := ℝ) (max 1 (H.degY y))]
        _ = 16 * (n : ℝ) := by simp [mul_comm]
    obtain ⟨M, hM_eq⟩ : ∃ M : ℕ, M = 200 := ⟨200, rfl⟩
    have hM_real : (M : ℝ) = 200 := by exact_mod_cast hM_eq
    have hM_ge2 : 2 ≤ M := by omega
    have hmu_bd : ∀ j : Fin M,
        1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (4 : ℝ) -
          ((j.val : ℝ) / (M : ℝ)) * (1 - (0 : ℝ)) < 191 / 400 := by
      intro j
      set pj : ℝ := ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)
      have hp0 : 0 ≤ pj := by dsimp only [pj]; rw [hM_real]; positivity
      have hp1 : pj ≤ 1 := by
        dsimp only [pj]; rw [div_le_one (by rw [hM_real]; norm_num)]
        exact_mod_cast j.isLt
      have hfd := (lemma7_max_fd (by norm_num : (1 : ℝ) < 4)).1 pj hp0 hp1
      have hgam := gammaVal_four_lt
      have heq : 1 - (1 - pj) ^ (4 : ℝ) - ((j.val : ℝ) / (M : ℝ)) * (1 - 0) =
          (1 - (1 - pj) ^ (4 : ℝ) - pj) + 1 / 200 := by
        dsimp only [pj]; rw [hM_real]; push_cast; ring
      linarith
    have hunion :
        (∑ j : Fin M,
          Real.exp (-2 * ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (4 : ℝ) -
              ((j.val : ℝ) / (M : ℝ)) * (1 - (0 : ℝ)))) ^ 2 /
            (if j.val + 1 = M then (1 : ℝ) else 16) * (n : ℝ))) < 1 := by
      have hterm : ∀ j : Fin M,
          Real.exp (-2 * ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (4 : ℝ) -
              ((j.val : ℝ) / (M : ℝ)) * (1 - (0 : ℝ)))) ^ 2 /
            (if j.val + 1 = M then (1 : ℝ) else 16) * (n : ℝ)) < Real.exp (-6) := by
        intro j
        apply Real.exp_lt_exp.mpr
        have hgap : (9 / 400 : ℝ) < (1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (4 : ℝ) -
              ((j.val : ℝ) / (M : ℝ)) * (1 - (0 : ℝ))) := by
          linarith [hmu_bd j]
        have hgap2 : (81 / 160000 : ℝ) < ((1 / 2 : ℝ) -
            (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (4 : ℝ) -
              ((j.val : ℝ) / (M : ℝ)) * (1 - (0 : ℝ)))) ^ 2 := by nlinarith
        have hnR : (94815 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
        split_ifs
        · nlinarith
        · nlinarith
      have hexp6 : (200 : ℝ) * Real.exp (-6) < 1 := by
        have he1 := rational_lt_exp_one
        have he6 : (200 : ℝ) < Real.exp 1 ^ 6 := by
          have hpow : (65 / 24 : ℝ) ^ 6 < Real.exp 1 ^ 6 :=
            pow_lt_pow_left₀ he1 (by norm_num) (by norm_num)
          have h200 : (200 : ℝ) < (65 / 24 : ℝ) ^ 6 := by norm_num
          linarith
        have hrew : Real.exp 1 ^ 6 = Real.exp 6 := by
          rw [← Real.exp_nat_mul]; norm_num
        rw [hrew] at he6
        rw [Real.exp_neg, mul_inv_lt_iff₀ (Real.exp_pos 6)]
        linarith
      calc (∑ j : Fin M,
              Real.exp (-2 * ((1 / 2 : ℝ) -
                (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (4 : ℝ) -
                  ((j.val : ℝ) / (M : ℝ)) * (1 - (0 : ℝ)))) ^ 2 /
                (if j.val + 1 = M then (1 : ℝ) else 16) * (n : ℝ)))
          < ∑ _j : Fin M, Real.exp (-6) :=
            Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty_iff.mpr ⟨⟨0, by omega⟩⟩)
              fun j _ => hterm j
        _ = (M : ℝ) * Real.exp (-6) := by simp
        _ = 200 * Real.exp (-6) := by rw [hM_real]
        _ < 1 := hexp6
    obtain ⟨k, hk_gt, htri⟩ := lemma6_random_bucket_ordering (by omega : 1 ≤ n) hM_ge2
      H (d := 4) (θ := 1 / 2) (qmax := 0) (Vvar := 16)
      (by norm_num) hE (by norm_num) (by norm_num) le_rfl (by norm_num) (by norm_num)
      Finset.univ (by simp) hYvar (fun j => by linarith [hmu_bd j]) hunion
    have hk_nat : n < 2 * k := by
      have : (n : ℝ) < 2 * (k : ℝ) := by linarith
      exact_mod_cast this
    exact ⟨k, hk_nat, htri⟩
  have htri : ∃ k : ℕ, n < 2 * k ∧ G.HasZeroUpperTri k := by
    rcases hdeg with hY | hX
    · exact htri_of_Y G hY
    · obtain ⟨k, hk, ht⟩ := htri_of_Y G.transpose ((G.transpose_maxDegY_iff).mpr hX)
      exact ⟨k, hk, (lemma3_transpose_duality G).mpr ht⟩
  obtain ⟨k, hk, hzero⟩ := htri
  obtain ⟨π, hacyc, hbounds⟩ := lemma1_upperTri_implies_bounds hzero
  exact ⟨k, hk, π, hacyc, fun A _ hs => hbounds A hs⟩

/-- Helper for Case (B) high-degree trimming: `Ylo = {y | degY y ≤ L}` satisfies both
`|Y \ Ylo| ≤ (d / (L + 1)) * n` and `∑_{y ∈ Ylo} max(1, degY y)^2 ≤ (1 + d * L) * n`. -/
lemma trimming_bounds {n L : ℕ} (hL : 1 ≤ L) (G : BipartiteGraph n) {d : ℝ}
    (hE : (G.edgeCount : ℝ) ≤ d * (n : ℝ)) :
    let Ylo := Finset.univ.filter fun y : Fin n => G.degY y ≤ L
    ((n - Ylo.card : ℕ) : ℝ) ≤ (d / ((L + 1 : ℕ) : ℝ)) * (n : ℝ) ∧
    ∑ y ∈ Ylo, ((max 1 (G.degY y) : ℕ) : ℝ) ^ 2 ≤ (1 + d * (L : ℝ)) * (n : ℝ) := by
  intro Ylo
  let Yhi := Finset.univ.filter fun y : Fin n => L < G.degY y
  have hpart : Ylo.card + Yhi.card = n := by
    have hdisj : Disjoint Ylo Yhi := by
      rw [Finset.disjoint_left]; intro y h1 h2
      have h1' := (Finset.mem_filter.mp h1).2
      have h2' := (Finset.mem_filter.mp h2).2
      omega
    have hunion : Ylo ∪ Yhi = Finset.univ := by
      ext y; simp only [Ylo, Yhi, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
      omega
    rw [← Finset.card_union_of_disjoint hdisj, hunion, Finset.card_univ, Fintype.card_fin]
  have hYhi_eq : n - Ylo.card = Yhi.card := by omega
  constructor
  · rw [hYhi_eq]
    have hsum_hi : (L + 1) * Yhi.card ≤ G.edgeCount := by
      calc (L + 1) * Yhi.card
          = ∑ _y ∈ Yhi, (L + 1) := by simp [mul_comm]
        _ ≤ ∑ y ∈ Yhi, G.degY y := Finset.sum_le_sum fun y hy => by
            have := (Finset.mem_filter.mp hy).2; omega
        _ ≤ ∑ y : Fin n, G.degY y :=
            Finset.sum_le_univ_sum_of_nonneg fun _ => Nat.zero_le _
    have hsum_hiR : ((L + 1 : ℕ) : ℝ) * (Yhi.card : ℝ) ≤ d * (n : ℝ) := by
      have h1 : ((L + 1 : ℕ) : ℝ) * (Yhi.card : ℝ) ≤ (G.edgeCount : ℝ) := by
        exact_mod_cast hsum_hi
      linarith
    have hLp : (0 : ℝ) < ((L + 1 : ℕ) : ℝ) := by positivity
    rw [div_mul_eq_mul_div, le_div_iff₀ hLp]
    linarith
  · have hpt : ∀ y ∈ Ylo, ((max 1 (G.degY y) : ℕ) : ℝ) ^ 2 ≤ 1 + (L : ℝ) * (G.degY y : ℝ) := by
      intro y hy
      have hyle : G.degY y ≤ L := (Finset.mem_filter.mp hy).2
      have hnat : max 1 (G.degY y) ^ 2 ≤ 1 + L * G.degY y := by
        rcases Nat.eq_zero_or_pos (G.degY y) with h0 | hpos
        · simp [h0]
        · have hmax : max 1 (G.degY y) = G.degY y := max_eq_right hpos
          rw [hmax, sq]
          have : G.degY y * G.degY y ≤ L * G.degY y := Nat.mul_le_mul_right _ hyle
          omega
      exact_mod_cast hnat
    have hsum_deg : (∑ y ∈ Ylo, (G.degY y : ℝ)) ≤ d * (n : ℝ) := by
      have h1 : ∑ y ∈ Ylo, G.degY y ≤ G.edgeCount :=
        Finset.sum_le_univ_sum_of_nonneg fun _ => Nat.zero_le _
      exact le_trans (by exact_mod_cast h1) hE
    have hYlo_le : (Ylo.card : ℝ) ≤ (n : ℝ) := by
      exact_mod_cast (show Ylo.card ≤ n by simpa using Finset.card_le_univ Ylo)
    calc ∑ y ∈ Ylo, ((max 1 (G.degY y) : ℕ) : ℝ) ^ 2
        ≤ ∑ y ∈ Ylo, (1 + (L : ℝ) * (G.degY y : ℝ)) := Finset.sum_le_sum hpt
      _ = (Ylo.card : ℝ) + (L : ℝ) * ∑ y ∈ Ylo, (G.degY y : ℝ) := by
          rw [Finset.sum_add_distrib, ← Finset.mul_sum]; simp
      _ ≤ (n : ℝ) + (L : ℝ) * (d * (n : ℝ)) := by
          have hLnn : (0 : ℝ) ≤ (L : ℝ) := Nat.cast_nonneg L
          nlinarith
      _ = (1 + d * (L : ℝ)) * (n : ℝ) := by ring

/-- **Theorem 3 (Arbitrary-Degree Sparse Graphs with `|E| ≤ 3n`, `PROOF.md` §6):**
Dropping ALL maximum-degree restrictions on both `X` and `Y`, every bipartite graph on
`n ≥ 590000` vertices with `|E| ≤ 3n` has a permutation `π` achieving `k > n / 2` and all
three lower bounds over every alphabet `s ≥ 2`. -/
theorem theorem3_sparse_3n {n : ℕ} (hn : 590000 ≤ n) (G : BipartiteGraph n)
    (hE : G.edgeCount ≤ 3 * n) :
    ∃ k : ℕ, n < 2 * k ∧
      ∃ π : Equiv.Perm (Fin n),
        G.HasAcyclicSubdigraph π k ∧
        ∀ (A : Type) [Fintype A], 2 ≤ Fintype.card A →
          (∀ w : ℕ, BroadcastProtocol G π A w → (Fintype.card A) ^ k ≤ w) ∧
          (∀ m : ℕ, CommonNodeCircuit G π A m → k ≤ m) ∧
          (∀ strat : GuessingStrategy G π A,
            (winningInputs G π A strat).card ≤ (Fintype.card A) ^ (n - k)) := by
  have hER : (G.edgeCount : ℝ) ≤ 3 * (n : ℝ) := by exact_mod_cast hE
  obtain ⟨hYhi, hYvar⟩ := trimming_bounds (L := 39) (by omega) G hER
  have hmu_bd : ∀ j : Fin 50,
      1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (50 : ℝ)) ^ (3 : ℝ) -
        ((j.val : ℝ) / (50 : ℝ)) * (1 - (3 / 40 : ℝ)) < 48 / 100 := by
    intro j
    set pj : ℝ := ((j.val + 1 : ℕ) : ℝ) / 50
    have hp0 : 0 ≤ pj := by positivity
    have hp1 : pj ≤ 1 := by
      dsimp only [pj]; rw [div_le_one (by norm_num)]; exact_mod_cast j.isLt
    have hfd := (lemma7_max_fd (by norm_num : (1 : ℝ) < 3)).1 pj hp0 hp1
    have hgam := gammaVal_three_lt
    have hjlt : (j.val : ℝ) / 50 < 1 := by
      rw [div_lt_one (by norm_num)]; exact_mod_cast j.isLt
    have heq : 1 - (1 - pj) ^ (3 : ℝ) - ((j.val : ℝ) / 50) * (1 - 3 / 40) =
        (1 - (1 - pj) ^ (3 : ℝ) - pj) + 1 / 50 + ((j.val : ℝ) / 50) * (3 / 40) := by
      dsimp only [pj]; push_cast; ring
    linarith
  have hunion :
      (∑ j : Fin 50,
        Real.exp (-2 * ((1 / 2 : ℝ) -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (50 : ℝ)) ^ (3 : ℝ) -
            ((j.val : ℝ) / (50 : ℝ)) * (1 - (3 / 40 : ℝ)))) ^ 2 /
          (if j.val + 1 = 50 then (1 : ℝ) else 118) * (n : ℝ))) < 1 := by
    have hterm : ∀ j : Fin 50,
        Real.exp (-2 * ((1 / 2 : ℝ) -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (50 : ℝ)) ^ (3 : ℝ) -
            ((j.val : ℝ) / (50 : ℝ)) * (1 - (3 / 40 : ℝ)))) ^ 2 /
          (if j.val + 1 = 50 then (1 : ℝ) else 118) * (n : ℝ)) < Real.exp (-4) := by
      intro j
      apply Real.exp_lt_exp.mpr
      have hgap : (1 / 50 : ℝ) < (1 / 2 : ℝ) -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (50 : ℝ)) ^ (3 : ℝ) -
            ((j.val : ℝ) / (50 : ℝ)) * (1 - (3 / 40 : ℝ))) := by linarith [hmu_bd j]
      have hgap2 : (1 / 2500 : ℝ) < ((1 / 2 : ℝ) -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (50 : ℝ)) ^ (3 : ℝ) -
            ((j.val : ℝ) / (50 : ℝ)) * (1 - (3 / 40 : ℝ)))) ^ 2 := by nlinarith
      have hnR : (590000 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
      split_ifs
      · nlinarith
      · nlinarith
    have hexp4 : (50 : ℝ) * Real.exp (-4) < 1 := by
      have he1 := rational_lt_exp_one
      have he4 : (50 : ℝ) < Real.exp 1 ^ 4 := by
        have hpow : (65 / 24 : ℝ) ^ 4 < Real.exp 1 ^ 4 :=
          pow_lt_pow_left₀ he1 (by norm_num) (by norm_num)
        have h50 : (50 : ℝ) < (65 / 24 : ℝ) ^ 4 := by norm_num
        linarith
      have hrew : Real.exp 1 ^ 4 = Real.exp 4 := by
        rw [← Real.exp_nat_mul]; norm_num
      rw [hrew] at he4
      rw [Real.exp_neg, mul_inv_lt_iff₀ (Real.exp_pos 4)]
      linarith
    calc (∑ j : Fin 50,
            Real.exp (-2 * ((1 / 2 : ℝ) -
              (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (50 : ℝ)) ^ (3 : ℝ) -
                ((j.val : ℝ) / (50 : ℝ)) * (1 - (3 / 40 : ℝ)))) ^ 2 /
              (if j.val + 1 = 50 then (1 : ℝ) else 118) * (n : ℝ)))
        < ∑ _j : Fin 50, Real.exp (-4) :=
          Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty fun j _ => hterm j
      _ = 50 * Real.exp (-4) := by simp
      _ < 1 := hexp4
  have hYhi' : ((n - (Finset.univ.filter fun y : Fin n => G.degY y ≤ 39).card : ℕ) : ℝ) ≤
      (3 / 40 : ℝ) * (n : ℝ) := by
    have h40 : ((39 + 1 : ℕ) : ℝ) = 40 := by norm_num
    rw [h40] at hYhi; exact hYhi
  have hYvar' : ∑ y ∈ (Finset.univ.filter fun y : Fin n => G.degY y ≤ 39),
      ((max 1 (G.degY y) : ℕ) : ℝ) ^ 2 ≤ (118 : ℝ) * (n : ℝ) := by
    have h118 : (1 + (3 : ℝ) * (39 : ℕ)) = 118 := by norm_num
    rw [h118] at hYvar; exact hYvar
  obtain ⟨k, hk_gt, htri⟩ := lemma6_random_bucket_ordering (by omega : 1 ≤ n) (by omega : 2 ≤ 50)
    G (d := 3) (θ := 1 / 2) (qmax := 3 / 40) (Vvar := 118)
    (by norm_num) hER (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (Finset.univ.filter fun y : Fin n => G.degY y ≤ 39) hYhi' hYvar'
    (fun j => by linarith [hmu_bd j]) hunion
  have hk_nat : n < 2 * k := by
    have : (n : ℝ) < 2 * (k : ℝ) := by linarith
    exact_mod_cast this
  obtain ⟨π, hacyc, hbounds⟩ := lemma1_upperTri_implies_bounds htri
  exact ⟨k, hk_nat, π, hacyc, fun A _ hs => hbounds A hs⟩

/-- **Theorem 4 (General Asymptotic Theorem for Arbitrary Average Degree `d ≥ 2`, `PROOF.md` §6):**
For every integer `d ≥ 2`, `α_d = 1 - γ_d = 1 - (d - 1) * d ^ (-d / (d - 1))`, and every
`δ ∈ (0, α_d)`, setting `M = ⌈4 / δ⌉₊` and `L = ⌈4d / δ⌉₊`, every `n`-vertex bipartite graph
with `|E| ≤ dn` and `n > 2 * (1 + d * L) / δ ^ 2 * log M` admits a permutation `π` with
`k > (α_d - δ) * n` achieving all three lower bounds over every alphabet `s ≥ 2`. -/
theorem theorem4_general_average_degree {d : ℕ} (hd : 2 ≤ d) {δ : ℝ} (hδ0 : 0 < δ)
    (hδ_lt : δ < 1 - gammaVal d) {n : ℕ}
    (hn_gt : 2 * (1 + (d : ℝ) * (Nat.ceil (4 * (d : ℝ) / δ) : ℝ)) / δ ^ 2 *
        Real.log (Nat.ceil (4 / δ) : ℝ) < (n : ℝ))
    (G : BipartiteGraph n) (hE : G.edgeCount ≤ d * n) :
    ∃ k : ℕ, ((1 - gammaVal d) - δ) * (n : ℝ) < (k : ℝ) ∧
      ∃ π : Equiv.Perm (Fin n),
        G.HasAcyclicSubdigraph π k ∧
        ∀ (A : Type) [Fintype A], 2 ≤ Fintype.card A →
          (∀ w : ℕ, BroadcastProtocol G π A w → (Fintype.card A) ^ k ≤ w) ∧
          (∀ m : ℕ, CommonNodeCircuit G π A m → k ≤ m) ∧
          (∀ strat : GuessingStrategy G π A,
            (winningInputs G π A strat).card ≤ (Fintype.card A) ^ (n - k)) := by
  have hd_gt1 : (1 : ℝ) < (d : ℝ) := by exact_mod_cast (show 1 < d by omega)
  have hgam_pos : 0 < gammaVal d := by unfold gammaVal; positivity
  have hδ_lt1 : δ < 1 := by linarith
  let M : ℕ := Nat.ceil (4 / δ)
  let L : ℕ := Nat.ceil (4 * (d : ℝ) / δ)
  have hM_ge : 4 / δ ≤ (M : ℝ) := Nat.le_ceil _
  have hL_ge : 4 * (d : ℝ) / δ ≤ (L : ℝ) := Nat.le_ceil _
  have hM_ge5 : 5 ≤ M := by
    have h4 : (4 : ℝ) < 4 / δ := by rw [lt_div_iff₀ hδ0]; nlinarith
    have : (4 : ℝ) < (M : ℝ) := lt_of_lt_of_le h4 hM_ge
    have hnat : 4 < M := by exact_mod_cast this
    omega
  have hL_ge1 : 1 ≤ L := by
    have : (0 : ℝ) < 4 * (d : ℝ) / δ := by positivity
    have : (0 : ℝ) < (L : ℝ) := lt_of_lt_of_le this hL_ge
    exact Nat.cast_pos.mp this
  have hM_pos : (0 : ℝ) < (M : ℝ) := by positivity
  have hlogM_pos : 0 < Real.log (M : ℝ) := Real.log_pos (by exact_mod_cast (show 1 < M by omega))
  have hn_pos_R : (0 : ℝ) < (n : ℝ) := by
    have hpos : 0 < 2 * (1 + (d : ℝ) * (L : ℝ)) / δ ^ 2 * Real.log (M : ℝ) := by positivity
    linarith
  have hn1 : 1 ≤ n := Nat.cast_pos.mp hn_pos_R
  let θ : ℝ := gammaVal d + δ
  have hθ0 : 0 < θ := by dsimp only [θ]; linarith
  have hθ1 : θ < 1 := by dsimp only [θ]; linarith
  let qmax : ℝ := (d : ℝ) / ((L + 1 : ℕ) : ℝ)
  have hq0 : 0 ≤ qmax := by dsimp only [qmax]; positivity
  have hq_lt : qmax < δ / 4 := by
    dsimp only [qmax]
    have hLp : (0 : ℝ) < ((L + 1 : ℕ) : ℝ) := by positivity
    have hLgt : 4 * (d : ℝ) / δ < ((L + 1 : ℕ) : ℝ) := by push_cast; linarith
    rw [div_lt_div_iff₀ hLp (by norm_num : (0 : ℝ) < 4)]
    have : 4 * (d : ℝ) < ((L + 1 : ℕ) : ℝ) * δ := (div_lt_iff₀ hδ0).mp hLgt
    linarith
  have hinvM : (1 : ℝ) / (M : ℝ) ≤ δ / 4 := by
    rw [div_le_div_iff₀ hM_pos (by norm_num : (0 : ℝ) < 4)]
    have := (div_le_iff₀ hδ0).mp hM_ge
    linarith
  have hER : (G.edgeCount : ℝ) ≤ (d : ℝ) * (n : ℝ) := by exact_mod_cast hE
  obtain ⟨hYhi, hYvar⟩ := trimming_bounds hL_ge1 G hER
  have hmu_bd : ∀ j : Fin M,
      1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
        ((j.val : ℝ) / (M : ℝ)) * (1 - qmax) < gammaVal d + δ / 2 := by
    intro j
    set pj : ℝ := ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)
    have hp0 : 0 ≤ pj := by positivity
    have hp1 : pj ≤ 1 := by
      dsimp only [pj]; rw [div_le_one hM_pos]; exact_mod_cast j.isLt
    have hfd := (lemma7_max_fd hd_gt1).1 pj hp0 hp1
    have hjlt : (j.val : ℝ) / (M : ℝ) < 1 := by
      rw [div_lt_one hM_pos]; exact_mod_cast j.isLt
    have heq : 1 - (1 - pj) ^ (d : ℝ) - ((j.val : ℝ) / (M : ℝ)) * (1 - qmax) =
        (1 - (1 - pj) ^ (d : ℝ) - pj) + 1 / (M : ℝ) + ((j.val : ℝ) / (M : ℝ)) * qmax := by
      dsimp only [pj]; push_cast; field_simp [ne_of_gt hM_pos]; ring
    have hqm : ((j.val : ℝ) / (M : ℝ)) * qmax ≤ qmax := by
      nlinarith
    linarith
  have hVvar_ge1 : (1 : ℝ) ≤ 1 + (d : ℝ) * (L : ℝ) := by
    have : (0 : ℝ) ≤ (d : ℝ) * (L : ℝ) := by positivity
    linarith
  have hVvar_pos : 0 < 1 + (d : ℝ) * (L : ℝ) := by linarith
  have hunion :
      (∑ j : Fin M,
        Real.exp (-2 * (θ -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
            ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
          (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) * (n : ℝ))) < 1 := by
    have hterm : ∀ j : Fin M,
        Real.exp (-2 * (θ -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
            ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
          (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) * (n : ℝ)) <
        Real.exp (-δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ)))) := by
      intro j
      apply Real.exp_lt_exp.mpr
      have hgap : δ / 2 < θ -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
            ((j.val : ℝ) / (M : ℝ)) * (1 - qmax)) := by
        dsimp only [θ]; linarith [hmu_bd j]
      have hgap2 : δ ^ 2 / 4 < (θ -
          (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
            ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 := by nlinarith
      have hden_le : (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) ≤
          1 + (d : ℝ) * (L : ℝ) := by split_ifs <;> linarith
      have hden_pos : 0 < (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) := by
        split_ifs <;> linarith
      have h1 : (δ ^ 2 / 4) / (1 + (d : ℝ) * (L : ℝ)) <
          (θ - (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
            ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
          (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) := by
        calc (δ ^ 2 / 4) / (1 + (d : ℝ) * (L : ℝ))
            < (θ - (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
                ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 / (1 + (d : ℝ) * (L : ℝ)) :=
              div_lt_div_of_pos_right hgap2 hVvar_pos
          _ ≤ _ := div_le_div_of_nonneg_left (sq_nonneg _) hden_pos hden_le
      have hmul := mul_lt_mul_of_pos_right h1 hn_pos_R
      have hrew1 : -2 * (δ ^ 2 / 4 / (1 + (d : ℝ) * (L : ℝ)) * (n : ℝ)) =
          -δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ))) := by
        field_simp [ne_of_gt hVvar_pos]; ring
      have hrew2 : -2 * (θ - (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
          ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
          (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) * (n : ℝ) =
          -2 * ((θ - (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
            ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
            (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) * (n : ℝ)) := by ring
      rw [hrew2, ← hrew1]
      linarith
    have hlt1 : (M : ℝ) * Real.exp (-δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ)))) < 1 := by
      rw [← Real.exp_log hM_pos, ← Real.exp_add, Real.exp_lt_one_iff]
      have hden_pos : 0 < 2 * (1 + (d : ℝ) * (L : ℝ)) := by positivity
      have hδ2_pos : 0 < δ ^ 2 := by positivity
      have hmul := mul_lt_mul_of_pos_left hn_gt hδ2_pos
      have hsimp : δ ^ 2 * (2 * (1 + (d : ℝ) * (L : ℝ)) / δ ^ 2 * Real.log (M : ℝ)) =
          2 * (1 + (d : ℝ) * (L : ℝ)) * Real.log (M : ℝ) := by
        field_simp [ne_of_gt hδ2_pos]
      rw [hsimp] at hmul
      have hdiv := (lt_div_iff₀ hden_pos).mpr (by linarith : Real.log (M : ℝ) * (2 * (1 + (d : ℝ) * (L : ℝ))) < δ ^ 2 * (n : ℝ))
      linarith [show -δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ))) =
        -(δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ)))) by ring]
    calc (∑ j : Fin M,
            Real.exp (-2 * (θ -
              (1 - (1 - ((j.val + 1 : ℕ) : ℝ) / (M : ℝ)) ^ (d : ℝ) -
                ((j.val : ℝ) / (M : ℝ)) * (1 - qmax))) ^ 2 /
              (if j.val + 1 = M then (1 : ℝ) else 1 + (d : ℝ) * (L : ℝ)) * (n : ℝ)))
        < ∑ _j : Fin M, Real.exp (-δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ)))) :=
          Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty_iff.mpr ⟨⟨0, by omega⟩⟩)
            fun j _ => hterm j
      _ = (M : ℝ) * Real.exp (-δ ^ 2 * (n : ℝ) / (2 * (1 + (d : ℝ) * (L : ℝ)))) := by simp
      _ < 1 := hlt1
  obtain ⟨k, hk_gt, htri⟩ := lemma6_random_bucket_ordering hn1 (by omega : 2 ≤ M)
    G (d := d) (θ := θ) (qmax := qmax) (Vvar := 1 + (d : ℝ) * (L : ℝ))
    (le_of_lt hd_gt1) hER hθ0 hθ1 hq0 (by dsimp only [θ]; linarith) hVvar_pos
    (Finset.univ.filter fun y : Fin n => G.degY y ≤ L) hYhi hYvar
    (fun j => by dsimp only [θ]; linarith [hmu_bd j]) hunion
  obtain ⟨π, hacyc, hbounds⟩ := lemma1_upperTri_implies_bounds htri
  have hk_rew : ((1 - gammaVal d) - δ) * (n : ℝ) < (k : ℝ) := by
    have : 1 - θ = (1 - gammaVal d) - δ := by dsimp only [θ]; ring
    rw [← this]; exact hk_gt
  exact ⟨k, hk_rew, π, hacyc, fun A _ hs => hbounds A hs⟩

/-- **Small-`n` Necessity of the "Sufficiently Large `n`" Quantifier (`PROOF.md` §7):**
For every `n ∈ {1, 2, 3, 4, 5, 6}`, there exists a bipartite graph `G` of maximum degree `≤ 3`
that simultaneously computes ALL `n!` permutations using at most `n / 2` Boolean common bits. -/
theorem small_n_counterexamples :
    ∀ n : ℕ, 1 ≤ n → n ≤ 6 →
      ∃ G : BipartiteGraph n, G.MaxDeg 3 ∧
        ∀ π : Equiv.Perm (Fin n), Nonempty (CommonNodeCircuit G π Bool (n / 2)) := by
  intro n h1 h6
  -- Helper: if every output `y` can recover the entire input vector `x` from `m` common bits + `N(y)`,
  -- then `G` realizes EVERY permutation `π` with `m` common bits!
  have of_universal : ∀ {n m : ℕ} (G : BipartiteGraph n)
      (common : Fin m → (Fin n → Bool) → Bool)
      (recAll : ∀ y : Fin n, (Fin m → Bool) → ({x : Fin n // G.adj x y} → Bool) → Fin n → Bool),
      (∀ x y z, recAll y (fun i => common i x) (fun v => x v.val) z = x z) →
      ∀ π : Equiv.Perm (Fin n), Nonempty (CommonNodeCircuit G π Bool m) := fun G common recAll hrec π =>
    ⟨{ common := common
       output := fun y c loc => recAll y c loc (π y)
       correct := fun x y => hrec x y (π y) }⟩
  interval_cases n
  · -- `n = 1`: `K_{1,1}`, `m = 0`
    let G : BipartiteGraph 1 := ⟨fun _ _ => True⟩
    refine ⟨G, ⟨fun _ => by simp [BipartiteGraph.degX, BipartiteGraph.nbhdX, G],
                fun _ => by simp [BipartiteGraph.degY, BipartiteGraph.nbhdY, G]⟩,
      of_universal G Fin.elim0 (fun _ _ loc z => loc ⟨z, trivial⟩) (fun _ _ _ => rfl)⟩
  · -- `n = 2`: `K_{2,2}`, `m = 0 ≤ 1`
    let G : BipartiteGraph 2 := ⟨fun _ _ => True⟩
    refine ⟨G, ⟨fun _ => by simp [BipartiteGraph.degX, BipartiteGraph.nbhdX, G],
                fun _ => by simp [BipartiteGraph.degY, BipartiteGraph.nbhdY, G]⟩,
      of_universal G (fun _ _ => false) (fun _ _ loc z => loc ⟨z, trivial⟩) (fun _ _ _ => rfl)⟩
  · -- `n = 3`: `K_{3,3}`, `m = 0 ≤ 1`
    let G : BipartiteGraph 3 := ⟨fun _ _ => True⟩
    refine ⟨G, ⟨fun _ => by simp [BipartiteGraph.degX, BipartiteGraph.nbhdX, G],
                fun _ => by simp [BipartiteGraph.degY, BipartiteGraph.nbhdY, G]⟩,
      of_universal G (fun _ _ => false) (fun _ _ loc z => loc ⟨z, trivial⟩) (fun _ _ _ => rfl)⟩
  · -- `n = 4`: `K_{4,4} - M` (`x ≠ y`), `f_0 = x_0 ⊕ x_1 ⊕ x_2 ⊕ x_3`, `f_1 = false` (`m = 2`)
    let G : BipartiteGraph 4 := ⟨fun x y => x ≠ y⟩
    have hdegX : G.MaxDegX 3 := fun x => by
      have heq : G.nbhdX x = Finset.univ.erase x := by
        ext y; simp [BipartiteGraph.nbhdX, G, eq_comm]
      simp [BipartiteGraph.degX, heq]
    have hdegY : G.MaxDegY 3 := fun y => by
      have heq : G.nbhdY y = Finset.univ.erase y := by
        ext x; simp [BipartiteGraph.nbhdY, G]
      simp [BipartiteGraph.degY, heq]
    let common : Fin 2 → (Fin 4 → Bool) → Bool := fun i x =>
      if i.val = 0 then xor (xor (x 0) (x 1)) (xor (x 2) (x 3)) else false
    let recAll4 : ∀ y : Fin 4, (Fin 2 → Bool) → ({x : Fin 4 // x ≠ y} → Bool) → Fin 4 → Bool :=
      fun y c loc z =>
        if h : z = y then
          let get : Fin 4 → Bool := fun u => if hu : u ≠ y then loc ⟨u, hu⟩ else false
          xor (c 0) (xor (xor (get 0) (get 1)) (xor (get 2) (get 3)))
        else loc ⟨z, h⟩
    refine ⟨G, ⟨hdegX, hdegY⟩, of_universal G common recAll4 fun x y z => ?_⟩
    dsimp only [recAll4, common]
    by_cases hz : z = y
    · subst hz
      simp only [↓reduceDIte]
      fin_cases z <;> simp <;> cases x 0 <;> cases x 1 <;> cases x 2 <;> cases x 3 <;> decide
    · simp only [hz, ↓reduceDIte]
  · -- `n = 5`: `N(y) = X \ {y, y+1 mod 5}`, `f_0 = x_0 ⊕ x_2 ⊕ x_4`, `f_1 = x_1 ⊕ x_3 ⊕ x_4` (`m = 2`)
    let G : BipartiteGraph 5 := ⟨fun x y => x.val ≠ y.val ∧ x.val ≠ (y.val + 1) % 5⟩
    have hdegX : G.MaxDegX 3 := fun x => by
      let S : Finset (Fin 5) := (Finset.univ.erase x).erase ⟨(x.val + 4) % 5, Nat.mod_lt _ (by omega)⟩
      have hsub : G.nbhdX x ⊆ S := by
        intro y hy
        have hxy : x.val ≠ y.val ∧ x.val ≠ (y.val + 1) % 5 := (G.mem_nbhdX).mp hy
        simp only [S, Finset.mem_erase, Finset.mem_univ, and_true]
        refine ⟨fun heq => hxy.2 ?_, fun heq => hxy.1 (congrArg Fin.val heq).symm⟩
        have hyval : y.val = (x.val + 4) % 5 := congrArg Fin.val heq
        omega
      have hne : (⟨(x.val + 4) % 5, Nat.mod_lt _ (by omega)⟩ : Fin 5) ∈ Finset.univ.erase x := by
        simp only [Finset.mem_erase, Finset.mem_univ, and_true]
        intro heq; have := congrArg Fin.val heq; dsimp only at this; omega
      have hScard : S.card = 3 := by
        simp only [S, Finset.card_erase_of_mem hne, Finset.card_erase_of_mem (Finset.mem_univ x),
          Finset.card_univ, Fintype.card_fin]
      exact le_trans (Finset.card_le_card hsub) (le_of_eq hScard)
    have hdegY : G.MaxDegY 3 := fun y => by
      let S : Finset (Fin 5) := (Finset.univ.erase y).erase ⟨(y.val + 1) % 5, Nat.mod_lt _ (by omega)⟩
      have hsub : G.nbhdY y ⊆ S := by
        intro x hx
        have hxy : x.val ≠ y.val ∧ x.val ≠ (y.val + 1) % 5 := (G.mem_nbhdY).mp hx
        simp only [S, Finset.mem_erase, Finset.mem_univ, and_true]
        exact ⟨fun heq => hxy.2 (congrArg Fin.val heq), fun heq => hxy.1 (congrArg Fin.val heq)⟩
      have hne : (⟨(y.val + 1) % 5, Nat.mod_lt _ (by omega)⟩ : Fin 5) ∈ Finset.univ.erase y := by
        simp only [Finset.mem_erase, Finset.mem_univ, and_true]
        intro heq; have := congrArg Fin.val heq; dsimp only at this; omega
      have hScard : S.card = 3 := by
        simp only [S, Finset.card_erase_of_mem hne, Finset.card_erase_of_mem (Finset.mem_univ y),
          Finset.card_univ, Fintype.card_fin]
      exact le_trans (Finset.card_le_card hsub) (le_of_eq hScard)
    let common : Fin 2 → (Fin 5 → Bool) → Bool := fun i x =>
      if i.val = 0 then xor (xor (x 0) (x 2)) (x 4) else xor (xor (x 1) (x 3)) (x 4)
    let recAll5 : ∀ y : Fin 5, (Fin 2 → Bool) → ({x : Fin 5 // G.adj x y} → Bool) → Fin 5 → Bool :=
      fun y c loc z =>
        if hz : G.adj z y then loc ⟨z, hz⟩
        else
          let get : Fin 5 → Bool := fun u => if hu : G.adj u y then loc ⟨u, hu⟩ else false
          match y.val, z.val with
          | 0, 0 => xor (c 0) (xor (get 2) (get 4))
          | 0, 1 => xor (c 1) (xor (get 3) (get 4))
          | 1, 1 => xor (c 1) (xor (get 3) (get 4))
          | 1, 2 => xor (c 0) (xor (get 0) (get 4))
          | 2, 2 => xor (c 0) (xor (get 0) (get 4))
          | 2, 3 => xor (c 1) (xor (get 1) (get 4))
          | 3, 3 => xor (c 1) (xor (get 1) (xor (c 0) (xor (get 0) (get 2))))
          | 3, 4 => xor (c 0) (xor (get 0) (get 2))
          | 4, 4 => xor (c 1) (xor (get 1) (get 3))
          | 4, 0 => xor (c 0) (xor (get 2) (xor (c 1) (xor (get 1) (get 3))))
          | _, _ => false
    refine ⟨G, ⟨hdegX, hdegY⟩, of_universal G common recAll5 fun x y z => ?_⟩
    dsimp only [recAll5, common]
    by_cases hz : G.adj z y
    · simp only [hz, ↓reduceDIte]
    · simp only [hz, ↓reduceDIte]
      obtain ⟨b0, hb0⟩ : ∃ b : Bool, x 0 = b := ⟨x 0, rfl⟩
      obtain ⟨b1, hb1⟩ : ∃ b : Bool, x 1 = b := ⟨x 1, rfl⟩
      obtain ⟨b2, hb2⟩ : ∃ b : Bool, x 2 = b := ⟨x 2, rfl⟩
      obtain ⟨b3, hb3⟩ : ∃ b : Bool, x 3 = b := ⟨x 3, rfl⟩
      obtain ⟨b4, hb4⟩ : ∃ b : Bool, x 4 = b := ⟨x 4, rfl⟩
      have hx_eq : ∀ u : Fin 5, x u =
          match u.val with | 0 => b0 | 1 => b1 | 2 => b2 | 3 => b3 | _ => b4 := by
        intro u; fin_cases u <;> simp [hb0, hb1, hb2, hb3, hb4]
      fin_cases y <;> fin_cases z
      all_goals try (exfalso; exact hz (by dsimp only [G]; omega))
      all_goals simp [G, hx_eq]
      all_goals clear hb0 hb1 hb2 hb3 hb4 hx_eq
      all_goals revert b0 b1 b2 b3 b4; decide
  · -- `n = 6`: `K_{3,3} ⊔ K_{3,3}` (`x < 3 ↔ y < 3`), `f_i = x_i ⊕ x_{i+3}` (`m = 3`)
    let G : BipartiteGraph 6 := ⟨fun x y => (x.val < 3 ↔ y.val < 3)⟩
    have hcard_half : ∀ b : Bool, (Finset.univ.filter fun u : Fin 6 => decide (u.val < 3) = b).card = 3 := by
      intro b; cases b
      · have heq : (Finset.univ.filter fun u : Fin 6 => decide (u.val < 3) = false) = {3, 4, 5} := by
          ext u; fin_cases u <;> simp
        rw [heq]; decide
      · have heq : (Finset.univ.filter fun u : Fin 6 => decide (u.val < 3) = true) = {0, 1, 2} := by
          ext u; fin_cases u <;> simp
        rw [heq]; decide
    have hdegX : G.MaxDegX 3 := fun x => by
      have heq : G.nbhdX x = Finset.univ.filter fun y : Fin 6 => decide (y.val < 3) = decide (x.val < 3) := by
        ext y; simp [BipartiteGraph.nbhdX, G, iff_comm]
      rw [BipartiteGraph.degX, heq, hcard_half]
    have hdegY : G.MaxDegY 3 := fun y => by
      have heq : G.nbhdY y = Finset.univ.filter fun x : Fin 6 => decide (x.val < 3) = decide (y.val < 3) := by
        ext x; simp [BipartiteGraph.nbhdY, G]
      rw [BipartiteGraph.degY, heq, hcard_half]
    let common : Fin 3 → (Fin 6 → Bool) → Bool := fun i x =>
      xor (x ⟨i.val, by omega⟩) (x ⟨i.val + 3, by omega⟩)
    let recAll6 : ∀ y : Fin 6, (Fin 3 → Bool) → ({x : Fin 6 // G.adj x y} → Bool) → Fin 6 → Bool :=
      fun y c loc z =>
        if hz : G.adj z y then loc ⟨z, hz⟩
        else if hlt : z.val < 3 then
          xor (c ⟨z.val, hlt⟩) (loc ⟨⟨z.val + 3, by omega⟩, by
            dsimp only [G] at hz ⊢; omega⟩)
        else
          xor (c ⟨z.val - 3, by omega⟩) (loc ⟨⟨z.val - 3, by omega⟩, by
            dsimp only [G] at hz ⊢; omega⟩)
    refine ⟨G, ⟨hdegX, hdegY⟩, of_universal G common recAll6 fun x y z => ?_⟩
    dsimp only [recAll6, common]
    by_cases hz : G.adj z y
    · simp only [hz, ↓reduceDIte]
    · simp only [hz, ↓reduceDIte]
      by_cases hlt : z.val < 3
      · simp only [hlt, ↓reduceDIte]
        have : x ⟨z.val, by omega⟩ = x z := rfl
        rw [this]
        cases x z <;> cases x ⟨z.val + 3, by omega⟩ <;> decide
      · simp only [hlt, ↓reduceDIte]
        have heq : (⟨z.val - 3 + 3, by omega⟩ : Fin 6) = z := Fin.ext (by dsimp; omega)
        rw [heq]
        cases x ⟨z.val - 3, by omega⟩ <;> cases x z <;> decide

#print axioms lemma1_upperTri_implies_bounds
#print axioms lemma2_ordering_excess
#print axioms lemma3_transpose_duality
#print axioms lemma4_hoeffding
#print axioms lemma5_mcdiarmid
#print axioms lemma6_random_bucket_ordering
#print axioms lemma7_max_fd
#print axioms theorem1_valiant_conj1
#print axioms valiant_1992_conjecture1_boolean
#print axioms theorem2_degree4
#print axioms theorem3_sparse_3n
#print axioms theorem4_general_average_degree
#print axioms small_n_counterexamples

end OpenMath.Valiant1992Depth3Permutations
