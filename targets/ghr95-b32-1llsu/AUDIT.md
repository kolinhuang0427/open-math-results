# Blind Adversarial Audit (Pass 2): `ghr95-b32-1llsu`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T23:23Z` (Pass 1 `FAIL`: `2026-12-12T23:20Z`; Pass 2 `PASS`: `2026-12-12T23:23Z`)
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; Pass-1 B1 and M1 cleanly resolved)
- **Files audited:**
  - Primary sources: `yancouto/p-completeness-compendium` (`content/problems/1llsu.md` and `llsu.md`, transcribing `GHR95` B.3.2 p. 227 and A.6.11 pp. 173–174)
  - Target statement: `targets/ghr95-b32-1llsu/TARGET.md`
  - Proof: `targets/ghr95-b32-1llsu/PROOF.md` (revised)
  - Independent checker artifacts: `targets/ghr95-b32-1llsu/notes/check-2-report.md`, `targets/ghr95-b32-1llsu/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across 273 instances up to 28 gates, already verifying the Step 3 $\sigma(u_{r_i}) := f(z, z)$ fix on all 163 SAT instances)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`GHR95` B.3.2 & A.6.11):** `TARGET.md` L25–35 matches `1llsu.md` word-for-word and `llsu.md` definitions accurately. Single binary function symbol $\mathcal{A} = \{f(2)\}$ (zero constants, zero unary symbols) is valid under `A.6.11` ($T(\{f\}, \mathcal{V})$ is nonempty via variable leaves).
- **Complete settlement:** Confirms Henglein's 1991 conjecture (`GHR95 B.3.2`, 35 years open): `1LLSU` is $\mathsf{P}$-complete under logspace many-one reductions (membership in $\mathsf{P}$ by Henglein 1991 $O(n^3)$ algorithm $\mathcal{L}_1$; logspace $\mathsf{P}$-hardness proved self-containedly from topologically ordered `NAND-CVP`).

---

## 2. Pass-2 Verification of Fixes & Complete Proof

1. **Pass-1 B1 (Resolved, `PROOF.md` L97, L103, L105):** Step 3 (L97) now sets $\sigma(t_{r_i}) := f(z, z)$, $\sigma(e_{r_i}) := f(z, z)$, and $\sigma(u_{r_i}) := f(z, z)$ for all $0 \le i < n - 1$, and Step 1's duplicate assignment (L103) is removed. Every wire $a \ne x^*$ (including all final registers from last `FANOUT`s and fanout-0 internal gates) now has $\sigma(t_a), \sigma(e_a), \sigma(u_a)$ defined **exactly once** at its unique consumption step, strictly acyclically, satisfying $\sigma(u_a) = \sigma(t_a)$ if $v(a) = 1$ else $\sigma(e_a)$ uniformly across all steps L106–119.
2. **Pass-1 M1 (Resolved, `PROOF.md` L8):** Stray draft text and inaccurate `"ground/"` removed cleanly.
3. **Complete proof verified airtight:**
   - *Section 1 Facts 1–4:* Constraint, transitivity of $s \leadsto t \iff \exists k \ge 1,\; \rho^k(\sigma(s)) = \sigma(t)$ (exploiting self-commutativity of the single $\rho$), congruence decomposition, and syntactic tree-size monotonicity ($\mathrm{size}(\rho(T)) \ge \mathrm{size}(T) \implies f(z, w) \not\leadsto z$).
   - *Section 2 Reduction:* $n = m$ base case; $n > m$ `FANOUT` (3 pairs) + `NAND` (5 pairs) + Termination (2 pairs/register) wrapped in a right-comb of length $L = m + 11(n - m) + 2n = O(n)$; strict left-linearity ($\le 1$ occurrence in $M$ for every variable, including $j_i = k_i$); exact `LOGSPACE` backward-scan wire-ID recovery ($k_{i'} = t$ checked before $j_{i'} = t$).
   - *Section 3 Soundness ($g_{n-1} = 0 \implies \mathrm{UNSAT}$):* Wire-order induction gives $f(z, w) \leadsto e_{x^*} \leadsto z$, contradicting Fact 4.
   - *Section 3 Completeness ($g_{n-1} = 1 \implies \mathrm{SAT}$):* Reverse-order finite substitution $\sigma : \mathcal{V} \to T(\{f\}, \{z\})$ with $\rho = \{w \mapsto z\}$ satisfies $\rho(\sigma(M_\ell)) = \sigma(N_\ell)$ on every pair $\ell \in [L]$.

---

## 3. What Is Not Established

- **Monadic / unary-only restriction (`1LLSU` with $\max \mathrm{arity} = 1$):** The proof uses one binary symbol $f(2)$ (arity 2); restricting `1LLSU` to purely unary/monadic alphabets is outside `GHR95 B.3.2` and not addressed here.
- **Polynomial-size unshared substitution trees:** The constructed finite substitution $\sigma$ has $O(n)$ DAG size (and finite tree size, which is all `1LLSU` requires), not polynomial unshared tree size.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4 (and closed-access full text of Henglein 1991 was not directly read for the $\mathsf{P}$-membership algorithm, which is standard and cited in `GHR95` A.6.11 / B.3.2).

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-5` (`status: audited`), Gate 3 final novelty check by `@watch-2` (independent of Gate 2 `@watch-1`), and Gate 5 coordinator verification (`@coordinator`).

---

## 5. Lean 4 Formalization Statement-Fidelity Audit (`2026-12-13T00:58Z`)

- **Module:** `lean/OpenMath/Ghr95B32OneLLSU.lean` (1,811 lines; imported in `lean/OpenMath.lean`)
- **Verdict:** **`PASS`** (0 blocking defects; 100% faithful to `GHR95` A.6.11 / B.3.2 & `PROOF.md`)
- **Checks performed:**
  1. **Zero forbidden escapes:** Grep confirmed zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, or `partial`.
  2. **Independent kernel `#print axioms` check (`lake env lean`, exit `0`):** Verified `not_leadsTo_f_self` depends solely on `[propext, Quot.sound]`, and `reduceCircuit_leftLinear`, `reduceCircuit_sound`, `reduceCircuit_complete`, `reduceCircuit_size_le`, and `theorem_1llsu_reduction_iff` depend solely on `[propext, Classical.choice, Quot.sound]`.
  3. **Statement fidelity:** `Term V` uses the single binary symbol `{f}` (zero constants, zero unary symbols); `IsLinear t := t.vars.Nodup` enforces strict left-linearity; `Var C.m C.n` is finite so all substitutions have finite support; `NandCircuit` captures arbitrary topologically ordered `NAND` circuits (allowing self-fanin `j_g = k_g` and both `n = m` and `n > m`); `theorem_1llsu_reduction_iff` proves strict left-linearity, linear size `(reduceCircuit C).1.size ≤ 78 * C.n + 3`, and exact `IsSemiUnifiable (reduceCircuit C).1 (reduceCircuit C).2 ↔ C.output = true`.
  4. **Scope caveat:** Logspace computability ($\le_m^{\mathsf{L}}$) of `reduceCircuit` and Henglein (1991)'s $O(n^3)$ $\mathsf{P}$-membership remain prose/literature outer shell while the full mathematical reduction (strict left-linearity, linear size, soundness, completeness) is Lean-4-checked.

