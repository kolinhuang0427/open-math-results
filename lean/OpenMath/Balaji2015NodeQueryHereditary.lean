import Mathlib.Combinatorics.SimpleGraph.Basic
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Sigma
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.Bitwise
import Mathlib.Order.Lattice.Nat
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-!
# Counterexample to Question 1 of Balaji–Datta–Kulkarni–Podder (2015 / MFCS 2016)

This file provides a complete, self-contained, axiom-free Lean 4 formalization refuting
Question 1 (`question:exponential`) of Nikhil Balaji, Samir Datta, Raghav Kulkarni, and
Supartha Podder, *"Graph properties in node-query setting: effect of breaking symmetry"*,
`arXiv:1510.08267v1` (2015; *MFCS 2016*, LIPIcs Vol. 58, 17:1–17:14), `intro.tex` L47–53,
L129–135 & `prelims.tex` L20–27:

> **Question 1 (`question:exponential`):** *Is it true that for every hereditary property `P`
> there exists an integer `k_P > 0` such that `min-cost(P) = Ω(n^{1/k_P})`?*

## Main Results

1. **Exact Definitions (`§1`):**
   - Arbitrary subgraph embeddings `Embeds H G` (injective graph homomorphisms), hereditary
     graph properties `IsHereditary P` (closed under isomorphism and deletion of both vertices
     and edges), node-query decision trees `NodeDT V`, `DecidesProp`, `nodeQueryCost`, and
     exact vertex/graph relevance `IsRelevantVertex`, `IsRelevantGraph`.

2. **Recursive Monotone Boolean Functions `f_m` (`§2`, Lemma 1):**
   - `evalF_mono`, `evalF_false_all`, `evalF_true_all`, `evalF_relevant`, and `evalF_dt`
     (`D(f_m) ≤ 2 t + 1` whenever `1 ≤ m ≤ 2^t`).

3. **Rigid Unicyclic Gadgets & Odd Cycles (`§3`, Lemma 2):**
   - Unified unicyclic gadgets `uniGadget cLen k code` (`T^{(k)}_u` with `cLen = 18k` and
     `I_{k,m}` with `cLen = 18k + 2`) and odd cycles `oddCycle L`.
   - `lemma2_oddCycle_not_embeds_uniGadget`, `lemma2_uniGadget_not_embeds_oddCycle`,
     `lemma2_oddCycle_embeds_iff`, and `lemma2_uniGadget_embeds_eq`: no member of `U` embeds
     as a subgraph into any distinct member of `U`.

4. **Hereditary Property `P`, Base Graphs `G_n`, and `O(log² n)` Upper Bound (`§4`, Lemmas 3–4 & Main Theorem):**
   - `P_isHereditary`: `P` is a hereditary graph property (closed under isomorphism, vertex
     deletion, and edge deletion).
   - `main_theorem_log_sq`: for **every** integer `n ≥ 481`, there is an `n`-vertex graph
     `G : SimpleGraph (Fin n)` all of whose vertices are relevant for `P` such that
     `9 * nodeQueryCost P G ≤ 821 * (Nat.log 2 n) ^ 2` (so `min-cost_n(P) ≤ 92 (log₂ n)²`).
   - `refutation_question1`: for every integer `K ≥ 1` and every `C ≥ 1`, there exist
     arbitrarily large `n ≥ 481` and relevant `n`-vertex graphs `G` with
     `C * (nodeQueryCost P G) ^ K < n`, unconditionally refuting `min-cost(P) = Ω(n^{1/K})`.
-/

namespace OpenMath.Balaji2015NodeQueryHereditary

open Classical

/-! ## §1. Graph Properties, Subgraph Embeddings, Node-Query Trees, and Relevance -/

/-- Subgraph embedding (injective graph homomorphism, NOT requiring induced edges). -/
def Embeds {U V : Type} (H : SimpleGraph U) (G : SimpleGraph V) : Prop :=
  ∃ f : U ↪ V, ∀ u₁ u₂, H.Adj u₁ u₂ → G.Adj (f u₁) (f u₂)

lemma Embeds.refl {V : Type} (G : SimpleGraph V) : Embeds G G :=
  ⟨Function.Embedding.refl V, fun _ _ h => h⟩

lemma Embeds.trans {U V W : Type} {H : SimpleGraph U} {G : SimpleGraph V} {K : SimpleGraph W}
    (h1 : Embeds H G) (h2 : Embeds G K) : Embeds H K := by
  rcases h1 with ⟨f, hf⟩
  rcases h2 with ⟨g, hg⟩
  exact ⟨f.trans g, fun u₁ u₂ hu => hg _ _ (hf u₁ u₂ hu)⟩

lemma Embeds.of_iso {U V : Type} {H : SimpleGraph U} {G : SimpleGraph V} (e : H ≃g G) :
    Embeds H G :=
  ⟨e.toEquiv.toEmbedding, fun _ _ h => e.map_rel_iff.mpr h⟩

lemma Embeds.of_induce {V : Type} (G : SimpleGraph V) (S : Set V) :
    Embeds (G.induce S) G :=
  ⟨Function.Embedding.subtype _, fun _ _ h => h⟩

lemma Embeds.of_le {V : Type} {H G : SimpleGraph V} (hle : H ≤ G) :
    Embeds H G :=
  ⟨Function.Embedding.refl V, fun _ _ h => hle h⟩

/-- A graph property on simple graphs (evaluated on finite graphs in `IsHereditary`, `DecidesProp`, etc.). -/
abbrev GraphProp := ∀ {V : Type}, SimpleGraph V → Prop

/-- A graph property is **hereditary** (Balaji et al. MFCS 2016 Def. 8) iff it is closed under
graph isomorphism, vertex deletion (`G.induce S`), and edge deletion (`H ≤ G`). -/
def IsHereditary (P : GraphProp) : Prop :=
  (∀ {U V : Type} [Fintype U] [Fintype V] (H : SimpleGraph U) (G : SimpleGraph V),
    Nonempty (H ≃g G) → (P H ↔ P G)) ∧
  (∀ {V : Type} [Fintype V] (G : SimpleGraph V) (S : Set V), P G → P (G.induce S)) ∧
  (∀ {V : Type} [Fintype V] (H G : SimpleGraph V), H ≤ G → P G → P H)

lemma isHereditary_of_embeds_closed {P : GraphProp}
    (h : ∀ {U V : Type} [Fintype U] [Fintype V] (H : SimpleGraph U) (G : SimpleGraph V),
      Embeds H G → P G → P H) :
    IsHereditary P := by
  refine ⟨fun H G ⟨e⟩ => ⟨fun hH => h G H (Embeds.of_iso e.symm) hH,
                         fun hG => h H G (Embeds.of_iso e) hG⟩,
          fun G S hG => h (G.induce S) G (Embeds.of_induce G S) hG,
          fun H G hle hG => h H G (Embeds.of_le hle) hG⟩

/-- Deterministic node-query decision tree over vertex set `V`. -/
inductive NodeDT (V : Type) : Type
  | leaf (ans : Bool)
  | query (v : V) (yesTree noTree : NodeDT V)

noncomputable def NodeDT.eval {V : Type} (S : Set V) : NodeDT V → Bool
  | .leaf ans => ans
  | .query v t1 t0 => if v ∈ S then t1.eval S else t0.eval S

def NodeDT.depth {V : Type} : NodeDT V → ℕ
  | .leaf _ => 0
  | .query _ t1 t0 => 1 + max t1.depth t0.depth

/-- `dt` decides `G[S] ∈ P` for all vertex subsets `S ⊆ V`. -/
def DecidesProp (P : GraphProp) {V : Type} [Fintype V] (G : SimpleGraph V) (dt : NodeDT V) : Prop :=
  ∀ S : Set V, (dt.eval S = true) ↔ P (G.induce S)

/-- Deterministic node-query complexity `cost(P, G)`. -/
noncomputable def nodeQueryCost (P : GraphProp) {V : Type} [Fintype V] (G : SimpleGraph V) : ℕ :=
  sInf { d : ℕ | ∃ dt : NodeDT V, DecidesProp P G dt ∧ dt.depth ≤ d }

lemma nodeQueryCost_le {P : GraphProp} {V : Type} [Fintype V] {G : SimpleGraph V}
    {dt : NodeDT V} (hdec : DecidesProp P G dt) :
    nodeQueryCost P G ≤ dt.depth :=
  Nat.sInf_le ⟨dt, hdec, le_rfl⟩

/-- Vertex `v` is relevant for `P` in `G` (`arXiv:1510.08267v1`, `intro.tex` L47–53). -/
def IsRelevantVertex (P : GraphProp) {V : Type} [Fintype V] (G : SimpleGraph V) (v : V) : Prop :=
  ∃ S : Set V, v ∈ S ∧ (P (G.induce S) ↔ ¬ P (G.induce (S \ {v})))

/-- Graph `G` is relevant for `P` iff every vertex of `G` is relevant for `P`. -/
def IsRelevantGraph (P : GraphProp) {V : Type} [Fintype V] (G : SimpleGraph V) : Prop :=
  ∀ v : V, IsRelevantVertex P G v

/-! ### Disjoint Union of Graphs -/

/-- Disjoint union of an indexed family of simple graphs. -/
def SigmaGraph {ι : Type} {Vs : ι → Type} (Gs : ∀ i, SimpleGraph (Vs i)) :
    SimpleGraph (Σ i, Vs i) where
  Adj x y := ∃ h : x.1 = y.1, (Gs y.1).Adj (h ▸ x.2) y.2
  symm := ⟨by
    rintro ⟨i, u⟩ ⟨j, v⟩ ⟨h, hadj⟩
    dsimp only at h hadj
    subst h
    exact ⟨rfl, (Gs i).symm.symm _ _ hadj⟩⟩
  loopless := ⟨by rintro ⟨i, u⟩ ⟨_, hadj⟩; exact (Gs i).loopless.irrefl u hadj⟩

lemma embeds_connected_into_sigmaGraph {ι U : Type} {Vs : ι → Type}
    {H : SimpleGraph U} {Gs : ∀ i, SimpleGraph (Vs i)}
    (hconn : H.Connected) (f : U ↪ Σ i, Vs i)
    (hf : ∀ u₁ u₂, H.Adj u₁ u₂ → (SigmaGraph Gs).Adj (f u₁) (f u₂)) :
    ∃ i : ι, ∃ g : U ↪ Vs i,
      (∀ u, f u = ⟨i, g u⟩) ∧ ∀ u₁ u₂, H.Adj u₁ u₂ → (Gs i).Adj (g u₁) (g u₂) := by
  obtain ⟨u₀⟩ := hconn.nonempty
  let i₀ := (f u₀).1
  have hsame : ∀ u : U, (f u).1 = i₀ := by
    intro u
    obtain ⟨p⟩ := hconn u₀ u
    suffices hwalk : ∀ {a b : U}, H.Walk a b → (f a).1 = (f b).1 from (hwalk p).symm
    intro a b w
    induction w with
    | nil => rfl
    | cons hadj _ ih =>
      rcases hf _ _ hadj with ⟨heq, _⟩
      exact heq.trans ih
  let gFun : U → Vs i₀ := fun u => (hsame u) ▸ (f u).2
  have hfg : ∀ u, f u = ⟨i₀, gFun u⟩ := fun u =>
    Sigma.ext (hsame u) (eqRec_heq (hsame u) (f u).2).symm
  have hginj : Function.Injective gFun := by
    intro u₁ u₂ h
    apply f.injective
    rw [hfg u₁, hfg u₂, h]
  refine ⟨i₀, ⟨gFun, hginj⟩, hfg, fun u₁ u₂ hadj => ?_⟩
  have hadj' := hf u₁ u₂ hadj
  rw [hfg u₁, hfg u₂] at hadj'
  rcases hadj' with ⟨_, hrel⟩
  exact hrel


/-! ## §2. Recursive Monotone Boolean Functions `f_m` (Lemma 1) -/

/-- Recursive monotone Boolean function `f_m : (Fin m → Bool) → Bool` (`COUNTEREXAMPLE.md` §1). -/
def evalF : (m : ℕ) → (Fin m → Bool) → Bool
  | 0, _ => false
  | 1, z => z ⟨0, by omega⟩
  | 2, z => z ⟨0, by omega⟩ && z ⟨1, by omega⟩
  | 3, z => (z ⟨0, by omega⟩ && z ⟨1, by omega⟩) ||
            (z ⟨1, by omega⟩ && z ⟨2, by omega⟩) ||
            (z ⟨0, by omega⟩ && z ⟨2, by omega⟩)
  | m + 4, z =>
      let mA := (m + 3) / 2
      let mB := (m + 2) / 2
      let zA : Fin mA → Bool := fun i => z ⟨2 + i.val, by omega⟩
      let zB : Fin mB → Bool := fun i => z ⟨2 + mA + i.val, by omega⟩
      (z ⟨0, by omega⟩ && (z ⟨1, by omega⟩ || evalF mA zA)) ||
      (z ⟨1, by omega⟩ && evalF mB zB)
termination_by m => m
decreasing_by all_goals omega

lemma evalF_mono : ∀ (m : ℕ) (z₁ z₂ : Fin m → Bool),
    (∀ i, z₁ i = true → z₂ i = true) → evalF m z₁ = true → evalF m z₂ = true := by
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro z₁ z₂ hle h1
    match m with
    | 0 => simp [evalF] at h1
    | 1 => simp only [evalF] at h1 ⊢; exact hle _ h1
    | 2 =>
      simp only [evalF, Bool.and_eq_true] at h1 ⊢
      exact ⟨hle _ h1.1, hle _ h1.2⟩
    | 3 =>
      simp only [evalF, Bool.or_eq_true, Bool.and_eq_true] at h1 ⊢
      rcases h1 with (⟨a, b⟩ | ⟨a, b⟩) | ⟨a, b⟩
      · exact Or.inl (Or.inl ⟨hle _ a, hle _ b⟩)
      · exact Or.inl (Or.inr ⟨hle _ a, hle _ b⟩)
      · exact Or.inr ⟨hle _ a, hle _ b⟩
    | m' + 4 =>
      simp only [evalF, Bool.or_eq_true, Bool.and_eq_true] at h1 ⊢
      rcases h1 with ⟨h0, h1' | hA⟩ | ⟨h1', hB⟩
      · exact Or.inl ⟨hle _ h0, Or.inl (hle _ h1')⟩
      · exact Or.inl ⟨hle _ h0, Or.inr (ih ((m' + 3) / 2) (by omega) _ _ (fun i hi => hle _ hi) hA)⟩
      · exact Or.inr ⟨hle _ h1', ih ((m' + 2) / 2) (by omega) _ _ (fun i hi => hle _ hi) hB⟩

lemma evalF_false_all : ∀ (m : ℕ), evalF m (fun _ => false) = false := by
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    match m with
    | 0 | 1 | 2 | 3 => simp [evalF]
    | m' + 4 =>
      simp only [evalF]
      have hA : evalF ((m' + 3) / 2) (fun _ => false) = false := ih _ (by omega)
      have hB : evalF ((m' + 2) / 2) (fun _ => false) = false := ih _ (by omega)
      simp [hA, hB]

lemma evalF_true_all : ∀ (m : ℕ), 1 ≤ m → evalF m (fun _ => true) = true := by
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro hm
    match m with
    | 0 => omega
    | 1 | 2 | 3 => simp [evalF]
    | m' + 4 =>
      simp [evalF]

/-- **Lemma 1(2):** Every variable `i : Fin m` is relevant for `evalF m`. -/
lemma evalF_relevant : ∀ (m : ℕ), 1 ≤ m → ∀ i : Fin m,
    ∃ z : Fin m → Bool, z i = true ∧ evalF m z = true ∧ evalF m (Function.update z i false) = false := by
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro hm i
    match m with
    | 0 => omega
    | 1 =>
      refine ⟨fun _ => true, rfl, by simp [evalF], ?_⟩
      have hi : i = ⟨0, Nat.zero_lt_succ 0⟩ := Fin.ext (by omega)
      subst hi; simp [evalF]
    | 2 =>
      refine ⟨fun _ => true, rfl, by simp [evalF], ?_⟩
      fin_cases i <;> simp [evalF]
    | 3 =>
      fin_cases i
      · exact ⟨fun j => decide (j.val = 0 ∨ j.val = 1), by decide, by simp [evalF], by simp [evalF]⟩
      · exact ⟨fun j => decide (j.val = 0 ∨ j.val = 1), by decide, by simp [evalF], by simp [evalF]⟩
      · exact ⟨fun j => decide (j.val = 0 ∨ j.val = 2), by decide, by simp [evalF], by simp [evalF]⟩
    | m' + 4 =>
      let mA := (m' + 3) / 2
      let mB := (m' + 2) / 2
      have hmA_pos : 1 ≤ mA := by omega
      have hmB_pos : 1 ≤ mB := by omega
      by_cases hi0 : i.val = 0
      · have hi : i = ⟨0, Nat.zero_lt_succ _⟩ := Fin.ext hi0
        subst hi
        let z : Fin (m' + 4) → Bool := fun j => decide (j.val = 0 ∨ (2 ≤ j.val ∧ j.val < 2 + mA))
        refine ⟨z, by simp [z], ?_, ?_⟩
        · simp only [evalF]
          have hz0 : z ⟨0, by omega⟩ = true := by simp [z]
          have hz1 : z ⟨1, by omega⟩ = false := by simp [z]
          have hzA : (fun j : Fin mA => z ⟨2 + j.val, by omega⟩) = fun _ => true := by
            funext j; simp only [z]; have := j.isLt; simp [show 2 ≤ 2 + j.val ∧ 2 + j.val < 2 + mA by omega]
          rw [hz0, hz1, hzA, evalF_true_all mA hmA_pos]; rfl
        · simp only [evalF]
          have hz0 : Function.update z ⟨0, by omega⟩ false ⟨0, by omega⟩ = false := by simp
          have hz1 : Function.update z ⟨0, by omega⟩ false ⟨1, by omega⟩ = false := by
            rw [Function.update_of_ne (Fin.ne_of_val_ne (by decide : (1 : ℕ) ≠ 0))]; simp [z]
          rw [hz0, hz1]; rfl
      · by_cases hi1 : i.val = 1
        · have hi : i = ⟨1, Nat.succ_lt_succ (Nat.zero_lt_succ _)⟩ := Fin.ext hi1
          subst hi
          let z : Fin (m' + 4) → Bool := fun j => decide (j.val = 1 ∨ 2 + mA ≤ j.val)
          refine ⟨z, by simp [z], ?_, ?_⟩
          · simp only [evalF]
            have hz0 : z ⟨0, by omega⟩ = false := by simp [z]
            have hz1 : z ⟨1, by omega⟩ = true := by simp [z]
            have hzB : (fun j : Fin mB => z ⟨2 + mA + j.val, by omega⟩) = fun _ => true := by
              funext j; simp only [z]; simp [show 2 + mA ≤ 2 + mA + j.val by omega]
            rw [hz0, hz1, hzB, evalF_true_all mB hmB_pos]; rfl
          · simp only [evalF]
            have hz0 : Function.update z ⟨1, by omega⟩ false ⟨0, by omega⟩ = false := by
              rw [Function.update_of_ne (Fin.ne_of_val_ne (by decide : (0 : ℕ) ≠ 1))]; simp [z]
            have hz1 : Function.update z ⟨1, by omega⟩ false ⟨1, by omega⟩ = false := by simp
            rw [hz0, hz1]; rfl
        · by_cases hiA : i.val < 2 + mA
          · let iA : Fin mA := ⟨i.val - 2, by omega⟩
            obtain ⟨zA, hzAi, hzA1, hzA0⟩ := ih mA (by omega) hmA_pos iA
            let z : Fin (m' + 4) → Bool := fun j =>
              if j.val = 0 then true
              else if h : 2 ≤ j.val ∧ j.val < 2 + mA then zA ⟨j.val - 2, by omega⟩
              else false
            refine ⟨z, ?_, ?_, ?_⟩
            · simp only [z, hi0, ↓reduceIte, show 2 ≤ i.val ∧ i.val < 2 + mA by omega]
              exact hzAi
            · simp only [evalF]
              have hz0 : z ⟨0, by omega⟩ = true := by simp [z]
              have hz1 : z ⟨1, by omega⟩ = false := by simp [z]
              have hzA' : (fun j : Fin mA => z ⟨2 + j.val, by omega⟩) = zA := by
                funext j
                have hj : 2 ≤ 2 + j.val ∧ 2 + j.val < 2 + mA := by omega
                simp only [z, show 2 + j.val ≠ 0 by omega, ↓reduceIte, hj]
                exact congrArg zA (Fin.ext (by dsimp; omega))
              rw [hz0, hz1, hzA', hzA1]; rfl
            · simp only [evalF]
              have hne0 : (⟨0, by omega⟩ : Fin (m' + 4)) ≠ i := fun h => hi0 (congrArg Fin.val h).symm
              have hne1 : (⟨1, by omega⟩ : Fin (m' + 4)) ≠ i := fun h => hi1 (congrArg Fin.val h).symm
              have hz0 : Function.update z i false ⟨0, by omega⟩ = true := by
                rw [Function.update_of_ne hne0]; simp [z]
              have hz1 : Function.update z i false ⟨1, by omega⟩ = false := by
                rw [Function.update_of_ne hne1]; simp [z]
              have hzA' : (fun j : Fin mA => Function.update z i false ⟨2 + j.val, by omega⟩) =
                  Function.update zA iA false := by
                funext j
                by_cases hjeq : j = iA
                · subst hjeq
                  have hidx : (⟨2 + iA.val, by omega⟩ : Fin (m' + 4)) = i := Fin.ext (by simp [iA]; omega)
                  rw [hidx, Function.update_self, Function.update_self]
                · have hne : (⟨2 + j.val, by omega⟩ : Fin (m' + 4)) ≠ i := fun h =>
                    hjeq (Fin.ext (by have := congrArg Fin.val h; simp [iA] at this ⊢; omega))
                  rw [Function.update_of_ne hne, Function.update_of_ne hjeq]
                  have hj : 2 ≤ 2 + j.val ∧ 2 + j.val < 2 + mA := by omega
                  simp only [z, show 2 + j.val ≠ 0 by omega, ↓reduceIte, hj]
                  exact congrArg zA (Fin.ext (by dsimp; omega))
              rw [hz0, hz1, hzA', hzA0]; rfl
          · let iB : Fin mB := ⟨i.val - (2 + mA), by omega⟩
            obtain ⟨zB, hzBi, hzB1, hzB0⟩ := ih mB (by omega) hmB_pos iB
            let z : Fin (m' + 4) → Bool := fun j =>
              if j.val = 1 then true
              else if h : 2 + mA ≤ j.val then zB ⟨j.val - (2 + mA), by omega⟩
              else false
            refine ⟨z, ?_, ?_, ?_⟩
            · simp only [z, hi1, ↓reduceIte, show 2 + mA ≤ i.val by omega, ↓reduceDIte]
              exact hzBi
            · simp only [evalF]
              have hz0 : z ⟨0, by omega⟩ = false := by simp [z]
              have hz1 : z ⟨1, by omega⟩ = true := by simp [z]
              have hzB' : (fun j : Fin mB => z ⟨2 + mA + j.val, by omega⟩) = zB := by
                funext j
                have hj : 2 + mA ≤ 2 + mA + j.val := by omega
                simp only [z, show 2 + mA + j.val ≠ 1 by omega, ↓reduceIte, hj, ↓reduceDIte]
                congr 1; exact Fin.ext (by dsimp; omega)
              rw [hz0, hz1, hzB', hzB1]; rfl
            · simp only [evalF]
              have hne0 : (⟨0, by omega⟩ : Fin (m' + 4)) ≠ i := fun h => hi0 (congrArg Fin.val h).symm
              have hne1 : (⟨1, by omega⟩ : Fin (m' + 4)) ≠ i := fun h => hi1 (congrArg Fin.val h).symm
              have hz0 : Function.update z i false ⟨0, by omega⟩ = false := by
                rw [Function.update_of_ne hne0]; simp [z]
              have hz1 : Function.update z i false ⟨1, by omega⟩ = true := by
                rw [Function.update_of_ne hne1]; simp [z]
              have hzB' : (fun j : Fin mB => Function.update z i false ⟨2 + mA + j.val, by omega⟩) =
                  Function.update zB iB false := by
                funext j
                by_cases hjeq : j = iB
                · subst hjeq
                  have hidx : (⟨2 + mA + iB.val, by omega⟩ : Fin (m' + 4)) = i := Fin.ext (by simp [iB]; omega)
                  rw [hidx, Function.update_self, Function.update_self]
                · have hne : (⟨2 + mA + j.val, by omega⟩ : Fin (m' + 4)) ≠ i := fun h =>
                    hjeq (Fin.ext (by have := congrArg Fin.val h; simp [iB] at this ⊢; omega))
                  rw [Function.update_of_ne hne, Function.update_of_ne hjeq]
                  have hj : 2 + mA ≤ 2 + mA + j.val := by omega
                  simp only [z, show 2 + mA + j.val ≠ 1 by omega, ↓reduceIte, hj, ↓reduceDIte]
                  congr 1; exact Fin.ext (by dsimp; omega)
              rw [hz0, hz1, hzB', hzB0]; rfl

/-- Relabel queried vertices along a map `g : U → V`. -/
def NodeDT.map {U V : Type} (g : U → V) : NodeDT U → NodeDT V
  | .leaf ans => .leaf ans
  | .query u t1 t0 => .query (g u) (t1.map g) (t0.map g)

lemma NodeDT.depth_map {U V : Type} (g : U → V) (dt : NodeDT U) :
    (dt.map g).depth = dt.depth := by
  induction dt with
  | leaf _ => rfl
  | query _ _ _ ih1 ih0 => simp [NodeDT.map, NodeDT.depth, ih1, ih0]

lemma NodeDT.eval_map {U V : Type} (g : U → V) (dt : NodeDT U) (S : Set V) :
    (dt.map g).eval S = dt.eval (g ⁻¹' S) := by
  induction dt with
  | leaf _ => rfl
  | query u _ _ ih1 ih0 =>
    simp only [NodeDT.map, NodeDT.eval, Set.mem_preimage]
    split_ifs <;> [exact ih1; exact ih0]

/-- **Lemma 1(3):** Whenever `1 ≤ m ≤ 2^t`, `evalF m` has a decision tree of depth `≤ 2t + 1`. -/
lemma evalF_dt : ∀ (m : ℕ), 1 ≤ m → ∀ t : ℕ, m ≤ 2 ^ t →
    ∃ dt : NodeDT (Fin m),
      (∀ z : Fin m → Bool, dt.eval {i | z i = true} = evalF m z) ∧ dt.depth ≤ 2 * t + 1 := by
  have hite : ∀ (b x y : Bool) [Decidable (b = true)], (if b = true then x else y) = cond b x y :=
    fun b x y _ => by cases b <;> simp
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    intro hm t hmt
    match m with
    | 0 => omega
    | 1 =>
      refine ⟨.query ⟨0, by omega⟩ (.leaf true) (.leaf false), fun z => ?_, by simp [NodeDT.depth]⟩
      simp only [NodeDT.eval, Set.mem_ofPred_eq, evalF, hite]
      cases z ⟨0, by omega⟩ <;> rfl
    | 2 =>
      have ht : 1 ≤ t := by
        cases t with | zero => simp at hmt | succ _ => omega
      refine ⟨.query ⟨0, by omega⟩ (.query ⟨1, by omega⟩ (.leaf true) (.leaf false)) (.leaf false),
        fun z => ?_, by simp [NodeDT.depth]; omega⟩
      simp only [NodeDT.eval, Set.mem_ofPred_eq, evalF, hite]
      cases z ⟨0, by omega⟩ <;> cases z ⟨1, by omega⟩ <;> rfl
    | 3 =>
      have ht : 2 ≤ t := by
        cases t with | zero => simp at hmt | succ t' => cases t' with | zero => simp at hmt | succ _ => omega
      refine ⟨.query ⟨0, by omega⟩
                (.query ⟨1, by omega⟩ (.leaf true) (.query ⟨2, by omega⟩ (.leaf true) (.leaf false)))
                (.query ⟨1, by omega⟩ (.query ⟨2, by omega⟩ (.leaf true) (.leaf false)) (.leaf false)),
        fun z => ?_, by simp [NodeDT.depth]; omega⟩
      simp only [NodeDT.eval, Set.mem_ofPred_eq, evalF, hite]
      cases z ⟨0, by omega⟩ <;> cases z ⟨1, by omega⟩ <;> cases z ⟨2, by omega⟩ <;> rfl
    | m' + 4 =>
      have ht : 2 ≤ t := by
        cases t with | zero => simp at hmt | succ t' => cases t' with | zero => simp at hmt | succ _ => omega
      let mA := (m' + 3) / 2
      let mB := (m' + 2) / 2
      have h2t : 2 ^ t = 2 * 2 ^ (t - 1) := by
        cases t with | zero => omega | succ t' => simp [pow_succ, mul_comm]
      have hmA_le : mA ≤ 2 ^ (t - 1) := by omega
      have hmB_le : mB ≤ 2 ^ (t - 1) := by omega
      obtain ⟨dtA, hevA, hdepA⟩ := ih mA (by omega) (by omega) (t - 1) hmA_le
      obtain ⟨dtB, hevB, hdepB⟩ := ih mB (by omega) (by omega) (t - 1) hmB_le
      let gA : Fin mA → Fin (m' + 4) := fun i => ⟨2 + i.val, by omega⟩
      let gB : Fin mB → Fin (m' + 4) := fun i => ⟨2 + mA + i.val, by omega⟩
      let dt : NodeDT (Fin (m' + 4)) :=
        .query ⟨0, by omega⟩
          (.query ⟨1, by omega⟩ (.leaf true) (dtA.map gA))
          (.query ⟨1, by omega⟩ (dtB.map gB) (.leaf false))
      refine ⟨dt, fun z => ?_, ?_⟩
      · simp only [dt, NodeDT.eval, Set.mem_ofPred_eq, evalF, hite]
        cases hz0 : z ⟨0, by omega⟩ <;> cases hz1 : z ⟨1, by omega⟩
        · simp
        · simp only [Bool.cond_false, Bool.cond_true, Bool.true_and, Bool.false_and, Bool.false_or]
          rw [NodeDT.eval_map]
          exact hevB (fun i => z (gB i))
        · simp only [Bool.cond_true, Bool.cond_false, Bool.true_and, Bool.false_or, Bool.false_and, Bool.or_false]
          rw [NodeDT.eval_map]
          exact hevA (fun i => z (gA i))
        · simp
      · simp only [dt, NodeDT.depth, NodeDT.depth_map]
        omega


/-! ## §3. Rigid Unicyclic Gadgets, Odd Cycles, and Subgraph Rigidity (Lemma 2) -/

/-- Cycle graph `C_L` on `Fin L` (`L ≥ 3`). -/
def cycleGraph (L : ℕ) : SimpleGraph (Fin L) where
  Adj u v := u ≠ v ∧ ((u.val + 1) % L = v.val ∨ (v.val + 1) % L = u.val)
  symm := ⟨by rintro u v ⟨hne, h⟩; exact ⟨hne.symm, h.symm⟩⟩
  loopless := ⟨fun u h => h.1 rfl⟩

lemma cycleGraph_adj_step {L : ℕ} (hL : 3 ≤ L) (i : Fin L) :
    (cycleGraph L).Adj i ⟨(i.val + 1) % L, Nat.mod_lt _ (by omega)⟩ := by
  refine ⟨?_, Or.inl rfl⟩
  intro heq
  have hv : i.val = (i.val + 1) % L := congrArg Fin.val heq
  by_cases h : i.val + 1 < L
  · rw [Nat.mod_eq_of_lt h] at hv; omega
  · have : i.val + 1 = L := by omega
    rw [this, Nat.mod_self] at hv; omega

lemma cycleGraph_connected {L : ℕ} (hL : 3 ≤ L) : (cycleGraph L).Connected := by
  refine { preconnected := ?_, nonempty := ⟨⟨0, by omega⟩⟩ }
  intro u v
  have hreach0 : ∀ k (hk : k < L), (cycleGraph L).Reachable ⟨0, by omega⟩ ⟨k, hk⟩ := by
    intro k
    induction k with
    | zero => intro _; exact SimpleGraph.Reachable.refl _
    | succ k ih =>
      intro hk
      have hstep := cycleGraph_adj_step hL ⟨k, by omega⟩
      have hmod : (k + 1) % L = k + 1 := Nat.mod_eq_of_lt hk
      have hstep' : (cycleGraph L).Adj ⟨k, by omega⟩ ⟨k + 1, hk⟩ := by
        simpa [hmod] using hstep
      exact (ih (by omega)).trans hstep'.reachable
  exact (hreach0 u.val u.isLt).symm.trans (hreach0 v.val v.isLt)

lemma cycleGraph_neighbors {L : ℕ} (hL : 3 ≤ L) (u v : Fin L) (hadj : (cycleGraph L).Adj u v) :
    v.val = (u.val + 1) % L ∨ v.val = (u.val + L - 1) % L := by
  rcases hadj with ⟨_, h1 | h2⟩
  · exact Or.inl h1.symm
  · right
    by_cases hv : v.val + 1 < L
    · rw [Nat.mod_eq_of_lt hv] at h2
      have : u.val + L - 1 = v.val + L := by omega
      rw [this, Nat.add_mod_right, Nat.mod_eq_of_lt v.isLt]
    · have hv' : v.val + 1 = L := by omega
      rw [hv', Nat.mod_self] at h2
      rw [← h2, zero_add, Nat.mod_eq_of_lt (by omega : L - 1 < L)]
      omega

/-- Any injective homomorphism from `C_M` to `C_L` (`M, L ≥ 3`) forces `M = L` and maps the cycle
rigidly by shift and orientation `±1`. -/
lemma cycle_embeds_cycle {M L : ℕ} (hM : 3 ≤ M) (hL : 3 ≤ L)
    (f : Fin M ↪ Fin L) (hf : ∀ u v, (cycleGraph M).Adj u v → (cycleGraph L).Adj (f u) (f v)) :
    M = L ∧
    (∀ i : Fin M, (f i).val = ((f ⟨0, by omega⟩).val + i.val) % L ∨
                  (∀ j : Fin M, (f j).val = ((f ⟨0, by omega⟩).val + j.val * (L - 1)) % L)) := by
  set a0 := (f ⟨0, by omega⟩).val
  have ha0 : a0 < L := (f ⟨0, by omega⟩).isLt
  have h01 : (cycleGraph M).Adj ⟨0, by omega⟩ ⟨1, by omega⟩ := by
    have := cycleGraph_adj_step hM ⟨0, by omega⟩
    simpa [Nat.mod_eq_of_lt (by omega : 1 < M)] using this
  -- Clean strong induction for both orientations simultaneously
  have horient :
      (∀ k (hk : k < M), (f ⟨k, hk⟩).val = (a0 + k) % L) ∨
      (∀ k (hk : k < M), (f ⟨k, hk⟩).val = (a0 + k * (L - 1)) % L) := by
    rcases cycleGraph_neighbors hL (f ⟨0, by omega⟩) (f ⟨1, by omega⟩) (hf _ _ h01) with h1 | h1
    · left
      intro k
      induction k using Nat.strong_induction_on with
      | ind k ih =>
        intro hk
        match k with
        | 0 => simp [a0, Nat.mod_eq_of_lt ha0]
        | 1 => exact h1
        | k' + 2 =>
          have hprev := ih (k' + 1) (by omega) (by omega)
          have hprev2 := ih k' (by omega) (by omega)
          have hadjM : (cycleGraph M).Adj ⟨k' + 1, by omega⟩ ⟨k' + 2, hk⟩ := by
            have := cycleGraph_adj_step hM ⟨k' + 1, by omega⟩
            simpa [Nat.mod_eq_of_lt (by omega : k' + 2 < M)] using this
          rcases cycleGraph_neighbors hL _ _ (hf _ _ hadjM) with hfwd | hbwd
          · rw [hfwd, hprev, Nat.mod_add_mod, add_assoc]
          · -- Backtracking contradicts injectivity of `f`!
            exfalso
            have hback : (f ⟨k' + 2, hk⟩).val = (f ⟨k', by omega⟩).val := by
              rw [hbwd, hprev, hprev2]
              have hEq : ((a0 + (k' + 1)) % L + L - 1) % L = (a0 + k') % L := by
                have hmod : ((a0 + (k' + 1)) % L + L - 1) = (a0 + (k' + 1)) % L + (L - 1) := by omega
                rw [hmod, Nat.mod_add_mod]
                have h2 : a0 + (k' + 1) + (L - 1) = a0 + k' + L := by omega
                rw [h2, Nat.add_mod_right]
              exact hEq
            have hinj := f.injective (Fin.ext hback)
            have := congrArg Fin.val hinj
            simp at this
    · right
      intro k
      induction k using Nat.strong_induction_on with
      | ind k ih =>
        intro hk
        match k with
        | 0 => simp [a0, Nat.mod_eq_of_lt ha0]
        | 1 => simpa [one_mul, Nat.add_sub_assoc (by omega : 1 ≤ L)] using h1
        | k' + 2 =>
          have hprev := ih (k' + 1) (by omega) (by omega)
          have hprev2 := ih k' (by omega) (by omega)
          have hadjM : (cycleGraph M).Adj ⟨k' + 1, by omega⟩ ⟨k' + 2, hk⟩ := by
            have := cycleGraph_adj_step hM ⟨k' + 1, by omega⟩
            simpa [Nat.mod_eq_of_lt (by omega : k' + 2 < M)] using this
          rcases cycleGraph_neighbors hL _ _ (hf _ _ hadjM) with hfwd | hbwd
          · exfalso
            have hback : (f ⟨k' + 2, hk⟩).val = (f ⟨k', by omega⟩).val := by
              rw [hfwd, hprev, hprev2, Nat.mod_add_mod]
              have h2 : a0 + (k' + 1) * (L - 1) + 1 = a0 + k' * (L - 1) + L := by
                rw [add_mul, one_mul]; omega
              rw [h2, Nat.add_mod_right]
            have hinj := f.injective (Fin.ext hback)
            have := congrArg Fin.val hinj
            simp at this
          · rw [hbwd, hprev]
            have hmod : (a0 + (k' + 1) * (L - 1)) % L + L - 1 =
                (a0 + (k' + 1) * (L - 1)) % L + (L - 1) := by omega
            rw [hmod, Nat.mod_add_mod, add_assoc]
            congr 1; ring
  -- Deduce `M = L` from injectivity + wrap-around edge `(M - 1) ~ 0`
  have hM_le_L : M ≤ L := by
    have := Fintype.card_le_of_injective f f.injective
    simpa using this
  have hwrap : (cycleGraph M).Adj ⟨M - 1, by omega⟩ ⟨0, by omega⟩ := by
    refine ⟨by intro h; have := congrArg Fin.val h; simp at this; omega, Or.inl ?_⟩
    have : M - 1 + 1 = M := by omega
    rw [this, Nat.mod_self]
  have hM_eq_L : M = L := by
    rcases horient with hpos | hneg
    · have hlast := hpos (M - 1) (by omega)
      rcases cycleGraph_neighbors hL (f ⟨M - 1, by omega⟩) (f ⟨0, by omega⟩) (hf _ _ hwrap) with h1 | h2
      · rw [hlast, Nat.mod_add_mod] at h1
        have hsum : a0 + (M - 1) + 1 = a0 + M := by omega
        rw [hsum] at h1
        by_contra hne
        have hlt : M < L := by omega
        have hbad : (a0 + M) % L ≠ a0 := by
          by_cases h : a0 + M < L
          · rw [Nat.mod_eq_of_lt h]; omega
          · have h2' : a0 + M - L < L := by omega
            rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt h2']; omega
        exact hbad h1.symm
      · rw [hlast] at h2
        have hmod : (a0 + (M - 1)) % L + L - 1 = (a0 + (M - 1)) % L + (L - 1) := by omega
        rw [hmod, Nat.mod_add_mod] at h2
        have hsum : a0 + (M - 1) + (L - 1) = a0 + (M - 2) + L := by omega
        rw [hsum, Nat.add_mod_right] at h2
        have hM2 := hpos (M - 2) (by omega)
        have heq : (f ⟨M - 2, by omega⟩).val = (f ⟨0, by omega⟩).val := hM2.trans h2.symm
        have := congrArg Fin.val (f.injective (Fin.ext heq))
        simp at this; omega
    · have hlast := hneg (M - 1) (by omega)
      rcases cycleGraph_neighbors hL (f ⟨M - 1, by omega⟩) (f ⟨0, by omega⟩) (hf _ _ hwrap) with h1 | h2
      · rw [hlast, Nat.mod_add_mod] at h1
        have hsum : a0 + (M - 1) * (L - 1) + 1 = a0 + (M - 2) * (L - 1) + L := by
          have : M - 1 = (M - 2) + 1 := by omega
          rw [this, add_mul, one_mul]; omega
        rw [hsum, Nat.add_mod_right] at h1
        have hM2 := hneg (M - 2) (by omega)
        have heq : (f ⟨M - 2, by omega⟩).val = (f ⟨0, by omega⟩).val := hM2.trans h1.symm
        have := congrArg Fin.val (f.injective (Fin.ext heq))
        simp at this; omega
      · rw [hlast] at h2
        have hmod : (a0 + (M - 1) * (L - 1)) % L + L - 1 =
            (a0 + (M - 1) * (L - 1)) % L + (L - 1) := by omega
        rw [hmod, Nat.mod_add_mod] at h2
        have hsum : a0 + (M - 1) * (L - 1) + (L - 1) = a0 + M * (L - 1) := by
          have : M = (M - 1) + 1 := by omega
          conv_rhs => rw [this, add_mul, one_mul]
          omega
        rw [hsum] at h2
        -- `(a0 + M*(L-1)) % L = a0` with `3 ≤ M ≤ L` forces `M = L`
        by_contra hne
        have hlt : M < L := by omega
        have hEq : a0 + M * (L - 1) + M = a0 + M * L := by
          have : M * (L - 1) + M = M * L := by
            cases L with | zero => omega | succ L' => simp [Nat.mul_succ]
          omega
        have hmod0 : (a0 + M * (L - 1) + M) % L = a0 := by
          rw [hEq, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt ha0]
        rw [Nat.add_mod, ← h2] at hmod0
        have hbad : (a0 + M % L) % L ≠ a0 := by
          rw [Nat.mod_eq_of_lt hlt]
          by_cases h : a0 + M < L
          · rw [Nat.mod_eq_of_lt h]; omega
          · have h2' : a0 + M - L < L := by omega
            rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt h2']; omega
        exact hbad hmod0
  refine ⟨hM_eq_L, fun i => ?_⟩
  rcases horient with hpos | hneg
  · exact Or.inl (hpos i.val i.isLt)
  · exact Or.inr (fun j => hneg j.val j.isLt)

/-- Vertex type of a unicyclic gadget with cycle length `cLen` and `8k` bit-encoding leaves. -/
inductive GadgetV (cLen k : ℕ) : Type
  | cyc (i : Fin cLen)
  | p3 (r : Fin 3)
  | p2 (r : Fin 2)
  | bit (j : Fin (8 * k))
  deriving DecidableEq

instance (cLen k : ℕ) : Fintype (GadgetV cLen k) :=
  Fintype.ofEquiv (Fin cLen ⊕ Fin 3 ⊕ Fin 2 ⊕ Fin (8 * k))
    { toFun := fun
        | .inl i => .cyc i
        | .inr (.inl r) => .p3 r
        | .inr (.inr (.inl r)) => .p2 r
        | .inr (.inr (.inr j)) => .bit j
      invFun := fun
        | .cyc i => .inl i
        | .p3 r => .inr (.inl r)
        | .p2 r => .inr (.inr (.inl r))
        | .bit j => .inr (.inr (.inr j))
      left_inv := fun x => by rcases x with _ | _ | _ | _ <;> rfl
      right_inv := fun x => by cases x <;> rfl }

lemma card_gadgetV (cLen k : ℕ) : Fintype.card (GadgetV cLen k) = cLen + 5 + 8 * k := by
  have heq : Fintype.card (GadgetV cLen k) =
      Fintype.card (Fin cLen ⊕ Fin 3 ⊕ Fin 2 ⊕ Fin (8 * k)) :=
    Fintype.card_congr
      { toFun := fun
          | .cyc i => .inl i
          | .p3 r => .inr (.inl r)
          | .p2 r => .inr (.inr (.inl r))
          | .bit j => .inr (.inr (.inr j))
        invFun := fun
          | .inl i => .cyc i
          | .inr (.inl r) => .p3 r
          | .inr (.inr (.inl r)) => .p2 r
          | .inr (.inr (.inr j)) => .bit j
        left_inv := fun x => by cases x <;> rfl
        right_inv := fun x => by rcases x with _ | _ | _ | _ <;> rfl }
  rw [heq]
  simp only [Fintype.card_sum, Fintype.card_fin]
  omega

/-- Attachment cycle index for bit `j < 8k` encoding `code : ℕ`. -/
def bitAttach (k code : ℕ) (j : Fin (8 * k)) : ℕ :=
  if Nat.testBit code j.val then 2 + j.val else 2 + 8 * k + j.val

/-- Directed adjacency helper for `uniGadget cLen k code` (valid whenever `18 * k ≤ cLen`). -/
def uniDirAdj (cLen k code : ℕ) : GadgetV cLen k → GadgetV cLen k → Prop
  | .cyc i, .cyc i' => (cycleGraph cLen).Adj i i'
  | .cyc i, .p3 r => i.val = 0 ∧ r.val = 0
  | .p3 r, .p3 r' => (r.val = 0 ∧ r'.val = 1) ∨ (r.val = 1 ∧ r'.val = 2)
  | .cyc i, .p2 r => i.val = 1 ∧ r.val = 0
  | .p2 r, .p2 r' => r.val = 0 ∧ r'.val = 1
  | .cyc i, .bit j => i.val = bitAttach k code j
  | _, _ => False

/-- Unified unicyclic gadget graph (`T^{(k)}_u` when `cLen = 18*k`, `I_{k,m}` when `cLen = 18*k + 2`). -/
def uniGadget (cLen k code : ℕ) : SimpleGraph (GadgetV cLen k) where
  Adj u v := uniDirAdj cLen k code u v ∨ uniDirAdj cLen k code v u
  symm := ⟨fun _ _ h => h.symm⟩
  loopless := ⟨fun u h => by
    have hdir : ¬ uniDirAdj cLen k code u u := by
      cases u with
      | cyc i => exact (cycleGraph cLen).loopless.irrefl i
      | p3 r => simp [uniDirAdj]; omega
      | p2 r => simp [uniDirAdj]; omega
      | bit j => simp [uniDirAdj]
    exact h.elim hdir hdir⟩

lemma uniGadget_connected {cLen k code : ℕ} (hk : 1 ≤ k) (hc : 18 * k ≤ cLen) :
    (uniGadget cLen k code).Connected := by
  have hc3 : 3 ≤ cLen := by omega
  have hcyc : ∀ i j : Fin cLen,
      (uniGadget cLen k code).Reachable (.cyc i) (.cyc j) := by
    intro i j
    obtain ⟨w⟩ := cycleGraph_connected hc3 i j
    exact (w.map ⟨GadgetV.cyc, fun h => Or.inl h⟩).reachable
  refine { preconnected := ?_, nonempty := ⟨.cyc ⟨0, by omega⟩⟩ }
  have hto0 : ∀ u : GadgetV cLen k,
      (uniGadget cLen k code).Reachable u (.cyc ⟨0, by omega⟩) := by
    intro u
    cases u with
    | cyc i => exact hcyc i ⟨0, by omega⟩
    | p3 r =>
      have h0 : (uniGadget cLen k code).Adj (.p3 ⟨0, by omega⟩) (.cyc ⟨0, by omega⟩) :=
        Or.inr ⟨rfl, rfl⟩
      have h1 : (uniGadget cLen k code).Adj (.p3 ⟨1, by omega⟩) (.p3 ⟨0, by omega⟩) :=
        Or.inr (Or.inl ⟨rfl, rfl⟩)
      have h2 : (uniGadget cLen k code).Adj (.p3 ⟨2, by omega⟩) (.p3 ⟨1, by omega⟩) :=
        Or.inr (Or.inr ⟨rfl, rfl⟩)
      fin_cases r
      · exact h0.reachable
      · exact h1.reachable.trans h0.reachable
      · exact h2.reachable.trans (h1.reachable.trans h0.reachable)
    | p2 r =>
      have h0 : (uniGadget cLen k code).Adj (.p2 ⟨0, by omega⟩) (.cyc ⟨1, by omega⟩) :=
        Or.inr ⟨rfl, rfl⟩
      have h1 : (uniGadget cLen k code).Adj (.p2 ⟨1, by omega⟩) (.p2 ⟨0, by omega⟩) :=
        Or.inr ⟨rfl, rfl⟩
      fin_cases r
      · exact h0.reachable.trans (hcyc ⟨1, by omega⟩ ⟨0, by omega⟩)
      · exact h1.reachable.trans (h0.reachable.trans (hcyc ⟨1, by omega⟩ ⟨0, by omega⟩))
    | bit j =>
      have hlt : bitAttach k code j < cLen := by
        unfold bitAttach; split_ifs <;> omega
      have h0 : (uniGadget cLen k code).Adj (.bit j) (.cyc ⟨bitAttach k code j, hlt⟩) :=
        Or.inr rfl
      exact h0.reachable.trans (hcyc _ ⟨0, by omega⟩)
  intro u v
  exact (hto0 u).trans (hto0 v).symm

/-- Proper 2-coloring of `uniGadget cLen k code` whenever `cLen` is even. -/
def uniColor (cLen k code : ℕ) : GadgetV cLen k → Bool
  | .cyc i => decide (i.val % 2 = 0)
  | .p3 r => decide ((r.val + 1) % 2 = 0)
  | .p2 r => decide (r.val % 2 = 0)
  | .bit j => decide ((bitAttach k code j + 1) % 2 = 0)

lemma uniColor_proper {cLen k code : ℕ} (heven : cLen % 2 = 0)
    {u v : GadgetV cLen k} (h : (uniGadget cLen k code).Adj u v) :
    uniColor cLen k code u ≠ uniColor cLen k code v := by
  have hdir : ∀ x y, uniDirAdj cLen k code x y →
      uniColor cLen k code x ≠ uniColor cLen k code y := by
    intro x y hxy
    rcases x with i | r | r | j <;> rcases y with i' | r' | r' | j' <;> simp only [uniDirAdj] at hxy
    · -- `cyc` to `cyc`
      rcases hxy with ⟨_, h1 | h2⟩
      · simp only [uniColor]
        by_cases hlt : i.val + 1 < cLen
        · rw [Nat.mod_eq_of_lt hlt] at h1; intro heq; simp at heq; omega
        · have heqL : i.val + 1 = cLen := by omega
          rw [heqL, Nat.mod_self] at h1; intro heq; simp at heq; omega
      · simp only [uniColor]
        by_cases hlt : i'.val + 1 < cLen
        · rw [Nat.mod_eq_of_lt hlt] at h2; intro heq; simp at heq; omega
        · have heqL : i'.val + 1 = cLen := by omega
          rw [heqL, Nat.mod_self] at h2; intro heq; simp at heq; omega
    · rcases hxy with ⟨h1, h2⟩; simp [uniColor, h1, h2]
    · rcases hxy with ⟨h1, h2⟩; simp [uniColor, h1, h2]
    · simp [uniColor, hxy]; omega
    · rcases hxy with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> simp [uniColor, h1, h2]
    · rcases hxy with ⟨h1, h2⟩; simp [uniColor, h1, h2]
  rcases h with h1 | h2
  · exact hdir _ _ h1
  · exact (hdir _ _ h2).symm

/-- **Lemma 2(1a):** No odd cycle `C_L` (`L ≥ 3` odd) embeds into an even-cycle `uniGadget`. -/
lemma lemma2_oddCycle_not_embeds_uniGadget {L cLen k code : ℕ}
    (hL : 3 ≤ L) (hLodd : L % 2 = 1) (heven : cLen % 2 = 0) :
    ¬ Embeds (cycleGraph L) (uniGadget cLen k code) := by
  rintro ⟨f, hf⟩
  let col : Fin L → Bool := fun i => uniColor cLen k code (f i)
  have halt : ∀ k (hk : k < L), col ⟨k, hk⟩ = xor (col ⟨0, by omega⟩) (decide (k % 2 = 1)) := by
    intro k
    induction k with
    | zero => intro _; simp
    | succ k ih =>
      intro hk
      have hadj : (cycleGraph L).Adj ⟨k, by omega⟩ ⟨k + 1, hk⟩ := by
        have := cycleGraph_adj_step hL ⟨k, by omega⟩
        simpa [Nat.mod_eq_of_lt hk] using this
      have hne : col ⟨k, by omega⟩ ≠ col ⟨k + 1, hk⟩ := uniColor_proper heven (hf _ _ hadj)
      have hprev := ih (by omega)
      have hmod : (k % 2 = 0 ∧ (k + 1) % 2 = 1) ∨ (k % 2 = 1 ∧ (k + 1) % 2 = 0) := by omega
      rcases hmod with ⟨hm0, hm1⟩ | ⟨hm0, hm1⟩ <;>
        cases hc0 : col ⟨0, by omega⟩ <;> cases hck : col ⟨k + 1, hk⟩ <;>
        simp_all
  have hwrap : (cycleGraph L).Adj ⟨L - 1, by omega⟩ ⟨0, by omega⟩ := by
    refine ⟨by intro h; have := congrArg Fin.val h; simp at this; omega, Or.inl ?_⟩
    have : L - 1 + 1 = L := by omega
    rw [this, Nat.mod_self]
  have hne := uniColor_proper heven (hf _ _ hwrap)
  have hlast := halt (L - 1) (by omega)
  have hmod : (L - 1) % 2 = 0 := by omega
  simp [hmod] at hlast
  exact hne hlast

/-- **Lemma 2(1b):** No `uniGadget` embeds into any cycle `C_L` (degree 3 vs max degree 2). -/
lemma lemma2_uniGadget_not_embeds_oddCycle {cLen k code L : ℕ}
    (hk : 1 ≤ k) (hc : 18 * k ≤ cLen) (hL : 3 ≤ L) :
    ¬ Embeds (uniGadget cLen k code) (cycleGraph L) := by
  rintro ⟨f, hf⟩
  have hc3 : 3 ≤ cLen := by omega
  let u0 : GadgetV cLen k := .cyc ⟨0, by omega⟩
  let u1 : GadgetV cLen k := .cyc ⟨1, by omega⟩
  let u2 : GadgetV cLen k := .cyc ⟨cLen - 1, by omega⟩
  let u3 : GadgetV cLen k := .p3 ⟨0, by omega⟩
  have hadj1 : (uniGadget cLen k code).Adj u0 u1 := Or.inl (by
    change (cycleGraph cLen).Adj ⟨0, by omega⟩ ⟨1, by omega⟩
    have := cycleGraph_adj_step hc3 ⟨0, by omega⟩
    simpa [Nat.mod_eq_of_lt (by omega : 1 < cLen)] using this)
  have hadj2 : (uniGadget cLen k code).Adj u0 u2 := Or.inl (by
    refine ⟨by intro h; have := congrArg Fin.val h; simp at this; omega, Or.inr ?_⟩
    have : cLen - 1 + 1 = cLen := by omega
    rw [this, Nat.mod_self])
  have hadj3 : (uniGadget cLen k code).Adj u0 u3 := Or.inl ⟨rfl, rfl⟩
  have hn1 := cycleGraph_neighbors hL (f u0) (f u1) (hf _ _ hadj1)
  have hn2 := cycleGraph_neighbors hL (f u0) (f u2) (hf _ _ hadj2)
  have hn3 := cycleGraph_neighbors hL (f u0) (f u3) (hf _ _ hadj3)
  have h12 : (f u1).val ≠ (f u2).val := fun h => by
    have := f.injective (Fin.ext h); dsimp only [u1, u2] at this; injection this with h'
    have := congrArg Fin.val h'; dsimp at this; omega
  have h13 : (f u1).val ≠ (f u3).val := fun h => by
    have := f.injective (Fin.ext h); dsimp only [u1, u3] at this; cases this
  have h23 : (f u2).val ≠ (f u3).val := fun h => by
    have := f.injective (Fin.ext h); dsimp only [u2, u3] at this; cases this
  rcases hn1 with h1 | h1 <;> rcases hn2 with h2 | h2 <;> rcases hn3 with h3 | h3 <;> omega

/-- **Lemma 2(1c):** `C_M` embeds into `C_L` iff `M = L`. -/
lemma lemma2_oddCycle_embeds_iff {M L : ℕ} (hM : 3 ≤ M) (hL : 3 ≤ L) :
    Embeds (cycleGraph M) (cycleGraph L) ↔ M = L := by
  constructor
  · rintro ⟨f, hf⟩; exact (cycle_embeds_cycle hM hL f hf).1
  · rintro rfl; exact Embeds.refl _

/-- Leaf-peeling helper: if `v` has at most 1 neighbor outside `D`, and `f : C_M ↪ G` avoids `D`,
then `f` also avoids `v`. -/
lemma cycle_avoids_deg1_outside {M : ℕ} (hM : 3 ≤ M) {V : Type} {G : SimpleGraph V}
    (f : Fin M ↪ V) (hf : ∀ u₁ u₂, (cycleGraph M).Adj u₁ u₂ → G.Adj (f u₁) (f u₂))
    (D : Set V) (hD : ∀ i, f i ∉ D) (v : V)
    (hdeg1 : ∃ w : V, ∀ x, G.Adj v x → x ∈ D ∨ x = w) :
    ∀ i, f i ≠ v := by
  intro i hfi
  obtain ⟨w, hw⟩ := hdeg1
  let i1 : Fin M := ⟨(i.val + 1) % M, Nat.mod_lt _ (by omega)⟩
  let i2 : Fin M := ⟨(i.val + M - 1) % M, Nat.mod_lt _ (by omega)⟩
  have hne : i1 ≠ i2 := by
    intro heq
    have hv := congrArg Fin.val heq
    simp only [i1, i2] at hv
    by_cases h1 : i.val + 1 < M
    · by_cases h2 : i.val = 0
      · rw [h2] at hv; simp [Nat.mod_eq_of_lt (by omega : 1 < M), Nat.mod_eq_of_lt (by omega : M - 1 < M)] at hv; omega
      · have hsub : i.val + M - 1 = (i.val - 1) + M := by omega
        rw [Nat.mod_eq_of_lt h1, hsub, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at hv; omega
    · have hiM : i.val + 1 = M := by omega
      have hsub : i.val + M - 1 = (i.val - 1) + M := by omega
      rw [hiM, Nat.mod_self, hsub, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at hv; omega
  have hadj1 : (cycleGraph M).Adj i i1 := cycleGraph_adj_step hM i
  have hadj2 : (cycleGraph M).Adj i i2 := by
    refine ⟨?_, Or.inr ?_⟩
    · intro heq
      have hv := congrArg Fin.val heq
      simp only [i2] at hv
      by_cases h2 : i.val = 0
      · rw [h2] at hv; simp [Nat.mod_eq_of_lt (by omega : M - 1 < M)] at hv; omega
      · have hsub : i.val + M - 1 = (i.val - 1) + M := by omega
        rw [hsub, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at hv; omega
    · by_cases h2 : i.val = 0
      · simp [i2, h2, Nat.mod_eq_of_lt (by omega : M - 1 < M), show M - 1 + 1 = M by omega]
      · have hsub : i.val + M - 1 = (i.val - 1) + M := by omega
        simp only [i2, hsub, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega : i.val - 1 < M)]
        have : i.val - 1 + 1 = i.val := by omega
        rw [this, Nat.mod_eq_of_lt i.isLt]
  have hf1 := hw (f i1) (hfi ▸ hf i i1 hadj1)
  have hf2 := hw (f i2) (hfi ▸ hf i i2 hadj2)
  have heq1 : f i1 = w := hf1.resolve_left (hD i1)
  have heq2 : f i2 = w := hf2.resolve_left (hD i2)
  exact hne (f.injective (heq1.trans heq2.symm))

/-- **Lemma 2(2):** A `uniGadget` embeds into another `uniGadget` only if they have the exact same
`cLen`, `k`, and `code` (assuming `cLen = 18*k` or `18*k + 2`, `code < 2^(8*k)`). -/
lemma lemma2_uniGadget_embeds_eq {cLen₁ k₁ code₁ cLen₂ k₂ code₂ : ℕ}
    (hk₁ : 1 ≤ k₁) (hk₂ : 1 ≤ k₂)
    (hc₁ : cLen₁ = 18 * k₁ ∨ cLen₁ = 18 * k₁ + 2)
    (hc₂ : cLen₂ = 18 * k₂ ∨ cLen₂ = 18 * k₂ + 2)
    (hcode₁ : code₁ < 2 ^ (8 * k₁)) (hcode₂ : code₂ < 2 ^ (8 * k₂))
    (hemb : Embeds (uniGadget cLen₁ k₁ code₁) (uniGadget cLen₂ k₂ code₂)) :
    cLen₁ = cLen₂ ∧ k₁ = k₂ ∧ code₁ = code₂ := by
  have h18_1 : 18 * k₁ ≤ cLen₁ := by omega
  have h18_2 : 18 * k₂ ≤ cLen₂ := by omega
  have hc3_1 : 3 ≤ cLen₁ := by omega
  have hc3_2 : 3 ≤ cLen₂ := by omega
  rcases hemb with ⟨f, hf⟩
  -- Restrict `f` to the cycle of `A`
  let fc : Fin cLen₁ ↪ GadgetV cLen₂ k₂ :=
    ⟨fun i => f (.cyc i), fun i₁ i₂ h => by cases f.injective h; rfl⟩
  have hfc : ∀ i₁ i₂, (cycleGraph cLen₁).Adj i₁ i₂ →
      (uniGadget cLen₂ k₂ code₂).Adj (fc i₁) (fc i₂) :=
    fun i₁ i₂ h => hf _ _ (Or.inl h)
  -- Step A: Peel all non-cycle vertices of `B` using `cycle_avoids_deg1_outside`
  have hno_bit : ∀ (j : Fin (8 * k₂)) (i : Fin cLen₁), fc i ≠ .bit j := fun j =>
    cycle_avoids_deg1_outside hc3_1 fc hfc ∅ (by simp) (.bit j)
      ⟨.cyc ⟨bitAttach k₂ code₂ j, by unfold bitAttach; split_ifs <;> omega⟩, fun x hx => by
        right; rcases hx with hx | hx <;> cases x <;> simp [uniDirAdj] at hx
        congr 1; exact Fin.ext hx⟩
  have hno_p2_1 : ∀ i : Fin cLen₁, fc i ≠ .p2 ⟨1, by omega⟩ :=
    cycle_avoids_deg1_outside hc3_1 fc hfc ∅ (by simp) (.p2 ⟨1, by omega⟩)
      ⟨.p2 ⟨0, by omega⟩, fun x hx => by
        right; rcases hx with hx | hx <;> cases x <;> simp [uniDirAdj] at hx
        subst hx; rfl⟩
  have hno_p2_0 : ∀ i : Fin cLen₁, fc i ≠ .p2 ⟨0, by omega⟩ :=
    cycle_avoids_deg1_outside hc3_1 fc hfc {.p2 ⟨1, by omega⟩}
      (fun i h => hno_p2_1 i (Set.mem_singleton_iff.mp h)) (.p2 ⟨0, by omega⟩)
      ⟨.cyc ⟨1, by omega⟩, fun x hx => by
        rcases hx with hx | hx <;> cases x <;> simp [uniDirAdj] at hx
        · left; exact Set.mem_singleton_iff.mpr (congrArg GadgetV.p2 (Fin.ext hx))
        · right; exact congrArg GadgetV.cyc (Fin.ext hx)⟩
  have hno_p3_2 : ∀ i : Fin cLen₁, fc i ≠ .p3 ⟨2, by omega⟩ :=
    cycle_avoids_deg1_outside hc3_1 fc hfc ∅ (by simp) (.p3 ⟨2, by omega⟩)
      ⟨.p3 ⟨1, by omega⟩, fun x hx => by
        right; rcases hx with hx | hx <;> cases x <;> simp [uniDirAdj] at hx
        congr 1; exact Fin.ext hx⟩
  have hno_p3_1 : ∀ i : Fin cLen₁, fc i ≠ .p3 ⟨1, by omega⟩ :=
    cycle_avoids_deg1_outside hc3_1 fc hfc {.p3 ⟨2, by omega⟩}
      (fun i h => hno_p3_2 i (Set.mem_singleton_iff.mp h)) (.p3 ⟨1, by omega⟩)
      ⟨.p3 ⟨0, by omega⟩, fun x hx => by
        rcases hx with hx | hx <;> cases x <;> simp [uniDirAdj] at hx
        · left; exact Set.mem_singleton_iff.mpr (congrArg GadgetV.p3 (Fin.ext hx))
        · right; subst hx; rfl⟩
  have hno_p3_0 : ∀ i : Fin cLen₁, fc i ≠ .p3 ⟨0, by omega⟩ :=
    cycle_avoids_deg1_outside hc3_1 fc hfc {.p3 ⟨1, by omega⟩}
      (fun i h => hno_p3_1 i (Set.mem_singleton_iff.mp h)) (.p3 ⟨0, by omega⟩)
      ⟨.cyc ⟨0, by omega⟩, fun x hx => by
        rcases hx with hx | hx <;> cases x <;> simp [uniDirAdj] at hx
        · left; exact Set.mem_singleton_iff.mpr (congrArg GadgetV.p3 (Fin.ext hx))
        · right; exact congrArg GadgetV.cyc (Fin.ext hx)⟩
  -- Therefore every `f (.cyc i)` is `.cyc (g i)`
  have hfc_cyc : ∀ i : Fin cLen₁, ∃ j : Fin cLen₂, f (.cyc i) = .cyc j := by
    intro i
    cases h : f (.cyc i) with
    | cyc j => exact ⟨j, rfl⟩
    | p3 r => fin_cases r <;> [exact (hno_p3_0 i h).elim; exact (hno_p3_1 i h).elim; exact (hno_p3_2 i h).elim]
    | p2 r => fin_cases r <;> [exact (hno_p2_0 i h).elim; exact (hno_p2_1 i h).elim]
    | bit j => exact (hno_bit j i h).elim
  choose g hg using hfc_cyc
  have hginj : Function.Injective g := fun i₁ i₂ h => by
    have := f.injective ((hg i₁).trans ((congrArg GadgetV.cyc h).trans (hg i₂).symm))
    cases this; rfl
  have hgadj : ∀ i₁ i₂, (cycleGraph cLen₁).Adj i₁ i₂ → (cycleGraph cLen₂).Adj (g i₁) (g i₂) := by
    intro i₁ i₂ h
    have ha := hf (.cyc i₁) (.cyc i₂) (Or.inl h)
    rw [hg i₁, hg i₂] at ha
    rcases ha with ha | ha
    · exact ha
    · exact (cycleGraph cLen₂).symm.symm _ _ ha
  -- Step B: Cycle rigidity forces `cLen₁ = cLen₂` and `k₁ = k₂`
  obtain ⟨hcEq, horient⟩ := cycle_embeds_cycle hc3_1 hc3_2 ⟨g, hginj⟩ hgadj
  have hkEq : k₁ = k₂ := by omega
  subst hcEq; subst hkEq
  -- `g : Fin cLen₁ → Fin cLen₁` is bijective, so every non-cycle vertex of `A` maps outside `cyc`!
  have hgbij : Function.Bijective g := Finite.injective_iff_bijective.mp hginj
  have hnoncyc : ∀ u : GadgetV cLen₁ k₁, (∀ i, u ≠ .cyc i) → ∀ j, f u ≠ .cyc j := by
    intro u hu j heq
    obtain ⟨i, rfl⟩ := hgbij.2 j
    exact hu i (f.injective (heq.trans (hg i).symm))
  -- Step C: `f (.p3 0), f (.p3 1), f (.p3 2)` is a 3-vertex path outside `cyc` => forces `g 0 = 0`!
  have hp3_0_ne : ∀ j, f (.p3 ⟨0, by omega⟩) ≠ .cyc j := hnoncyc _ (fun _ h => by cases h)
  have hp3_1_ne : ∀ j, f (.p3 ⟨1, by omega⟩) ≠ .cyc j := hnoncyc _ (fun _ h => by cases h)
  have hp3_2_ne : ∀ j, f (.p3 ⟨2, by omega⟩) ≠ .cyc j := hnoncyc _ (fun _ h => by cases h)
  have hadj_p3_01 : (uniGadget cLen₁ k₁ code₂).Adj (f (.p3 ⟨0, by omega⟩)) (f (.p3 ⟨1, by omega⟩)) :=
    hf _ _ (Or.inl (Or.inl ⟨rfl, rfl⟩))
  have hadj_p3_12 : (uniGadget cLen₁ k₁ code₂).Adj (f (.p3 ⟨1, by omega⟩)) (f (.p3 ⟨2, by omega⟩)) :=
    hf _ _ (Or.inl (Or.inr ⟨rfl, rfl⟩))
  have hadj_c0_p3 : (uniGadget cLen₁ k₁ code₂).Adj (.cyc (g ⟨0, by omega⟩)) (f (.p3 ⟨0, by omega⟩)) := by
    rw [← hg ⟨0, by omega⟩]; exact hf _ _ (Or.inl ⟨rfl, rfl⟩)
  have hfp3_1 : f (.p3 ⟨1, by omega⟩) = .p3 ⟨1, by omega⟩ := by
    cases h1 : f (.p3 ⟨1, by omega⟩) with
    | cyc j => exact (hp3_1_ne j h1).elim
    | bit j =>
      rw [h1] at hadj_p3_01
      cases h0 : f (.p3 ⟨0, by omega⟩) with
      | cyc i => exact (hp3_0_ne i h0).elim
      | p3 _ | p2 _ | bit _ => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
    | p2 r =>
      -- `p2` only has 1 non-cycle neighbor, so `f(p3 0)` and `f(p3 2)` would collide!
      have hne02 : f (.p3 ⟨0, by omega⟩) ≠ f (.p3 ⟨2, by omega⟩) := fun h => by
        have := f.injective h; cases this
      rw [h1] at hadj_p3_01 hadj_p3_12
      fin_cases r
      · -- `p2 0` has only `p2 1` outside `cyc`
        have h0eq : f (.p3 ⟨0, by omega⟩) = .p2 ⟨1, by omega⟩ := by
          cases h0 : f (.p3 ⟨0, by omega⟩) with
          | cyc j => exact (hp3_0_ne j h0).elim
          | p3 _ | bit _ => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
          | p2 r0 => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h; congr 1; exact Fin.ext h
        have h2eq : f (.p3 ⟨2, by omega⟩) = .p2 ⟨1, by omega⟩ := by
          cases h2 : f (.p3 ⟨2, by omega⟩) with
          | cyc j => exact (hp3_2_ne j h2).elim
          | p3 _ | bit _ => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h
          | p2 r2 => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h; congr 1; exact Fin.ext h
        exact (hne02 (h0eq.trans h2eq.symm)).elim
      · -- `p2 1` has only `p2 0` outside `cyc`
        have h0eq : f (.p3 ⟨0, by omega⟩) = .p2 ⟨0, by omega⟩ := by
          cases h0 : f (.p3 ⟨0, by omega⟩) with
          | cyc j => exact (hp3_0_ne j h0).elim
          | p3 _ | bit _ => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
          | p2 r0 => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h; subst h; rfl
        have h2eq : f (.p3 ⟨2, by omega⟩) = .p2 ⟨0, by omega⟩ := by
          cases h2 : f (.p3 ⟨2, by omega⟩) with
          | cyc j => exact (hp3_2_ne j h2).elim
          | p3 _ | bit _ => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h
          | p2 r2 => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h; subst h; rfl
        exact (hne02 (h0eq.trans h2eq.symm)).elim
    | p3 r =>
      have hne02 : f (.p3 ⟨0, by omega⟩) ≠ f (.p3 ⟨2, by omega⟩) := fun h => by
        have := f.injective h; cases this
      rw [h1] at hadj_p3_01 hadj_p3_12
      fin_cases r
      · -- `p3 0` has only `p3 1` outside `cyc`
        have h0eq : f (.p3 ⟨0, by omega⟩) = .p3 ⟨1, by omega⟩ := by
          cases h0 : f (.p3 ⟨0, by omega⟩) with
          | cyc j => exact (hp3_0_ne j h0).elim
          | p2 _ | bit _ => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
          | p3 r0 => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h; congr 1; exact Fin.ext h
        have h2eq : f (.p3 ⟨2, by omega⟩) = .p3 ⟨1, by omega⟩ := by
          cases h2 : f (.p3 ⟨2, by omega⟩) with
          | cyc j => exact (hp3_2_ne j h2).elim
          | p2 _ | bit _ => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h
          | p3 r2 => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h; congr 1; exact Fin.ext h
        exact (hne02 (h0eq.trans h2eq.symm)).elim
      · rfl
      · -- `p3 2` has only `p3 1` outside `cyc`
        have h0eq : f (.p3 ⟨0, by omega⟩) = .p3 ⟨1, by omega⟩ := by
          cases h0 : f (.p3 ⟨0, by omega⟩) with
          | cyc j => exact (hp3_0_ne j h0).elim
          | p2 _ | bit _ => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
          | p3 r0 => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h; congr 1; exact Fin.ext h
        have h2eq : f (.p3 ⟨2, by omega⟩) = .p3 ⟨1, by omega⟩ := by
          cases h2 : f (.p3 ⟨2, by omega⟩) with
          | cyc j => exact (hp3_2_ne j h2).elim
          | p2 _ | bit _ => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h
          | p3 r2 => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h; congr 1; exact Fin.ext h
        exact (hne02 (h0eq.trans h2eq.symm)).elim
  have hfp3_0 : f (.p3 ⟨0, by omega⟩) = .p3 ⟨0, by omega⟩ := by
    rw [hfp3_1] at hadj_p3_01
    cases h0 : f (.p3 ⟨0, by omega⟩) with
    | cyc j => exact (hp3_0_ne j h0).elim
    | p2 _ | bit _ => rw [h0] at hadj_p3_01; rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
    | p3 r0 =>
      rw [h0] at hadj_p3_01 hadj_c0_p3
      fin_cases r0
      · rfl
      · rcases hadj_p3_01 with h | h <;> simp [uniDirAdj] at h
      · rcases hadj_c0_p3 with h | h <;> simp [uniDirAdj] at h
  have hfp3_2 : f (.p3 ⟨2, by omega⟩) = .p3 ⟨2, by omega⟩ := by
    rw [hfp3_1] at hadj_p3_12
    have hne02 : f (.p3 ⟨2, by omega⟩) ≠ .p3 ⟨0, by omega⟩ := fun h => by
      have := f.injective (h.trans hfp3_0.symm); cases this
    cases h2 : f (.p3 ⟨2, by omega⟩) with
    | cyc j => exact (hp3_2_ne j h2).elim
    | p2 _ | bit _ => rw [h2] at hadj_p3_12; rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h
    | p3 r2 =>
      rw [h2] at hadj_p3_12 hne02
      fin_cases r2
      · exact (hne02 rfl).elim
      · rcases hadj_p3_12 with h | h <;> simp [uniDirAdj] at h
      · rfl
  have hg0 : (g ⟨0, by omega⟩).val = 0 := by
    rw [hfp3_0] at hadj_c0_p3
    rcases hadj_c0_p3 with ⟨h, _⟩ | h
    · exact h
    · simp [uniDirAdj] at h
  -- Step D: `f (.p2 0), f (.p2 1)` is an adjacent pair outside `cyc ∪ p3` => forces `g 1 = 1`!
  have hp2_0_ne : ∀ j, f (.p2 ⟨0, by omega⟩) ≠ .cyc j := hnoncyc _ (fun _ h => by cases h)
  have hp2_1_ne : ∀ j, f (.p2 ⟨1, by omega⟩) ≠ .cyc j := hnoncyc _ (fun _ h => by cases h)
  have hp2_0_ne_p3 : ∀ r, f (.p2 ⟨0, by omega⟩) ≠ .p3 r := fun r h => by
    fin_cases r
    · cases f.injective (h.trans hfp3_0.symm)
    · cases f.injective (h.trans hfp3_1.symm)
    · cases f.injective (h.trans hfp3_2.symm)
  have hadj_p2_01 : (uniGadget cLen₁ k₁ code₂).Adj (f (.p2 ⟨0, by omega⟩)) (f (.p2 ⟨1, by omega⟩)) :=
    hf _ _ (Or.inl ⟨rfl, rfl⟩)
  have hadj_c1_p2 : (uniGadget cLen₁ k₁ code₂).Adj (.cyc (g ⟨1, by omega⟩)) (f (.p2 ⟨0, by omega⟩)) := by
    rw [← hg ⟨1, by omega⟩]; exact hf _ _ (Or.inl ⟨rfl, rfl⟩)
  have hfp2_0 : f (.p2 ⟨0, by omega⟩) = .p2 ⟨0, by omega⟩ := by
    cases h0 : f (.p2 ⟨0, by omega⟩) with
    | cyc j => exact (hp2_0_ne j h0).elim
    | p3 r => exact (hp2_0_ne_p3 r h0).elim
    | bit j =>
      rw [h0] at hadj_p2_01
      cases h1 : f (.p2 ⟨1, by omega⟩) with
      | cyc i => exact (hp2_1_ne i h1).elim
      | p3 _ | p2 _ | bit _ => rw [h1] at hadj_p2_01; rcases hadj_p2_01 with h | h <;> simp [uniDirAdj] at h
    | p2 r0 =>
      rw [h0] at hadj_c1_p2
      fin_cases r0
      · rfl
      · rcases hadj_c1_p2 with h | h <;> simp [uniDirAdj] at h
  have hfp2_1 : f (.p2 ⟨1, by omega⟩) = .p2 ⟨1, by omega⟩ := by
    rw [hfp2_0] at hadj_p2_01
    cases h1 : f (.p2 ⟨1, by omega⟩) with
    | cyc j => exact (hp2_1_ne j h1).elim
    | p3 _ | bit _ => rw [h1] at hadj_p2_01; rcases hadj_p2_01 with h | h <;> simp [uniDirAdj] at h
    | p2 r1 =>
      rw [h1] at hadj_p2_01
      fin_cases r1
      · rcases hadj_p2_01 with h | h <;> simp [uniDirAdj] at h
      · rfl
  have hg1 : (g ⟨1, by omega⟩).val = 1 := by
    rw [hfp2_0] at hadj_c1_p2
    rcases hadj_c1_p2 with ⟨h, _⟩ | h
    · exact h
    · simp [uniDirAdj] at h
  -- Step E: `g 0 = 0` and `g 1 = 1` fixes `g i = i` pointwise!
  have hg_id : ∀ i : Fin cLen₁, g i = i := by
    intro i
    rcases horient i with hpos | hneg
    · dsimp only [Function.Embedding.coeFn_mk] at hpos
      apply Fin.ext; rw [hpos, hg0, zero_add, Nat.mod_eq_of_lt i.isLt]
    · exfalso
      have h1 := hneg ⟨1, by omega⟩
      dsimp only [Function.Embedding.coeFn_mk] at h1
      rw [hg1, hg0, zero_add, one_mul, Nat.mod_eq_of_lt (by omega : cLen₁ - 1 < cLen₁)] at h1
      omega
  -- Step F: Every `f (.bit j)` must map to some `.bit j'` attached to the SAME cycle vertex!
  have hbits_eq : ∀ j : ℕ, j < 8 * k₁ → Nat.testBit code₁ j = Nat.testBit code₂ j := by
    intro j hj
    let jFin : Fin (8 * k₁) := ⟨j, hj⟩
    have hne_cyc : ∀ i, f (.bit jFin) ≠ .cyc i := hnoncyc _ (fun _ h => by cases h)
    have hne_p3 : ∀ r, f (.bit jFin) ≠ .p3 r := fun r h => by
      fin_cases r
      · cases f.injective (h.trans hfp3_0.symm)
      · cases f.injective (h.trans hfp3_1.symm)
      · cases f.injective (h.trans hfp3_2.symm)
    have hne_p2 : ∀ r, f (.bit jFin) ≠ .p2 r := fun r h => by
      fin_cases r
      · cases f.injective (h.trans hfp2_0.symm)
      · cases f.injective (h.trans hfp2_1.symm)
    have hlt1 : bitAttach k₁ code₁ jFin < cLen₁ := by unfold bitAttach; split_ifs <;> omega
    have hadj : (uniGadget cLen₁ k₁ code₂).Adj (.cyc ⟨bitAttach k₁ code₁ jFin, hlt1⟩) (f (.bit jFin)) := by
      have h1 : f (.cyc ⟨bitAttach k₁ code₁ jFin, hlt1⟩) = .cyc ⟨bitAttach k₁ code₁ jFin, hlt1⟩ := by
        rw [hg, hg_id]
      rw [← h1]
      exact hf _ _ (Or.inl rfl)
    cases hbj : f (.bit jFin) with
    | cyc i => exact (hne_cyc i hbj).elim
    | p3 r => exact (hne_p3 r hbj).elim
    | p2 r => exact (hne_p2 r hbj).elim
    | bit j' =>
      rw [hbj] at hadj
      rcases hadj with heq | hfalse
      · dsimp only [uniDirAdj] at heq
        have hj'lt : j'.val < 8 * k₁ := j'.isLt
        cases hb1 : Nat.testBit code₁ j <;> cases hb2 : Nat.testBit code₂ j'.val
        · simp only [jFin, bitAttach, hb1, hb2, Bool.false_eq_true, ↓reduceIte] at heq
          have hj' : j'.val = j := by omega
          rw [← hj', hb2]
        · simp only [jFin, bitAttach, hb1, hb2, Bool.false_eq_true, ↓reduceIte] at heq; omega
        · simp only [jFin, bitAttach, hb1, hb2, Bool.false_eq_true, ↓reduceIte] at heq; omega
        · simp only [jFin, bitAttach, hb1, hb2, ↓reduceIte] at heq
          have hj' : j'.val = j := by omega
          rw [← hj', hb2]
      · simp [uniDirAdj] at hfalse
  refine ⟨rfl, rfl, ?_⟩
  apply Nat.eq_of_testBit_eq
  intro j
  by_cases hj : j < 8 * k₁
  · exact hbits_eq j hj
  · have h1 : Nat.testBit code₁ j = false :=
      Nat.testBit_lt_two_pow (lt_of_lt_of_le hcode₁ (Nat.pow_le_pow_right (by omega) (by omega)))
    have h2 : Nat.testBit code₂ j = false :=
      Nat.testBit_lt_two_pow (lt_of_lt_of_le hcode₂ (Nat.pow_le_pow_right (by omega) (by omega)))
    rw [h1, h2]


/-! ## §4. Hereditary Property `P`, Base Graphs `G_n`, and `O(log² n)` Query Complexity -/

/-- Threshold `N_min(k) = 200 k² + (26k + 7) + (26k + 5) · 2^{3k}` (`COUNTEREXAMPLE.md` §3). -/
def Nmin (k : ℕ) : ℕ :=
  200 * k ^ 2 + (26 * k + 7) + (26 * k + 5) * 2 ^ (3 * k)

lemma Nmin_one : Nmin 1 = 481 := by decide

lemma Nmin_strict_mono (k : ℕ) : Nmin k < Nmin (k + 1) := by
  unfold Nmin
  have hpow : 2 ^ (3 * k) < 2 ^ (3 * (k + 1)) := Nat.pow_lt_pow_right (by omega) (by omega)
  have hmul : (26 * k + 5) * 2 ^ (3 * k) < (26 * (k + 1) + 5) * 2 ^ (3 * (k + 1)) :=
    Nat.mul_lt_mul_of_lt_of_lt (by omega) hpow
  nlinarith

lemma Nmin_mono {a b : ℕ} (h : a ≤ b) : Nmin a ≤ Nmin b := by
  induction h with
  | refl => exact le_rfl
  | step _ ih => exact le_trans ih (le_of_lt (Nmin_strict_mono _))

lemma lt_two_pow (n : ℕ) : n < 2 ^ n := by
  induction n with
  | zero => simp
  | succ m ih => rw [pow_succ]; omega

lemma Nmin_unbounded (n : ℕ) : ∃ k : ℕ, n < Nmin (k + 1) := by
  refine ⟨n, ?_⟩
  have h1 : n < 2 ^ n := lt_two_pow n
  have h2 : 2 ^ n ≤ 2 ^ (3 * (n + 1)) := Nat.pow_le_pow_right (by omega) (by omega)
  unfold Nmin
  nlinarith

lemma Nmin_succ_le_bound (k : ℕ) (hk : 1 ≤ k) :
    Nmin (k + 1) ≤ (26 * k + 5) * 2 ^ (8 * k) := by
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ k hk ih =>
    have hstep : Nmin (k + 2) ≤ 16 * Nmin (k + 1) := by
      unfold Nmin
      have hpow : 2 ^ (3 * (k + 2)) = 8 * 2 ^ (3 * (k + 1)) := by
        have : 3 * (k + 2) = 3 * (k + 1) + 3 := by omega
        rw [this, pow_add]; ring
      rw [hpow]
      have hmul : (26 * (k + 2) + 5) * (8 * 2 ^ (3 * (k + 1))) ≤
          16 * ((26 * (k + 1) + 5) * 2 ^ (3 * (k + 1))) := by
        have hcoeff : (26 * (k + 2) + 5) * 8 ≤ 16 * (26 * (k + 1) + 5) := by omega
        calc (26 * (k + 2) + 5) * (8 * 2 ^ (3 * (k + 1)))
            = ((26 * (k + 2) + 5) * 8) * 2 ^ (3 * (k + 1)) := by ring
          _ ≤ (16 * (26 * (k + 1) + 5)) * 2 ^ (3 * (k + 1)) :=
              Nat.mul_le_mul_right _ hcoeff
          _ = 16 * ((26 * (k + 1) + 5) * 2 ^ (3 * (k + 1))) := by ring
      nlinarith
    have hrhs : 16 * ((26 * k + 5) * 2 ^ (8 * k)) ≤ (26 * (k + 1) + 5) * 2 ^ (8 * (k + 1)) := by
      have hpow : 2 ^ (8 * (k + 1)) = 256 * 2 ^ (8 * k) := by
        have : 8 * (k + 1) = 8 * k + 8 := by omega
        rw [this, pow_add]; ring
      rw [hpow]
      nlinarith
    exact le_trans hstep (le_trans (Nat.mul_le_mul_left 16 ih) hrhs)

/-- Parameter decomposition `(k, m, L)` for every `n ≥ 481` (`COUNTEREXAMPLE.md` §3). -/
lemma param_decomp (n : ℕ) (hn : 481 ≤ n) :
    ∃ (k m L : ℕ),
      1 ≤ k ∧ Nmin k ≤ n ∧ n < Nmin (k + 1) ∧
      4 ≤ m ∧ m ≤ 2 ^ (8 * k) ∧
      L % 2 = 1 ∧ 200 * k ^ 2 + 1 ≤ L ∧ L ≤ 200 * k ^ 2 + 52 * k + 9 ∧
      (26 * k + 7) + m * (26 * k + 5) + L = n := by
  let k := Nat.find (Nmin_unbounded n)
  have hk_gt : n < Nmin (k + 1) := Nat.find_spec (Nmin_unbounded n)
  have hk_pos : 1 ≤ k := by
    by_contra h0
    have hk0 : k = 0 := by omega
    rw [hk0, zero_add, Nmin_one] at hk_gt
    omega
  have hk_le : Nmin k ≤ n := by
    by_contra hlt
    push Not at hlt
    have hmin := Nat.find_min (Nmin_unbounded n) (show k - 1 < k by omega)
    have : k - 1 + 1 = k := by omega
    rw [this] at hmin
    exact hmin hlt
  let rem := n - (26 * k + 7) - 200 * k ^ 2
  have hrem_ge : (26 * k + 5) * 2 ^ (3 * k) ≤ rem := by
    dsimp only [rem]; unfold Nmin at hk_le; omega
  let m0 := rem / (26 * k + 5)
  let r := rem % (26 * k + 5)
  have hdivmod : m0 * (26 * k + 5) + r = rem := by
    dsimp only [m0, r]; rw [mul_comm]; exact Nat.div_add_mod rem (26 * k + 5)
  have hr_lt : r < 26 * k + 5 := Nat.mod_lt _ (by omega)
  have hm0_ge : 2 ^ (3 * k) ≤ m0 := by
    have : (26 * k + 5) * 2 ^ (3 * k) ≤ (26 * k + 5) * m0 + r := by linarith
    by_contra hlt
    nlinarith
  have h2_3k : 8 ≤ 2 ^ (3 * k) := by
    have := Nat.pow_le_pow_right (by omega : 1 ≤ 2) (show 3 ≤ 3 * k by omega)
    simpa using this
  have hbd := Nmin_succ_le_bound k hk_pos
  have hm0_le : m0 ≤ 2 ^ (8 * k) := by
    have : m0 * (26 * k + 5) < (26 * k + 5) * 2 ^ (8 * k) := by
      dsimp only [rem] at hdivmod; omega
    nlinarith
  by_cases hrodd : r % 2 = 1
  · refine ⟨k, m0, 200 * k ^ 2 + r, hk_pos, hk_le, hk_gt, by omega, hm0_le,
      by omega, by omega, by omega, ?_⟩
    dsimp only [rem] at hdivmod; unfold Nmin at hk_le; omega
  · refine ⟨k, m0 - 1, 200 * k ^ 2 + r + (26 * k + 5), hk_pos, hk_le, hk_gt,
      by omega, by omega, by omega, by omega, by omega, ?_⟩
    have hm1 : (m0 - 1) * (26 * k + 5) + (26 * k + 5) = m0 * (26 * k + 5) := by
      have hm0_pos : 1 ≤ m0 := by omega
      rw [Nat.sub_mul, one_mul, Nat.sub_add_cancel (Nat.le_mul_of_pos_left _ hm0_pos)]
    dsimp only [rem] at hdivmod; unfold Nmin at hk_le; omega

/-- Forbidden composite gadget `I_{k, m} ⊔ ⨆_{u ∈ S} T^{(k)}_u` for `S ⊆ Fin m`. -/
def ForbCompV (k m : ℕ) (S : Finset (Fin m)) : Type :=
  GadgetV (18 * k + 2) k ⊕ (Σ _u : ↥S, GadgetV (18 * k) k)

instance (k m : ℕ) (S : Finset (Fin m)) : Fintype (ForbCompV k m S) := by
  unfold ForbCompV; infer_instance

/-- Disjoint union `I_{k, m} ⊔ ⨆_{u ∈ S} T^{(k)}_u` (`COUNTEREXAMPLE.md` §3). -/
def forbCompGraph (k m : ℕ) (S : Finset (Fin m)) : SimpleGraph (ForbCompV k m S) :=
  SimpleGraph.comap
    (fun
      | Sum.inl x => (⟨Sum.inl (), x⟩ : Σ i : Unit ⊕ ↥S,
          match i with | .inl () => GadgetV (18 * k + 2) k | .inr _ => GadgetV (18 * k) k)
      | Sum.inr ⟨u, x⟩ => ⟨Sum.inr u, x⟩)
    (SigmaGraph (ι := Unit ⊕ ↥S)
      (Vs := fun | .inl () => GadgetV (18 * k + 2) k | .inr _ => GadgetV (18 * k) k)
      (fun
        | .inl () => uniGadget (18 * k + 2) k (m - 1)
        | .inr u => uniGadget (18 * k) k u.val.val))

/-- The hereditary graph property `P` (`COUNTEREXAMPLE.md` §3): avoids all odd cycles `P_L`
(`L ∈ ⋃_{k ≥ 1} [200k² + 1, 200k² + 52k + 9]` odd) and all composite forbidden subgraphs
`I_{k, m} ⊔ ⨆_{u ∈ S} T^{(k)}_u` (`k ≥ 1`, `4 ≤ m ≤ 2^{8k}`, `evalF m (1_S) = true`). -/
def propP : GraphProp := fun {_V} G =>
  (∀ k L : ℕ, 1 ≤ k → L % 2 = 1 → 200 * k ^ 2 + 1 ≤ L → L ≤ 200 * k ^ 2 + 52 * k + 9 →
    ¬ Embeds (cycleGraph L) G) ∧
  (∀ (k m : ℕ) (S : Finset (Fin m)),
    1 ≤ k → 4 ≤ m → m ≤ 2 ^ (8 * k) →
    evalF m (fun i => decide (i ∈ S)) = true →
    ¬ Embeds (forbCompGraph k m S) G)

/-- `propP` is a genuine hereditary graph property (closed under isomorphism, vertex deletion,
and edge deletion). -/
theorem propP_isHereditary : IsHereditary propP := by
  refine isHereditary_of_embeds_closed fun H G hemb ⟨hP1, hP2⟩ => ?_
  exact ⟨fun k L hk hodd hlo hhi h => hP1 k L hk hodd hlo hhi (h.trans hemb),
         fun k m S hk hm1 hm2 hF h => hP2 k m S hk hm1 hm2 hF (h.trans hemb)⟩

/-- Component index type for base graph `G_{k, m, L} = I_{k, m} ⊔ (⨆_{u : Fin m} T^{(k)}_u) ⊔ P_L`. -/
inductive BaseComp (m : ℕ) : Type
  | ind
  | var (u : Fin m)
  | odd
  deriving DecidableEq

instance (m : ℕ) : Fintype (BaseComp m) :=
  Fintype.ofEquiv (Unit ⊕ Fin m ⊕ Unit)
    { toFun := fun | .inl () => .ind | .inr (.inl u) => .var u | .inr (.inr ()) => .odd
      invFun := fun | .ind => .inl () | .var u => .inr (.inl u) | .odd => .inr (.inr ())
      left_inv := fun x => by rcases x with ⟨⟩ | _ | ⟨⟩ <;> rfl
      right_inv := fun x => by cases x <;> rfl }

abbrev BaseCompV (k m L : ℕ) : BaseComp m → Type
  | .ind => GadgetV (18 * k + 2) k
  | .var _ => GadgetV (18 * k) k
  | .odd => Fin L

instance (k m L : ℕ) (c : BaseComp m) : Fintype (BaseCompV k m L c) := by
  cases c <;> dsimp [BaseCompV] <;> infer_instance

def baseCompGraph (k m L : ℕ) : ∀ c : BaseComp m, SimpleGraph (BaseCompV k m L c)
  | .ind => uniGadget (18 * k + 2) k (m - 1)
  | .var u => uniGadget (18 * k) k u.val
  | .odd => cycleGraph L

/-- The raw base graph `G_{k, m, L}` on `Σ c : BaseComp m, BaseCompV k m L c`. -/
def baseGraph (k m L : ℕ) : SimpleGraph (Σ c : BaseComp m, BaseCompV k m L c) :=
  SigmaGraph (baseCompGraph k m L)

lemma card_baseGraph (k m L : ℕ) :
    Fintype.card (Σ c : BaseComp m, BaseCompV k m L c) = (26 * k + 7) + m * (26 * k + 5) + L := by
  rw [Fintype.card_sigma]
  have hsum : (∑ c : BaseComp m, Fintype.card (BaseCompV k m L c)) =
      Fintype.card (BaseCompV k m L .ind) +
      (∑ u : Fin m, Fintype.card (BaseCompV k m L (.var u))) +
      Fintype.card (BaseCompV k m L .odd) := by
    have heq : (Finset.univ : Finset (BaseComp m)) =
        insert .ind (insert .odd (Finset.univ.image BaseComp.var)) := by
      ext c; cases c <;> simp
    rw [heq, Finset.sum_insert (by simp), Finset.sum_insert (by simp),
        Finset.sum_image (fun _ _ _ _ h => by cases h; rfl)]
    ring
  rw [hsum]
  simp only [BaseCompV, card_gadgetV, Fintype.card_fin, Finset.sum_const, Finset.card_univ,
    smul_eq_mul]
  ring

/-- **Lemma 3 (`COUNTEREXAMPLE.md` §4):** Exact characterization of `(baseGraph k m L)[S] ∈ propP`. -/
lemma lemma3_baseGraph_iff {k m L : ℕ}
    (hk : 1 ≤ k) (hm1 : 4 ≤ m) (hm2 : m ≤ 2 ^ (8 * k))
    (hLodd : L % 2 = 1) (hLlo : 200 * k ^ 2 + 1 ≤ L) (hLhi : L ≤ 200 * k ^ 2 + 52 * k + 9)
    (S : Set (Σ c : BaseComp m, BaseCompV k m L c)) :
    ¬ propP ((baseGraph k m L).induce S) ↔
      (∀ x : Fin L, (⟨.odd, x⟩ : Σ c, BaseCompV k m L c) ∈ S) ∨
      ((∀ x : GadgetV (18 * k + 2) k, (⟨.ind, x⟩ : Σ c, BaseCompV k m L c) ∈ S) ∧
       evalF m (fun u => decide (∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : Σ c, BaseCompV k m L c) ∈ S)) = true) := by
  have hL3 : 3 ≤ L := by nlinarith
  -- Helper: embedding a connected component into `(baseGraph k m L).induce S` lands inside `S`
  have lift_emb : ∀ {U : Type} {H : SimpleGraph U} (hconn : H.Connected),
      Embeds H ((baseGraph k m L).induce S) →
      ∃ c : BaseComp m, ∃ g : U ↪ BaseCompV k m L c,
        (∀ u, (⟨c, g u⟩ : Σ c, BaseCompV k m L c) ∈ S) ∧
        (∀ u₁ u₂, H.Adj u₁ u₂ → (baseCompGraph k m L c).Adj (g u₁) (g u₂)) := by
    intro U H hconn ⟨f, hf⟩
    let f' : U ↪ Σ c : BaseComp m, BaseCompV k m L c := f.trans (Function.Embedding.subtype _)
    have hf' : ∀ u₁ u₂, H.Adj u₁ u₂ → (baseGraph k m L).Adj (f' u₁) (f' u₂) := hf
    obtain ⟨c, g, hfg, hga⟩ := embeds_connected_into_sigmaGraph hconn f' hf'
    refine ⟨c, g, fun u => ?_, hga⟩
    have hmem : (f' u) ∈ S := (f u).property
    rwa [hfg u] at hmem
  constructor
  · -- `(⇒)`
    intro hnotP
    unfold propP at hnotP
    push Not at hnotP
    by_cases h1 : ∃ k' L', 1 ≤ k' ∧ L' % 2 = 1 ∧ 200 * k' ^ 2 + 1 ≤ L' ∧
        L' ≤ 200 * k' ^ 2 + 52 * k' + 9 ∧ Embeds (cycleGraph L') ((baseGraph k m L).induce S)
    · -- Forbidden odd cycle embeds
      left
      rcases h1 with ⟨k', L', hk', hodd', hlo', hhi', hemb⟩
      have hL'3 : 3 ≤ L' := by nlinarith
      obtain ⟨c, g, hgS, hga⟩ := lift_emb (cycleGraph_connected hL'3) hemb
      cases c with
      | ind =>
        exact (lemma2_oddCycle_not_embeds_uniGadget hL'3 hodd' (by omega) ⟨g, hga⟩).elim
      | var u =>
        exact (lemma2_oddCycle_not_embeds_uniGadget hL'3 hodd' (by omega) ⟨g, hga⟩).elim
      | odd =>
        have hEq : L' = L := (lemma2_oddCycle_embeds_iff hL'3 hL3).mp ⟨g, hga⟩
        subst hEq
        have hgbij : Function.Bijective g := Finite.injective_iff_bijective.mp g.injective
        intro x
        obtain ⟨u, rfl⟩ := hgbij.2 x
        exact hgS u
    · -- Forbidden composite `I_{k', m'} ⊔ ⨆_{u ∈ M} T^{(k')}_u` embeds
      right
      push Not at h1
      obtain ⟨k', m', M, hk', hm1', hm2', hFM, ⟨f, hf⟩⟩ := hnotP h1
      -- Restrict `f` to `I_{k', m'}`
      let fI : GadgetV (18 * k' + 2) k' ↪ ↥S :=
        ⟨fun x => f (.inl x), fun x₁ x₂ h => by cases f.injective h; rfl⟩
      have hfI : Embeds (uniGadget (18 * k' + 2) k' (m' - 1)) ((baseGraph k m L).induce S) :=
        ⟨fI, fun x₁ x₂ h => hf _ _ ⟨rfl, h⟩⟩
      obtain ⟨cI, gI, hgIS, hgIa⟩ := lift_emb (uniGadget_connected hk' (by omega)) hfI
      have hkmEq : k' = k ∧ m' = m ∧ ∀ x, (⟨.ind, x⟩ : Σ c, BaseCompV k m L c) ∈ S := by
        cases cI with
        | odd => exact (lemma2_uniGadget_not_embeds_oddCycle hk' (by omega) hL3 ⟨gI, hgIa⟩).elim
        | var u =>
          have ⟨hc, _, _⟩ := lemma2_uniGadget_embeds_eq hk' hk (Or.inr rfl) (Or.inl rfl)
            (by omega) (lt_of_lt_of_le u.isLt hm2) ⟨gI, hgIa⟩
          omega
        | ind =>
          have ⟨_, hkEq, hcodeEq⟩ := lemma2_uniGadget_embeds_eq hk' hk (Or.inr rfl) (Or.inr rfl)
            (by omega) (by omega) ⟨gI, hgIa⟩
          have hmEq : m' = m := by omega
          subst hkEq; subst hmEq
          have hgbij : Function.Bijective gI := Finite.injective_iff_bijective.mp gI.injective
          refine ⟨rfl, rfl, fun x => ?_⟩
          obtain ⟨y, rfl⟩ := hgbij.2 x
          exact hgIS y
      rcases hkmEq with ⟨hkEq, hmEq, hIinS⟩
      subst k'; subst m'
      refine ⟨hIinS, ?_⟩
      -- Show every `u ∈ M` has `V(T^{(k)}_u) ⊆ S`
      have hMsub : ∀ u : Fin m, u ∈ M →
          ∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : Σ c, BaseCompV k m L c) ∈ S := by
        intro u hu
        let fT : GadgetV (18 * k) k ↪ ↥S :=
          ⟨fun x => f (.inr ⟨⟨u, hu⟩, x⟩), fun x₁ x₂ h => by cases f.injective h; rfl⟩
        have hfT : Embeds (uniGadget (18 * k) k u.val) ((baseGraph k m L).induce S) :=
          ⟨fT, fun x₁ x₂ h => hf _ _ ⟨rfl, h⟩⟩
        obtain ⟨cT, gT, hgTS, hgTa⟩ := lift_emb (uniGadget_connected hk (by omega)) hfT
        cases cT with
        | odd => exact (lemma2_uniGadget_not_embeds_oddCycle hk (by omega) hL3 ⟨gT, hgTa⟩).elim
        | ind =>
          have ⟨hc, _, _⟩ := lemma2_uniGadget_embeds_eq hk hk (Or.inl rfl) (Or.inr rfl)
            (lt_of_lt_of_le u.isLt hm2) (by omega) ⟨gT, hgTa⟩
          omega
        | var u' =>
          have ⟨_, _, hcodeEq⟩ := lemma2_uniGadget_embeds_eq hk hk (Or.inl rfl) (Or.inl rfl)
            (lt_of_lt_of_le u.isLt hm2) (lt_of_lt_of_le u'.isLt hm2) ⟨gT, hgTa⟩
          have huEq : u' = u := Fin.ext hcodeEq.symm
          subst huEq
          have hgbij : Function.Bijective gT := Finite.injective_iff_bijective.mp gT.injective
          intro x
          obtain ⟨y, rfl⟩ := hgbij.2 x
          exact hgTS y
      exact evalF_mono m (fun i => decide (i ∈ M)) _
        (fun i hi => decide_eq_true (hMsub i (of_decide_eq_true hi))) hFM
  · -- `(⇐)`
    rintro (hPinS | ⟨hIinS, hFtrue⟩) hP
    · -- `P_L` embeds into `(baseGraph k m L).induce S`, contradicting `hP.1`
      refine hP.1 k L hk hLodd hLlo hLhi ?_
      refine ⟨⟨fun x => ⟨⟨.odd, x⟩, hPinS x⟩, fun x₁ x₂ h => by cases h; rfl⟩,
        fun x₁ x₂ hadj => ⟨rfl, hadj⟩⟩
    · -- `I_{k,m} ⊔ ⨆_{u ∈ M} T^{(k)}_u` embeds, contradicting `hP.2`
      let M : Finset (Fin m) := Finset.univ.filter fun u =>
        ∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : Σ c, BaseCompV k m L c) ∈ S
      have hFM : evalF m (fun i => decide (i ∈ M)) = true := by
        convert hFtrue using 2
        funext i; simp [M]
      refine hP.2 k m M hk hm1 hm2 hFM ?_
      refine ⟨⟨fun
          | .inl x => ⟨⟨.ind, x⟩, hIinS x⟩
          | .inr ⟨u, x⟩ => ⟨⟨.var u.val, x⟩, (Finset.mem_filter.mp u.property).2 x⟩, ?_⟩, ?_⟩
      · intro a b hab
        cases a <;> cases b <;> simp only [Subtype.mk.injEq] at hab
        · cases hab; rfl
        · cases hab
        · cases hab
        · rename_i a' b'
          rcases a' with ⟨u₁, x₁⟩; rcases b' with ⟨u₂, x₂⟩
          injection hab with h1 h2
          injection h1 with hu
          have hu' : u₁ = u₂ := Subtype.ext hu
          subst hu'
          cases h2
          rfl
      · intro a b hadj
        cases a <;> cases b
        · rcases hadj with ⟨_, h⟩; exact ⟨rfl, h⟩
        · rcases hadj with ⟨h, _⟩; cases h
        · rcases hadj with ⟨h, _⟩; cases h
        · rename_i a' b'
          rcases a' with ⟨u₁, x₁⟩; rcases b' with ⟨u₂, x₂⟩
          rcases hadj with ⟨hu, hx⟩
          have hu' : u₁ = u₂ := by cases hu; rfl
          subst hu'
          exact ⟨rfl, hx⟩

private lemma decide_eq_true_any {p : Prop} {d : Decidable p} (h : p) : @decide p d = true := by
  cases d with | isFalse hn => exact (hn h).elim | isTrue _ => rfl

private lemma decide_eq_false_any {p : Prop} {d : Decidable p} (h : ¬ p) : @decide p d = false := by
  cases d with | isFalse _ => rfl | isTrue hp => exact (h hp).elim

/-- **Lemma 4 (`COUNTEREXAMPLE.md` §4):** Every vertex of `baseGraph k m L` is relevant for `propP`. -/
lemma lemma4_baseGraph_relevant {k m L : ℕ}
    (hk : 1 ≤ k) (hm1 : 4 ≤ m) (hm2 : m ≤ 2 ^ (8 * k))
    (hLodd : L % 2 = 1) (hLlo : 200 * k ^ 2 + 1 ≤ L) (hLhi : L ≤ 200 * k ^ 2 + 52 * k + 9) :
    IsRelevantGraph propP (baseGraph k m L) := by
  intro ⟨c, v⟩
  cases c with
  | odd =>
    let S : Set (Σ c : BaseComp m, BaseCompV k m L c) := {p | p.1 = .odd}
    refine ⟨S, rfl, ?_⟩
    have hnotP : ¬ propP ((baseGraph k m L).induce S) :=
      (lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi S).mpr (Or.inl fun _ => rfl)
    have hPdel : propP ((baseGraph k m L).induce (S \ {⟨.odd, v⟩})) := by
      by_contra h
      rcases (lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi _).mp h with hP | ⟨hI, _⟩
      · exact (hP v).2 rfl
      · have h0 := (hI (.cyc ⟨0, by omega⟩)).1; cases h0
    exact ⟨fun h => (hnotP h).elim, fun h => (h hPdel).elim⟩
  | ind =>
    let S : Set (Σ c : BaseComp m, BaseCompV k m L c) := {p | p.1 ≠ .odd}
    refine ⟨S, by simp [S], ?_⟩
    have hnotP : ¬ propP ((baseGraph k m L).induce S) := by
      refine (lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi S).mpr (Or.inr ⟨fun _ => by simp [S], ?_⟩)
      refine (congrArg (evalF m) ?_).trans (evalF_true_all m (by omega))
      funext u; simp [S]
    have hPdel : propP ((baseGraph k m L).induce (S \ {⟨.ind, v⟩})) := by
      by_contra h
      rcases (lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi _).mp h with hP | ⟨hI, _⟩
      · have h0 := (hP ⟨0, by nlinarith⟩).1; exact h0 rfl
      · exact (hI v).2 rfl
    exact ⟨fun h => (hnotP h).elim, fun h => (h hPdel).elim⟩
  | var u =>
    obtain ⟨z, hzu, hz1, hz0⟩ := evalF_relevant m (by omega) u
    let S : Set (Σ c : BaseComp m, BaseCompV k m L c) :=
      {p | p.1 = .ind ∨ ∃ w : Fin m, p.1 = .var w ∧ z w = true}
    refine ⟨S, Or.inr ⟨u, rfl, hzu⟩, ?_⟩
    have hnotP : ¬ propP ((baseGraph k m L).induce S) := by
      refine (lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi S).mpr (Or.inr ⟨fun _ => Or.inl rfl, ?_⟩)
      refine (congrArg (evalF m) ?_).trans hz1
      funext w
      cases hzw : z w
      · simp only [decide_eq_false_iff_not, not_forall]
        refine ⟨.cyc ⟨0, by omega⟩, ?_⟩
        rintro (h | ⟨w', hw', hzw'⟩)
        · cases h
        · cases hw'; rw [hzw] at hzw'; cases hzw'
      · exact decide_eq_true_any (fun _ => Or.inr ⟨w, rfl, hzw⟩)
    have hPdel : propP ((baseGraph k m L).induce (S \ {⟨.var u, v⟩})) := by
      by_contra h
      rcases (lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi _).mp h with hP | ⟨_, hF⟩
      · rcases (hP ⟨0, by nlinarith⟩).1 with h1 | ⟨_, h2, _⟩
        · cases h1
        · cases h2
      · have hF' : evalF m (Function.update z u false) = true := by
          refine (congrArg (evalF m) ?_).symm.trans hF
          funext w
          by_cases hwu : w = u
          · subst hwu
            rw [Function.update_self]
            exact decide_eq_false_any (not_forall.mpr ⟨v, fun hv => hv.2 rfl⟩)
          · rw [Function.update_of_ne hwu]
            cases hzw : z w
            · refine decide_eq_false_any (not_forall.mpr ⟨.cyc ⟨0, by omega⟩, fun h => ?_⟩)
              rcases h.1 with h1 | ⟨w', hw', hzw'⟩
              · cases h1
              · cases hw'; rw [hzw] at hzw'; cases hzw'
            · refine decide_eq_true_any fun x => ⟨Or.inr ⟨w, rfl, hzw⟩, fun heq => ?_⟩
              have : BaseComp.var w = BaseComp.var u := congrArg Sigma.fst heq
              cases this; exact hwu rfl
        rw [hz0] at hF'
        cases hF'
    exact ⟨fun h => (hnotP h).elim, fun h => (h hPdel).elim⟩

/-! ### Decision Tree Composition for `O(log² n)` Node-Query Complexity -/

/-- Query every vertex in list `xs` sequentially: if all are in `S`, run `yesT`; else `noT`. -/
def queryAll {V : Type} : List V → NodeDT V → NodeDT V → NodeDT V
  | [], yesT, _ => yesT
  | x :: xs, yesT, noT => .query x (queryAll xs yesT noT) noT

lemma queryAll_eval {V : Type} (xs : List V) (yesT noT : NodeDT V) (S : Set V) :
    (queryAll xs yesT noT).eval S = if (∀ x ∈ xs, x ∈ S) then yesT.eval S else noT.eval S := by
  induction xs with
  | nil => simp [queryAll]
  | cons x xs ih =>
    simp only [queryAll, NodeDT.eval, List.mem_cons, forall_eq_or_imp]
    by_cases hx : x ∈ S
    · simp only [hx, ↓reduceIte, true_and]; exact ih
    · simp only [hx, ↓reduceIte, false_and]

lemma queryAll_depth {V : Type} (xs : List V) (yesT noT : NodeDT V) :
    (queryAll xs yesT noT).depth ≤ xs.length + max yesT.depth noT.depth := by
  induction xs with
  | nil => simp [queryAll]
  | cons x xs ih =>
    simp only [queryAll, NodeDT.depth, List.length_cons]
    omega

/-- Compose an outer decision tree over `U` with block tests `block u : List V`, returning `ans`
negated or directly via `onTrue`/`onFalse` continuations at the leaves. -/
def substBlock {U V : Type} (block : U → List V) (onTrue onFalse : NodeDT V) :
    NodeDT U → NodeDT V
  | .leaf true => onTrue
  | .leaf false => onFalse
  | .query u t1 t0 => queryAll (block u) (substBlock block onTrue onFalse t1)
                                          (substBlock block onTrue onFalse t0)

lemma substBlock_eval {U V : Type} (block : U → List V) (onTrue onFalse : NodeDT V)
    (dt : NodeDT U) (S : Set V) :
    (substBlock block onTrue onFalse dt).eval S =
      if dt.eval {u | ∀ x ∈ block u, x ∈ S} = true then onTrue.eval S else onFalse.eval S := by
  induction dt with
  | leaf b => cases b <;> simp [substBlock, NodeDT.eval]
  | query u t1 t0 ih1 ih0 =>
    dsimp only [substBlock]
    rw [queryAll_eval]
    by_cases hu : ∀ x ∈ block u, x ∈ S
    · rw [ite_eq_left_of_eq_true _ _ (eq_true hu)]
      have hq : (NodeDT.query u t1 t0).eval {u | ∀ x ∈ block u, x ∈ S} =
          t1.eval {u | ∀ x ∈ block u, x ∈ S} := by
        simp only [NodeDT.eval, Set.mem_ofPred_eq]
        rw [ite_eq_left_of_eq_true _ _ (eq_true hu)]
      rw [hq]; exact ih1
    · rw [ite_eq_right_of_eq_false _ _ (eq_false hu)]
      have hq : (NodeDT.query u t1 t0).eval {u | ∀ x ∈ block u, x ∈ S} =
          t0.eval {u | ∀ x ∈ block u, x ∈ S} := by
        simp only [NodeDT.eval, Set.mem_ofPred_eq]
        rw [ite_eq_right_of_eq_false _ _ (eq_false hu)]
      rw [hq]; exact ih0

lemma substBlock_depth {U V : Type} (block : U → List V) {B : ℕ}
    (hB : ∀ u, (block u).length ≤ B) (onTrue onFalse : NodeDT V) (dt : NodeDT U) :
    (substBlock block onTrue onFalse dt).depth ≤ dt.depth * B + max onTrue.depth onFalse.depth := by
  induction dt with
  | leaf b =>
    cases b
    · simp only [substBlock, NodeDT.depth, zero_mul, zero_add]; exact le_max_right _ _
    · simp only [substBlock, NodeDT.depth, zero_mul, zero_add]; exact le_max_left _ _
  | query u t1 t0 ih1 ih0 =>
    simp only [substBlock, NodeDT.depth]
    have hq := queryAll_depth (block u) (substBlock block onTrue onFalse t1)
      (substBlock block onTrue onFalse t0)
    have hbu := hB u
    have hmax : max (substBlock block onTrue onFalse t1).depth
                    (substBlock block onTrue onFalse t0).depth ≤
                max t1.depth t0.depth * B + max onTrue.depth onFalse.depth := by
      apply max_le
      · exact le_trans ih1 (Nat.add_le_add_right (Nat.mul_le_mul_right B (le_max_left ..)) _)
      · exact le_trans ih0 (Nat.add_le_add_right (Nat.mul_le_mul_right B (le_max_right ..)) _)
    calc (queryAll (block u) _ _).depth
        ≤ (block u).length + max _ _ := hq
      _ ≤ B + (max t1.depth t0.depth * B + max onTrue.depth onFalse.depth) :=
          Nat.add_le_add hbu hmax
      _ = (1 + max t1.depth t0.depth) * B + max onTrue.depth onFalse.depth := by ring

/-- Upper bound `cost(propP, baseGraph k m L) ≤ 821 * k²` (`COUNTEREXAMPLE.md` §4). -/
lemma baseGraph_cost_le {k m L : ℕ}
    (hk : 1 ≤ k) (hm1 : 4 ≤ m) (hm2 : m ≤ 2 ^ (8 * k))
    (hLodd : L % 2 = 1) (hLlo : 200 * k ^ 2 + 1 ≤ L) (hLhi : L ≤ 200 * k ^ 2 + 52 * k + 9) :
    nodeQueryCost propP (baseGraph k m L) ≤ 821 * k ^ 2 := by
  let V := Σ c : BaseComp m, BaseCompV k m L c
  let listI : List V := (Finset.univ : Finset (GadgetV (18 * k + 2) k)).toList.map fun x => ⟨.ind, x⟩
  let listP : List V := (Finset.univ : Finset (Fin L)).toList.map fun x => ⟨.odd, x⟩
  let listT : Fin m → List V := fun u =>
    (Finset.univ : Finset (GadgetV (18 * k) k)).toList.map fun x => ⟨.var u, x⟩
  have hlenI : listI.length = 26 * k + 7 := by
    simp only [listI, List.length_map, Finset.length_toList, Finset.card_univ, card_gadgetV]; omega
  have hlenP : listP.length = L := by
    simp only [listP, List.length_map, Finset.length_toList, Finset.card_univ, Fintype.card_fin]
  have hlenT : ∀ u : Fin m, (listT u).length = 26 * k + 5 := fun u => by
    simp only [listT, List.length_map, Finset.length_toList, Finset.card_univ, card_gadgetV]; omega
  -- Decision tree `dtF` for `evalF m` of depth `≤ 16k + 1`
  obtain ⟨dtF, hdtF_eval, hdtF_dep⟩ := evalF_dt m (by omega) (8 * k) hm2
  -- Check `P_L`: return `false` (`∉ P`) if all of `P_L` is in `S`, else `true` (`∈ P`)
  let dtP : NodeDT V := queryAll listP (.leaf false) (.leaf true)
  -- If `I_{k,m}` is all in `S`: run `dtF` over `T^{(k)}_u` blocks; if `f_m = 1` output `false`, else check `dtP`
  let dtMid : NodeDT V := substBlock listT (.leaf false) dtP dtF
  let dtFull : NodeDT V := queryAll listI dtMid dtP
  have hdec : DecidesProp propP (baseGraph k m L) dtFull := by
    intro S
    have hI_iff : (∀ x ∈ listI, x ∈ S) ↔ ∀ x : GadgetV (18 * k + 2) k, (⟨.ind, x⟩ : V) ∈ S := by
      constructor
      · intro h x; exact h _ (List.mem_map.mpr ⟨x, Finset.mem_toList.mpr (Finset.mem_univ x), rfl⟩)
      · rintro h _ hx; rcases List.mem_map.mp hx with ⟨x, _, rfl⟩; exact h x
    have hP_iff : (∀ x ∈ listP, x ∈ S) ↔ ∀ x : Fin L, (⟨.odd, x⟩ : V) ∈ S := by
      constructor
      · intro h x; exact h _ (List.mem_map.mpr ⟨x, Finset.mem_toList.mpr (Finset.mem_univ x), rfl⟩)
      · rintro h _ hx; rcases List.mem_map.mp hx with ⟨x, _, rfl⟩; exact h x
    have hT_iff : ∀ u, (∀ x ∈ listT u, x ∈ S) ↔ ∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : V) ∈ S := by
      intro u
      constructor
      · intro h x; exact h _ (List.mem_map.mpr ⟨x, Finset.mem_toList.mpr (Finset.mem_univ x), rfl⟩)
      · rintro h _ hx; rcases List.mem_map.mp hx with ⟨x, _, rfl⟩; exact h x
    have hdtP_eval : dtP.eval S = true ↔ ¬ ∀ x : Fin L, (⟨.odd, x⟩ : V) ∈ S := by
      dsimp only [dtP]
      rw [queryAll_eval]
      by_cases h : ∀ x : Fin L, (⟨.odd, x⟩ : V) ∈ S
      · have hl : ∀ x ∈ listP, x ∈ S := hP_iff.mpr h
        rw [ite_eq_left_of_eq_true _ _ (eq_true hl)]
        simp [h, NodeDT.eval]
      · have hl : ¬ ∀ x ∈ listP, x ∈ S := fun h' => h (hP_iff.mp h')
        rw [ite_eq_right_of_eq_false _ _ (eq_false hl)]
        simp [h, NodeDT.eval]
    have hdtF_S : dtF.eval {u | ∀ x ∈ listT u, x ∈ S} =
        evalF m (fun u => decide (∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : V) ∈ S)) := by
      have hset : ({u : Fin m | ∀ x ∈ listT u, x ∈ S}) =
          {u : Fin m | decide (∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : V) ∈ S) = true} := by
        ext u; simp [hT_iff u]
      rw [hset]
      exact hdtF_eval _
    have hiff := lemma3_baseGraph_iff hk hm1 hm2 hLodd hLlo hLhi S
    dsimp only [dtFull]
    rw [queryAll_eval]
    by_cases hI : ∀ x : GadgetV (18 * k + 2) k, (⟨.ind, x⟩ : V) ∈ S
    · have hlI : ∀ x ∈ listI, x ∈ S := hI_iff.mpr hI
      rw [ite_eq_left_of_eq_true _ _ (eq_true hlI)]
      dsimp only [dtMid]
      rw [substBlock_eval, hdtF_S]
      by_cases hF : evalF m (fun u => decide (∀ x : GadgetV (18 * k) k, (⟨.var u, x⟩ : V) ∈ S)) = true
      · rw [ite_eq_left_of_eq_true _ _ (eq_true hF)]
        simp only [NodeDT.eval, Bool.false_eq_true, false_iff]
        exact hiff.mpr (Or.inr ⟨hI, hF⟩)
      · rw [ite_eq_right_of_eq_false _ _ (eq_false hF), hdtP_eval]
        constructor
        · intro hnoP; by_contra hnotP
          rcases hiff.mp hnotP with hP | ⟨_, hF'⟩
          · exact hnoP hP
          · exact hF hF'
        · intro hP hPinS; exact hiff.mpr (Or.inl hPinS) hP
    · have hlI : ¬ ∀ x ∈ listI, x ∈ S := fun h' => hI (hI_iff.mp h')
      rw [ite_eq_right_of_eq_false _ _ (eq_false hlI), hdtP_eval]
      constructor
      · intro hnoP; by_contra hnotP
        rcases hiff.mp hnotP with hP | ⟨hI', _⟩
        · exact hnoP hP
        · exact hI hI'
      · intro hP hPinS; exact hiff.mpr (Or.inl hPinS) hP
  have hdep_P : dtP.depth ≤ L := by
    have := queryAll_depth listP (.leaf false) (.leaf true)
    simp only [hlenP, NodeDT.depth, max_self, add_zero] at this
    exact this
  have hdep_Mid : dtMid.depth ≤ (16 * k + 1) * (26 * k + 5) + L := by
    have h1 := substBlock_depth listT (B := 26 * k + 5) (fun u => le_of_eq (hlenT u))
      (.leaf false) dtP dtF
    simp only [NodeDT.depth, zero_max] at h1
    have h2 : dtF.depth * (26 * k + 5) ≤ (16 * k + 1) * (26 * k + 5) :=
      Nat.mul_le_mul_right _ (by omega)
    dsimp only [dtMid]
    omega
  have hdep_Full : dtFull.depth ≤ 821 * k ^ 2 := by
    have h1 := queryAll_depth listI dtMid dtP
    rw [hlenI] at h1
    have hmax : max dtMid.depth dtP.depth ≤ (16 * k + 1) * (26 * k + 5) + L :=
      max_le hdep_Mid (by omega)
    have hsum : (26 * k + 7) + ((16 * k + 1) * (26 * k + 5) + L) ≤ 821 * k ^ 2 := by
      have hk2 : k ≤ k ^ 2 := by nlinarith
      have h1_le : 1 ≤ k ^ 2 := by nlinarith
      nlinarith
    exact le_trans h1 (le_trans (Nat.add_le_add_left hmax _) hsum)
  exact le_trans (nodeQueryCost_le hdec) hdep_Full

/-- Transport relevance and node-query cost across a graph isomorphism `G ≃g G'`. -/
lemma transport_relevant_and_cost {U V : Type} [Fintype U] [Fintype V]
    {G : SimpleGraph U} {G' : SimpleGraph V} (e : G ≃g G')
    (hrel : IsRelevantGraph propP G) :
    IsRelevantGraph propP G' ∧ nodeQueryCost propP G' ≤ nodeQueryCost propP G := by
  have hiso_ind : ∀ S : Set V, Nonempty ((G.induce (e ⁻¹' S)) ≃g (G'.induce S)) := fun S =>
    ⟨{ toFun := fun ⟨u, hu⟩ => ⟨e u, hu⟩
       invFun := fun ⟨v, hv⟩ => ⟨e.symm v, by simpa using hv⟩
       left_inv := fun ⟨u, _⟩ => Subtype.ext (e.symm_apply_apply u)
       right_inv := fun ⟨v, _⟩ => Subtype.ext (e.apply_symm_apply v)
       map_rel_iff' := fun {a b} => e.map_rel_iff }⟩
  have hP_ind : ∀ S : Set V, propP (G.induce (e ⁻¹' S)) ↔ propP (G'.induce S) :=
    fun S => propP_isHereditary.1 _ _ (hiso_ind S)
  constructor
  · intro v
    obtain ⟨S, hmem, hiff⟩ := hrel (e.symm v)
    let S' : Set V := e.symm ⁻¹' S
    refine ⟨S', hmem, ?_⟩
    have hpre : e ⁻¹' S' = S := by ext u; simp [S']
    have hpredel : e ⁻¹' (S' \ {v}) = S \ {e.symm v} := by
      ext u; simp only [Set.mem_preimage, Set.mem_sdiff, Set.mem_singleton_iff, S',
        e.symm_apply_apply]
      constructor
      · rintro ⟨h1, h2⟩; exact ⟨h1, fun h => h2 (by rw [h, e.apply_symm_apply])⟩
      · rintro ⟨h1, h2⟩; exact ⟨h1, fun h => h2 (by rw [← h, e.symm_apply_apply])⟩
    have h1 := hP_ind S'
    have h2 := hP_ind (S' \ {v})
    rw [hpre] at h1
    rw [hpredel] at h2
    exact h1.symm.trans (hiff.trans (not_congr h2))
  · -- Transport any deciding decision tree for `G` along `e`
    refine le_csInf ?_ ?_
    · -- Nonempty: full binary tree over `Fintype.card U` decides any property
      let allU : List U := (Finset.univ : Finset U).toList
      have hex_dt : ∃ dt : NodeDT U, DecidesProp propP G dt := by
        -- Build brute-force tree querying all vertices of `U`
        suffices h : ∀ (rem : List U) (acc : Set U),
            ∃ dt : NodeDT U, ∀ S : Set U,
              (∀ u ∉ rem, u ∈ S ↔ u ∈ acc) → (dt.eval S = true ↔ propP (G.induce S)) by
          obtain ⟨dt, hdt⟩ := h allU ∅
          exact ⟨dt, fun S => hdt S (fun u hu => (hu (by simp [allU])).elim)⟩
        intro rem
        induction rem with
        | nil =>
          intro acc
          refine ⟨.leaf (decide (propP (G.induce acc))), fun S hS => ?_⟩
          have hEq : S = acc := Set.ext fun u => hS u (by simp)
          subst hEq; simp [NodeDT.eval]
        | cons u us ih =>
          intro acc
          obtain ⟨t1, ht1⟩ := ih (insert u acc)
          obtain ⟨t0, ht0⟩ := ih (acc \ {u})
          refine ⟨.query u t1 t0, fun S hS => ?_⟩
          simp only [NodeDT.eval]
          by_cases hu : u ∈ S
          · simp only [hu, ↓reduceIte]
            apply ht1 S
            intro x hx
            by_cases hxu : x = u
            · subst hxu; simp [hu]
            · simp only [Set.mem_insert_iff, hxu, false_or]
              exact hS x (by simp [hxu, hx])
          · simp only [hu, ↓reduceIte]
            apply ht0 S
            intro x hx
            by_cases hxu : x = u
            · subst hxu; simp [hu]
            · simp only [Set.mem_sdiff, Set.mem_singleton_iff, hxu, not_false_eq_true, and_true]
              exact hS x (by simp [hxu, hx])
      obtain ⟨dt, hdt⟩ := hex_dt
      exact ⟨dt.depth, dt, hdt, le_rfl⟩
    · rintro d ⟨dt, hdec, hdep⟩
      have hdec' : DecidesProp propP G' (dt.map e) := fun S => by
        rw [NodeDT.eval_map]
        exact (hdec (e ⁻¹' S)).trans (hP_ind S)
      calc nodeQueryCost propP G'
          ≤ (dt.map e).depth := nodeQueryCost_le hdec'
        _ = dt.depth := NodeDT.depth_map e dt
        _ ≤ d := hdep

/-- **Main Theorem (`COUNTEREXAMPLE.md` §4):**
For every integer `n ≥ 481`, there exists an `n`-vertex simple graph `G` all of whose vertices
are relevant for the hereditary property `propP`, with
`9 * nodeQueryCost propP G ≤ 821 * (Nat.log 2 n)²` (so `min-cost_n(P) ≤ 92 (log₂ n)²`). -/
theorem main_theorem_log_sq (n : ℕ) (hn : 481 ≤ n) :
    ∃ G : SimpleGraph (Fin n),
      IsRelevantGraph propP G ∧
      9 * nodeQueryCost propP G ≤ 821 * (Nat.log 2 n) ^ 2 := by
  obtain ⟨k, m, L, hk, hk_le, _, hm1, hm2, hLodd, hLlo, hLhi, hcard_sum⟩ := param_decomp n hn
  let V := Σ c : BaseComp m, BaseCompV k m L c
  have hVcard : Fintype.card V = n := by rw [card_baseGraph, hcard_sum]
  let eqV : V ≃ Fin n := Fintype.equivFinOfCardEq hVcard
  let G : SimpleGraph (Fin n) := SimpleGraph.comap eqV.symm (baseGraph k m L)
  let iso : baseGraph k m L ≃g G :=
    { toEquiv := eqV
      map_rel_iff' := by intro a b; simp [G] }
  have hrel0 := lemma4_baseGraph_relevant hk hm1 hm2 hLodd hLlo hLhi
  have hcost0 := baseGraph_cost_le hk hm1 hm2 hLodd hLlo hLhi
  obtain ⟨hrel, hcost_le⟩ := transport_relevant_and_cost iso hrel0
  have hpow_le_n : 2 ^ (3 * k) ≤ n := by
    have : 2 ^ (3 * k) ≤ Nmin k := by
      unfold Nmin
      have hpos : 1 ≤ 26 * k + 5 := by omega
      exact le_trans (Nat.le_mul_of_pos_left _ hpos) (Nat.le_add_left _ _)
    exact le_trans this hk_le
  have h3k_le_log : 3 * k ≤ Nat.log 2 n := Nat.le_log_of_pow_le (by omega) hpow_le_n
  refine ⟨G, hrel, ?_⟩
  have hsq : 9 * k ^ 2 ≤ (Nat.log 2 n) ^ 2 := by
    have : (3 * k) ^ 2 ≤ (Nat.log 2 n) ^ 2 := Nat.pow_le_pow_left h3k_le_log 2
    linarith
  calc 9 * nodeQueryCost propP G
      ≤ 9 * nodeQueryCost propP (baseGraph k m L) := Nat.mul_le_mul_left 9 hcost_le
    _ ≤ 9 * (821 * k ^ 2) := Nat.mul_le_mul_left 9 hcost0
    _ = 821 * (9 * k ^ 2) := by ring
    _ ≤ 821 * (Nat.log 2 n) ^ 2 := Nat.mul_le_mul_left 821 hsq

/-- **Refutation of Question 1 (`arXiv:1510.08267v1` `question:exponential`):**
There is a hereditary graph property `propP` such that for every integer `K ≥ 1`, every constant
factor `C ≥ 1`, and every threshold `N₀`, there exists `n ≥ N₀` and a relevant `n`-vertex graph
`G` with `C * (nodeQueryCost propP G)^K < n` (i.e., `min-cost_n(P) = o(n^{1/K})`, refuting
`min-cost(P) = Ω(n^{1/K})` for all `K > 0`). -/
theorem refutation_question1 :
    IsHereditary propP ∧
    ∀ (K C N₀ : ℕ), 1 ≤ K → 1 ≤ C →
      ∃ n ≥ N₀, ∃ G : SimpleGraph (Fin n),
        IsRelevantGraph propP G ∧
        C * (nodeQueryCost propP G) ^ K < n := by
  refine ⟨propP_isHereditary, fun K C N₀ hK hC => ?_⟩
  -- Pick `k` large enough that `Nmin k ≥ N₀` and `C * (821 * k²)^K < 2^{3k}`
  let B : ℕ := C * 821 ^ K
  have hB_pos : 1 ≤ B := Nat.mul_pos hC (Nat.one_le_pow K 821 (by omega))
  let t : ℕ := max (max N₀ 1) (max B (2 * K + 2))
  let k : ℕ := (2 * K + 1) * t
  have hk_pos : 1 ≤ k := by
    have ht1 : 1 ≤ t := le_trans (le_max_right N₀ 1) (le_max_left ..)
    dsimp only [k]; nlinarith
  let n : ℕ := Nmin k
  have hn_481 : 481 ≤ n := by
    have : Nmin 1 ≤ Nmin k := Nmin_mono hk_pos
    rwa [Nmin_one] at this
  have hn_N0 : N₀ ≤ n := by
    have htN : N₀ ≤ t := le_trans (le_max_left N₀ 1) (le_max_left ..)
    have hkn : N₀ ≤ k := by dsimp only [k]; nlinarith
    have : k ≤ Nmin k := by unfold Nmin; omega
    exact le_trans hkn this
  -- Use `(k, m, L)` decomposition of `n = Nmin k`, giving cost `≤ 821 * k²`
  obtain ⟨k', m, L, hk', hk'_le, hk'_gt, hm1, hm2, hLodd, hLlo, hLhi, hcard_sum⟩ :=
    param_decomp n hn_481
  have hk'eq : k' = k := by
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
    · have := Nmin_mono (show k' + 1 ≤ k by omega)
      omega
    · have := Nmin_mono (show k + 1 ≤ k' by omega)
      have := Nmin_strict_mono k
      omega
  subst hk'eq
  let V := Σ c : BaseComp m, BaseCompV k m L c
  have hVcard : Fintype.card V = n := by rw [card_baseGraph, hcard_sum]
  let eqV : V ≃ Fin n := Fintype.equivFinOfCardEq hVcard
  let G : SimpleGraph (Fin n) := SimpleGraph.comap eqV.symm (baseGraph k m L)
  let iso : baseGraph k m L ≃g G := { toEquiv := eqV, map_rel_iff' := fun {a b} => by simp [G] }
  obtain ⟨hrel, hcost_le⟩ := transport_relevant_and_cost iso
    (lemma4_baseGraph_relevant hk' hm1 hm2 hLodd hLlo hLhi)
  have hcost_bd : nodeQueryCost propP G ≤ 821 * k ^ 2 :=
    le_trans hcost_le (baseGraph_cost_le hk' hm1 hm2 hLodd hLlo hLhi)
  -- Pure-integer bound `C * (821 * k²)^K < 2^{3k} < Nmin k = n`
  have h2t : t < 2 ^ t := lt_two_pow t
  have hB_lt : B < 2 ^ (3 * t) := by
    have hBt : B ≤ t := le_trans (le_max_left ..) (le_max_right ..)
    have hpow : 2 ^ t ≤ 2 ^ (3 * t) := Nat.pow_le_pow_right (by omega) (by omega)
    exact lt_of_le_of_lt hBt (lt_of_lt_of_le h2t hpow)
  have hk_lt : k < 2 ^ (3 * t) := by
    have h2K : 2 * K + 1 < 2 ^ t := by
      have : 2 * K + 2 ≤ t := le_trans (le_max_right ..) (le_max_right ..)
      omega
    calc k = (2 * K + 1) * t := rfl
      _ < 2 ^ t * 2 ^ t := Nat.mul_lt_mul_of_lt_of_lt h2K h2t
      _ = 2 ^ (2 * t) := by rw [← pow_add, two_mul]
      _ ≤ 2 ^ (3 * t) := Nat.pow_le_pow_right (by omega) (by omega)
  have hLHS_lt : C * (821 * k ^ 2) ^ K < 2 ^ (3 * k) := by
    have hpowk : k ^ (2 * K) < (2 ^ (3 * t)) ^ (2 * K) :=
      Nat.pow_lt_pow_left hk_lt (by omega)
    calc C * (821 * k ^ 2) ^ K
        = B * k ^ (2 * K) := by
            dsimp only [B]; rw [mul_pow, ← pow_mul]; ring
      _ < 2 ^ (3 * t) * (2 ^ (3 * t)) ^ (2 * K) :=
          Nat.mul_lt_mul_of_lt_of_lt hB_lt hpowk
      _ = 2 ^ (3 * t + 3 * t * (2 * K)) := by rw [← pow_mul, ← pow_add]
      _ = 2 ^ (3 * k) := by congr 1; dsimp only [k]; ring
  have h2_3k_lt_n : 2 ^ (3 * k) < n := by
    dsimp only [n]; unfold Nmin
    have hpos : 1 ≤ 26 * k + 5 := by omega
    have hmul : 2 ^ (3 * k) ≤ (26 * k + 5) * 2 ^ (3 * k) := Nat.le_mul_of_pos_left _ hpos
    nlinarith
  refine ⟨n, hn_N0, G, hrel, ?_⟩
  have hcostK : C * (nodeQueryCost propP G) ^ K ≤ C * (821 * k ^ 2) ^ K :=
    Nat.mul_le_mul_left C (Nat.pow_le_pow_left hcost_bd K)
  exact lt_of_le_of_lt hcostK (lt_trans hLHS_lt h2_3k_lt_n)

#print axioms propP_isHereditary
#print axioms evalF_relevant
#print axioms evalF_dt
#print axioms lemma2_oddCycle_not_embeds_uniGadget
#print axioms lemma2_uniGadget_not_embeds_oddCycle
#print axioms lemma2_oddCycle_embeds_iff
#print axioms lemma2_uniGadget_embeds_eq
#print axioms lemma3_baseGraph_iff
#print axioms lemma4_baseGraph_relevant
#print axioms main_theorem_log_sq
#print axioms refutation_question1

end OpenMath.Balaji2015NodeQueryHereditary
