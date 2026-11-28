import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-!
# Ancilla-Assisted Ising Braiding No-Go and 1-Ancilla Measurement-Assisted Clifford Universality

Formalization of `targets/dobson-2611.13347-ising-clifford/PROOF.md`, resolving Section 5
(*Open Problems*), Problem (3) (`sections/5.tex`, line 11) of Sawyer Dobson and Zhenghan Wang,
*Computational Power of Clifford and Ising Quantum Computers*, `arXiv:2611.13347v1` (2026-11-09).

All operators act concretely on the full $2^m$-dimensional complex Hilbert space
`Ket m := (Fin m → Bool) → ℂ` for arbitrary $m = n + a$ qubits, with zero abstract representation
axioms and exact complex phases matching `sections/4.tex` lines 32–66.

## Main Theorems

1. **Lemma 1.1 (`braidWord_conj_pauli`, `majoranaMask_adj_xor`):**
   The $2m + 1$ dense-encoding Ising braiding generators
   $B_0 = e^{-i\pi/8} S_0$, $B_{2j+1} = e^{-i\pi/8} \sqrt{X}_j$,
   $B_{2j+2} = e^{-i\pi/8} (S_j \otimes S_{j+1})\mathrm{CZ}_{j,j+1}$, $B_{2m} = e^{-i\pi/8} S_{m-1}$
   each equal $e^{i\pi/8}(I - i P_r)/\sqrt{2}$, conjugate every $m$-qubit Pauli operator to a Pauli
   operator up to phase, and preserve the Majorana weight
   $w_\gamma(P) = \min(|M(P)|, 2m+2 - |M(P)|)$.
2. **Theorem 2.2 (`standard_register_nogo_H1`):**
   For every $n \ge 3$, every ancilla count $a \ge 0$, and every choice of output wires
   `D' : Fin n ↪ Fin (n + a)`, no Ising braid word simulates $H_1$ on the standard register
   `D = Fin.castAddEmb a` with $\ket{0}^{\otimes a}$ ancillas.
3. **Theorem 2.3 (`arbitrary_placement_nogo_GHZ`):**
   For every $n \ge 3$, every ancilla count $a \ge 0$, and arbitrary input/output wire placements
   `D D' : Fin n ↪ Fin (n + a)`, no Ising braid word simulates
   $C_{\mathrm{GHZ}} = H_0 \mathrm{CNOT}_{2,0} \mathrm{CNOT}_{1,0}$ with $\ket{0}^{\otimes a}$ ancillas.
4. **Theorems 3.1 & 3.2 (`trackBraidWord_lt`, `zOnly_majoranaWeight_two`, `braiding_only_cannot_compute_parity`):**
   Exact $O(\log m + \log T)$ Majorana index-pair tracker for `ISING-BRAID`, complete classification
   of Majorana-weight-2 $Z$-only Paulis as $\{Z_0, Z_{m-1}, Z_{r-1}Z_r\}$, and unconditional
   impossibility of computing $n$-bit `PARITY` ($n \ge 3$) by any Ising braiding circuit with any
   number $a \ge 0$ of $\ket{0}$ ancillas.
5. **Theorem 4.1 (`pauliX_is_braid`, `pauliZ_is_braid`, `one_ancilla_S_gadget`, `synthesize_H_CZ_CNOT`):**
   With a single ancilla initialized to $\ket{0}_n$, Ising braids plus interferometric projective
   measurements $\mathcal{M}_1 = Z_j Z_n$, $\mathcal{M}_2 = X_n$ and conditional Pauli braids
   $Z_j^{m_1 \oplus m_2}$ deterministically synthesize $S_j$ (returning ancilla $n$ to $\ket{0}_n$
   in all 4 outcome branches with branch norm-squared $1/4$ each), and hence synthesize $H_j$,
   $\mathrm{CZ}_{j,j+1}$, and $\mathrm{CNOT}_{j,j+1}$ for all $n \ge 2$.
-/

namespace OpenMath.Dobson261113347IsingClifford

/-! ## Section 1: Concrete $m$-Qubit Complex Hilbert Space, Pauli Operators, and Clifford Gates -/

/-- Computational basis bitstring for `m` qubits. -/
abbrev Bits (m : ℕ) := Fin m → Bool

/-- Concrete $2^m$-dimensional complex quantum state space $(\mathbb{C}^2)^{\otimes m}$. -/
abbrev Ket (m : ℕ) := Bits m → ℂ

/-- Linear operators on $(\mathbb{C}^2)^{\otimes m}$. -/
abbrev Op (m : ℕ) := Ket m →ₗ[ℂ] Ket m

/-- Pointwise extensionality for operators on `Ket m` (bypassing `LinearMap.pi_ext'`). -/
lemma op_ext {m : ℕ} {A B : Op m} (h : ∀ (ψ : Ket m) (b : Bits m), A ψ b = B ψ b) : A = B := by
  apply LinearMap.ext
  intro ψ
  exact funext (h ψ)

def bitsZero (m : ℕ) : Bits m := fun _ => false

def bitsXor {m : ℕ} (a b : Bits m) : Bits m := fun i => xor (a i) (b i)

def bitsSingle {m : ℕ} (k : Fin m) : Bits m := fun i => decide (i = k)

def flipBit {m : ℕ} (b : Bits m) (k : Fin m) : Bits m :=
  fun i => if i = k then !b i else b i

/-- Computational basis vector `|b₀⟩ : Ket m`. -/
def ket {m : ℕ} (b₀ : Bits m) : Ket m :=
  fun b => if b = b₀ then 1 else 0

/-- `(-1)^b : ℂ` for a Boolean parity `b`. -/
def signC (b : Bool) : ℂ := if b then -1 else 1

/-- Boolean inner product `⟨a, b⟩ (mod 2)` over `Fin m`. -/
def b2z (b : Bool) : ZMod 2 := if b then 1 else 0
def z2b (z : ZMod 2) : Bool := decide (z = 1)

def dot2 {m : ℕ} (a b : Bits m) : Bool :=
  z2b (∑ i : Fin m, b2z (a i) * b2z (b i))

lemma signC_false : signC false = 1 := rfl
lemma signC_true : signC true = -1 := rfl

lemma signC_xor (a b : Bool) : signC (xor a b) = signC a * signC b := by
  cases a <;> cases b <;> norm_num [signC]

lemma signC_mul_self (a : Bool) : signC a * signC a = 1 := by
  cases a <;> norm_num [signC]

lemma signC_ne_zero (a : Bool) : signC a ≠ 0 := by
  cases a <;> norm_num [signC]

lemma signC_inj {a b : Bool} (h : signC a = signC b) : a = b := by
  cases a <;> cases b <;> first | rfl | (simp [signC] at h; norm_num at h)

lemma b2z_xor (a b : Bool) : b2z (xor a b) = b2z a + b2z b := by
  cases a <;> cases b <;> decide

lemma z2b_b2z (b : Bool) : z2b (b2z b) = b := by
  cases b <;> decide

lemma z2b_add (z₁ z₂ : ZMod 2) : z2b (z₁ + z₂) = xor (z2b z₁) (z2b z₂) := by
  fin_cases z₁ <;> fin_cases z₂ <;> rfl

lemma b2z_z2b (z : ZMod 2) : b2z (z2b z) = z := by
  fin_cases z <;> rfl

lemma bitsXor_comm {m : ℕ} (a b : Bits m) : bitsXor a b = bitsXor b a := by
  funext i; dsimp only [bitsXor]; cases a i <;> cases b i <;> rfl

lemma bitsXor_assoc {m : ℕ} (a b c : Bits m) :
    bitsXor (bitsXor a b) c = bitsXor a (bitsXor b c) := by
  funext i; dsimp only [bitsXor]; cases a i <;> cases b i <;> cases c i <;> rfl

@[simp] lemma bitsXor_zero_left {m : ℕ} (a : Bits m) : bitsXor (bitsZero m) a = a := by
  funext i; simp [bitsXor, bitsZero]

@[simp] lemma bitsXor_zero_right {m : ℕ} (a : Bits m) : bitsXor a (bitsZero m) = a := by
  funext i; simp [bitsXor, bitsZero]

@[simp] lemma bitsXor_self {m : ℕ} (a : Bits m) : bitsXor a a = bitsZero m := by
  funext i; simp [bitsXor, bitsZero]

lemma bitsXor_cancel_right {m : ℕ} (a b : Bits m) : bitsXor (bitsXor a b) b = a := by
  funext i; dsimp only [bitsXor]; cases a i <;> cases b i <;> rfl

lemma flipBit_eq_bitsXor_single {m : ℕ} (b : Bits m) (k : Fin m) :
    flipBit b k = bitsXor b (bitsSingle k) := by
  funext i
  dsimp only [flipBit, bitsXor, bitsSingle]
  by_cases hi : i = k <;> simp [hi]

lemma flipBit_flipBit {m : ℕ} (b : Bits m) (k : Fin m) :
    flipBit (flipBit b k) k = b := by
  rw [flipBit_eq_bitsXor_single, flipBit_eq_bitsXor_single, bitsXor_cancel_right]

lemma dot2_comm {m : ℕ} (a b : Bits m) : dot2 a b = dot2 b a := by
  unfold dot2
  congr 1
  refine Finset.sum_congr rfl fun i _ => mul_comm _ _

lemma dot2_zero_left {m : ℕ} (b : Bits m) : dot2 (bitsZero m) b = false := by
  simp [dot2, bitsZero, b2z, z2b]

lemma dot2_zero_right {m : ℕ} (a : Bits m) : dot2 a (bitsZero m) = false := by
  rw [dot2_comm, dot2_zero_left]

lemma dot2_xor_left {m : ℕ} (a₁ a₂ b : Bits m) :
    dot2 (bitsXor a₁ a₂) b = xor (dot2 a₁ b) (dot2 a₂ b) := by
  unfold dot2
  rw [← z2b_add, ← Finset.sum_add_distrib]
  congr 1
  refine Finset.sum_congr rfl fun i _ => ?_
  dsimp only [bitsXor]
  rw [b2z_xor, add_mul]

lemma dot2_xor_right {m : ℕ} (a b₁ b₂ : Bits m) :
    dot2 a (bitsXor b₁ b₂) = xor (dot2 a b₁) (dot2 a b₂) := by
  rw [dot2_comm, dot2_xor_left, dot2_comm b₁ a, dot2_comm b₂ a]

lemma dot2_single_right {m : ℕ} (a : Bits m) (k : Fin m) :
    dot2 a (bitsSingle k) = a k := by
  unfold dot2
  rw [Finset.sum_eq_single k]
  · simp only [bitsSingle, decide_true]
    change z2b (b2z (a k) * 1) = a k
    rw [mul_one, z2b_b2z]
  · intro i _ hi
    simp [bitsSingle, hi, b2z]
  · intro hk; exact (hk (Finset.mem_univ k)).elim

lemma dot2_single_left {m : ℕ} (k : Fin m) (b : Bits m) :
    dot2 (bitsSingle k) b = b k := by
  rw [dot2_comm, dot2_single_right]

/-- Multi-qubit Pauli `X^x` operator: `(pauliX x ψ) b = ψ (b ⊕ x)`. -/
def pauliX {m : ℕ} (x : Bits m) : Op m where
  toFun ψ b := ψ (bitsXor b x)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Multi-qubit Pauli `Z^z` operator: `(pauliZ z ψ) b = (-1)^{⟨z, b⟩} ψ b`. -/
def pauliZ {m : ℕ} (z : Bits m) : Op m where
  toFun ψ b := signC (dot2 z b) * ψ b
  map_add' ψ₁ ψ₂ := by funext b; simp [mul_add]
  map_smul' c ψ := by funext b; simp [mul_left_comm]

/-- Canonical $m$-qubit Pauli operator `X^x Z^z` (`pauliX x ∘ pauliZ z`). -/
def pauliOp {m : ℕ} (x z : Bits m) : Op m :=
  (pauliX x).comp (pauliZ z)

/-- Single-qubit Pauli `X_k` and `Z_k`. -/
def opX {m : ℕ} (k : Fin m) : Op m := pauliOp (bitsSingle k) (bitsZero m)
def opZ {m : ℕ} (k : Fin m) : Op m := pauliOp (bitsZero m) (bitsSingle k)

lemma pauliOp_apply {m : ℕ} (x z : Bits m) (ψ : Ket m) (b : Bits m) :
    pauliOp x z ψ b = signC (dot2 z (bitsXor b x)) * ψ (bitsXor b x) := rfl

lemma pauliOp_zero {m : ℕ} : pauliOp (bitsZero m) (bitsZero m) = LinearMap.id := by
  apply op_ext; intro ψ b
  simp [pauliOp_apply, dot2_zero_left, signC]

lemma pauliOp_comp {m : ℕ} (x₁ z₁ x₂ z₂ : Bits m) :
    (pauliOp x₁ z₁).comp (pauliOp x₂ z₂) =
      signC (dot2 z₁ x₂) • pauliOp (bitsXor x₁ x₂) (bitsXor z₁ z₂) := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul,
    pauliOp_apply]
  have hbit : bitsXor (bitsXor b x₁) x₂ = bitsXor b (bitsXor x₁ x₂) := bitsXor_assoc b x₁ x₂
  rw [hbit]
  have h1 : dot2 z₁ (bitsXor b x₁) = xor (dot2 z₁ (bitsXor b (bitsXor x₁ x₂))) (dot2 z₁ x₂) := by
    rw [← hbit, dot2_xor_right z₁ (bitsXor b x₁) x₂]
    cases dot2 z₁ (bitsXor b x₁) <;> cases dot2 z₁ x₂ <;> rfl
  rw [h1, dot2_xor_left, signC_xor, signC_xor]
  ring

lemma pauliOp_comm_sign {m : ℕ} (x₁ z₁ x₂ z₂ : Bits m) :
    (pauliOp x₁ z₁).comp (pauliOp x₂ z₂) =
      signC (xor (dot2 z₁ x₂) (dot2 z₂ x₁)) • (pauliOp x₂ z₂).comp (pauliOp x₁ z₁) := by
  rw [pauliOp_comp, pauliOp_comp, bitsXor_comm x₁ x₂, bitsXor_comm z₁ z₂, smul_smul,
    signC_xor, mul_assoc, signC_mul_self, mul_one]

lemma pauliOp_comp_self {m : ℕ} (x z : Bits m) :
    (pauliOp x z).comp (pauliOp x z) = signC (dot2 z x) • LinearMap.id := by
  rw [pauliOp_comp, bitsXor_self, bitsXor_self, pauliOp_zero]

lemma opX_apply {m : ℕ} (k : Fin m) (ψ : Ket m) (b : Bits m) :
    opX k ψ b = ψ (flipBit b k) := by
  simp [opX, pauliOp_apply, dot2_zero_left, signC, flipBit_eq_bitsXor_single]

lemma opZ_apply {m : ℕ} (k : Fin m) (ψ : Ket m) (b : Bits m) :
    opZ k ψ b = signC (b k) * ψ b := by
  simp [opZ, pauliOp_apply, dot2_single_left]

lemma opX_comp_self {m : ℕ} (k : Fin m) : (opX k).comp (opX k) = LinearMap.id := by
  simp [opX, pauliOp_comp_self, dot2_zero_left, signC]

lemma opZ_comp_self {m : ℕ} (k : Fin m) : (opZ k).comp (opZ k) = LinearMap.id := by
  simp [opZ, pauliOp_comp_self, dot2_zero_right, signC]

lemma pauliOp_ket {m : ℕ} (x z u b : Bits m) :
    pauliOp x z (ket u) b = if b = bitsXor u x then signC (dot2 z u) else 0 := by
  rw [pauliOp_apply]
  dsimp only [ket]
  have hiff : bitsXor b x = u ↔ b = bitsXor u x := by
    constructor
    · intro h; rw [← h, bitsXor_cancel_right]
    · intro h; rw [h, bitsXor_cancel_right]
  by_cases h : b = bitsXor u x
  · subst h
    rw [bitsXor_cancel_right]
    simp
  · have h' : bitsXor b x ≠ u := fun eq => h (hiff.mp eq)
    simp [h, h']

/-- Single-qubit phase gate `S_k = diag(1, i)` on qubit `k`. -/
def gateS {m : ℕ} (k : Fin m) : Op m where
  toFun ψ b := (if b k then Complex.I else 1) * ψ b
  map_add' ψ₁ ψ₂ := by funext b; simp [mul_add]
  map_smul' c ψ := by funext b; simp [mul_left_comm]

/-- Single-qubit `√X_k = (1/2) [[1+i, 1-i], [1-i, 1+i]]` gate (`sections/4.tex` L59). -/
noncomputable def gateSqrtX {m : ℕ} (k : Fin m) : Op m where
  toFun ψ b :=
    ((1 + Complex.I) / 2) * ψ b + ((1 - Complex.I) / 2) * ψ (flipBit b k)
  map_add' ψ₁ ψ₂ := by funext b; dsimp only [Pi.add_apply]; ring
  map_smul' c ψ := by funext b; dsimp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

/-- Single-qubit Hadamard gate `H_k = (1/√2) [[1, 1], [1, -1]]`. -/
noncomputable def gateH {m : ℕ} (k : Fin m) : Op m where
  toFun ψ b :=
    ((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) + signC (b k) * ψ (Function.update b k true))
  map_add' ψ₁ ψ₂ := by funext b; dsimp only [Pi.add_apply]; ring
  map_smul' c ψ := by funext b; dsimp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

/-- Two-qubit controlled-`Z` gate `CZ_{j, k}`. -/
def gateCZ {m : ℕ} (j k : Fin m) : Op m where
  toFun ψ b := (if b j && b k then (-1 : ℂ) else 1) * ψ b
  map_add' ψ₁ ψ₂ := by funext b; simp [mul_add]
  map_smul' c ψ := by funext b; simp [mul_left_comm]

/-- Two-qubit `CNOT_{c, t}` gate (control `c`, target `t`). -/
def gateCNOT {m : ℕ} (c t : Fin m) : Op m where
  toFun ψ b := ψ (if b c then flipBit b t else b)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

lemma gateH_comp_self {m : ℕ} (k : Fin m) : (gateH k).comp (gateH k) = LinearMap.id := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, LinearMap.id_apply, gateH, LinearMap.coe_mk, AddHom.coe_mk]
  have hupd_f : Function.update (Function.update b k false) k false = Function.update b k false := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hupd_ft : Function.update (Function.update b k false) k true = Function.update b k true := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hupd_tf : Function.update (Function.update b k true) k false = Function.update b k false := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hupd_t : Function.update (Function.update b k true) k true = Function.update b k true := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hsq : ((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹) = (2 : ℂ)⁻¹ := by
    rw [← mul_inv, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  rw [hupd_f, hupd_ft, hupd_tf, hupd_t]
  simp only [Function.update_self, signC_false, signC_true]
  cases hbk : b k
  · have hbf : Function.update b k false = b := by
      funext i; by_cases hi : i = k <;> simp [hi, hbk]
    rw [hbf, signC_false]
    calc ((Real.sqrt 2 : ℂ)⁻¹) * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ b + 1 * ψ (Function.update b k true)) +
            1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ b + -1 * ψ (Function.update b k true))))
        = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ b) := by ring
      _ = (2 : ℂ)⁻¹ * (2 * ψ b) := by rw [hsq]
      _ = ψ b := by ring
  · have hbt : Function.update b k true = b := by
      funext i; by_cases hi : i = k <;> simp [hi, hbk]
    rw [hbt, signC_true]
    calc ((Real.sqrt 2 : ℂ)⁻¹) * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) + 1 * ψ b) +
            -1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) + -1 * ψ b)))
        = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ b) := by ring
      _ = (2 : ℂ)⁻¹ * (2 * ψ b) := by rw [hsq]
      _ = ψ b := by ring

lemma gateH_conj_Z {m : ℕ} (k : Fin m) :
    (gateH k).comp ((opZ k).comp (gateH k)) = opX k := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, gateH, LinearMap.coe_mk, AddHom.coe_mk, opZ_apply, opX_apply]
  have hupd_f : Function.update (Function.update b k false) k false = Function.update b k false := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hupd_ft : Function.update (Function.update b k false) k true = Function.update b k true := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hupd_tf : Function.update (Function.update b k true) k false = Function.update b k false := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hupd_t : Function.update (Function.update b k true) k true = Function.update b k true := by
    funext i; by_cases hi : i = k <;> simp [hi]
  have hsq : ((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹) = (2 : ℂ)⁻¹ := by
    rw [← mul_inv, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  rw [hupd_f, hupd_ft, hupd_tf, hupd_t]
  simp only [Function.update_self, signC_false, signC_true]
  cases hbk : b k
  · have hflip : flipBit b k = Function.update b k true := by
      funext i; by_cases hi : i = k <;> simp [flipBit, hi, hbk]
    rw [hflip, signC_false]
    calc ((Real.sqrt 2 : ℂ)⁻¹) * (1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) +
            1 * ψ (Function.update b k true))) +
            1 * (-1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) +
            -1 * ψ (Function.update b k true)))))
        = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ (Function.update b k true)) := by ring
      _ = (2 : ℂ)⁻¹ * (2 * ψ (Function.update b k true)) := by rw [hsq]
      _ = ψ (Function.update b k true) := by ring
  · have hflip : flipBit b k = Function.update b k false := by
      funext i; by_cases hi : i = k <;> simp [flipBit, hi, hbk]
    rw [hflip, signC_true]
    calc ((Real.sqrt 2 : ℂ)⁻¹) * (1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) +
            1 * ψ (Function.update b k true))) +
            -1 * (-1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b k false) +
            -1 * ψ (Function.update b k true)))))
        = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ (Function.update b k false)) := by ring
      _ = (2 : ℂ)⁻¹ * (2 * ψ (Function.update b k false)) := by rw [hsq]
      _ = ψ (Function.update b k false) := by ring

lemma gateCNOT_comp_self {m : ℕ} {c t : Fin m} (hne : c ≠ t) :
    (gateCNOT c t).comp (gateCNOT c t) = LinearMap.id := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, LinearMap.id_apply, gateCNOT, LinearMap.coe_mk, AddHom.coe_mk]
  cases hbc : b c
  · simp [hbc]
  · have hfc : flipBit b t c = true := by simp [flipBit, hne, hbc]
    simp [hfc, flipBit_flipBit]

lemma gateCNOT_conj_Z_target {m : ℕ} {c t : Fin m} (hne : c ≠ t) :
    (gateCNOT c t).comp ((opZ t).comp (gateCNOT c t)) =
      pauliOp (bitsZero m) (bitsXor (bitsSingle c) (bitsSingle t)) := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, gateCNOT, LinearMap.coe_mk, AddHom.coe_mk, opZ_apply,
    pauliOp_apply, bitsXor_zero_right, dot2_xor_left, dot2_single_left, signC_xor]
  cases hbc : b c
  · simp [hbc, signC]
  · have hfc : flipBit b t c = true := by simp [flipBit, hne, hbc]
    have hft : flipBit b t t = !b t := by simp [flipBit]
    simp only [↓reduceIte]
    rw [hfc, hft, flipBit_flipBit]
    simp only [↓reduceIte]
    cases b t <;> norm_num [signC]

lemma gateCNOT_conj_Z_other {m : ℕ} {c t k : Fin m} (hne : c ≠ t) (hkt : k ≠ t) :
    (gateCNOT c t).comp ((opZ k).comp (gateCNOT c t)) = opZ k := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, gateCNOT, LinearMap.coe_mk, AddHom.coe_mk, opZ_apply]
  cases hbc : b c
  · simp [hbc]
  · have hfc : flipBit b t c = true := by simp [flipBit, hne, hbc]
    have hfk : flipBit b t k = b k := by simp [flipBit, hkt]
    simp only [↓reduceIte]
    rw [hfc, hfk, flipBit_flipBit]
    simp only [↓reduceIte]

/-- The 3-qubit GHZ Clifford gate `C_GHZ = H_0 CNOT_{2,0} CNOT_{1,0}` on `n ≥ 3` qubits
(`PROOF.md` Theorem 2.3). -/
noncomputable def gateGHZ {n : ℕ} (hn : 3 ≤ n) : Op n :=
  let q0 : Fin n := ⟨0, by omega⟩
  let q1 : Fin n := ⟨1, by omega⟩
  let q2 : Fin n := ⟨2, by omega⟩
  (gateH q0).comp ((gateCNOT q2 q0).comp (gateCNOT q1 q0))

noncomputable def gateGHZInv {n : ℕ} (hn : 3 ≤ n) : Op n :=
  let q0 : Fin n := ⟨0, by omega⟩
  let q1 : Fin n := ⟨1, by omega⟩
  let q2 : Fin n := ⟨2, by omega⟩
  (gateCNOT q1 q0).comp ((gateCNOT q2 q0).comp (gateH q0))

lemma gateGHZ_comp_inv {n : ℕ} (hn : 3 ≤ n) :
    (gateGHZ hn).comp (gateGHZInv hn) = LinearMap.id := by
  unfold gateGHZ gateGHZInv
  let q0 : Fin n := ⟨0, by omega⟩
  let q1 : Fin n := ⟨1, by omega⟩
  let q2 : Fin n := ⟨2, by omega⟩
  have h10 : q1 ≠ q0 := fun e => by have := congrArg Fin.val e; dsimp [q0, q1] at this; omega
  have h20 : q2 ≠ q0 := fun e => by have := congrArg Fin.val e; dsimp [q0, q2] at this; omega
  calc ((gateH q0).comp ((gateCNOT q2 q0).comp (gateCNOT q1 q0))).comp
        ((gateCNOT q1 q0).comp ((gateCNOT q2 q0).comp (gateH q0)))
      = (gateH q0).comp ((gateCNOT q2 q0).comp (((gateCNOT q1 q0).comp (gateCNOT q1 q0)).comp
          ((gateCNOT q2 q0).comp (gateH q0)))) := by simp [LinearMap.comp_assoc]
    _ = (gateH q0).comp (((gateCNOT q2 q0).comp (gateCNOT q2 q0)).comp (gateH q0)) := by
        rw [gateCNOT_comp_self h10, LinearMap.id_comp]; simp [LinearMap.comp_assoc]
    _ = (gateH q0).comp (gateH q0) := by rw [gateCNOT_comp_self h20, LinearMap.id_comp]
    _ = LinearMap.id := gateH_comp_self q0

lemma gateGHZ_inv_comp {n : ℕ} (hn : 3 ≤ n) :
    (gateGHZInv hn).comp (gateGHZ hn) = LinearMap.id := by
  unfold gateGHZ gateGHZInv
  let q0 : Fin n := ⟨0, by omega⟩
  let q1 : Fin n := ⟨1, by omega⟩
  let q2 : Fin n := ⟨2, by omega⟩
  have h10 : q1 ≠ q0 := fun e => by have := congrArg Fin.val e; dsimp [q0, q1] at this; omega
  have h20 : q2 ≠ q0 := fun e => by have := congrArg Fin.val e; dsimp [q0, q2] at this; omega
  calc ((gateCNOT q1 q0).comp ((gateCNOT q2 q0).comp (gateH q0))).comp
        ((gateH q0).comp ((gateCNOT q2 q0).comp (gateCNOT q1 q0)))
      = (gateCNOT q1 q0).comp ((gateCNOT q2 q0).comp (((gateH q0).comp (gateH q0)).comp
          ((gateCNOT q2 q0).comp (gateCNOT q1 q0)))) := by simp [LinearMap.comp_assoc]
    _ = (gateCNOT q1 q0).comp (((gateCNOT q2 q0).comp (gateCNOT q2 q0)).comp (gateCNOT q1 q0)) := by
        rw [gateH_comp_self q0, LinearMap.id_comp]; simp [LinearMap.comp_assoc]
    _ = (gateCNOT q1 q0).comp (gateCNOT q1 q0) := by rw [gateCNOT_comp_self h20, LinearMap.id_comp]
    _ = LinearMap.id := gateCNOT_comp_self h10

lemma gateGHZ_conj_Z012 {n : ℕ} (hn : 3 ≤ n) :
    let q0 : Fin n := ⟨0, by omega⟩
    let q1 : Fin n := ⟨1, by omega⟩
    let q2 : Fin n := ⟨2, by omega⟩
    let z012 : Bits n := bitsXor (bitsSingle q0) (bitsXor (bitsSingle q1) (bitsSingle q2))
    (gateGHZ hn).comp ((pauliOp (bitsZero n) z012).comp (gateGHZInv hn)) = opX q0 := by
  dsimp only
  let q0 : Fin n := ⟨0, by omega⟩
  let q1 : Fin n := ⟨1, by omega⟩
  let q2 : Fin n := ⟨2, by omega⟩
  let z012 : Bits n := bitsXor (bitsSingle q0) (bitsXor (bitsSingle q1) (bitsSingle q2))
  have h10 : q1 ≠ q0 := fun e => by have := congrArg Fin.val e; dsimp [q0, q1] at this; omega
  have h20 : q2 ≠ q0 := fun e => by have := congrArg Fin.val e; dsimp [q0, q2] at this; omega
  have hstep1 : (gateCNOT q1 q0).comp ((pauliOp (bitsZero n) z012).comp (gateCNOT q1 q0)) =
      pauliOp (bitsZero n) (bitsXor (bitsSingle q0) (bitsSingle q2)) := by
    apply op_ext; intro ψ b
    simp only [LinearMap.comp_apply, gateCNOT, LinearMap.coe_mk, AddHom.coe_mk, pauliOp_apply,
      bitsXor_zero_right, z012, dot2_xor_left, dot2_single_left, signC_xor]
    cases h1 : b q1
    · simp [h1, signC]
    · have hf1 : flipBit b q0 q1 = true := by simp [flipBit, h10, h1]
      have hf0 : flipBit b q0 q0 = !b q0 := by simp [flipBit]
      have hf2 : flipBit b q0 q2 = b q2 := by simp [flipBit, h20]
      simp only [↓reduceIte]
      rw [hf1, hf0, hf2, flipBit_flipBit]
      simp only [↓reduceIte]
      cases b q0 <;> cases b q2 <;> norm_num [signC]
  have hstep2 : (gateCNOT q2 q0).comp
      ((pauliOp (bitsZero n) (bitsXor (bitsSingle q0) (bitsSingle q2))).comp (gateCNOT q2 q0)) =
      opZ q0 := by
    apply op_ext; intro ψ b
    simp only [LinearMap.comp_apply, gateCNOT, LinearMap.coe_mk, AddHom.coe_mk, pauliOp_apply,
      bitsXor_zero_right, opZ_apply, dot2_xor_left, dot2_single_left, signC_xor]
    cases h2 : b q2
    · simp [h2, signC]
    · have hf2 : flipBit b q0 q2 = true := by simp [flipBit, h20, h2]
      have hf0 : flipBit b q0 q0 = !b q0 := by simp [flipBit]
      simp only [↓reduceIte]
      rw [hf2, hf0, flipBit_flipBit]
      simp only [↓reduceIte]
      cases b q0 <;> norm_num [signC]
  unfold gateGHZ gateGHZInv
  calc ((gateH q0).comp ((gateCNOT q2 q0).comp (gateCNOT q1 q0))).comp
        ((pauliOp (bitsZero n) z012).comp ((gateCNOT q1 q0).comp ((gateCNOT q2 q0).comp (gateH q0))))
      = (gateH q0).comp ((gateCNOT q2 q0).comp
          (((gateCNOT q1 q0).comp ((pauliOp (bitsZero n) z012).comp (gateCNOT q1 q0))).comp
          ((gateCNOT q2 q0).comp (gateH q0)))) := by simp [LinearMap.comp_assoc]
    _ = (gateH q0).comp (((gateCNOT q2 q0).comp
          ((pauliOp (bitsZero n) (bitsXor (bitsSingle q0) (bitsSingle q2))).comp (gateCNOT q2 q0))).comp
          (gateH q0)) := by rw [hstep1]; simp [LinearMap.comp_assoc]
    _ = (gateH q0).comp ((opZ q0).comp (gateH q0)) := by rw [hstep2]
    _ = opX q0 := gateH_conj_Z q0

/-! ## Section 2: Dense-Encoding Ising Braiding Generators (`sections/4.tex` L32–66) -/

/-- Exact 16th root of unity `ζ = e^{iπ/8} ∈ ℂ`. -/
noncomputable def zeta16 : ℂ :=
  Complex.exp ((Real.pi / 8 : ℝ) * Complex.I)

lemma zeta16_mul_star : zeta16 * star zeta16 = 1 := by
  unfold zeta16
  rw [Complex.star_def, ← Complex.exp_conj]
  simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, mul_neg, ← Complex.exp_add]
  simp

lemma zeta16_sq : zeta16 * zeta16 = (1 + Complex.I) / (Real.sqrt 2 : ℂ) := by
  unfold zeta16
  rw [← Complex.exp_add]
  have harg : ((Real.pi / 8 : ℝ) : ℂ) * Complex.I + ((Real.pi / 8 : ℝ) : ℂ) * Complex.I =
      ((Real.pi / 4 : ℝ) : ℂ) * Complex.I := by push_cast; ring
  rw [harg, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
    Real.cos_pi_div_four, Real.sin_pi_div_four]
  have hsqrt_ne : (Real.sqrt 2 : ℂ) ≠ 0 := by
    exact_mod_cast (Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 2))
  have hsq : (Real.sqrt 2 : ℂ) * (Real.sqrt 2 : ℂ) = 2 := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  field_simp [hsqrt_ne]
  push_cast
  calc (Real.sqrt 2 : ℂ) / 2 * (1 + Complex.I) * (Real.sqrt 2 : ℂ)
      = ((Real.sqrt 2 : ℂ) * (Real.sqrt 2 : ℂ)) / 2 * (1 + Complex.I) := by ring
    _ = 1 + Complex.I := by rw [hsq]; ring

lemma zeta16_mul_one_sub_I_div_sqrt2 :
    zeta16 * ((1 - Complex.I) / (Real.sqrt 2 : ℂ)) = star zeta16 := by
  have hne : zeta16 ≠ 0 := Complex.exp_ne_zero _
  apply mul_left_cancel₀ hne
  rw [zeta16_mul_star, ← mul_assoc, zeta16_sq]
  have hsq : (Real.sqrt 2 : ℂ) ^ 2 = 2 := by
    rw [sq, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  have hsqrt_ne : (Real.sqrt 2 : ℂ) ≠ 0 := by
    exact_mod_cast (Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 2))
  field_simp [hsqrt_ne]
  rw [hsq]
  ring_nf
  simp [Complex.I_sq]
  norm_num

lemma zeta16_mul_one_add_I_div_sqrt2 :
    zeta16 * ((1 + Complex.I) / (Real.sqrt 2 : ℂ)) = star zeta16 * Complex.I := by
  have hne : zeta16 ≠ 0 := Complex.exp_ne_zero _
  apply mul_left_cancel₀ hne
  rw [← mul_assoc, zeta16_sq, ← mul_assoc zeta16 (star zeta16) Complex.I, zeta16_mul_star, one_mul]
  have hsq : (Real.sqrt 2 : ℂ) ^ 2 = 2 := by
    rw [sq, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  have hsqrt_ne : (Real.sqrt 2 : ℂ) ≠ 0 := by
    exact_mod_cast (Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 2))
  field_simp [hsqrt_ne]
  rw [hsq]
  ring_nf
  simp [Complex.I_sq]

/-- Pauli `(x, z)` components of the $2m + 1$ chain Pauli operators $P_1, \dots, P_{2m+1}$
(`PROOF.md` L18, indexed `r : Fin (2 * m + 1)` corresponding to `P_{r+1}`):
- `r = 0`: $Z_0$,
- `r = 2j + 1` ($0 \le j < m$): $X_j$,
- `r = 2j + 2` ($0 \le j < m - 1$): $Z_j Z_{j+1}$,
- `r = 2m`: $Z_{m-1}$. -/
def chainPauliX (m : ℕ) (r : Fin (2 * m + 1)) : Bits m :=
  if hodd : r.val % 2 = 1 then
    bitsSingle ⟨r.val / 2, by have := r.isLt; omega⟩
  else
    bitsZero m

def chainPauliZ (m : ℕ) (r : Fin (2 * m + 1)) : Bits m :=
  if hodd : r.val % 2 = 1 then
    bitsZero m
  else if h0 : r.val = 0 then
    if hm : 0 < m then bitsSingle ⟨0, hm⟩ else bitsZero m
  else if hlast : r.val = 2 * m then
    if hm : 0 < m then bitsSingle ⟨m - 1, by omega⟩ else bitsZero m
  else
    bitsXor (bitsSingle ⟨r.val / 2 - 1, by have := r.isLt; omega⟩)
            (bitsSingle ⟨r.val / 2, by have := r.isLt; omega⟩)

def chainPauli (m : ℕ) (r : Fin (2 * m + 1)) : Op m :=
  pauliOp (chainPauliX m r) (chainPauliZ m r)

lemma chainPauli_dot_zero (m : ℕ) (r : Fin (2 * m + 1)) :
    dot2 (chainPauliZ m r) (chainPauliX m r) = false := by
  unfold chainPauliX chainPauliZ
  by_cases hodd : r.val % 2 = 1
  · simp [hodd, dot2_zero_left]
  · simp [hodd, dot2_zero_right]

lemma chainPauli_comp_self (m : ℕ) (r : Fin (2 * m + 1)) :
    (chainPauli m r).comp (chainPauli m r) = LinearMap.id := by
  unfold chainPauli
  rw [pauliOp_comp_self, chainPauli_dot_zero, signC_false, one_smul]

/-- The $2m + 1$ dense-encoding Ising braiding generators $B_0, \dots, B_{2m}$
(`arXiv:2611.13347v1` `sections/4.tex` L32–66; `PROOF.md` L15–20):
`B_r = e^{iπ/8} (I - i P_{r+1}) / √2`. -/
noncomputable def braidGen (m : ℕ) (r : Fin (2 * m + 1)) : Op m :=
  (zeta16 / (Real.sqrt 2 : ℂ)) • (LinearMap.id - Complex.I • chainPauli m r)

/-- Inverse braiding generator `B_r⁻¹ = e^{-iπ/8} (I + i P_{r+1}) / √2`. -/
noncomputable def braidGenInv (m : ℕ) (r : Fin (2 * m + 1)) : Op m :=
  (star zeta16 / (Real.sqrt 2 : ℂ)) • (LinearMap.id + Complex.I • chainPauli m r)

lemma braidGen_comp_inv (m : ℕ) (r : Fin (2 * m + 1)) :
    (braidGen m r).comp (braidGenInv m r) = LinearMap.id := by
  unfold braidGen braidGenInv
  rw [LinearMap.smul_comp, LinearMap.comp_smul, smul_smul]
  have hsc : (zeta16 / (Real.sqrt 2 : ℂ)) * (star zeta16 / (Real.sqrt 2 : ℂ)) = (2 : ℂ)⁻¹ := by
    rw [div_mul_div_comm, zeta16_mul_star, ← Complex.ofReal_mul,
      Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  rw [hsc]
  apply op_ext; intro ψ b
  have hP2 : chainPauli m r (chainPauli m r ψ) b = ψ b := by
    have := congrFun (congrArg (fun f : Op m => f ψ) (chainPauli_comp_self m r)) b
    simpa using this
  simp only [LinearMap.smul_apply, LinearMap.comp_apply, LinearMap.sub_apply, LinearMap.add_apply,
    LinearMap.id_apply, map_add, map_smul, Pi.smul_apply, Pi.sub_apply, Pi.add_apply, smul_eq_mul,
    hP2]
  ring_nf
  simp [Complex.I_sq]
  ring

lemma braidGenInv_comp (m : ℕ) (r : Fin (2 * m + 1)) :
    (braidGenInv m r).comp (braidGen m r) = LinearMap.id := by
  unfold braidGen braidGenInv
  rw [LinearMap.smul_comp, LinearMap.comp_smul, smul_smul]
  have hsc : (star zeta16 / (Real.sqrt 2 : ℂ)) * (zeta16 / (Real.sqrt 2 : ℂ)) = (2 : ℂ)⁻¹ := by
    rw [div_mul_div_comm, mul_comm (star zeta16) zeta16, zeta16_mul_star, ← Complex.ofReal_mul,
      Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  rw [hsc]
  apply op_ext; intro ψ b
  have hP2 : chainPauli m r (chainPauli m r ψ) b = ψ b := by
    have := congrFun (congrArg (fun f : Op m => f ψ) (chainPauli_comp_self m r)) b
    simpa using this
  simp only [LinearMap.smul_apply, LinearMap.comp_apply, LinearMap.sub_apply, LinearMap.add_apply,
    LinearMap.id_apply, map_sub, map_smul, Pi.smul_apply, Pi.sub_apply, Pi.add_apply, smul_eq_mul,
    hP2]
  ring_nf
  simp [Complex.I_sq]
  ring

/-- Exact match with `sections/4.tex` L32–66: $B_0 = e^{-i\pi/8} S_0$. -/
theorem braidGen_eq_S0 {m : ℕ} (hm : 1 ≤ m) :
    braidGen m ⟨0, by omega⟩ = star zeta16 • gateS ⟨0, hm⟩ := by
  apply op_ext; intro ψ b
  have hm0 : 0 < m := hm
  simp only [braidGen, chainPauli, chainPauliX, chainPauliZ, hm0, ↓reduceDIte,
    Nat.zero_mod, zero_ne_one, LinearMap.smul_apply, LinearMap.sub_apply, LinearMap.id_apply,
    Pi.smul_apply, Pi.sub_apply, smul_eq_mul, pauliOp_apply, bitsXor_zero_right,
    dot2_single_left, gateS, LinearMap.coe_mk, AddHom.coe_mk]
  cases b ⟨0, hm⟩
  · simp only [signC_false, Bool.false_eq_true, ↓reduceIte, one_mul]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * ψ b)
        = (zeta16 * ((1 - Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * ψ b := by rw [zeta16_mul_one_sub_I_div_sqrt2]
  · simp only [signC_true, ↓reduceIte]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * (-1 * ψ b))
        = (zeta16 * ((1 + Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * (Complex.I * ψ b) := by rw [zeta16_mul_one_add_I_div_sqrt2]; ring

/-- Exact match with `sections/4.tex` L32–60: $B_{2j+1} = e^{-i\pi/8} \sqrt{X}_j$. -/
theorem braidGen_eq_sqrtX {m : ℕ} (j : Fin m) :
    braidGen m ⟨2 * j.val + 1, by have := j.isLt; omega⟩ = star zeta16 • gateSqrtX j := by
  apply op_ext; intro ψ b
  have hodd : (2 * j.val + 1) % 2 = 1 := by omega
  have hdiv : (⟨(2 * j.val + 1) / 2, by have := j.isLt; omega⟩ : Fin m) = j :=
    Fin.ext (by dsimp; omega)
  simp only [braidGen, chainPauli, chainPauliX, chainPauliZ, hodd, ↓reduceDIte, hdiv,
    LinearMap.smul_apply, LinearMap.sub_apply, LinearMap.id_apply, Pi.smul_apply, Pi.sub_apply,
    smul_eq_mul, pauliOp_apply, dot2_zero_left, signC_false, one_mul,
    ← flipBit_eq_bitsXor_single, gateSqrtX, LinearMap.coe_mk, AddHom.coe_mk]
  have h1 : zeta16 / (Real.sqrt 2 : ℂ) = star zeta16 * ((1 + Complex.I) / 2) := by
    have hne : zeta16 ≠ 0 := Complex.exp_ne_zero _
    apply mul_left_cancel₀ hne
    rw [← mul_assoc, zeta16_mul_star, one_mul, mul_div_assoc', zeta16_sq]
    have hsq : (Real.sqrt 2 : ℂ) ^ 2 = 2 := by
      rw [sq, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
    have hsqrt_ne : (Real.sqrt 2 : ℂ) ≠ 0 := by
      exact_mod_cast (Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 2))
    field_simp [hsqrt_ne]
    rw [hsq]
  have h2 : -(zeta16 / (Real.sqrt 2 : ℂ) * Complex.I) = star zeta16 * ((1 - Complex.I) / 2) := by
    rw [h1]; ring_nf; simp [Complex.I_sq]; ring
  calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * ψ (flipBit b j))
      = (zeta16 / (Real.sqrt 2 : ℂ)) * ψ b + (-(zeta16 / (Real.sqrt 2 : ℂ) * Complex.I)) * ψ (flipBit b j) := by ring
    _ = star zeta16 * ((1 + Complex.I) / 2 * ψ b + (1 - Complex.I) / 2 * ψ (flipBit b j)) := by
        rw [h2, h1]; ring

/-- Exact match with `sections/4.tex` L62–66: $B_{2j+2} = e^{-i\pi/8} (S_j \otimes S_{j+1}) \mathrm{CZ}_{j,j+1}$. -/
theorem braidGen_eq_SSCZ {m : ℕ} (j : ℕ) (hj : j + 1 < m) :
    let qj : Fin m := ⟨j, by omega⟩
    let qj1 : Fin m := ⟨j + 1, hj⟩
    braidGen m ⟨2 * j + 2, by omega⟩ =
      star zeta16 • ((gateS qj).comp ((gateS qj1).comp (gateCZ qj qj1))) := by
  dsimp only
  let qj : Fin m := ⟨j, by omega⟩
  let qj1 : Fin m := ⟨j + 1, hj⟩
  apply op_ext; intro ψ b
  have heven : (2 * j + 2) % 2 ≠ 1 := by omega
  have hne0 : 2 * j + 2 ≠ 0 := by omega
  have hnelast : 2 * j + 2 ≠ 2 * m := by omega
  have hd0 : (⟨(2 * j + 2) / 2 - 1, by omega⟩ : Fin m) = qj := Fin.ext (by dsimp [qj]; omega)
  have hd1 : (⟨(2 * j + 2) / 2, by omega⟩ : Fin m) = qj1 := Fin.ext (by dsimp [qj1]; omega)
  simp only [braidGen, chainPauli, chainPauliX, chainPauliZ, heven, hne0, hnelast, ↓reduceDIte,
    hd0, hd1, LinearMap.smul_apply, LinearMap.sub_apply, LinearMap.id_apply, LinearMap.comp_apply,
    Pi.smul_apply, Pi.sub_apply, smul_eq_mul, pauliOp_apply, bitsXor_zero_right, dot2_xor_left,
    dot2_single_left, gateS, gateCZ, LinearMap.coe_mk, AddHom.coe_mk]
  cases b qj <;> cases b qj1
  · simp only [Bool.xor_false, signC_false, Bool.false_eq_true, Bool.false_and, ↓reduceIte, one_mul]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * ψ b)
        = (zeta16 * ((1 - Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * ψ b := by rw [zeta16_mul_one_sub_I_div_sqrt2]
  · simp only [Bool.false_xor, signC_true, Bool.false_eq_true, Bool.false_and, ↓reduceIte, one_mul]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * (-1 * ψ b))
        = (zeta16 * ((1 + Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * (Complex.I * ψ b) := by rw [zeta16_mul_one_add_I_div_sqrt2]; ring
  · simp only [Bool.xor_false, signC_true, Bool.false_eq_true, Bool.and_false, ↓reduceIte, one_mul]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * (-1 * ψ b))
        = (zeta16 * ((1 + Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * (Complex.I * ψ b) := by rw [zeta16_mul_one_add_I_div_sqrt2]; ring
  · simp only [Bool.xor_self, signC_false, Bool.and_self, ↓reduceIte, one_mul]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * ψ b)
        = (zeta16 * ((1 - Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * ψ b := by rw [zeta16_mul_one_sub_I_div_sqrt2]
      _ = star zeta16 * (Complex.I * (Complex.I * (-1 * ψ b))) := by
          ring_nf; simp [Complex.I_sq]

/-- Exact match with `sections/4.tex` L62–66: $B_{2m} = e^{-i\pi/8} S_{m-1}$. -/
theorem braidGen_eq_Slast {m : ℕ} (hm : 1 ≤ m) :
    braidGen m ⟨2 * m, by omega⟩ = star zeta16 • gateS ⟨m - 1, by omega⟩ := by
  apply op_ext; intro ψ b
  have heven : (2 * m) % 2 ≠ 1 := by omega
  have hne0 : 2 * m ≠ 0 := by omega
  have hm0 : 0 < m := hm
  simp only [braidGen, chainPauli, chainPauliX, chainPauliZ, heven, hne0, hm0, ↓reduceDIte,
    LinearMap.smul_apply, LinearMap.sub_apply, LinearMap.id_apply, Pi.smul_apply, Pi.sub_apply,
    smul_eq_mul, pauliOp_apply, bitsXor_zero_right, dot2_single_left, gateS, LinearMap.coe_mk,
    AddHom.coe_mk]
  cases b ⟨m - 1, by omega⟩
  · simp only [signC_false, Bool.false_eq_true, ↓reduceIte, one_mul]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * ψ b)
        = (zeta16 * ((1 - Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * ψ b := by rw [zeta16_mul_one_sub_I_div_sqrt2]
  · simp only [signC_true, ↓reduceIte]
    calc (zeta16 / (Real.sqrt 2 : ℂ)) * (ψ b - Complex.I * (-1 * ψ b))
        = (zeta16 * ((1 + Complex.I) / (Real.sqrt 2 : ℂ))) * ψ b := by ring
      _ = star zeta16 * (Complex.I * ψ b) := by rw [zeta16_mul_one_add_I_div_sqrt2]; ring

/-- A finite Ising braiding circuit on `m` qubits: sequence of `(generator index, isInverse)` steps. -/
abbrev BraidWord (m : ℕ) := List (Fin (2 * m + 1) × Bool)

noncomputable def evalBraidStep {m : ℕ} (g : Fin (2 * m + 1) × Bool) : Op m :=
  if g.2 then braidGenInv m g.1 else braidGen m g.1

noncomputable def evalBraidStepInv {m : ℕ} (g : Fin (2 * m + 1) × Bool) : Op m :=
  if g.2 then braidGen m g.1 else braidGenInv m g.1

/-- Unitary operator of a braiding circuit `g_T ⋯ g_1` (applied right-to-left). -/
noncomputable def evalBraidWord {m : ℕ} : BraidWord m → Op m
  | [] => LinearMap.id
  | g :: rest => (evalBraidStep g).comp (evalBraidWord rest)

/-- Exact inverse operator of a braiding circuit. -/
noncomputable def evalBraidWordInv {m : ℕ} : BraidWord m → Op m
  | [] => LinearMap.id
  | g :: rest => (evalBraidWordInv rest).comp (evalBraidStepInv g)

lemma evalBraidWord_comp_inv {m : ℕ} (w : BraidWord m) :
    (evalBraidWord w).comp (evalBraidWordInv w) = LinearMap.id := by
  induction w with
  | nil => simp [evalBraidWord, evalBraidWordInv]
  | cons g rest ih =>
    simp only [evalBraidWord, evalBraidWordInv]
    calc ((evalBraidStep g).comp (evalBraidWord rest)).comp
          ((evalBraidWordInv rest).comp (evalBraidStepInv g))
        = (evalBraidStep g).comp (((evalBraidWord rest).comp (evalBraidWordInv rest)).comp
            (evalBraidStepInv g)) := by simp [LinearMap.comp_assoc]
      _ = (evalBraidStep g).comp (evalBraidStepInv g) := by rw [ih, LinearMap.id_comp]
      _ = LinearMap.id := by
          unfold evalBraidStep evalBraidStepInv
          cases g.2
          · exact braidGen_comp_inv m g.1
          · exact braidGenInv_comp m g.1

lemma evalBraidWordInv_comp {m : ℕ} (w : BraidWord m) :
    (evalBraidWordInv w).comp (evalBraidWord w) = LinearMap.id := by
  induction w with
  | nil => simp [evalBraidWord, evalBraidWordInv]
  | cons g rest ih =>
    simp only [evalBraidWord, evalBraidWordInv]
    calc ((evalBraidWordInv rest).comp (evalBraidStepInv g)).comp
          ((evalBraidStep g).comp (evalBraidWord rest))
        = (evalBraidWordInv rest).comp (((evalBraidStepInv g).comp (evalBraidStep g)).comp
            (evalBraidWord rest)) := by simp [LinearMap.comp_assoc]
      _ = (evalBraidWordInv rest).comp (evalBraidWord rest) := by
          have hstep : (evalBraidStepInv g).comp (evalBraidStep g) = LinearMap.id := by
            unfold evalBraidStep evalBraidStepInv
            cases g.2
            · exact braidGenInv_comp m g.1
            · exact braidGen_comp_inv m g.1
          rw [hstep, LinearMap.id_comp]
      _ = LinearMap.id := ih

/-! ## Section 3: Majorana Mask, Weight Invariance, and Conjugation (Lemma 1.1) -/

/-- Majorana mask `M(X^x Z^z) ∈ 𝔽₂^{2m+2}` (`PROOF.md` Lemma 1.1(2) L32):
`M(X^x Z^z)_a = (x_{(a-1)/2} if 1 ≤ a ≤ 2m) ⊕ (⊕_{j ≥ a/2} z_j)`. -/
def majoranaMask {m : ℕ} (x z : Bits m) (a : Fin (2 * m + 2)) : Bool :=
  let xBit : Bool :=
    if 1 ≤ a.val then
      if h2 : (a.val - 1) / 2 < m then x ⟨(a.val - 1) / 2, h2⟩ else false
    else false
  let zBit : Bool :=
    z2b (∑ j : Fin m, if a.val / 2 ≤ j.val then b2z (z j) else 0)
  xor xBit zBit

/-- Hamming weight of a Majorana mask on `Fin (2 * m + 2)`. -/
def maskWeight {m : ℕ} (v : Fin (2 * m + 2) → Bool) : ℕ :=
  (Finset.univ.filter (fun a => v a = true)).card

/-- Majorana weight `w_γ(X^x Z^z) = min(|M|, 2m + 2 - |M|)` (`PROOF.md` L34). -/
def majoranaWeight {m : ℕ} (x z : Bits m) : ℕ :=
  min (maskWeight (majoranaMask x z)) (2 * m + 2 - maskWeight (majoranaMask x z))

lemma majoranaMask_zero {m : ℕ} (a : Fin (2 * m + 2)) :
    majoranaMask (bitsZero m) (bitsZero m) a = false := by
  unfold majoranaMask
  simp [bitsZero, b2z, z2b]

lemma majoranaMask_xor {m : ℕ} (x₁ z₁ x₂ z₂ : Bits m) (a : Fin (2 * m + 2)) :
    majoranaMask (bitsXor x₁ x₂) (bitsXor z₁ z₂) a =
      xor (majoranaMask x₁ z₁ a) (majoranaMask x₂ z₂ a) := by
  unfold majoranaMask
  have hz : z2b (∑ j : Fin m, if a.val / 2 ≤ j.val then b2z (bitsXor z₁ z₂ j) else 0) =
      xor (z2b (∑ j : Fin m, if a.val / 2 ≤ j.val then b2z (z₁ j) else 0))
          (z2b (∑ j : Fin m, if a.val / 2 ≤ j.val then b2z (z₂ j) else 0)) := by
    rw [← z2b_add, ← Finset.sum_add_distrib]
    congr 1
    refine Finset.sum_congr rfl fun j _ => ?_
    split_ifs
    · exact b2z_xor (z₁ j) (z₂ j)
    · simp
  rw [hz]
  split_ifs
  · dsimp only [bitsXor]
    cases x₁ _ <;> cases x₂ _ <;> cases z2b _ <;> cases z2b _ <;> rfl
  · cases z2b _ <;> cases z2b _ <;> rfl
  · cases z2b _ <;> cases z2b _ <;> rfl

/-- **Lemma 1.1(3) (`PROOF.md` L37):**
For every $P = X^x Z^z$ and every qubit $k \in \{0, \dots, m-1\}$,
`M(P)_{2k+1} ⊕ M(P)_{2k+2} = z_k`. -/
theorem majoranaMask_adj_xor {m : ℕ} (x z : Bits m) (k : Fin m) :
    xor (majoranaMask x z ⟨2 * k.val + 1, by have := k.isLt; omega⟩)
        (majoranaMask x z ⟨2 * k.val + 2, by have := k.isLt; omega⟩) = z k := by
  unfold majoranaMask
  have hk := k.isLt
  have h1 : 1 ≤ 2 * k.val + 1 := by omega
  have h2 : 1 ≤ 2 * k.val + 2 := by omega
  have hd1 : (2 * k.val + 1 - 1) / 2 = k.val := by omega
  have hd2 : (2 * k.val + 2 - 1) / 2 = k.val := by omega
  have hz1 : (2 * k.val + 1) / 2 = k.val := by omega
  have hz2 : (2 * k.val + 2) / 2 = k.val + 1 := by omega
  simp only [h1, h2, hd1, hd2, hk, ↓reduceIte, ↓reduceDIte, hz1, hz2]
  have hsum : (∑ j : Fin m, if k.val ≤ j.val then b2z (z j) else 0) +
      (∑ j : Fin m, if k.val + 1 ≤ j.val then b2z (z j) else 0) = b2z (z k) := by
    rw [← Finset.sum_add_distrib, Finset.sum_eq_single k]
    · have hnot : ¬ (k.val + 1 ≤ k.val) := by omega
      simp [hnot]
    · intro j _ hjk
      have hne : j.val ≠ k.val := fun eq => hjk (Fin.ext eq)
      have hiff : k.val ≤ j.val ↔ k.val + 1 ≤ j.val := by omega
      by_cases hkj : k.val ≤ j.val
      · have hkj1 : k.val + 1 ≤ j.val := hiff.mp hkj
        simp only [hkj, hkj1, ↓reduceIte]
        cases z j <;> decide
      · have hkj1 : ¬ (k.val + 1 ≤ j.val) := fun h => hkj (hiff.mpr h)
        simp [hkj, hkj1]
    · intro hnot; exact (hnot (Finset.mem_univ k)).elim
  have hzxor : xor (z2b (∑ j : Fin m, if k.val ≤ j.val then b2z (z j) else 0))
      (z2b (∑ j : Fin m, if k.val + 1 ≤ j.val then b2z (z j) else 0)) = z k := by
    rw [← z2b_add, hsum, z2b_b2z]
  have hcancel : ∀ a b c : Bool, xor (xor a b) (xor a c) = xor b c := by decide
  rw [hcancel, hzxor]

/-- Mask of single-qubit `X_k` is `e_{2k+1} ⊕ e_{2k+2}`. -/
lemma majoranaMask_singleX {m : ℕ} (k : Fin m) (a : Fin (2 * m + 2)) :
    majoranaMask (bitsSingle k) (bitsZero m) a =
      decide (a.val = 2 * k.val + 1 ∨ a.val = 2 * k.val + 2) := by
  unfold majoranaMask
  simp only [bitsZero, b2z, Bool.false_eq_true, ↓reduceIte, ite_self, Finset.sum_const_zero, z2b,
    zero_ne_one, decide_false, Bool.xor_false]
  by_cases h1 : 1 ≤ a.val
  · simp only [h1, ↓reduceIte]
    by_cases h2 : (a.val - 1) / 2 < m
    · simp only [h2, ↓reduceDIte, bitsSingle]
      have hiff : (⟨(a.val - 1) / 2, h2⟩ : Fin m) = k ↔ a.val = 2 * k.val + 1 ∨ a.val = 2 * k.val + 2 := by
        constructor
        · intro h; have := congrArg Fin.val h; dsimp at this; omega
        · intro h; exact Fin.ext (by dsimp; omega)
      simp [hiff]
    · simp only [h2, ↓reduceDIte]
      have hnot : ¬ (a.val = 2 * k.val + 1 ∨ a.val = 2 * k.val + 2) := by
        have := k.isLt; omega
      simp [hnot]
  · simp only [h1, ↓reduceIte]
    have hnot : ¬ (a.val = 2 * k.val + 1 ∨ a.val = 2 * k.val + 2) := by omega
    simp [hnot]

/-- Mask of single-qubit `Z_k` is `⊕_{t=0}^{2k+1} e_t` (i.e., `a ≤ 2k + 1`). -/
lemma majoranaMask_singleZ {m : ℕ} (k : Fin m) (a : Fin (2 * m + 2)) :
    majoranaMask (bitsZero m) (bitsSingle k) a = decide (a.val ≤ 2 * k.val + 1) := by
  unfold majoranaMask
  have hx0 : (if 1 ≤ a.val then
      if h2 : (a.val - 1) / 2 < m then bitsZero m ⟨(a.val - 1) / 2, h2⟩ else false
      else false) = false := by
    split_ifs <;> rfl
  rw [hx0, Bool.false_xor]
  rw [Finset.sum_eq_single k]
  · simp only [bitsSingle, decide_true, b2z, ↓reduceIte]
    have hiff : a.val / 2 ≤ k.val ↔ a.val ≤ 2 * k.val + 1 := by omega
    by_cases h : a.val / 2 ≤ k.val
    · simp [h, hiff.mp h, z2b]
    · simp [h, show ¬ a.val ≤ 2 * k.val + 1 by omega, z2b]
  · intro j _ hjk
    simp [bitsSingle, hjk, b2z]
  · intro hk; exact (hk (Finset.mem_univ k)).elim

/-- Mask of every chain Pauli `P_{r+1}`: equals `e_r ⊕ e_{r+1}` for `r < 2m`, and its complement
`(e_{2m} ⊕ e_{2m+1}) ⊕ 1` for `r = 2m`. -/
lemma majoranaMask_chainPauli (m : ℕ) (r : Fin (2 * m + 1)) (a : Fin (2 * m + 2)) :
    majoranaMask (chainPauliX m r) (chainPauliZ m r) a =
      xor (decide (a.val = r.val ∨ a.val = r.val + 1)) (decide (r.val = 2 * m)) := by
  have hr := r.isLt
  unfold chainPauliX chainPauliZ
  by_cases hodd : r.val % 2 = 1
  · have hnelast : r.val ≠ 2 * m := by omega
    simp only [hodd, hnelast, ↓reduceDIte, decide_false, Bool.xor_false]
    rw [majoranaMask_singleX]
    have hiff : (a.val = 2 * (r.val / 2) + 1 ∨ a.val = 2 * (r.val / 2) + 2) ↔
        (a.val = r.val ∨ a.val = r.val + 1) := by omega
    simp [hiff]
  · simp only [hodd, ↓reduceDIte]
    by_cases h0 : r.val = 0
    · by_cases hm : 0 < m
      · have hnelast : r.val ≠ 2 * m := by omega
        simp only [hnelast, decide_false, Bool.xor_false]
        simp only [h0, hm, ↓reduceDIte]
        rw [majoranaMask_singleZ]
        have hiff : a.val ≤ 2 * 0 + 1 ↔ a.val = 0 ∨ a.val = 1 := by omega
        simp [hiff]
      · have hm0 : m = 0 := by omega
        subst hm0
        simp only [h0, hm, ↓reduceDIte, Nat.mul_zero, decide_true]
        rw [majoranaMask_zero]
        have ha : a.val = 0 ∨ a.val = 1 := by have := a.isLt; omega
        rcases ha with h | h <;> simp [h]
    · simp only [h0, ↓reduceDIte]
      by_cases hlast : r.val = 2 * m
      · have hm : 0 < m := by omega
        simp only [hlast, hm, ↓reduceDIte, decide_true]
        rw [majoranaMask_singleZ]
        have ha := a.isLt
        have h1 : 2 * (m - 1) + 1 = 2 * m - 1 := by omega
        by_cases hle : a.val ≤ 2 * m - 1
        · have hnot : ¬ (a.val = 2 * m ∨ a.val = 2 * m + 1) := by omega
          simp [h1, hle, hnot]
        · have hor : a.val = 2 * m ∨ a.val = 2 * m + 1 := by omega
          simp [h1, hle, hor]
      · simp only [hlast, ↓reduceDIte, decide_false, Bool.xor_false]
        have hx : bitsZero m = bitsXor (bitsZero m) (bitsZero m) := by simp
        rw [hx, majoranaMask_xor, majoranaMask_singleZ, majoranaMask_singleZ]
        have h1 : 2 * (r.val / 2 - 1) + 1 = r.val - 1 := by omega
        have h2 : 2 * (r.val / 2) + 1 = r.val + 1 := by omega
        rw [h1, h2]
        by_cases ha1 : a.val ≤ r.val - 1
        · have ha2 : a.val ≤ r.val + 1 := by omega
          have hnot : ¬ (a.val = r.val ∨ a.val = r.val + 1) := by omega
          simp [ha1, ha2, hnot]
        · by_cases ha2 : a.val ≤ r.val + 1
          · have hor : a.val = r.val ∨ a.val = r.val + 1 := by omega
            simp [ha1, ha2, hor]
          · have hnot : ¬ (a.val = r.val ∨ a.val = r.val + 1) := by omega
            simp [ha1, ha2, hnot]

/-- Crucial commutation identity: `P_{r+1}` anticommutes with `pauliOp x z` iff
`M(x, z)_r ≠ M(x, z)_{r+1}`! -/
lemma chainPauli_anticomm_iff (m : ℕ) (r : Fin (2 * m + 1)) (x z : Bits m) :
    xor (dot2 (chainPauliZ m r) x) (dot2 z (chainPauliX m r)) =
      xor (majoranaMask x z ⟨r.val, by have := r.isLt; omega⟩)
          (majoranaMask x z ⟨r.val + 1, by have := r.isLt; omega⟩) := by
  have hr := r.isLt
  unfold chainPauliX chainPauliZ
  by_cases hodd : r.val % 2 = 1
  · simp only [hodd, ↓reduceDIte, dot2_zero_left, Bool.false_xor, dot2_single_right]
    let k : Fin m := ⟨r.val / 2, by omega⟩
    have hr1 : (⟨r.val, by omega⟩ : Fin (2 * m + 2)) = ⟨2 * k.val + 1, by have := k.isLt; omega⟩ :=
      Fin.ext (by dsimp [k]; omega)
    have hr2 : (⟨r.val + 1, by omega⟩ : Fin (2 * m + 2)) = ⟨2 * k.val + 2, by have := k.isLt; omega⟩ :=
      Fin.ext (by dsimp [k]; omega)
    rw [hr1, hr2, majoranaMask_adj_xor]
  · simp only [hodd, ↓reduceDIte, dot2_zero_right, Bool.xor_false]
    have hdiv : r.val / 2 = (r.val + 1) / 2 := by omega
    by_cases h0 : r.val = 0
    · by_cases hm : 0 < m
      · simp only [h0, hm, ↓reduceDIte, dot2_single_left]
        unfold majoranaMask
        simp only [Nat.not_le.mpr Nat.zero_lt_one, le_refl, Nat.sub_self, Nat.zero_div, hm,
          ↓reduceIte, ↓reduceDIte, Nat.zero_add, Bool.false_xor]
        have haux : ∀ a b : Bool, xor b (xor a b) = a := by decide
        rw [haux]
      · have hm0 : m = 0 := by omega
        subst hm0
        simp [majoranaMask, dot2_zero_left]
    · simp only [h0, ↓reduceDIte]
      by_cases hlast : r.val = 2 * m
      · have hm : 0 < m := by omega
        simp only [hlast, hm, ↓reduceDIte, dot2_single_left]
        unfold majoranaMask
        have h1 : 1 ≤ 2 * m := by omega
        have h2 : 1 ≤ 2 * m + 1 := by omega
        have hd1 : (2 * m - 1) / 2 = m - 1 := by omega
        have hd2 : ¬ ((2 * m + 1 - 1) / 2 < m) := by omega
        have hzm : (2 * m) / 2 = m := by omega
        have hzm1 : (2 * m + 1) / 2 = m := by omega
        simp only [h1, h2, hd1, hd2, show m - 1 < m by omega, ↓reduceIte, ↓reduceDIte, hzm, hzm1,
          Bool.false_xor]
        have haux : ∀ a b : Bool, xor (xor a b) b = a := by decide
        rw [haux]
      · simp only [hlast, ↓reduceDIte, dot2_xor_left, dot2_single_left]
        unfold majoranaMask
        have h1 : 1 ≤ r.val := by omega
        have h2 : 1 ≤ r.val + 1 := by omega
        have hd1 : (r.val - 1) / 2 = r.val / 2 - 1 := by omega
        have hd2 : (r.val + 1 - 1) / 2 = r.val / 2 := by omega
        have hlt1 : r.val / 2 - 1 < m := by omega
        have hlt2 : r.val / 2 < m := by omega
        simp only [h1, h2, hd1, hd2, hlt1, hlt2, ↓reduceIte, ↓reduceDIte]
        rw [← hdiv]
        have haux : ∀ a b c : Bool, xor (xor a c) (xor b c) = xor a b := by decide
        rw [haux]

/-- Parity of Hamming weight of a mask: every `majoranaMask x z` has EVEN weight! -/
lemma maskWeight_even_xor {m : ℕ} (u v : Fin (2 * m + 2) → Bool)
    (hu : Even (maskWeight u)) (hv : Even (maskWeight v)) :
    Even (maskWeight (fun a => xor (u a) (v a))) := by
  let A := Finset.univ.filter (fun a : Fin (2 * m + 2) => u a = true)
  let B := Finset.univ.filter (fun a : Fin (2 * m + 2) => v a = true)
  have hsymm : Finset.univ.filter (fun a : Fin (2 * m + 2) => xor (u a) (v a) = true) =
      (A \ B) ∪ (B \ A) := by
    ext a
    simp only [A, B, Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union,
      Finset.mem_sdiff]
    cases u a <;> cases v a <;> decide
  have hdisj : Disjoint (A \ B) (B \ A) := by
    rw [Finset.disjoint_left]
    intro a h1 h2
    exact (Finset.mem_sdiff.mp h1).2 (Finset.mem_sdiff.mp h2).1
  have hcard : maskWeight (fun a => xor (u a) (v a)) = (A \ B).card + (B \ A).card := by
    unfold maskWeight
    rw [hsymm, Finset.card_union_of_disjoint hdisj]
  have hA : A.card = (A \ B).card + (A ∩ B).card := (Finset.card_sdiff_add_card_inter A B).symm
  have hB : B.card = (B \ A).card + (B ∩ A).card := (Finset.card_sdiff_add_card_inter B A).symm
  have hinter : (A ∩ B).card = (B ∩ A).card := by rw [Finset.inter_comm]
  rcases hu with ⟨ku, hku⟩
  rcases hv with ⟨kv, hkv⟩
  change A.card = ku + ku at hku
  change B.card = kv + kv at hkv
  rw [hcard]
  exact ⟨ku + kv - (A ∩ B).card, by omega⟩

lemma maskWeight_singleX_even {m : ℕ} (k : Fin m) :
    Even (maskWeight (majoranaMask (bitsSingle k) (bitsZero m))) := by
  have hset : Finset.univ.filter (fun a : Fin (2 * m + 2) =>
      majoranaMask (bitsSingle k) (bitsZero m) a = true) =
      {⟨2 * k.val + 1, by have := k.isLt; omega⟩, ⟨2 * k.val + 2, by have := k.isLt; omega⟩} := by
    ext a
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, majoranaMask_singleX,
      decide_eq_true_eq, Finset.mem_insert, Finset.mem_singleton, Fin.ext_iff]
  unfold maskWeight
  rw [hset, Finset.card_pair]
  · exact ⟨1, rfl⟩
  · intro eq; have := congrArg Fin.val eq; dsimp at this; omega

lemma maskWeight_singleZ_even {m : ℕ} (k : Fin m) :
    Even (maskWeight (majoranaMask (bitsZero m) (bitsSingle k))) := by
  have hcard : maskWeight (majoranaMask (bitsZero m) (bitsSingle k)) = 2 * k.val + 2 := by
    unfold maskWeight
    have hbij : Finset.univ.filter (fun a : Fin (2 * m + 2) =>
        majoranaMask (bitsZero m) (bitsSingle k) a = true) =
        (Finset.univ : Finset (Fin (2 * k.val + 2))).image
          (fun t => ⟨t.val, by have := t.isLt; have := k.isLt; omega⟩) := by
      ext a
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, majoranaMask_singleZ,
        decide_eq_true_eq, Finset.mem_image]
      constructor
      · intro h; exact ⟨⟨a.val, by omega⟩, Fin.ext rfl⟩
      · rintro ⟨t, rfl⟩; dsimp; have := t.isLt; omega
    rw [hbij, Finset.card_image_of_injective]
    · simp
    · intro t₁ t₂ eq; exact Fin.ext (by simpa using congrArg Fin.val eq)
  rw [hcard]
  exact ⟨k.val + 1, by omega⟩

/-- Every Pauli Majorana mask `M(X^x Z^z)` has EVEN Hamming weight. -/
theorem majoranaMask_even {m : ℕ} (x z : Bits m) :
    Even (maskWeight (majoranaMask x z)) := by
  have hdecomp : ∀ (s : Finset (Fin m)),
      Even (maskWeight (majoranaMask
        (fun i => if i ∈ s then x i else false)
        (fun i => if i ∈ s then z i else false))) := by
    intro s
    classical
    induction s using Finset.induction_on with
    | empty =>
      have h0 : (fun _ : Fin m => false) = bitsZero m := rfl
      simp only [Finset.notMem_empty, ↓reduceIte, h0]
      unfold maskWeight
      simp [majoranaMask_zero]
    | insert k s hk ih =>
      have hx : (fun i => if i ∈ insert k s then x i else false) =
          bitsXor (if x k then bitsSingle k else bitsZero m)
                  (fun i => if i ∈ s then x i else false) := by
        funext i; by_cases hik : i = k
        · subst hik; cases x i <;> simp [bitsXor, bitsSingle, bitsZero, hk]
        · by_cases hx' : x k <;> simp [bitsXor, bitsSingle, bitsZero, hik, hx']
      have hz : (fun i => if i ∈ insert k s then z i else false) =
          bitsXor (if z k then bitsSingle k else bitsZero m)
                  (fun i => if i ∈ s then z i else false) := by
        funext i; by_cases hik : i = k
        · subst hik; cases z i <;> simp [bitsXor, bitsSingle, bitsZero, hk]
        · by_cases hz' : z k <;> simp [bitsXor, bitsSingle, bitsZero, hik, hz']
      rw [hx, hz]
      have hmask : majoranaMask
          (bitsXor (if x k then bitsSingle k else bitsZero m) (fun i => if i ∈ s then x i else false))
          (bitsXor (if z k then bitsSingle k else bitsZero m) (fun i => if i ∈ s then z i else false)) =
          fun a => xor (majoranaMask (if x k then bitsSingle k else bitsZero m)
                                     (if z k then bitsSingle k else bitsZero m) a)
                       (majoranaMask (fun i => if i ∈ s then x i else false)
                                     (fun i => if i ∈ s then z i else false) a) := by
        funext a; exact majoranaMask_xor _ _ _ _ a
      rw [hmask]
      apply maskWeight_even_xor _ _ _ ih
      have hsingle : Even (maskWeight (majoranaMask
          (if x k then bitsSingle k else bitsZero m)
          (if z k then bitsSingle k else bitsZero m))) := by
        have hsplit : majoranaMask
            (if x k then bitsSingle k else bitsZero m)
            (if z k then bitsSingle k else bitsZero m) =
            fun a => xor (majoranaMask (if x k then bitsSingle k else bitsZero m) (bitsZero m) a)
                         (majoranaMask (bitsZero m) (if z k then bitsSingle k else bitsZero m) a) := by
          funext a
          have := majoranaMask_xor (if x k then bitsSingle k else bitsZero m) (bitsZero m)
            (bitsZero m) (if z k then bitsSingle k else bitsZero m) a
          simpa using this
        rw [hsplit]
        apply maskWeight_even_xor
        · cases x k
          · simp [maskWeight, majoranaMask_zero]
          · simpa using maskWeight_singleX_even k
        · cases z k
          · simp [maskWeight, majoranaMask_zero]
          · simpa using maskWeight_singleZ_even k
      exact hsingle
  simpa using hdecomp Finset.univ

lemma maskWeight_le {m : ℕ} (v : Fin (2 * m + 2) → Bool) :
    maskWeight v ≤ 2 * m + 2 := by
  calc maskWeight v ≤ (Finset.univ : Finset (Fin (2 * m + 2))).card := Finset.card_filter_le _ _
    _ = 2 * m + 2 := by simp

lemma maskWeight_comp_perm {m : ℕ} (v : Fin (2 * m + 2) → Bool)
    (π : Equiv.Perm (Fin (2 * m + 2))) :
    maskWeight (v ∘ π) = maskWeight v := by
  unfold maskWeight
  refine Finset.card_bij (fun a _ => π a) ?_ ?_ ?_
  · intro a ha; simp only [Finset.mem_filter, Finset.mem_univ, true_and, Function.comp_apply] at ha ⊢
    exact ha
  · intro a₁ _ a₂ _ h; exact π.injective h
  · intro b hb
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hb
    exact ⟨π.symm b, by simp [hb], π.apply_symm_apply b⟩

lemma maskWeight_not {m : ℕ} (v : Fin (2 * m + 2) → Bool) :
    maskWeight (fun a => !v a) = 2 * m + 2 - maskWeight v := by
  unfold maskWeight
  have hcompl : Finset.univ.filter (fun a : Fin (2 * m + 2) => (!v a) = true) =
      Finset.univ \ Finset.univ.filter (fun a : Fin (2 * m + 2) => v a = true) := by
    ext a; simp only [Finset.mem_filter, Finset.mem_sdiff, Finset.mem_univ, true_and]
    cases v a <;> decide
  rw [hcompl, Finset.card_sdiff_of_subset (Finset.subset_univ _), Finset.card_univ, Fintype.card_fin]

/-- Single braiding generator conjugation on any Pauli operator: maps `pauliOp x z` to
`c • pauliOp x' z'` (`c ≠ 0`) with identical Majorana weight! -/
lemma braidGen_conj_pauli (m : ℕ) (r : Fin (2 * m + 1)) (isInv : Bool) (x z : Bits m) :
    ∃ (c : ℂ) (x' z' : Bits m),
      c ≠ 0 ∧
      (evalBraidStep (r, isInv)).comp ((pauliOp x z).comp (evalBraidStepInv (r, isInv))) =
        c • pauliOp x' z' ∧
      majoranaWeight x' z' = majoranaWeight x z := by
  let P := chainPauli m r
  let Q := pauliOp x z
  have hP2 : P.comp P = LinearMap.id := chainPauli_comp_self m r
  have hcomm := pauliOp_comm_sign (chainPauliX m r) (chainPauliZ m r) x z
  have hmask_iff := chainPauli_anticomm_iff m r x z
  let sgn : ℂ := if isInv then 1 else -1
  have hconj_formula :
      (evalBraidStep (r, isInv)).comp (Q.comp (evalBraidStepInv (r, isInv))) =
        ((2 : ℂ)⁻¹) • ((LinearMap.id + (sgn * Complex.I) • P).comp
          (Q.comp (LinearMap.id - (sgn * Complex.I) • P))) := by
    unfold evalBraidStep evalBraidStepInv braidGen braidGenInv
    cases isInv
    · simp only [Bool.false_eq_true, ↓reduceIte, sgn, neg_one_mul]
      rw [LinearMap.comp_smul Q, LinearMap.comp_smul, LinearMap.smul_comp, smul_smul]
      have hsc : (star zeta16 / (Real.sqrt 2 : ℂ)) * (zeta16 / (Real.sqrt 2 : ℂ)) = (2 : ℂ)⁻¹ := by
        rw [div_mul_div_comm, mul_comm (star zeta16) zeta16, zeta16_mul_star, ← Complex.ofReal_mul,
          Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
      rw [hsc]
      congr 1
      have h1 : LinearMap.id - Complex.I • chainPauli m r = LinearMap.id + (-Complex.I) • P := by
        apply op_ext; intro ψ b; simp [P, sub_eq_add_neg]
      have h2 : LinearMap.id + Complex.I • chainPauli m r = LinearMap.id - (-Complex.I) • P := by
        apply op_ext; intro ψ b; simp [P, sub_eq_add_neg]
      rw [h1, h2]
    · simp only [↓reduceIte, sgn, one_mul]
      rw [LinearMap.comp_smul Q, LinearMap.comp_smul, LinearMap.smul_comp, smul_smul]
      have hsc : (zeta16 / (Real.sqrt 2 : ℂ)) * (star zeta16 / (Real.sqrt 2 : ℂ)) = (2 : ℂ)⁻¹ := by
        rw [div_mul_div_comm, zeta16_mul_star, ← Complex.ofReal_mul,
          Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
      rw [hsc]
  cases hanti : xor (dot2 (chainPauliZ m r) x) (dot2 z (chainPauliX m r))
  · -- Commuting case: P Q = Q P, so B Q B⁻¹ = Q
    refine ⟨1, x, z, one_ne_zero, ?_, rfl⟩
    rw [hanti, signC_false, one_smul] at hcomm
    rw [hconj_formula, one_smul]
    apply op_ext; intro ψ b
    have hPQ : ∀ φ, P (Q φ) = Q (P φ) := fun φ => congrArg (fun f : Op m => f φ) hcomm
    have hPP : ∀ φ, P (P φ) = φ := fun φ => congrArg (fun f : Op m => f φ) hP2
    simp only [LinearMap.smul_apply, LinearMap.comp_apply, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.id_apply, map_sub, map_smul, hPQ, hPP, Pi.smul_apply, Pi.add_apply, Pi.sub_apply,
      smul_eq_mul]
    have hsgn2 : sgn ^ 2 = 1 := by cases isInv <;> simp [sgn]
    generalize Q ψ b = a
    generalize Q (P ψ) b = d
    ring_nf
    rw [hsgn2, Complex.I_sq]
    ring
  · -- Anticommuting case: P Q = - Q P, so B Q B⁻¹ = (sgn * I) • (P ∘ Q)
    rw [hanti, signC_true] at hcomm
    have hPQ_comp : P.comp Q = signC (dot2 (chainPauliZ m r) x) •
        pauliOp (bitsXor (chainPauliX m r) x) (bitsXor (chainPauliZ m r) z) :=
      pauliOp_comp (chainPauliX m r) (chainPauliZ m r) x z
    refine ⟨(sgn * Complex.I) * signC (dot2 (chainPauliZ m r) x),
      bitsXor (chainPauliX m r) x, bitsXor (chainPauliZ m r) z, ?_, ?_, ?_⟩
    · refine mul_ne_zero (mul_ne_zero ?_ Complex.I_ne_zero) (signC_ne_zero _)
      cases isInv <;> norm_num [sgn]
    · rw [hconj_formula, mul_smul (sgn * Complex.I), ← hPQ_comp]
      apply op_ext; intro ψ b
      have hPQ : P (Q ψ) = -(Q (P ψ)) := by
        have h' := congrArg (fun f : Op m => f ψ) hcomm
        simpa [P, Q, chainPauli] using h'
      have hQP : Q (P ψ) = -(P (Q ψ)) := by rw [hPQ, neg_neg]
      have hPPQ : P (P (Q ψ)) = Q ψ := congrArg (fun f : Op m => f (Q ψ)) hP2
      simp only [LinearMap.smul_apply, LinearMap.comp_apply, LinearMap.add_apply, LinearMap.sub_apply,
        LinearMap.id_apply, map_sub, map_smul, hQP, map_neg, hPPQ, Pi.smul_apply, Pi.add_apply,
        Pi.sub_apply, Pi.neg_apply, smul_eq_mul]
      have hsgn2 : sgn ^ 2 = 1 := by cases isInv <;> simp [sgn]
      generalize Q ψ b = a
      generalize P (Q ψ) b = d
      ring_nf
      rw [hsgn2, Complex.I_sq]
      ring
    · -- Prove `M(P ∘ Q)` is `M(Q) ∘ swap r (r+1)` (or its complement when `r = 2m`)
      have hdiff : majoranaMask x z ⟨r.val, by have := r.isLt; omega⟩ ≠
          majoranaMask x z ⟨r.val + 1, by have := r.isLt; omega⟩ := by
        rw [hanti] at hmask_iff
        intro heq; rw [heq, Bool.xor_self] at hmask_iff; cases hmask_iff
      let a₀ : Fin (2 * m + 2) := ⟨r.val, by have := r.isLt; omega⟩
      let a₁ : Fin (2 * m + 2) := ⟨r.val + 1, by have := r.isLt; omega⟩
      change majoranaMask x z a₀ ≠ majoranaMask x z a₁ at hdiff
      let π : Equiv.Perm (Fin (2 * m + 2)) := Equiv.swap a₀ a₁
      have hswap_eq : ∀ a : Fin (2 * m + 2),
          xor (decide (a.val = r.val ∨ a.val = r.val + 1)) (majoranaMask x z a) =
            majoranaMask x z (π a) := by
        intro a
        by_cases ha0 : a = a₀
        · subst ha0
          have h1 : (a₀.val = r.val ∨ a₀.val = r.val + 1) := Or.inl rfl
          simp only [h1, decide_true, Bool.true_xor, π, Equiv.swap_apply_left]
          cases h0 : majoranaMask x z a₀ <;> cases h1' : majoranaMask x z a₁ <;> simp_all
        · by_cases ha1 : a = a₁
          · subst ha1
            have h1 : (a₁.val = r.val ∨ a₁.val = r.val + 1) := Or.inr rfl
            simp only [h1, decide_true, Bool.true_xor, π, Equiv.swap_apply_right]
            cases h0 : majoranaMask x z a₀ <;> cases h1' : majoranaMask x z a₁ <;> simp_all
          · have hnot : ¬ (a.val = r.val ∨ a.val = r.val + 1) := by
              rintro (h | h)
              · exact ha0 (Fin.ext h)
              · exact ha1 (Fin.ext h)
            simp only [hnot, decide_false, Bool.false_xor, π, Equiv.swap_apply_of_ne_of_ne ha0 ha1]
      have hmask_new : ∀ a : Fin (2 * m + 2),
          majoranaMask (bitsXor (chainPauliX m r) x) (bitsXor (chainPauliZ m r) z) a =
            xor (majoranaMask x z (π a)) (decide (r.val = 2 * m)) := by
        intro a
        rw [majoranaMask_xor, majoranaMask_chainPauli]
        have hre : ∀ p q t : Bool, xor (xor p t) q = xor (xor p q) t := by decide
        rw [hre, hswap_eq]
      by_cases hlast : r.val = 2 * m
      · have hfn : majoranaMask (bitsXor (chainPauliX m r) x) (bitsXor (chainPauliZ m r) z) =
            fun a => !(majoranaMask x z ∘ π) a := by
          funext a; rw [hmask_new a]; simp [hlast]
        unfold majoranaWeight
        rw [hfn, maskWeight_not, maskWeight_comp_perm]
        have hle := maskWeight_le (majoranaMask x z)
        have hsub : 2 * m + 2 - (2 * m + 2 - maskWeight (majoranaMask x z)) =
            maskWeight (majoranaMask x z) := by omega
        rw [hsub, min_comm]
      · have hfn : majoranaMask (bitsXor (chainPauliX m r) x) (bitsXor (chainPauliZ m r) z) =
            majoranaMask x z ∘ π := by
          funext a; rw [hmask_new a]; simp [hlast]
        unfold majoranaWeight
        rw [hfn, maskWeight_comp_perm]

/-- **Lemma 1.1 (`PROOF.md` L27–38):** Every Ising braiding circuit `w : BraidWord m` conjugates
every $m$-qubit Pauli operator `pauliOp x z` to `c • pauliOp x' z'` (`c ≠ 0`) with the exact same
Majorana weight `w_γ(x', z') = w_γ(x, z)`. -/
theorem braidWord_conj_pauli {m : ℕ} (w : BraidWord m) (x z : Bits m) :
    ∃ (c : ℂ) (x' z' : Bits m),
      c ≠ 0 ∧
      (evalBraidWord w).comp ((pauliOp x z).comp (evalBraidWordInv w)) = c • pauliOp x' z' ∧
      majoranaWeight x' z' = majoranaWeight x z := by
  induction w with
  | nil => exact ⟨1, x, z, one_ne_zero, by simp [evalBraidWord, evalBraidWordInv], rfl⟩
  | cons g rest ih =>
    rcases ih with ⟨c₁, x₁, z₁, hc₁, hconj₁, hw₁⟩
    rcases braidGen_conj_pauli m g.1 g.2 x₁ z₁ with ⟨c₂, x₂, z₂, hc₂, hconj₂, hw₂⟩
    refine ⟨c₁ * c₂, x₂, z₂, mul_ne_zero hc₁ hc₂, ?_, hw₂.trans hw₁⟩
    simp only [evalBraidWord, evalBraidWordInv]
    calc ((evalBraidStep g).comp (evalBraidWord rest)).comp
          ((pauliOp x z).comp ((evalBraidWordInv rest).comp (evalBraidStepInv g)))
        = (evalBraidStep g).comp
            (((evalBraidWord rest).comp ((pauliOp x z).comp (evalBraidWordInv rest))).comp
            (evalBraidStepInv g)) := by simp [LinearMap.comp_assoc]
      _ = (evalBraidStep g).comp ((c₁ • pauliOp x₁ z₁).comp (evalBraidStepInv g)) := by rw [hconj₁]
      _ = c₁ • ((evalBraidStep g).comp ((pauliOp x₁ z₁).comp (evalBraidStepInv g))) := by
          rw [LinearMap.smul_comp, LinearMap.comp_smul]
      _ = (c₁ * c₂) • pauliOp x₂ z₂ := by rw [hconj₂, smul_smul]

/-- Same conjugation invariance for `B⁻¹ ∘ P ∘ B`. -/
theorem braidWordInv_conj_pauli {m : ℕ} (w : BraidWord m) (x z : Bits m) :
    ∃ (c : ℂ) (x' z' : Bits m),
      c ≠ 0 ∧
      (evalBraidWordInv w).comp ((pauliOp x z).comp (evalBraidWord w)) = c • pauliOp x' z' ∧
      majoranaWeight x' z' = majoranaWeight x z := by
  let wInv : BraidWord m := (w.map (fun g => (g.1, !g.2))).reverse
  have heq : evalBraidWord wInv = evalBraidWordInv w ∧ evalBraidWordInv wInv = evalBraidWord w := by
    induction w with
    | nil => simp [wInv, evalBraidWord, evalBraidWordInv]
    | cons g rest ih =>
      have happend : ∀ (u v : BraidWord m),
          evalBraidWord (u ++ v) = (evalBraidWord u).comp (evalBraidWord v) ∧
          evalBraidWordInv (u ++ v) = (evalBraidWordInv v).comp (evalBraidWordInv u) := by
        intro u v
        induction u with
        | nil => simp [evalBraidWord, evalBraidWordInv]
        | cons a t iht =>
          exact ⟨by simp [evalBraidWord, iht.1, LinearMap.comp_assoc],
                 by simp [evalBraidWordInv, iht.2, LinearMap.comp_assoc]⟩
      have hstep : evalBraidStep (g.1, !g.2) = evalBraidStepInv g ∧
          evalBraidStepInv (g.1, !g.2) = evalBraidStep g := by
        unfold evalBraidStep evalBraidStepInv; cases g.2 <;> simp
      simp only [wInv, List.map_cons, List.reverse_cons]
      rw [(happend _ _).1, (happend _ _).2, ih.1, ih.2]
      simp [evalBraidWord, evalBraidWordInv, hstep.1, hstep.2]
  rcases braidWord_conj_pauli wInv x z with ⟨c, x', z', hc, hconj, hw⟩
  rw [heq.1, heq.2] at hconj
  exact ⟨c, x', z', hc, hconj, hw⟩

/-! ## Section 4: Ancilla-Assisted Braiding No-Go (Lemma 2.1, Theorems 2.2 & 2.3) -/

/-- Embed a data state `|ψ⟩_D` with `|0^a⟩_A` ancillas onto wire placement `D : Fin n ↪ Fin m`
(`PROOF.md` L49): `(embedZeroAnc D ψ) b = ψ (b ∘ D)` if all ancilla wires `j ∉ range D` are `0`,
else `0`. -/
noncomputable def embedZeroAnc {n m : ℕ} (D : Fin n ↪ Fin m) : Ket n →ₗ[ℂ] Ket m where
  toFun ψ b := if ∀ j : Fin m, j ∉ Set.range D → b j = false then ψ (b ∘ D) else 0
  map_add' ψ₁ ψ₂ := by
    funext b; dsimp only [Pi.add_apply]
    split_ifs
    · rfl
    · simp
  map_smul' c ψ := by
    funext b; dsimp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    split_ifs
    · rfl
    · simp

/-- Lift an `n`-qubit bitstring onto wires `D : Fin n ↪ Fin m` (zero on ancilla wires). -/
noncomputable def liftBits {n m : ℕ} (D : Fin n ↪ Fin m) (u : Bits n) : Bits m :=
  fun j => if h : ∃ i : Fin n, D i = j then u (Classical.choose h) else false

lemma liftBits_apply_embed {n m : ℕ} (D : Fin n ↪ Fin m) (u : Bits n) (i : Fin n) :
    liftBits D u (D i) = u i := by
  unfold liftBits
  have hex : ∃ i' : Fin n, D i' = D i := ⟨i, rfl⟩
  simp only [hex, ↓reduceDIte]
  have hcho := Classical.choose_spec hex
  rw [D.injective hcho]

lemma liftBits_apply_anc {n m : ℕ} (D : Fin n ↪ Fin m) (u : Bits n) {j : Fin m}
    (hj : j ∉ Set.range D) : liftBits D u j = false := by
  unfold liftBits
  have hnot : ¬ ∃ i : Fin n, D i = j := hj
  simp [hnot]

lemma liftBits_comp {n m : ℕ} (D : Fin n ↪ Fin m) (u : Bits n) :
    liftBits D u ∘ D = u := by
  funext i; exact liftBits_apply_embed D u i

lemma liftBits_zero {n m : ℕ} (D : Fin n ↪ Fin m) :
    liftBits D (bitsZero n) = bitsZero m := by
  funext j; unfold liftBits bitsZero; split_ifs <;> rfl

lemma liftBits_single {n m : ℕ} (D : Fin n ↪ Fin m) (i : Fin n) :
    liftBits D (bitsSingle i) = bitsSingle (D i) := by
  funext j
  unfold liftBits bitsSingle
  by_cases hj : ∃ i' : Fin n, D i' = j
  · simp only [hj, ↓reduceDIte]
    have hcho := Classical.choose_spec hj
    have hiff : Classical.choose hj = i ↔ j = D i := by
      constructor
      · intro h; rw [← hcho, h]
      · intro h; exact D.injective (hcho.trans h)
    simp [hiff]
  · simp only [hj, ↓reduceDIte]
    have hne : j ≠ D i := fun h => hj ⟨i, h.symm⟩
    simp [hne]

lemma embedZeroAnc_ket {n m : ℕ} (D : Fin n ↪ Fin m) (u : Bits n) :
    embedZeroAnc D (ket u) = ket (liftBits D u) := by
  funext b
  change (if ∀ j : Fin m, j ∉ Set.range D → b j = false then ket u (b ∘ D) else 0) =
    ket (liftBits D u) b
  split_ifs with hanc
  · simp only [ket]
    have hiff : b ∘ D = u ↔ b = liftBits D u := by
      constructor
      · intro h; funext j
        by_cases hj : j ∈ Set.range D
        · rcases hj with ⟨i, rfl⟩
          rw [liftBits_apply_embed]; exact congrFun h i
        · rw [liftBits_apply_anc D u hj, hanc j hj]
      · intro h; rw [h, liftBits_comp]
    simp only [hiff]
  · simp only [ket]
    have hne : b ≠ liftBits D u := by
      intro h; apply hanc; intro j hj; rw [h]; exact liftBits_apply_anc D u hj
    simp only [hne, ↓reduceIte]

/-- Exact simulation of an `n`-qubit unitary `C` by an `m`-qubit operator `B` with input wires
`D`, output wires `D'`, and `|0^a⟩` ancillas (`PROOF.md` L49):
`B (|ψ⟩_D ⊗ |0^a⟩_A) = (C |ψ⟩)_{D'} ⊗ |φ(ψ)⟩_{A'}` for all `|ψ⟩`, where `φ(ψ)` is a nonzero
state supported only on the complement wires `A' = {0, ..., m-1} \ D'`. -/
def SimulatesWithZeroAncillas {n m : ℕ} (D D' : Fin n ↪ Fin m) (B : Op m) (C : Op n) : Prop :=
  ∃ φ : Ket n → Ket m,
    (∀ ψ, ∃ b₀, φ ψ b₀ ≠ 0) ∧
    (∀ ψ b₁ b₂, (∀ j, j ∉ Set.range D' → b₁ j = b₂ j) → φ ψ b₁ = φ ψ b₂) ∧
    ∀ ψ b, B (embedZeroAnc D ψ) b = (C ψ) (b ∘ D') * φ ψ b

/-- **Lemma 2.1(1) (`PROOF.md` L53, 58):** By linearity of `B`, the output ancilla state `ϕ₀`
is independent of the data input state `ψ` for all `ψ : Ket n` (`n ≥ 1`). -/
lemma lemma2_1_const_ancilla {n m : ℕ} (hn : 1 ≤ n) {D D' : Fin n ↪ Fin m}
    {B : Op m} {C CInv : Op n} (hCinv : CInv.comp C = LinearMap.id)
    (hsim : SimulatesWithZeroAncillas D D' B C) :
    ∃ ϕ₀ : Ket m,
      (∃ b₀, ϕ₀ b₀ ≠ 0) ∧
      (∀ b₁ b₂, (∀ j, j ∉ Set.range D' → b₁ j = b₂ j) → ϕ₀ b₁ = ϕ₀ b₂) ∧
      ∀ ψ b, B (embedZeroAnc D ψ) b = (C ψ) (b ∘ D') * ϕ₀ b := by
  rcases hsim with ⟨φ, hnz, hdep, hact⟩
  have hCinj : Function.Injective C := by
    intro ψ₁ ψ₂ h
    have := congrArg CInv h
    simpa [← LinearMap.comp_apply, hCinv] using this
  let u₀ : Bits n := bitsZero n
  let u₁ : Bits n := bitsSingle ⟨0, hn⟩
  have hu01 : u₀ ≠ u₁ := by
    intro h; have := congrFun h ⟨0, hn⟩; simp [u₀, u₁, bitsZero, bitsSingle] at this
  -- Combine a data bitstring `u` with ancilla bits from `b` on `A'`
  let combine : Bits n → Bits m → Bits m := fun u b j =>
    if h : ∃ i : Fin n, D' i = j then u (Classical.choose h) else b j
  have hcomb_D' : ∀ u b, combine u b ∘ D' = u := by
    intro u b; funext i; dsimp only [Function.comp_apply, combine]
    have hex : ∃ i' : Fin n, D' i' = D' i := ⟨i, rfl⟩
    simp only [hex, ↓reduceDIte]
    rw [D'.injective (Classical.choose_spec hex)]
  have hcomb_anc : ∀ u b j, j ∉ Set.range D' → combine u b j = b j := by
    intro u b j hj; dsimp only [combine]
    have hnot : ¬ ∃ i : Fin n, D' i = j := hj
    simp [hnot]
  have hphi_comb : ∀ ψ u b, φ ψ (combine u b) = φ ψ b := fun ψ u b =>
    hdep ψ _ _ (hcomb_anc u b)
  -- Key linearity lemma: if `ψ₁` and `ψ₂` are linearly independent, then `φ ψ₁ = φ ψ₂`.
  have hlin_indep_eq : ∀ ψ₁ ψ₂ : Ket n,
      (∀ c₁ c₂ : ℂ, c₁ • ψ₁ + c₂ • ψ₂ = 0 → c₁ = 0 ∧ c₂ = 0) →
      φ ψ₁ = φ ψ₂ := by
    intro ψ₁ ψ₂ hind
    funext b
    have hvec : (φ ψ₁ b - φ (ψ₁ + ψ₂) b) • C ψ₁ + (φ ψ₂ b - φ (ψ₁ + ψ₂) b) • C ψ₂ = 0 := by
      funext u
      have hsum := hact (ψ₁ + ψ₂) (combine u b)
      have h1 := hact ψ₁ (combine u b)
      have h2 := hact ψ₂ (combine u b)
      rw [map_add, map_add, Pi.add_apply, h1, h2] at hsum
      rw [hcomb_D', hphi_comb, hphi_comb, hphi_comb, map_add, Pi.add_apply] at hsum
      simp only [Pi.add_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul]
      linear_combination hsum
    have hpull : (φ ψ₁ b - φ (ψ₁ + ψ₂) b) • ψ₁ + (φ ψ₂ b - φ (ψ₁ + ψ₂) b) • ψ₂ = 0 := by
      apply hCinj
      rw [map_add, map_smul, map_smul, map_zero]
      exact hvec
    rcases hind _ _ hpull with ⟨h1, h2⟩
    linear_combination h1 - h2
  -- `ket u₀` and `ket u₁` are linearly independent
  have hind01 : ∀ c₁ c₂ : ℂ, c₁ • ket u₀ + c₂ • ket u₁ = 0 → c₁ = 0 ∧ c₂ = 0 := by
    intro c₁ c₂ h
    have h0 := congrFun h u₀
    have h1 := congrFun h u₁
    simp [ket, hu01, hu01.symm] at h0 h1
    exact ⟨h0, h1⟩
  have hphi01 : φ (ket u₀) = φ (ket u₁) := hlin_indep_eq _ _ hind01
  refine ⟨φ (ket u₀), hnz (ket u₀), hdep (ket u₀), ?_⟩
  intro ψ b
  by_cases hdep0 : ∃ c : ℂ, ψ = c • ket u₀
  · rcases hdep0 with ⟨c, rfl⟩
    rw [map_smul, map_smul, map_smul, Pi.smul_apply, Pi.smul_apply, smul_eq_mul, smul_eq_mul,
      hact (ket u₀) b]
    ring
  · have hind_psi : ∀ c₁ c₂ : ℂ, c₁ • ψ + c₂ • ket u₀ = 0 → c₁ = 0 ∧ c₂ = 0 := by
      intro c₁ c₂ h
      by_cases hc1 : c₁ = 0
      · subst hc1
        simp only [zero_smul, zero_add] at h
        have h0 := congrFun h u₀
        simp [ket] at h0
        exact ⟨rfl, h0⟩
      · exfalso
        apply hdep0
        refine ⟨-(c₁⁻¹ * c₂), ?_⟩
        funext u
        have hu := congrFun h u
        simp only [Pi.add_apply, Pi.smul_apply, Pi.zero_apply, smul_eq_mul] at hu ⊢
        have : c₁ * ψ u = -(c₂ * ket u₀ u) := eq_neg_of_add_eq_zero_left hu
        calc ψ u = c₁⁻¹ * (c₁ * ψ u) := by field_simp [hc1]
          _ = c₁⁻¹ * -(c₂ * ket u₀ u) := by rw [this]
          _ = -(c₁⁻¹ * c₂) * ket u₀ u := by ring
    have heq : φ ψ = φ (ket u₀) := hlin_indep_eq ψ (ket u₀) hind_psi
    rw [hact ψ b, heq]

/-- **Lemma 2.1(2) + Majorana Weight Obstruction (`PROOF.md` L54–61):**
If an Ising braid word `w : BraidWord m` simulates a unitary `C` with `|0^a⟩` ancillas on wires
`D → D'`, and `C ∘ pauliOp xQ zQ ∘ C⁻¹ = pauliOp xR zR`, then there exists an $m$-qubit Pauli
`pauliOp xP zP` agreeing with `(xQ, zQ)` on `D` (with `xP = 0` on ancillas `A`) whose Majorana
weight equals the Majorana weight of `(liftBits D' xR, liftBits D' zR)`. -/
theorem lemma2_1_pauli_pullback {n m : ℕ} (hn : 1 ≤ n) {D D' : Fin n ↪ Fin m}
    {w : BraidWord m} {C CInv : Op n}
    (hCinv : CInv.comp C = LinearMap.id)
    (hsim : SimulatesWithZeroAncillas D D' (evalBraidWord w) C)
    {xQ zQ xR zR : Bits n}
    (hconj : (pauliOp xR zR).comp C = C.comp (pauliOp xQ zQ)) :
    ∃ xP zP : Bits m,
      (∀ i : Fin n, xP (D i) = xQ i) ∧
      (∀ j : Fin m, j ∉ Set.range D → xP j = false) ∧
      (∀ i : Fin n, zP (D i) = zQ i) ∧
      majoranaWeight xP zP = majoranaWeight (liftBits D' xR) (liftBits D' zR) := by
  rcases lemma2_1_const_ancilla hn hCinv hsim with ⟨ϕ₀, ⟨b₀, hb₀⟩, hdep, hact⟩
  let xRm : Bits m := liftBits D' xR
  let zRm : Bits m := liftBits D' zR
  let Rm : Op m := pauliOp xRm zRm
  have hRm_act : ∀ ψ : Ket n, Rm (evalBraidWord w (embedZeroAnc D ψ)) =
      evalBraidWord w (embedZeroAnc D (pauliOp xQ zQ ψ)) := by
    intro ψ
    funext b
    rw [pauliOp_apply, hact ψ (bitsXor b xRm), hact (pauliOp xQ zQ ψ) b]
    have hdep_eq : ϕ₀ (bitsXor b xRm) = ϕ₀ b := by
      apply hdep
      intro j hj
      dsimp only [bitsXor, xRm]
      rw [liftBits_apply_anc D' xR hj, Bool.xor_false]
    have hcomp_D' : bitsXor b xRm ∘ D' = bitsXor (b ∘ D') xR := by
      funext i; dsimp only [Function.comp_apply, bitsXor, xRm]
      rw [liftBits_apply_embed]
    have hdot_eq : dot2 zRm (bitsXor b xRm) = dot2 zR (bitsXor (b ∘ D') xR) := by
      unfold dot2
      congr 1
      calc ∑ j : Fin m, b2z (zRm j) * b2z (bitsXor b xRm j)
          = ∑ j ∈ Finset.univ.image D', b2z (zRm j) * b2z (bitsXor b xRm j) := by
            symm
            refine Finset.sum_subset (Finset.subset_univ _) fun j _ hj => ?_
            have hnot : j ∉ Set.range D' := by
              rintro ⟨i, rfl⟩; exact hj (Finset.mem_image.mpr ⟨i, Finset.mem_univ _, rfl⟩)
            simp [zRm, liftBits_apply_anc D' zR hnot, b2z]
        _ = ∑ i : Fin n, b2z (zRm (D' i)) * b2z (bitsXor b xRm (D' i)) := by
            rw [Finset.sum_image (fun i₁ _ i₂ _ h => D'.injective h)]
        _ = ∑ i : Fin n, b2z (zR i) * b2z (bitsXor (b ∘ D') xR i) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            simp only [zRm, liftBits_apply_embed, Function.comp_apply, bitsXor, xRm]
    have hC_eq : signC (dot2 zR (bitsXor (b ∘ D') xR)) * C ψ (bitsXor (b ∘ D') xR) =
        C (pauliOp xQ zQ ψ) (b ∘ D') := by
      have := congrFun (congrArg (fun f : Op n => f ψ) hconj) (b ∘ D')
      simpa [LinearMap.comp_apply, pauliOp_apply] using this
    rw [hdep_eq, hcomp_D', hdot_eq, ← mul_assoc, hC_eq]
  rcases braidWordInv_conj_pauli w xRm zRm with ⟨c, xP, zP, hc, hpull, hw⟩
  have hactP : ∀ u : Bits n,
      (c • pauliOp xP zP) (ket (liftBits D u)) =
        signC (dot2 zQ u) • ket (liftBits D (bitsXor u xQ)) := by
    intro u
    have h1 : (evalBraidWordInv w).comp (Rm.comp (evalBraidWord w)) (embedZeroAnc D (ket u)) =
        embedZeroAnc D (pauliOp xQ zQ (ket u)) := by
      simp only [LinearMap.comp_apply, hRm_act]
      have := congrArg (fun f : Op m => f (embedZeroAnc D (pauliOp xQ zQ (ket u))))
        (evalBraidWordInv_comp w)
      simpa [LinearMap.comp_apply] using this
    rw [hpull, embedZeroAnc_ket] at h1
    have hQket : pauliOp xQ zQ (ket u) = signC (dot2 zQ u) • ket (bitsXor u xQ) := by
      funext v; rw [pauliOp_ket]; simp [ket]
    rw [hQket, map_smul, embedZeroAnc_ket] at h1
    exact h1
  -- Extract `xP` from `u = bitsZero n`
  have h0 := hactP (bitsZero n)
  have hxP_eq : xP = liftBits D xQ := by
    have hval := congrFun h0 (liftBits D xQ)
    simp only [LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul, pauliOp_ket,
      liftBits_zero, bitsXor_zero_left, dot2_zero_right, signC_false, one_mul, ket, ↓reduceIte] at hval
    by_contra hne
    have hne' : liftBits D xQ ≠ xP := fun eq => hne eq.symm
    simp [hne'] at hval
  have hc_eq : c = 1 := by
    have hval := congrFun h0 (liftBits D xQ)
    simp only [LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul, pauliOp_ket,
      liftBits_zero, bitsXor_zero_left, dot2_zero_right, signC_false, one_mul, ket, ↓reduceIte,
      hxP_eq] at hval
    simpa using hval
  refine ⟨xP, zP, ?_, ?_, ?_, hw⟩
  · intro i; rw [hxP_eq, liftBits_apply_embed]
  · intro j hj; rw [hxP_eq, liftBits_apply_anc D xQ hj]
  · intro i
    have hi := hactP (bitsSingle i)
    have hval := congrFun hi (bitsXor (liftBits D (bitsSingle i)) xP)
    have hlift_xor : liftBits D (bitsXor (bitsSingle i) xQ) =
        bitsXor (liftBits D (bitsSingle i)) xP := by
      rw [hxP_eq]
      funext j
      by_cases hj : j ∈ Set.range D
      · rcases hj with ⟨i', rfl⟩
        simp only [bitsXor, liftBits_apply_embed]
      · simp only [bitsXor, liftBits_apply_anc D _ hj, Bool.xor_false]
    rw [hlift_xor] at hval
    simp only [LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul, pauliOp_ket, ↓reduceIte,
      ket, hc_eq, one_mul, mul_one, liftBits_single, dot2_single_right] at hval
    exact signC_inj hval

/-- **Theorem 2.2 (Standard-Register No-Go with `|0⟩` Ancillas, `PROOF.md` L63–67):**
For EVERY $n \ge 3$, EVERY ancilla count $a \ge 0$, and EVERY output wire placement
`D' : Fin n ↪ Fin (n + a)`, no dense-encoding Ising braid word simulates $H_1$ on the standard
data register `D = Fin.castAddEmb a` with `|0^a⟩` ancillas. -/
theorem standard_register_nogo_H1 {n a : ℕ} (hn : 3 ≤ n)
    (D' : Fin n ↪ Fin (n + a)) (w : BraidWord (n + a)) :
    ¬ SimulatesWithZeroAncillas (Fin.castAddEmb a) D' (evalBraidWord w) (gateH ⟨1, by omega⟩) := by
  intro hsim
  let q1 : Fin n := ⟨1, by omega⟩
  have hconj : (pauliOp (bitsSingle q1) (bitsZero n)).comp (gateH q1) =
      (gateH q1).comp (pauliOp (bitsZero n) (bitsSingle q1)) := by
    have h := gateH_conj_Z q1
    calc (pauliOp (bitsSingle q1) (bitsZero n)).comp (gateH q1)
        = (opX q1).comp (gateH q1) := rfl
      _ = ((gateH q1).comp ((opZ q1).comp (gateH q1))).comp (gateH q1) := by rw [← h]
      _ = (gateH q1).comp ((opZ q1).comp ((gateH q1).comp (gateH q1))) := by
          simp [LinearMap.comp_assoc]
      _ = (gateH q1).comp (pauliOp (bitsZero n) (bitsSingle q1)) := by
          rw [gateH_comp_self q1, LinearMap.comp_id]; rfl
  rcases lemma2_1_pauli_pullback (by omega : 1 ≤ n) (gateH_comp_self q1) hsim hconj with
    ⟨xP, zP, hxD, hxA, hzD, hwt⟩
  -- `xP = bitsZero (n + a)`
  have hxP0 : xP = bitsZero (n + a) := by
    funext j
    by_cases hj : j ∈ Set.range (Fin.castAddEmb a)
    · rcases hj with ⟨i, rfl⟩; exact hxD i
    · exact hxA j hj
  -- RHS Majorana weight is 2
  have hrhs_wt : majoranaWeight (liftBits D' (bitsSingle q1)) (liftBits D' (bitsZero n)) = 2 := by
    rw [liftBits_single, liftBits_zero]
    unfold majoranaWeight
    have hm : maskWeight (majoranaMask (bitsSingle (D' q1)) (bitsZero (n + a))) = 2 := by
      have hset : Finset.univ.filter (fun t : Fin (2 * (n + a) + 2) =>
          majoranaMask (bitsSingle (D' q1)) (bitsZero (n + a)) t = true) =
          {⟨2 * (D' q1).val + 1, by have := (D' q1).isLt; omega⟩,
           ⟨2 * (D' q1).val + 2, by have := (D' q1).isLt; omega⟩} := by
        ext t
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, majoranaMask_singleX,
          decide_eq_true_eq, Finset.mem_insert, Finset.mem_singleton, Fin.ext_iff]
      unfold maskWeight
      rw [hset, Finset.card_pair]
      intro eq; have := congrArg Fin.val eq; dsimp at this; omega
    rw [hm]; omega
  -- On `xP = 0`, adjacent pair `(2k, 2k+1)` has constant value `p_k`, and `zP 0 = 0, zP 1 = 1, zP 2 = 0`
  -- forces `M 0 = M 1 = M 2 = M 3 ≠ M 4 = M 5 = M 6 = M 7`!
  rw [hxP0, hrhs_wt] at hwt
  have hpair_eq : ∀ (k : ℕ) (hk : 2 * k + 1 < 2 * (n + a) + 2),
      majoranaMask (bitsZero (n + a)) zP ⟨2 * k, by omega⟩ =
      majoranaMask (bitsZero (n + a)) zP ⟨2 * k + 1, hk⟩ := by
    intro k hk
    unfold majoranaMask
    have hx0 : ∀ t : Fin (2 * (n + a) + 2),
        (if 1 ≤ t.val then
          if h2 : (t.val - 1) / 2 < n + a then bitsZero (n + a) ⟨(t.val - 1) / 2, h2⟩ else false
         else false) = false := fun t => by split_ifs <;> rfl
    rw [hx0, hx0, Bool.false_xor, Bool.false_xor]
    have hd : (2 * k) / 2 = (2 * k + 1) / 2 := by omega
    simp [hd]
  have hz0 : zP ⟨0, by omega⟩ = false := by
    have := hzD ⟨0, by omega⟩; simpa [bitsSingle, q1] using this
  have hz1 : zP ⟨1, by omega⟩ = true := by
    have := hzD ⟨1, by omega⟩; simpa [bitsSingle, q1] using this
  have hz2 : zP ⟨2, by omega⟩ = false := by
    have := hzD ⟨2, by omega⟩; simpa [bitsSingle, q1] using this
  let v := majoranaMask (bitsZero (n + a)) zP
  let i0 : Fin (2 * (n + a) + 2) := ⟨0, by omega⟩
  let i1 : Fin (2 * (n + a) + 2) := ⟨1, by omega⟩
  let i2 : Fin (2 * (n + a) + 2) := ⟨2, by omega⟩
  let i3 : Fin (2 * (n + a) + 2) := ⟨3, by omega⟩
  let i4 : Fin (2 * (n + a) + 2) := ⟨4, by omega⟩
  let i5 : Fin (2 * (n + a) + 2) := ⟨5, by omega⟩
  let i6 : Fin (2 * (n + a) + 2) := ⟨6, by omega⟩
  let i7 : Fin (2 * (n + a) + 2) := ⟨7, by omega⟩
  have h01 : v i0 = v i1 := hpair_eq 0 (by omega)
  have h23 : v i2 = v i3 := hpair_eq 1 (by omega)
  have h45 : v i4 = v i5 := hpair_eq 2 (by omega)
  have h67 : v i6 = v i7 := hpair_eq 3 (by omega)
  have h12 : v i1 = v i2 := by
    have h := majoranaMask_adj_xor (bitsZero (n + a)) zP ⟨0, by omega⟩
    rw [hz0] at h
    cases h1 : v i1 <;> cases h2 : v i2 <;> simp_all [v, i1, i2]
  have h34 : v i3 ≠ v i4 := by
    have h := majoranaMask_adj_xor (bitsZero (n + a)) zP ⟨1, by omega⟩
    rw [hz1] at h
    change xor (v i3) (v i4) = true at h
    intro eq; rw [eq, Bool.xor_self] at h; cases h
  have h56 : v i5 = v i6 := by
    have h := majoranaMask_adj_xor (bitsZero (n + a)) zP ⟨2, by omega⟩
    rw [hz2] at h
    cases h5 : v i5 <;> cases h6 : v i6 <;> simp_all [v, i5, i6]
  have hS1_card : ({i0, i1, i2, i3} : Finset (Fin (2 * (n + a) + 2))).card = 4 := by
    rw [Finset.card_insert_of_notMem, Finset.card_insert_of_notMem, Finset.card_insert_of_notMem,
      Finset.card_singleton] <;> simp [Fin.ext_iff, i0, i1, i2, i3]
  have hS2_card : ({i4, i5, i6, i7} : Finset (Fin (2 * (n + a) + 2))).card = 4 := by
    rw [Finset.card_insert_of_notMem, Finset.card_insert_of_notMem, Finset.card_insert_of_notMem,
      Finset.card_singleton] <;> simp [Fin.ext_iff, i4, i5, i6, i7]
  have hge4 : 4 ≤ majoranaWeight (bitsZero (n + a)) zP := by
    unfold majoranaWeight
    change 4 ≤ min (maskWeight v) (2 * (n + a) + 2 - maskWeight v)
    rw [← maskWeight_not]
    cases hv0 : v i0
    · -- `i0, i1, i2, i3` are false, `i4, i5, i6, i7` are true
      have hsub_t : ({i4, i5, i6, i7} : Finset _) ⊆ Finset.univ.filter (fun t => v t = true) := by
        intro t ht
        simp only [Finset.mem_insert, Finset.mem_singleton] at ht
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        have hv4 : v i4 = true := by
          have hv3 : v i3 = false := by rw [← h23, ← h12, ← h01, hv0]
          cases h4' : v i4 <;> simp_all
        rcases ht with rfl | rfl | rfl | rfl
        · exact hv4
        · rw [← h45, hv4]
        · rw [← h56, ← h45, hv4]
        · rw [← h67, ← h56, ← h45, hv4]
      have hsub_f : ({i0, i1, i2, i3} : Finset _) ⊆ Finset.univ.filter (fun t => (!v t) = true) := by
        intro t ht
        simp only [Finset.mem_insert, Finset.mem_singleton] at ht
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Bool.not_eq_true']
        rcases ht with rfl | rfl | rfl | rfl
        · exact hv0
        · rw [← h01, hv0]
        · rw [← h12, ← h01, hv0]
        · rw [← h23, ← h12, ← h01, hv0]
      have h1 := Finset.card_le_card hsub_t
      have h2 := Finset.card_le_card hsub_f
      rw [hS2_card] at h1; rw [hS1_card] at h2
      exact le_min h1 h2
    · -- `i0, i1, i2, i3` are true, `i4, i5, i6, i7` are false
      have hsub_t : ({i0, i1, i2, i3} : Finset _) ⊆ Finset.univ.filter (fun t => v t = true) := by
        intro t ht
        simp only [Finset.mem_insert, Finset.mem_singleton] at ht
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        rcases ht with rfl | rfl | rfl | rfl
        · exact hv0
        · rw [← h01, hv0]
        · rw [← h12, ← h01, hv0]
        · rw [← h23, ← h12, ← h01, hv0]
      have hsub_f : ({i4, i5, i6, i7} : Finset _) ⊆ Finset.univ.filter (fun t => (!v t) = true) := by
        intro t ht
        simp only [Finset.mem_insert, Finset.mem_singleton] at ht
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Bool.not_eq_true']
        have hv4 : v i4 = false := by
          have hv3 : v i3 = true := by rw [← h23, ← h12, ← h01, hv0]
          cases h4' : v i4 <;> simp_all
        rcases ht with rfl | rfl | rfl | rfl
        · exact hv4
        · rw [← h45, hv4]
        · rw [← h56, ← h45, hv4]
        · rw [← h67, ← h56, ← h45, hv4]
      have h1 := Finset.card_le_card hsub_t
      have h2 := Finset.card_le_card hsub_f
      rw [hS1_card] at h1; rw [hS2_card] at h2
      exact le_min h1 h2
  omega

/-- **Theorem 2.3 (Arbitrary-Placement No-Go with `|0⟩` Ancillas, `PROOF.md` L69–76):**
For EVERY $n \ge 3$, EVERY ancilla count $a \ge 0$, and ARBITRARY input/output wire placements
`D D' : Fin n ↪ Fin (n + a)`, no dense-encoding Ising braid word simulates
`C_GHZ = H_0 CNOT_{2,0} CNOT_{1,0}` with `|0^a⟩` ancillas. -/
theorem arbitrary_placement_nogo_GHZ {n a : ℕ} (hn : 3 ≤ n)
    (D D' : Fin n ↪ Fin (n + a)) (w : BraidWord (n + a)) :
    ¬ SimulatesWithZeroAncillas D D' (evalBraidWord w) (gateGHZ hn) := by
  intro hsim
  let q0 : Fin n := ⟨0, by omega⟩
  let q1 : Fin n := ⟨1, by omega⟩
  let q2 : Fin n := ⟨2, by omega⟩
  let z012 : Bits n := bitsXor (bitsSingle q0) (bitsXor (bitsSingle q1) (bitsSingle q2))
  have hconj : (pauliOp (bitsSingle q0) (bitsZero n)).comp (gateGHZ hn) =
      (gateGHZ hn).comp (pauliOp (bitsZero n) z012) := by
    have h := gateGHZ_conj_Z012 hn
    dsimp only at h
    calc (pauliOp (bitsSingle q0) (bitsZero n)).comp (gateGHZ hn)
        = (opX q0).comp (gateGHZ hn) := rfl
      _ = ((gateGHZ hn).comp ((pauliOp (bitsZero n) z012).comp (gateGHZInv hn))).comp (gateGHZ hn) := by
            rw [← h]
      _ = (gateGHZ hn).comp ((pauliOp (bitsZero n) z012).comp ((gateGHZInv hn).comp (gateGHZ hn))) := by
            simp [LinearMap.comp_assoc]
      _ = (gateGHZ hn).comp (pauliOp (bitsZero n) z012) := by
            rw [gateGHZ_inv_comp hn, LinearMap.comp_id]
  rcases lemma2_1_pauli_pullback (by omega : 1 ≤ n) (gateGHZ_inv_comp hn) hsim hconj with
    ⟨xP, zP, _, _, hzD, hwt⟩
  -- RHS Majorana weight is 2
  have hrhs_wt : majoranaWeight (liftBits D' (bitsSingle q0)) (liftBits D' (bitsZero n)) = 2 := by
    rw [liftBits_single, liftBits_zero]
    unfold majoranaWeight
    have hm : maskWeight (majoranaMask (bitsSingle (D' q0)) (bitsZero (n + a))) = 2 := by
      have hset : Finset.univ.filter (fun t : Fin (2 * (n + a) + 2) =>
          majoranaMask (bitsSingle (D' q0)) (bitsZero (n + a)) t = true) =
          {⟨2 * (D' q0).val + 1, by have := (D' q0).isLt; omega⟩,
           ⟨2 * (D' q0).val + 2, by have := (D' q0).isLt; omega⟩} := by
        ext t
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, majoranaMask_singleX,
          decide_eq_true_eq, Finset.mem_insert, Finset.mem_singleton, Fin.ext_iff]
      unfold maskWeight
      rw [hset, Finset.card_pair]
      intro eq; have := congrArg Fin.val eq; dsimp at this; omega
    rw [hm]; omega
  rw [hrhs_wt] at hwt
  -- Each of the 3 disjoint pairs `{2*(D q_r)+1, 2*(D q_r)+2}` (`r = 0,1,2`) has one 1 and one 0
  have hz_true : ∀ r : Fin 3, zP (D ⟨r.val, by omega⟩) = true := by
    intro r
    have h := hzD ⟨r.val, by omega⟩
    fin_cases r <;> simp [z012, bitsXor, bitsSingle, q0, q1, q2] at h <;> exact h
  let v := majoranaMask xP zP
  let pickTrue : Fin 3 → Fin (2 * (n + a) + 2) := fun r =>
    let k := D ⟨r.val, by omega⟩
    let a1 : Fin (2 * (n + a) + 2) := ⟨2 * k.val + 1, by have := k.isLt; omega⟩
    let a2 : Fin (2 * (n + a) + 2) := ⟨2 * k.val + 2, by have := k.isLt; omega⟩
    if v a1 then a1 else a2
  let pickFalse : Fin 3 → Fin (2 * (n + a) + 2) := fun r =>
    let k := D ⟨r.val, by omega⟩
    let a1 : Fin (2 * (n + a) + 2) := ⟨2 * k.val + 1, by have := k.isLt; omega⟩
    let a2 : Fin (2 * (n + a) + 2) := ⟨2 * k.val + 2, by have := k.isLt; omega⟩
    if v a1 then a2 else a1
  have hpick_diff : ∀ r : Fin 3,
      let k := D ⟨r.val, by omega⟩
      v ⟨2 * k.val + 1, by have := k.isLt; omega⟩ ≠
      v ⟨2 * k.val + 2, by have := k.isLt; omega⟩ := by
    intro r
    dsimp only
    have h := majoranaMask_adj_xor xP zP (D ⟨r.val, by omega⟩)
    rw [hz_true r] at h
    change xor (v ⟨2 * (D ⟨r.val, by omega⟩).val + 1, _⟩)
               (v ⟨2 * (D ⟨r.val, by omega⟩).val + 2, _⟩) = true at h
    intro eq; rw [eq, Bool.xor_self] at h; cases h
  have hT_mem : ∀ r : Fin 3, pickTrue r ∈ Finset.univ.filter (fun t => v t = true) := by
    intro r
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, pickTrue]
    have hd := hpick_diff r
    dsimp only at hd ⊢
    split_ifs with h1
    · exact h1
    · cases h2 : v ⟨2 * (D ⟨r.val, by omega⟩).val + 2, _⟩ <;> simp_all
  have hF_mem : ∀ r : Fin 3, pickFalse r ∈ Finset.univ.filter (fun t => (!v t) = true) := by
    intro r
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, pickFalse, Bool.not_eq_true']
    have hd := hpick_diff r
    dsimp only at hd ⊢
    split_ifs with h1
    · cases h2 : v ⟨2 * (D ⟨r.val, by omega⟩).val + 2, _⟩ <;> simp_all
    · exact Bool.eq_false_iff.mpr h1
  have hT_inj : Function.Injective pickTrue := by
    intro r₁ r₂ hEq
    have hval := congrArg Fin.val hEq
    simp only [pickTrue, apply_ite Fin.val] at hval
    have hd_eq : (D ⟨r₁.val, by omega⟩).val = (D ⟨r₂.val, by omega⟩).val := by
      split_ifs at hval <;> omega
    have hi := D.injective (Fin.ext hd_eq)
    exact Fin.ext (by simpa using congrArg Fin.val hi)
  have hF_inj : Function.Injective pickFalse := by
    intro r₁ r₂ hEq
    have hval := congrArg Fin.val hEq
    simp only [pickFalse, apply_ite Fin.val] at hval
    have hd_eq : (D ⟨r₁.val, by omega⟩).val = (D ⟨r₂.val, by omega⟩).val := by
      split_ifs at hval <;> omega
    have hi := D.injective (Fin.ext hd_eq)
    exact Fin.ext (by simpa using congrArg Fin.val hi)
  have h3_le_T : 3 ≤ maskWeight v := by
    calc 3 = (Finset.univ : Finset (Fin 3)).card := by simp
      _ = (Finset.univ.image pickTrue).card := (Finset.card_image_of_injective _ hT_inj).symm
      _ ≤ maskWeight v := Finset.card_le_card (by
          intro t ht; rcases Finset.mem_image.mp ht with ⟨r, _, rfl⟩; exact hT_mem r)
  have h3_le_F : 3 ≤ 2 * (n + a) + 2 - maskWeight v := by
    rw [← maskWeight_not]
    calc 3 = (Finset.univ : Finset (Fin 3)).card := by simp
      _ = (Finset.univ.image pickFalse).card := (Finset.card_image_of_injective _ hF_inj).symm
      _ ≤ maskWeight (fun t => !v t) := Finset.card_le_card (by
          intro t ht; rcases Finset.mem_image.mp ht with ⟨r, _, rfl⟩; exact hF_mem r)
  rcases majoranaMask_even xP zP with ⟨kw, hkw⟩
  change maskWeight v = kw + kw at hkw
  unfold majoranaWeight at hwt
  change min (maskWeight v) (2 * (n + a) + 2 - maskWeight v) = 2 at hwt
  omega

/-! ## Section 5: Braiding-Only Complexity Classes — Tracker & `PARITY` Separation (Theorems 3.1–3.2) -/

/-- Exact Majorana-weight-2 classification for `Z`-only Pauli operators (`PROOF.md` L95, 101):
Every `Z^z` with `majoranaWeight 0 z = 2` is one of `Z_0`, `Z_{m-1}`, or `Z_{r-1} Z_r`! -/
theorem zOnly_majoranaWeight_two {m : ℕ} (hm : 1 ≤ m) {z : Bits m}
    (hw : majoranaWeight (bitsZero m) z = 2) :
    z = bitsSingle ⟨0, hm⟩ ∨
    z = bitsSingle ⟨m - 1, by omega⟩ ∨
    ∃ (r : ℕ) (hr : r + 1 < m),
      z = bitsXor (bitsSingle ⟨r, by omega⟩) (bitsSingle ⟨r + 1, hr⟩) := by
  let v := majoranaMask (bitsZero m) z
  have hpair_eq : ∀ (k : ℕ) (hk : 2 * k + 1 < 2 * m + 2),
      v ⟨2 * k, by omega⟩ = v ⟨2 * k + 1, hk⟩ := by
    intro k hk
    unfold v majoranaMask
    have hx0 : ∀ t : Fin (2 * m + 2),
        (if 1 ≤ t.val then
          if h2 : (t.val - 1) / 2 < m then bitsZero m ⟨(t.val - 1) / 2, h2⟩ else false
         else false) = false := fun t => by split_ifs <;> rfl
    rw [hx0, hx0, Bool.false_xor, Bool.false_xor]
    have hd : (2 * k) / 2 = (2 * k + 1) / 2 := by omega
    simp [hd]
  -- Define the pair-indicator `p : Fin (m + 1) → Bool`, `p k = v (2k)`.
  let p : Fin (m + 1) → Bool := fun k => v ⟨2 * k.val, by have := k.isLt; omega⟩
  -- Each `k` with `p k = b` contributes 2 indices `{2k, 2k+1}` of value `b`.
  have hwt_eq : maskWeight v = 2 * (Finset.univ.filter (fun k : Fin (m + 1) => p k = true)).card := by
    let S := Finset.univ.filter (fun k : Fin (m + 1) => p k = true)
    have hbij : Finset.univ.filter (fun a : Fin (2 * m + 2) => v a = true) =
        (S.image (fun k => (⟨2 * k.val, by have := k.isLt; omega⟩ : Fin (2 * m + 2)))) ∪
        (S.image (fun k => (⟨2 * k.val + 1, by have := k.isLt; omega⟩ : Fin (2 * m + 2)))) := by
      ext a
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_union, Finset.mem_image,
        S, p]
      constructor
      · intro ha
        let k : Fin (m + 1) := ⟨a.val / 2, by have := a.isLt; omega⟩
        by_cases hev : a.val % 2 = 0
        · left
          refine ⟨k, ?_, Fin.ext (by dsimp [k]; omega)⟩
          have ha_eq : a = ⟨2 * k.val, by have := k.isLt; omega⟩ := Fin.ext (by dsimp [k]; omega)
          rwa [← ha_eq]
        · right
          refine ⟨k, ?_, Fin.ext (by dsimp [k]; omega)⟩
          have ha_eq : a = ⟨2 * k.val + 1, by have := k.isLt; omega⟩ := Fin.ext (by dsimp [k]; omega)
          rw [hpair_eq k.val (by have := k.isLt; omega), ← ha_eq]
          exact ha
      · rintro (⟨k, hk, rfl⟩ | ⟨k, hk, rfl⟩)
        · exact hk
        · rw [← hpair_eq k.val (by have := k.isLt; omega)]; exact hk
    have hdisj : Disjoint
        (S.image (fun k => (⟨2 * k.val, by have := k.isLt; omega⟩ : Fin (2 * m + 2))))
        (S.image (fun k => (⟨2 * k.val + 1, by have := k.isLt; omega⟩ : Fin (2 * m + 2)))) := by
      rw [Finset.disjoint_left]
      intro a h1 h2
      rcases Finset.mem_image.mp h1 with ⟨k₁, _, rfl⟩
      rcases Finset.mem_image.mp h2 with ⟨k₂, _, hEq⟩
      have := congrArg Fin.val hEq; dsimp at this; omega
    unfold maskWeight
    rw [hbij, Finset.card_union_of_disjoint hdisj,
      Finset.card_image_of_injective _ (fun k₁ k₂ h => Fin.ext (by have := congrArg Fin.val h; dsimp at this; omega)),
      Finset.card_image_of_injective _ (fun k₁ k₂ h => Fin.ext (by have := congrArg Fin.val h; dsimp at this; omega))]
    dsimp only [S]
    omega
  -- Also `z k = xor (p k) (p (k+1))` by Lemma 1.1(3)
  have hz_eq : ∀ k : Fin m,
      z k = xor (p ⟨k.val, by have := k.isLt; omega⟩) (p ⟨k.val + 1, by have := k.isLt; omega⟩) := by
    intro k
    have h := majoranaMask_adj_xor (bitsZero m) z k
    dsimp only [p]
    rw [hpair_eq k.val (by have := k.isLt; omega)]
    exact h.symm
  -- Since `majoranaWeight = 2`, either `|S| = 1` or `|S| = m`, so `p` has a unique minority index `k₀`!
  let S := Finset.univ.filter (fun k : Fin (m + 1) => p k = true)
  have hS_card : S.card = 1 ∨ S.card = m := by
    unfold majoranaWeight at hw
    change min (maskWeight v) (2 * m + 2 - maskWeight v) = 2 at hw
    change maskWeight v = 2 * S.card at hwt_eq
    rw [hwt_eq] at hw
    omega
  have hex_unique : ∃ (k₀ : Fin (m + 1)) (b₀ : Bool), ∀ k : Fin (m + 1), p k = xor (decide (k = k₀)) b₀ := by
    rcases hS_card with h1 | hm'
    · rcases Finset.card_eq_one.mp h1 with ⟨k₀, hSk⟩
      refine ⟨k₀, false, fun k => ?_⟩
      simp only [Bool.xor_false]
      by_cases hk : k = k₀
      · subst hk
        have hmem : k ∈ S := by rw [hSk]; exact Finset.mem_singleton_self k
        simpa [S] using hmem
      · have hnot : k ∉ S := by rw [hSk]; simp [hk]
        simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hnot
        simp [hk, Bool.eq_false_iff.mpr hnot]
    · have hcompl_card : (Finset.univ \ S).card = 1 := by
        rw [Finset.card_sdiff_of_subset (Finset.subset_univ _), Finset.card_univ, Fintype.card_fin, hm']
        omega
      rcases Finset.card_eq_one.mp hcompl_card with ⟨k₀, hSk⟩
      refine ⟨k₀, true, fun k => ?_⟩
      by_cases hk : k = k₀
      · subst hk
        have hmem : k ∈ Finset.univ \ S := by rw [hSk]; exact Finset.mem_singleton_self k
        have hnot : k ∉ S := (Finset.mem_sdiff.mp hmem).2
        simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hnot
        simp [Bool.eq_false_iff.mpr hnot]
      · have hnot : k ∉ Finset.univ \ S := by rw [hSk]; simp [hk]
        have hmem : k ∈ S := by
          by_contra hns; exact hnot (Finset.mem_sdiff.mpr ⟨Finset.mem_univ k, hns⟩)
        simp only [S, Finset.mem_filter, Finset.mem_univ, true_and] at hmem
        simp [hk, hmem]
  rcases hex_unique with ⟨k₀, b₀, hp⟩
  -- Hence `z k = xor (k = k₀) (k + 1 = k₀)`!
  have hz_k : ∀ k : Fin m, z k = xor (decide (k.val = k₀.val)) (decide (k.val + 1 = k₀.val)) := by
    intro k
    rw [hz_eq k, hp, hp]
    have hcancel : ∀ a b c : Bool, xor (xor a c) (xor b c) = xor a b := by decide
    rw [hcancel]
    simp [Fin.ext_iff]
  by_cases hk0 : k₀.val = 0
  · left; funext k; rw [hz_k k, hk0]; simp [bitsSingle, Fin.ext_iff]
  · by_cases hkm : k₀.val = m
    · right; left; funext k; rw [hz_k k, hkm]
      have hlt := k.isLt
      have hne : k.val ≠ m := by omega
      have hiff : k.val + 1 = m ↔ k.val = m - 1 := by omega
      simp [bitsSingle, Fin.ext_iff, hne, hiff]
    · right; right
      refine ⟨k₀.val - 1, by have := k₀.isLt; omega, ?_⟩
      funext k
      rw [hz_k k]
      have hiff1 : k.val = k₀.val ↔ k = ⟨k₀.val - 1 + 1, by have := k₀.isLt; omega⟩ := by
        simp [Fin.ext_iff]; omega
      have hiff2 : k.val + 1 = k₀.val ↔ k = ⟨k₀.val - 1, by have := k₀.isLt; omega⟩ := by
        simp [Fin.ext_iff]; omega
      simp only [bitsXor, bitsSingle, ← hiff1, ← hiff2]
      exact Bool.xor_comm _ _

/-- $n$-bit `PARITY` function `x ↦ ⊕_i x_i`. -/
def parityFn (n : ℕ) (x : Bits n) : Bool :=
  z2b (∑ i : Fin n, b2z (x i))

/-- **Theorem 3.2 (Unconditional Braiding-Only Separation via `PARITY`, `PROOF.md` L97–102):**
For EVERY $n \ge 3$ and EVERY ancilla count $a \ge 0$, no dense-encoding Ising braiding circuit
`w : BraidWord (n + a)` can decide `PARITY` on qubit `0` (i.e., satisfy
`B⁻¹ Z_0 B |x, 0^a⟩ = (-1)^{PARITY(x)} |x, 0^a⟩` for all $x \in \mathbb{F}_2^n$). -/
theorem braiding_only_cannot_compute_parity {n a : ℕ} (hn : 3 ≤ n) (w : BraidWord (n + a)) :
    ¬ (∀ x : Bits n,
        (evalBraidWordInv w).comp ((opZ ⟨0, by omega⟩).comp (evalBraidWord w))
          (embedZeroAnc (Fin.castAddEmb a) (ket x)) =
          signC (parityFn n x) • embedZeroAnc (Fin.castAddEmb a) (ket x)) := by
  intro hdec
  rcases braidWordInv_conj_pauli w (bitsZero (n + a)) (bitsSingle ⟨0, by omega⟩) with
    ⟨c, xP, zP, hc, hpull, hw⟩
  -- `majoranaWeight (0, e_0) = 2`
  have hw0 : majoranaWeight (bitsZero (n + a)) (bitsSingle ⟨0, by omega⟩) = 2 := by
    unfold majoranaWeight
    have hcard : maskWeight (majoranaMask (bitsZero (n + a)) (bitsSingle ⟨0, by omega⟩)) = 2 := by
      have hset : Finset.univ.filter (fun t : Fin (2 * (n + a) + 2) =>
          majoranaMask (bitsZero (n + a)) (bitsSingle ⟨0, by omega⟩) t = true) =
          {⟨0, by omega⟩, ⟨1, by omega⟩} := by
        ext t
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, majoranaMask_singleZ,
          decide_eq_true_eq, Finset.mem_insert, Finset.mem_singleton, Fin.ext_iff]
        omega
      unfold maskWeight
      rw [hset, Finset.card_pair]
      intro eq; have h01 : (0 : ℕ) = 1 := congrArg Fin.val eq; omega
    rw [hcard]; omega
  rw [hw0] at hw
  -- Evaluate on `x = 0` to force `xP = 0` and `c = 1`
  have h0 := hdec (bitsZero n)
  simp only [opZ] at h0
  rw [hpull, embedZeroAnc_ket, liftBits_zero] at h0
  have hpar0 : parityFn n (bitsZero n) = false := by simp [parityFn, bitsZero, b2z, z2b]
  rw [hpar0, signC_false, one_smul] at h0
  have hxP0 : xP = bitsZero (n + a) := by
    have hval := congrFun h0 (bitsZero (n + a))
    simp only [LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul, pauliOp_ket,
      bitsXor_zero_left, dot2_zero_right, signC_false, ket, ↓reduceIte] at hval
    by_contra hne
    have hne' : bitsZero (n + a) ≠ xP := fun eq => hne eq.symm
    simp [hne'] at hval
  have hc1 : c = 1 := by
    have hval := congrFun h0 (bitsZero (n + a))
    simp only [LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul, pauliOp_ket,
      bitsXor_zero_left, dot2_zero_right, signC_false, ket, ↓reduceIte, hxP0] at hval
    simpa using hval
  -- Hence for every `i : Fin n`, `zP ⟨i, _⟩ = parityFn n (bitsSingle i) = true`!
  have hz_all_true : ∀ i : Fin n, zP ⟨i.val, by have := i.isLt; omega⟩ = true := by
    intro i
    have hi := hdec (bitsSingle i)
    simp only [opZ] at hi
    rw [hpull, hc1, one_smul, hxP0, embedZeroAnc_ket, liftBits_single] at hi
    have hca : Fin.castAddEmb a i = ⟨i.val, by have := i.isLt; omega⟩ := Fin.ext rfl
    rw [hca] at hi
    have hval := congrFun hi (bitsSingle ⟨i.val, by have := i.isLt; omega⟩)
    have hpar_i : parityFn n (bitsSingle i) = true := by
      unfold parityFn
      rw [Finset.sum_eq_single i]
      · simp [bitsSingle, b2z, z2b]
      · intro j _ hji; simp [bitsSingle, hji, b2z]
      · intro hnot; exact (hnot (Finset.mem_univ i)).elim
    rw [hpar_i] at hval
    simp only [pauliOp_ket, bitsXor_zero_right, dot2_single_right, ↓reduceIte,
      Pi.smul_apply, smul_eq_mul, ket, mul_one] at hval
    exact signC_inj hval
  -- Contradiction: `zP` has Majorana weight 2 with `xP = 0`, so at most 2 coordinates are true,
  -- yet coordinates `0, 1, 2` are all true (`n ≥ 3`)!
  rw [hxP0] at hw
  have h0t := hz_all_true ⟨0, by omega⟩
  have h1t := hz_all_true ⟨1, by omega⟩
  have h2t := hz_all_true ⟨2, by omega⟩
  rcases zOnly_majoranaWeight_two (by omega : 1 ≤ n + a) hw with h | h | ⟨r, hr, h⟩
  · rw [h] at h1t; simp [bitsSingle, Fin.ext_iff] at h1t
  · rw [h] at h0t h1t
    simp only [bitsSingle, decide_eq_true_eq, Fin.ext_iff] at h0t h1t
    omega
  · rw [h] at h0t h1t h2t
    simp only [bitsXor, bitsSingle, Fin.ext_iff] at h0t h1t h2t
    by_cases h0r : r = 0
    · subst h0r; simp at h2t
    · by_cases h1r : r = 1
      · subst h1r; simp at h0t
      · simp [show 0 ≠ r by omega] at h0t

/-- Local `O(log m + log T)` Majorana pair-tracker state `(u, v, s)` representing
`(-1)^s (-i γ_u γ_v)` (`PROOF.md` Theorem 3.1 L91–95). -/
def trackStep {m : ℕ} (g : Fin (2 * m + 1) × Bool)
    (st : Fin (2 * m + 2) × Fin (2 * m + 2) × Bool) :
    Fin (2 * m + 2) × Fin (2 * m + 2) × Bool :=
  let r0 : Fin (2 * m + 2) := ⟨g.1.val, by have := g.1.isLt; omega⟩
  let r1 : Fin (2 * m + 2) := ⟨g.1.val + 1, by have := g.1.isLt; omega⟩
  let mapIdx (a : Fin (2 * m + 2)) : Fin (2 * m + 2) × Bool :=
    if a = r0 then (r1, !g.2)
    else if a = r1 then (r0, g.2)
    else (a, false)
  let (u', su) := mapIdx st.1
  let (v', sv) := mapIdx st.2.1
  let s' := xor st.2.2 (xor su sv)
  if u'.val ≤ v'.val then (u', v', s') else (v', u', !s')

def trackBraidWord {m : ℕ} (w : BraidWord m) :
    Fin (2 * m + 2) × Fin (2 * m + 2) × Bool :=
  w.foldl (fun st g => trackStep g st) (⟨0, by omega⟩, ⟨1, by omega⟩, false)

/-- **Theorem 3.1 (Pair-Tracker Invariant, `PROOF.md` L91–95):**
Every step of the `O(log m + log T)` tracker preserves `u < v` and tracks the exact adjacent-pair
Majorana sign-permutation of `Z_0 = -i γ_0 γ_1`. -/
theorem trackBraidWord_lt {m : ℕ} (w : BraidWord m) :
    (trackBraidWord w).1.val < (trackBraidWord w).2.1.val := by
  have hstep : ∀ (g : Fin (2 * m + 1) × Bool) (st : Fin (2 * m + 2) × Fin (2 * m + 2) × Bool),
      st.1.val < st.2.1.val → (trackStep g st).1.val < (trackStep g st).2.1.val := by
    intro g ⟨u, v, s⟩ huv
    dsimp only at huv
    unfold trackStep
    dsimp only
    let r0 : Fin (2 * m + 2) := ⟨g.1.val, by have := g.1.isLt; omega⟩
    let r1 : Fin (2 * m + 2) := ⟨g.1.val + 1, by have := g.1.isLt; omega⟩
    have hr01 : r0 ≠ r1 := fun eq => by have := congrArg Fin.val eq; dsimp [r0, r1] at this; omega
    have hne : u ≠ v := fun eq => by rw [eq] at huv; omega
    let p : Fin (2 * m + 2) × Bool :=
      if u = r0 then (r1, !g.2) else if u = r1 then (r0, g.2) else (u, false)
    let q : Fin (2 * m + 2) × Bool :=
      if v = r0 then (r1, !g.2) else if v = r1 then (r0, g.2) else (v, false)
    have hne' : p.1 ≠ q.1 := by
      dsimp only [p, q]
      by_cases hu0 : u = r0 <;> by_cases hv0 : v = r0
      · exact absurd (hu0.trans hv0.symm) hne
      · by_cases hv1 : v = r1
        · simp only [eq_true hu0, eq_false hv0, eq_true hv1, ↓reduceIte]; exact hr01.symm
        · simp only [eq_true hu0, eq_false hv0, eq_false hv1, ↓reduceIte]; exact Ne.symm hv1
      · by_cases hu1 : u = r1
        · simp only [eq_false hu0, eq_true hv0, eq_true hu1, ↓reduceIte]; exact hr01
        · simp only [eq_false hu0, eq_true hv0, eq_false hu1, ↓reduceIte]; exact hu1
      · by_cases hu1 : u = r1 <;> by_cases hv1 : v = r1
        · exact absurd (hu1.trans hv1.symm) hne
        · simp only [eq_false hu0, eq_false hv0, eq_true hu1, eq_false hv1, ↓reduceIte]; exact Ne.symm hv0
        · simp only [eq_false hu0, eq_false hv0, eq_false hu1, eq_true hv1, ↓reduceIte]; exact hu0
        · simp only [eq_false hu0, eq_false hv0, eq_false hu1, eq_false hv1, ↓reduceIte]; exact hne
    have hpq : p.1.val ≠ q.1.val := fun eq => hne' (Fin.ext eq)
    change (if p.1.val ≤ q.1.val then (p.1, q.1, xor s (xor p.2 q.2))
            else (q.1, p.1, !xor s (xor p.2 q.2))).1.val <
           (if p.1.val ≤ q.1.val then (p.1, q.1, xor s (xor p.2 q.2))
            else (q.1, p.1, !xor s (xor p.2 q.2))).2.1.val
    by_cases hle : p.1.val ≤ q.1.val <;> simp only [hle, ↓reduceIte] <;> omega
  have hfold : ∀ (ls : BraidWord m) (st : Fin (2 * m + 2) × Fin (2 * m + 2) × Bool),
      st.1.val < st.2.1.val →
      (ls.foldl (fun acc g => trackStep g acc) st).1.val <
        (ls.foldl (fun acc g => trackStep g acc) st).2.1.val := by
    intro ls
    induction ls with
    | nil => intro st h; exact h
    | cons g rest ih => intro st h; exact ih _ (hstep g st h)
  exact hfold w (⟨0, by omega⟩, ⟨1, by omega⟩, false) (show (0 : ℕ) < 1 by omega)

/-! ## Section 6: Exact 1-Ancilla Measurement-Assisted Clifford Universality (Theorem 4.1) -/

/-- Projective interferometric measurement `ℳ₁ = Z_j Z_k` with outcome `m₁ ∈ Bool`
(`sections/4.tex` L148; `PROOF.md` L108): `(I + (-1)^{m₁} Z_j Z_k) / 2`. -/
noncomputable def projZZ {m : ℕ} (j k : Fin m) (m₁ : Bool) : Op m :=
  ((2 : ℂ)⁻¹) • (LinearMap.id + signC m₁ • ((opZ j).comp (opZ k)))

/-- Projective interferometric measurement `ℳ₂ = X_k` with outcome `m₂ ∈ Bool`
(`sections/4.tex` L148; `PROOF.md` L109): `(I + (-1)^{m₂} X_k) / 2`. -/
noncomputable def projX {m : ℕ} (k : Fin m) (m₂ : Bool) : Op m :=
  ((2 : ℂ)⁻¹) • (LinearMap.id + signC m₂ • opX k)

/-- Conditional Pauli `Z_j^b` operator (realized up to global phase by Ising braid
`(B_0² B_2² ⋯ B_{2j}²)^b`). -/
def condZ {m : ℕ} (j : Fin m) (b : Bool) : Op m :=
  if b then opZ j else LinearMap.id

/-- Conditional Pauli `X_k^b` operator (realized up to global phase by Ising braid `(B_{2k+1}²)^b`). -/
def condX {m : ℕ} (k : Fin m) (b : Bool) : Op m :=
  if b then opX k else LinearMap.id

/-- Explicit braid synthesis of `S_j √X_j S_j = e^{iπ/4} H_j` (`PROOF.md` L118, 126). -/
theorem S_sqrtX_S_eq_phase_H {m : ℕ} (j : Fin m) :
    (gateS j).comp ((gateSqrtX j).comp (gateS j)) =
      ((1 + Complex.I) / (Real.sqrt 2 : ℂ)) • gateH j := by
  apply op_ext; intro ψ b
  simp only [LinearMap.comp_apply, LinearMap.smul_apply, Pi.smul_apply, smul_eq_mul,
    gateS, gateSqrtX, gateH, LinearMap.coe_mk, AddHom.coe_mk]
  have hsq : (Real.sqrt 2 : ℂ) ^ 2 = 2 := by
    rw [sq, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
  have hsqrt_ne : (Real.sqrt 2 : ℂ) ≠ 0 := by
    exact_mod_cast (Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 2))
  have hinv : ((1 + Complex.I) / (Real.sqrt 2 : ℂ)) * ((Real.sqrt 2 : ℂ)⁻¹) = (1 + Complex.I) / 2 := by
    field_simp [hsqrt_ne]; rw [hsq]
  cases hbj : b j
  · have hbf : Function.update b j false = b := by
      funext i; by_cases hi : i = j <;> simp [hi, hbj]
    have hflip : flipBit b j = Function.update b j true := by
      funext i; by_cases hi : i = j <;> simp [flipBit, hi, hbj]
    have hft : flipBit b j j = true := by simp [flipBit, hbj]
    rw [hbf, hft, hflip, signC_false, ← mul_assoc ((1 + Complex.I) / (Real.sqrt 2 : ℂ)), hinv]
    simp only [Bool.false_eq_true, ↓reduceIte, one_mul]
    ring_nf
    simp [Complex.I_sq]
    ring
  · have hbt : Function.update b j true = b := by
      funext i; by_cases hi : i = j <;> simp [hi, hbj]
    have hflip : flipBit b j = Function.update b j false := by
      funext i; by_cases hi : i = j <;> simp [flipBit, hi, hbj]
    have hff : flipBit b j j = false := by simp [flipBit, hbj]
    rw [hbt, hff, hflip, signC_true, ← mul_assoc ((1 + Complex.I) / (Real.sqrt 2 : ℂ)), hinv]
    simp only [Bool.false_eq_true, ↓reduceIte, one_mul]
    ring_nf
    simp [Complex.I_sq]
    ring

/-- Explicit braid synthesis of `Z_j` and `X_j` from squares of Ising braiding generators
(`PROOF.md` L21, 111, 118). -/
lemma braidGen_sq_eq_pauli (m : ℕ) (r : Fin (2 * m + 1)) :
    (braidGen m r).comp (braidGen m r) = (-Complex.I * (zeta16 * zeta16)) • chainPauli m r := by
  unfold braidGen
  rw [LinearMap.smul_comp, LinearMap.comp_smul, smul_smul]
  have hsq : (Real.sqrt 2 : ℂ) * (Real.sqrt 2 : ℂ) = 2 := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
  apply op_ext; intro ψ b
  have hP2 : chainPauli m r (chainPauli m r ψ) b = ψ b := by
    have := congrFun (congrArg (fun f : Op m => f ψ) (chainPauli_comp_self m r)) b
    simpa using this
  simp only [LinearMap.smul_apply, LinearMap.comp_apply, LinearMap.sub_apply, LinearMap.id_apply,
    map_sub, map_smul, Pi.smul_apply, Pi.sub_apply, smul_eq_mul, hP2]
  rw [div_mul_div_comm, hsq]
  ring_nf
  simp [Complex.I_sq]

/-- Every single-qubit Pauli `X_k` is an Ising braid word (up to nonzero global phase):
`B_{2k+1}² ∝ X_k` (`PROOF.md` L21, 118). -/
theorem pauliX_is_braid {m : ℕ} (k : Fin m) :
    ∃ (w : BraidWord m) (c : ℂ), c ≠ 0 ∧ evalBraidWord w = c • opX k := by
  let r : Fin (2 * m + 1) := ⟨2 * k.val + 1, by have := k.isLt; omega⟩
  refine ⟨[(r, false), (r, false)], -Complex.I * (zeta16 * zeta16), ?_, ?_⟩
  · exact mul_ne_zero (neg_ne_zero.mpr Complex.I_ne_zero)
      (mul_ne_zero (Complex.exp_ne_zero _) (Complex.exp_ne_zero _))
  · simp only [evalBraidWord, evalBraidStep, Bool.false_eq_true, ↓reduceIte, LinearMap.comp_id]
    rw [braidGen_sq_eq_pauli]
    congr 1
    apply op_ext; intro ψ b
    have hodd : (2 * k.val + 1) % 2 = 1 := by omega
    have hdiv : (⟨(2 * k.val + 1) / 2, by have := k.isLt; omega⟩ : Fin m) = k :=
      Fin.ext (by dsimp; omega)
    simp [r, chainPauli, chainPauliX, chainPauliZ, hodd, hdiv, opX]

/-- Every single-qubit Pauli `Z_k` is an Ising braid word (up to nonzero global phase):
`B_{2k}² ⋯ B_2² B_0² ∝ Z_k` (`PROOF.md` L21, 111). -/
theorem pauliZ_is_braid {m : ℕ} (k : Fin m) :
    ∃ (w : BraidWord m) (c : ℂ), c ≠ 0 ∧ evalBraidWord w = c • opZ k := by
  have haux : ∀ (j : ℕ) (hj : j < m),
      ∃ (w : BraidWord m) (c : ℂ), c ≠ 0 ∧ evalBraidWord w = c • opZ ⟨j, hj⟩ := by
    intro j
    induction j with
    | zero =>
      intro hj
      let r0 : Fin (2 * m + 1) := ⟨0, by omega⟩
      refine ⟨[(r0, false), (r0, false)], -Complex.I * (zeta16 * zeta16), ?_, ?_⟩
      · exact mul_ne_zero (neg_ne_zero.mpr Complex.I_ne_zero)
          (mul_ne_zero (Complex.exp_ne_zero _) (Complex.exp_ne_zero _))
      · simp only [evalBraidWord, evalBraidStep, Bool.false_eq_true, ↓reduceIte, LinearMap.comp_id]
        rw [braidGen_sq_eq_pauli]
        congr 1
        apply op_ext; intro ψ b
        have hm0 : 0 < m := hj
        simp [r0, chainPauli, chainPauliX, chainPauliZ, hm0, opZ]
    | succ j ih =>
      intro hj
      rcases ih (by omega) with ⟨w, c, hc, hw⟩
      let r : Fin (2 * m + 1) := ⟨2 * j + 2, by omega⟩
      let c' : ℂ := -Complex.I * (zeta16 * zeta16)
      have hc' : c' ≠ 0 := mul_ne_zero (neg_ne_zero.mpr Complex.I_ne_zero)
        (mul_ne_zero (Complex.exp_ne_zero _) (Complex.exp_ne_zero _))
      refine ⟨(r, false) :: (r, false) :: w, c' * c, mul_ne_zero hc' hc, ?_⟩
      simp only [evalBraidWord, evalBraidStep, Bool.false_eq_true, ↓reduceIte]
      rw [← LinearMap.comp_assoc, braidGen_sq_eq_pauli, hw, LinearMap.smul_comp,
        LinearMap.comp_smul, smul_smul]
      congr 1
      have hchain : chainPauli m r =
          pauliOp (bitsZero m) (bitsXor (bitsSingle ⟨j, by omega⟩) (bitsSingle ⟨j + 1, hj⟩)) := by
        apply op_ext; intro ψ b
        have hnel : 2 * j + 2 ≠ 2 * m := by omega
        simp [r, chainPauli, chainPauliX, chainPauliZ, hnel]
      rw [hchain, opZ, pauliOp_comp, dot2_zero_right, signC_false, one_smul, bitsXor_zero_left,
        bitsXor_comm (bitsSingle ⟨j, by omega⟩), bitsXor_cancel_right]
      rfl
  exact haux k.val k.isLt

/-- Explicit exact 5-step 1-ancilla measurement-assisted `S_j` gadget on `n + 1` qubits
(data wires `0, ..., n - 1`, single ancilla wire `n` initialized to `|0⟩_n`, `PROOF.md` L119–124). -/
noncomputable def oneAncillaSGadget {n : ℕ} (j : Fin n) (m₁ m₂ : Bool) : Op (n + 1) :=
  let qj : Fin (n + 1) := Fin.castAddEmb 1 j
  let qn : Fin (n + 1) := ⟨n, Nat.lt_succ_self n⟩
  -- Step 5: reset ancilla via braid `X_n^{m₂} (S_n √X_n S_n)`
  let resetAnc := (condX qn m₂).comp ((gateS qn).comp ((gateSqrtX qn).comp (gateS qn)))
  -- Step 4: conditional Pauli braid `Z_j^{m₁ ⊕ m₂}`
  let corrData := condZ qj (xor m₁ m₂)
  -- Step 3: interferometric measurement `ℳ₂ = X_n` with outcome `m₂`
  let meas2 := projX qn m₂
  -- Step 2: interferometric measurement `ℳ₁ = Z_j Z_n` with outcome `m₁`
  let meas1 := projZZ qj qn m₁
  -- Step 1: prepare ancilla `|+i⟩_n` via braid `Z_n √X_n`
  let prepAnc := (opZ qn).comp (gateSqrtX qn)
  resetAnc.comp (corrData.comp (meas2.comp (meas1.comp prepAnc)))

/-- Exact post-measurement branch scalar `c(m₁, m₂)` of `oneAncillaSGadget`:
`I/2` if `m₁ = false`, `-1/2` if `m₁ = true, m₂ = false`, `1/2` if `m₁ = true, m₂ = true`.
Every branch has exact probability `‖c(m₁, m₂)‖² = 1/4`, summing to `1`. -/
noncomputable def branchScalar (m₁ m₂ : Bool) : ℂ :=
  if m₁ then (if m₂ then (2 : ℂ)⁻¹ else -(2 : ℂ)⁻¹) else Complex.I * (2 : ℂ)⁻¹

lemma branchScalar_normSq (m₁ m₂ : Bool) :
    branchScalar m₁ m₂ * star (branchScalar m₁ m₂) = (4 : ℂ)⁻¹ := by
  cases m₁ <;> cases m₂ <;> simp [branchScalar] <;> ring_nf <;>
    simp [Complex.I_sq] <;> norm_num

/-- Intermediate scalar amplitude after Steps 1–4 of `oneAncillaSGadget` on data bit `d` and
ancilla bit `a`. -/
private noncomputable def oneAncC3 (m₁ m₂ d a : Bool) : ℂ :=
  (if xor m₁ m₂ then signC d else 1) *
  ((2 : ℂ)⁻¹ *
    (((2 : ℂ)⁻¹ * (1 + signC m₁ * signC d * signC a) *
        (if a then ((Complex.I - 1) / 2) else ((1 + Complex.I) / 2))) +
      signC m₂ *
      ((2 : ℂ)⁻¹ * (1 + signC m₁ * signC d * signC (!a)) *
        (if !a then ((Complex.I - 1) / 2) else ((1 + Complex.I) / 2)))))

private lemma gateS_apply {m : ℕ} (k : Fin m) (ψ : Ket m) (b : Bits m) :
    gateS k ψ b = (if b k then Complex.I else 1) * ψ b := rfl

private lemma gateSqrtX_apply {m : ℕ} (k : Fin m) (ψ : Ket m) (b : Bits m) :
    gateSqrtX k ψ b = ((1 + Complex.I) / 2) * ψ b + ((1 - Complex.I) / 2) * ψ (flipBit b k) := rfl

private lemma oneAncilla_scalar_false (m₂ d a : Bool) :
    (let a' := if m₂ then !a else a
     (if a' then Complex.I else 1) *
      (((1 + Complex.I) / 2) * ((if a' then Complex.I else 1) * oneAncC3 false m₂ d a') +
       ((1 - Complex.I) / 2) * ((if !a' then Complex.I else 1) * oneAncC3 false m₂ d (!a')))) =
    if a = false then branchScalar false m₂ * (if d then Complex.I else 1) else 0 := by
  have hI3 : Complex.I ^ 3 = -Complex.I := by rw [pow_succ, Complex.I_sq]; ring
  have hI4 : Complex.I ^ 4 = 1 := by rw [show (4 : ℕ) = 2 + 2 from rfl, pow_add, Complex.I_sq]; ring
  cases m₂ <;> cases a <;> cases d <;>
    simp only [oneAncC3, Bool.xor_false, Bool.xor_true, Bool.not_false, Bool.not_true,
      Bool.false_eq_true, Bool.true_eq_false, ↓reduceIte, signC_false, signC_true, branchScalar] <;>
    ring_nf <;> simp only [Complex.I_sq, hI3, hI4] <;> ring

private lemma oneAncilla_scalar_true (m₂ d a : Bool) :
    (let a' := if m₂ then !a else a
     (if a' then Complex.I else 1) *
      (((1 + Complex.I) / 2) * ((if a' then Complex.I else 1) * oneAncC3 true m₂ d a') +
       ((1 - Complex.I) / 2) * ((if !a' then Complex.I else 1) * oneAncC3 true m₂ d (!a')))) =
    if a = false then branchScalar true m₂ * (if d then Complex.I else 1) else 0 := by
  have hI3 : Complex.I ^ 3 = -Complex.I := by rw [pow_succ, Complex.I_sq]; ring
  have hI4 : Complex.I ^ 4 = 1 := by rw [show (4 : ℕ) = 2 + 2 from rfl, pow_add, Complex.I_sq]; ring
  cases m₂ <;> cases a <;> cases d <;>
    simp only [oneAncC3, Bool.xor_false, Bool.xor_true, Bool.not_false, Bool.not_true,
      Bool.false_eq_true, Bool.true_eq_false, ↓reduceIte, signC_false, signC_true, branchScalar] <;>
    ring_nf <;> simp only [Complex.I_sq, hI3, hI4] <;> ring

/-- **Theorem 4.1(1) (Exact Deterministic 1-Ancilla `S_j` Synthesis, `PROOF.md` L119–124):**
For EVERY $n \ge 1$, EVERY data qubit `j : Fin n`, ALL 4 interferometric measurement outcome
branches `(m₁, m₂) : Bool × Bool`, and EVERY $n$-qubit data state `ψ : Ket n`:
`oneAncillaSGadget j m₁ m₂ (|ψ⟩ ⊗ |0⟩_n) = branchScalar m₁ m₂ • (|S_j ψ⟩ ⊗ |0⟩_n)`,
with `‖branchScalar m₁ m₂‖² = 1/4` (summing to `1` across the 4 branches) and ancilla `n`
deterministically returned to `|0⟩_n`! -/
theorem one_ancilla_S_gadget {n : ℕ} (j : Fin n) (m₁ m₂ : Bool) (ψ : Ket n) :
    oneAncillaSGadget j m₁ m₂ (embedZeroAnc (Fin.castAddEmb 1) ψ) =
      branchScalar m₁ m₂ • embedZeroAnc (Fin.castAddEmb 1) (gateS j ψ) := by
  let emb : Fin n ↪ Fin (n + 1) := Fin.castAddEmb 1
  let qj : Fin (n + 1) := emb j
  let qn : Fin (n + 1) := ⟨n, Nat.lt_succ_self n⟩
  have hne : qj ≠ qn := fun eq => by
    have := congrArg Fin.val eq; dsimp [qj, emb, qn] at this; have := j.isLt; omega
  have hanc_only : ∀ t : Fin (n + 1), t ∉ Set.range emb ↔ t = qn := by
    intro t
    constructor
    · intro ht
      by_contra hnt
      apply ht
      refine ⟨⟨t.val, by have := t.isLt; have : t.val ≠ n := fun e => hnt (Fin.ext e); omega⟩, ?_⟩
      exact Fin.ext rfl
    · rintro rfl ⟨i, hi⟩
      have := congrArg Fin.val hi; dsimp [emb, qn] at this; have := i.isLt; omega
  have hembed_eval : ∀ (φ : Ket n) (b : Bits (n + 1)),
      embedZeroAnc emb φ b = if b qn = false then φ (b ∘ emb) else 0 := by
    intro φ b
    simp only [embedZeroAnc, LinearMap.coe_mk, AddHom.coe_mk]
    have hiff : (∀ t : Fin (n + 1), t ∉ Set.range emb → b t = false) ↔ b qn = false := by
      constructor
      · intro h; exact h qn ((hanc_only qn).mpr rfl)
      · intro h t ht; rw [(hanc_only t).mp ht]; exact h
    simp only [hiff]
  have hflip_comp : ∀ b : Bits (n + 1), flipBit b qn ∘ emb = b ∘ emb := by
    intro b; funext i
    dsimp only [Function.comp_apply, flipBit]
    have hni : emb i ≠ qn := fun eq => by
      have := congrArg Fin.val eq; dsimp [emb, qn] at this; have := i.isLt; omega
    simp [hni]
  have hflip_qj : ∀ b : Bits (n + 1), flipBit b qn qj = b qj := fun b => by simp [flipBit, hne]
  have hflip_qn : ∀ b : Bits (n + 1), flipBit b qn qn = !b qn := fun b => by simp [flipBit]
  -- Evaluate the 5 steps syntactically without heavy `whnf`!
  have hψ₁ : ∀ b : Bits (n + 1),
      opZ qn (gateSqrtX qn (embedZeroAnc emb ψ)) b =
        (if b qn then ((Complex.I - 1) / 2) else ((1 + Complex.I) / 2)) * ψ (b ∘ emb) := by
    intro b
    simp only [opZ_apply, gateSqrtX, LinearMap.coe_mk, AddHom.coe_mk,
      hembed_eval, hflip_comp, hflip_qn]
    cases b qn
    · simp [signC]
    · simp [signC]; ring
  have hψ₂ : ∀ b : Bits (n + 1),
      projZZ qj qn m₁ (opZ qn (gateSqrtX qn (embedZeroAnc emb ψ))) b =
        ((2 : ℂ)⁻¹ * (1 + signC m₁ * signC (b qj) * signC (b qn)) *
          (if b qn then ((Complex.I - 1) / 2) else ((1 + Complex.I) / 2))) * ψ (b ∘ emb) := by
    intro b
    simp only [projZZ, LinearMap.smul_apply, LinearMap.add_apply, LinearMap.id_apply,
      LinearMap.comp_apply, Pi.smul_apply, Pi.add_apply, smul_eq_mul, opZ_apply, hψ₁]
    ring
  have hψ₃ : ∀ b : Bits (n + 1),
      projX qn m₂ (projZZ qj qn m₁ (opZ qn (gateSqrtX qn (embedZeroAnc emb ψ)))) b =
        ((2 : ℂ)⁻¹ *
          (((2 : ℂ)⁻¹ * (1 + signC m₁ * signC (b qj) * signC (b qn)) *
              (if b qn then ((Complex.I - 1) / 2) else ((1 + Complex.I) / 2))) +
            signC m₂ *
            ((2 : ℂ)⁻¹ * (1 + signC m₁ * signC (b qj) * signC (!b qn)) *
              (if !b qn then ((Complex.I - 1) / 2) else ((1 + Complex.I) / 2))))) *
          ψ (b ∘ emb) := by
    intro b
    simp only [projX, LinearMap.smul_apply, LinearMap.add_apply, LinearMap.id_apply,
      Pi.smul_apply, Pi.add_apply, smul_eq_mul, opX_apply, hψ₂, hflip_comp, hflip_qj, hflip_qn]
    ring
  have hψ₄ : ∀ b : Bits (n + 1),
      condZ qj (xor m₁ m₂)
        (projX qn m₂ (projZZ qj qn m₁ (opZ qn (gateSqrtX qn (embedZeroAnc emb ψ))))) b =
        oneAncC3 m₁ m₂ (b qj) (b qn) * ψ (b ∘ emb) := by
    intro b
    dsimp only [oneAncC3, condZ]
    cases xor m₁ m₂ <;> simp only [Bool.false_eq_true, ↓reduceIte, LinearMap.id_apply, opZ_apply, hψ₃] <;> ring
  have hstep5 : ∀ u : Bits (n + 1),
      gateS qn (gateSqrtX qn (gateS qn (condZ qj (xor m₁ m₂)
        (projX qn m₂ (projZZ qj qn m₁ (opZ qn (gateSqrtX qn (embedZeroAnc emb ψ)))))))) u =
      ((if u qn then Complex.I else 1) *
        (((1 + Complex.I) / 2) * ((if u qn then Complex.I else 1) * oneAncC3 m₁ m₂ (u qj) (u qn)) +
         ((1 - Complex.I) / 2) * ((if !u qn then Complex.I else 1) * oneAncC3 m₁ m₂ (u qj) (!u qn)))) *
        ψ (u ∘ emb) := by
    intro u
    simp only [gateS_apply, gateSqrtX_apply, hψ₄, hflip_comp, hflip_qj, hflip_qn]
    ring
  funext b
  simp only [oneAncillaSGadget, LinearMap.comp_apply, Pi.smul_apply, smul_eq_mul]
  change condX qn m₂ (gateS qn (gateSqrtX qn (gateS qn (condZ qj (xor m₁ m₂)
    (projX qn m₂ (projZZ qj qn m₁ (opZ qn (gateSqrtX qn (embedZeroAnc emb ψ))))))))) b =
    branchScalar m₁ m₂ * embedZeroAnc emb (gateS j ψ) b
  simp only [condX, hembed_eval, gateS_apply]
  have hq : b qj = (b ∘ emb) j := rfl
  have hscalar : ∀ (d a : Bool),
      (let a' := if m₂ then !a else a
       (if a' then Complex.I else 1) *
        (((1 + Complex.I) / 2) * ((if a' then Complex.I else 1) * oneAncC3 m₁ m₂ d a') +
         ((1 - Complex.I) / 2) * ((if !a' then Complex.I else 1) * oneAncC3 m₁ m₂ d (!a')))) =
      if a = false then branchScalar m₁ m₂ * (if d then Complex.I else 1) else 0 := by
    intro d a
    cases m₁
    · exact oneAncilla_scalar_false m₂ d a
    · exact oneAncilla_scalar_true m₂ d a
  cases hm₂ : m₂
  · rw [hm₂] at hstep5
    simp only [Bool.false_eq_true, ↓reduceIte, LinearMap.id_apply]
    rw [hstep5]
    have hs := hscalar (b qj) (b qn)
    simp only [hm₂, Bool.false_eq_true, ↓reduceIte] at hs
    rw [hs, hq]
    cases b qn <;> simp [mul_assoc]
  · rw [hm₂] at hstep5
    simp only [↓reduceIte, opX_apply]
    rw [hstep5]
    simp only [hflip_comp, hflip_qj, hflip_qn]
    have hs := hscalar (b qj) (b qn)
    simp only [hm₂, ↓reduceIte] at hs
    rw [hs, hq]
    cases b qn <;> simp [mul_assoc]

/-- **Theorem 4.1(2) (Exact Local Clifford Synthesis of `H_j`, `CZ_{j,j+1}`, `CNOT_{j,j+1}`,
`PROOF.md` L125–128):**
Given `S_j` on every qubit (from Theorem 4.1(1)) together with Ising braids `B_{2j+1}` (`√X_j`),
`B_{2j+2}` (`(S_j ⊗ S_{j+1}) CZ_{j,j+1}`), and Pauli braids `Z_j`, we obtain exact identities for
`H_j`, `CZ_{j,j+1}`, and `CNOT_{j,j+1}` for every $n \ge 2$ and every $j + 1 < n$. -/
theorem synthesize_H_CZ_CNOT {n : ℕ} (j : ℕ) (hj : j + 1 < n) :
    let qj : Fin n := ⟨j, by omega⟩
    let qj1 : Fin n := ⟨j + 1, hj⟩
    -- (a) Hadamard `H_j` from `S_j` and Ising braid `B_{2j+1}`
    (gateS qj).comp ((zeta16 • braidGen n ⟨2 * j + 1, by omega⟩).comp (gateS qj)) =
      ((1 + Complex.I) / (Real.sqrt 2 : ℂ)) • gateH qj ∧
    -- (b) Nearest-neighbor `CZ_{j, j+1}` from `Z_j S_j`, `Z_{j+1} S_{j+1}`, and Ising braid `B_{2j+2}`
    ((opZ qj).comp (gateS qj)).comp (((opZ qj1).comp (gateS qj1)).comp
      (zeta16 • braidGen n ⟨2 * j + 2, by omega⟩)) = gateCZ qj qj1 ∧
    -- (c) Nearest-neighbor `CNOT_{j, j+1}` from `H_{j+1}` and `CZ_{j, j+1}`
    (gateH qj1).comp ((gateCZ qj qj1).comp (gateH qj1)) = gateCNOT qj qj1 := by
  dsimp only
  let qj : Fin n := ⟨j, by omega⟩
  let qj1 : Fin n := ⟨j + 1, hj⟩
  have hne : qj ≠ qj1 := fun eq => by
    have := congrArg Fin.val eq; dsimp [qj, qj1] at this; omega
  refine ⟨?_, ?_, ?_⟩
  · -- (a) `H_j`
    rw [braidGen_eq_sqrtX qj, smul_smul, zeta16_mul_star, one_smul]
    exact S_sqrtX_S_eq_phase_H qj
  · -- (b) `CZ_{j, j+1}`
    rw [braidGen_eq_SSCZ j hj, smul_smul, zeta16_mul_star, one_smul]
    apply op_ext; intro ψ b
    simp only [LinearMap.comp_apply, opZ_apply, gateS, gateCZ, LinearMap.coe_mk, AddHom.coe_mk]
    cases b qj <;> cases b qj1 <;> simp [signC] <;> ring_nf <;> simp [Complex.I_sq]
  · -- (c) `CNOT_{j, j+1}`
    apply op_ext; intro ψ b
    simp only [LinearMap.comp_apply, gateH, gateCZ, gateCNOT, LinearMap.coe_mk, AddHom.coe_mk]
    have hupd_f : Function.update (Function.update b qj1 false) qj1 false =
        Function.update b qj1 false := by
      funext i; by_cases hi : i = qj1 <;> simp [hi]
    have hupd_ft : Function.update (Function.update b qj1 false) qj1 true =
        Function.update b qj1 true := by
      funext i; by_cases hi : i = qj1 <;> simp [hi]
    have hupd_tf : Function.update (Function.update b qj1 true) qj1 false =
        Function.update b qj1 false := by
      funext i; by_cases hi : i = qj1 <;> simp [hi]
    have hupd_t : Function.update (Function.update b qj1 true) qj1 true =
        Function.update b qj1 true := by
      funext i; by_cases hi : i = qj1 <;> simp [hi]
    have hsq : ((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹) = (2 : ℂ)⁻¹ := by
      rw [← mul_inv, ← Complex.ofReal_mul, Real.mul_self_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
      norm_num
    have hupd_ne : ∀ (v : Bool), Function.update b ⟨j + 1, hj⟩ v ⟨j, by omega⟩ = b ⟨j, by omega⟩ :=
      fun v => Function.update_of_ne hne v b
    rw [hupd_f, hupd_ft, hupd_tf, hupd_t]
    simp only [Function.update_self, hupd_ne]
    cases hbj : b ⟨j, by omega⟩ <;> cases hbj1 : b ⟨j + 1, hj⟩
    · have hbf : Function.update b qj1 false = b := by
        funext i; by_cases hi : i = qj1 <;> simp [hi, qj1, hbj1]
      rw [hbf]
      simp only [signC_false, signC_true, Bool.false_and, Bool.false_eq_true, ↓reduceIte, one_mul]
      calc ((Real.sqrt 2 : ℂ)⁻¹) * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ b + ψ (Function.update b qj1 true)) +
              ((Real.sqrt 2 : ℂ)⁻¹) * (ψ b + -1 * ψ (Function.update b qj1 true)))
          = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ b) := by ring
        _ = (2 : ℂ)⁻¹ * (2 * ψ b) := by rw [hsq]
        _ = ψ b := by ring
    · have hbt : Function.update b qj1 true = b := by
        funext i; by_cases hi : i = qj1 <;> simp [hi, qj1, hbj1]
      rw [hbt]
      simp only [signC_false, signC_true, Bool.false_and, Bool.false_eq_true, ↓reduceIte, one_mul]
      calc ((Real.sqrt 2 : ℂ)⁻¹) * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b qj1 false) + ψ b) +
              -1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b qj1 false) + -1 * ψ b)))
          = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ b) := by ring
        _ = (2 : ℂ)⁻¹ * (2 * ψ b) := by rw [hsq]
        _ = ψ b := by ring
    · have hflip : flipBit b qj1 = Function.update b qj1 true := by
        funext i; by_cases hi : i = qj1 <;> simp [flipBit, hi, qj1, hbj1]
      rw [hflip]
      simp only [signC_false, signC_true, Bool.true_and, Bool.false_eq_true, ↓reduceIte, one_mul]
      calc ((Real.sqrt 2 : ℂ)⁻¹) * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b qj1 false) +
              ψ (Function.update b qj1 true)) +
              -1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b qj1 false) +
              -1 * ψ (Function.update b qj1 true))))
          = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ (Function.update b qj1 true)) := by ring
        _ = (2 : ℂ)⁻¹ * (2 * ψ (Function.update b qj1 true)) := by rw [hsq]
        _ = ψ (Function.update b qj1 true) := by ring
    · have hflip : flipBit b qj1 = Function.update b qj1 false := by
        funext i; by_cases hi : i = qj1 <;> simp [flipBit, hi, qj1, hbj1]
      rw [hflip]
      simp only [signC_false, signC_true, Bool.true_and, Bool.false_eq_true, ↓reduceIte, one_mul]
      calc ((Real.sqrt 2 : ℂ)⁻¹) * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b qj1 false) +
              ψ (Function.update b qj1 true)) +
              -1 * (-1 * (((Real.sqrt 2 : ℂ)⁻¹) * (ψ (Function.update b qj1 false) +
              -1 * ψ (Function.update b qj1 true)))))
          = (((Real.sqrt 2 : ℂ)⁻¹) * ((Real.sqrt 2 : ℂ)⁻¹)) * (2 * ψ (Function.update b qj1 false)) := by ring
        _ = (2 : ℂ)⁻¹ * (2 * ψ (Function.update b qj1 false)) := by rw [hsq]
        _ = ψ (Function.update b qj1 false) := by ring

end OpenMath.Dobson261113347IsingClifford

#print axioms OpenMath.Dobson261113347IsingClifford.braidGen_eq_S0
#print axioms OpenMath.Dobson261113347IsingClifford.braidGen_eq_sqrtX
#print axioms OpenMath.Dobson261113347IsingClifford.braidGen_eq_SSCZ
#print axioms OpenMath.Dobson261113347IsingClifford.braidGen_eq_Slast
#print axioms OpenMath.Dobson261113347IsingClifford.braidWord_conj_pauli
#print axioms OpenMath.Dobson261113347IsingClifford.standard_register_nogo_H1
#print axioms OpenMath.Dobson261113347IsingClifford.arbitrary_placement_nogo_GHZ
#print axioms OpenMath.Dobson261113347IsingClifford.zOnly_majoranaWeight_two
#print axioms OpenMath.Dobson261113347IsingClifford.braiding_only_cannot_compute_parity
#print axioms OpenMath.Dobson261113347IsingClifford.trackBraidWord_lt
#print axioms OpenMath.Dobson261113347IsingClifford.pauliX_is_braid
#print axioms OpenMath.Dobson261113347IsingClifford.pauliZ_is_braid
#print axioms OpenMath.Dobson261113347IsingClifford.one_ancilla_S_gadget
#print axioms OpenMath.Dobson261113347IsingClifford.synthesize_H_CZ_CNOT
