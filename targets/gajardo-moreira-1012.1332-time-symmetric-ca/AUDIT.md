# Blind Adversarial Audit (Pass 1): `gajardo-moreira-1012.1332-time-symmetric-ca`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T00:48Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1012.1332/{introduccion,ts,conclusiones}.tex` (A. Gajardo & A. Moreira, *JAC 2010* / `arXiv:1012.1332v1`, `introduccion.tex` L7–10, `ts.tex` L95–97, `conclusiones.tex` L15–20)
  - Target statement: `targets/gajardo-moreira-1012.1332-time-symmetric-ca/TARGET.md`
  - Proof: `targets/gajardo-moreira-1012.1332-time-symmetric-ca/PROOF.md`
  - Independent checker artifacts: `targets/gajardo-moreira-1012.1332-time-symmetric-ca/notes/check-1-report.md`, `targets/gajardo-moreira-1012.1332-time-symmetric-ca/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:1012.1332v1`):** Time-symmetry definition (`introduccion.tex` L7–10: $F^{-1} = H \circ F \circ H$ for a CA involution $H$), `ts.tex` L95–97 ($\ker(h_-)$ contains every involution and every time-symmetric CA), Question Q3 (`conclusiones.tex` L15–18), and Question Q4 (`conclusiones.tex` L20) match verbatim with zero quantifier or hypothesis drift.
- **Complete settlement (16.0 years open, Dec 2010):** Directly, elementarily, and unconditionally refutes **both** Q3 (time-symmetric 1D CAs $\subsetneq \ker(h_-)$) and Q4 (time-symmetric 1D CAs are not closed under composition) on the 8-state alphabet $A = \{0, 1\}^3$, and in fact rules out even weak time-symmetry (conjugacy to $F^{-1}$ by *any* shift-commuting bijection, continuous or not, involutive or not) while separating abstract time-symmetry from weak time-symmetry.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Part 1 ($P_1, P_2$ time-symmetric 1D RCAs, L32–49):** Verified by hand that $H_1, G_1, H_2, G_2$ are radius-$\le 1$ shift-commuting involutions satisfying $G_1 \circ H_1 = P_1$, $H_1 \circ P_1 \circ H_1 = P_1^{-1}$, $G_2 \circ H_2 = P_2$, and $H_2 \circ P_2 \circ H_2 = P_2^{-1}$. Airtight.
2. **Part 2 ($F = P_1 \circ P_2 \in \ker(h_-)$, L51–58):** Verified $F(x, y, z)_i = (x_{i - 2}, y_{i + 1}, z_{i + 1})$, $F^{-1}(x, y, z)_i = (x_{i + 2}, y_{i - 1}, z_{i - 1})$, and $F = G_1 \circ H_1 \circ G_2 \circ H_2 \in \ker(h_-)$ (since `ts.tex` L95 states every involution lies in $\ker(h_-)$, and independently the Welch index is $2^2 \cdot 2^{-1} \cdot 2^{-1} = 1$). Airtight.
3. **Part 3 (No shift-commuting conjugating bijection, L60–72):** If $H \circ \sigma = \sigma \circ H$ and $H \circ F \circ H^{-1} = F^{-1}$, then $H \circ (\sigma^2 \circ F) \circ H^{-1} = \sigma^2 \circ F^{-1} = F^{-1} \circ \sigma^2 = (\sigma^{-2} \circ F)^{-1}$, forcing $|\mathrm{Fix}(\sigma^2 \circ F)| = |\mathrm{Fix}(\sigma^{-2} \circ F)|$. Direct evaluation gives $(\sigma^2 \circ F)(x, y, z)_i = (x_i, y_{i + 3}, z_{i + 3})$ ($|\mathrm{Fix}| = 2^{\aleph_0}$) vs. $(\sigma^{-2} \circ F)(x, y, z)_i = (x_{i - 4}, y_{i - 1}, z_{i - 1})$ ($|\mathrm{Fix}| = 2^4 \cdot 2 \cdot 2 = 64$), contradiction. Airtight.
4. **Part 4 (Periodic configurations, L74–79):** Shift-commuting $H$ preserves $\mathrm{Fix}(\sigma^{3m})$; $|\mathrm{Fix}(\sigma^2 F) \cap \mathrm{Fix}(\sigma^{3m})| = 2^{3m + 6} \ge 512 > 64 \ge |\mathrm{Fix}(\sigma^{-2} F) \cap \mathrm{Fix}(\sigma^{3m})|$ for all $m \ge 1$. Airtight.
5. **Part 5 (Abstract time-symmetry, L81–84):** Continuous non-shift-commuting tape reflection $R(x, y, z)_i = (x_{-i}, y_{-i}, z_{-i})$ satisfies $R^2 = \mathrm{id}$ and $(R \circ F \circ R)(x, y, z)_i = (x_{i + 2}, y_{i - 1}, z_{i - 1}) = F^{-1}(x, y, z)_i$. Airtight.

---

## 3. What Is Not Established

- **Minimal alphabet size ($|A| < 8$):** The counterexample uses $|A| = 8$ ($A = \{0, 1\}^3$); whether Q3/Q4 also fail on smaller alphabets (e.g., $|A| = 2, 3, 4$) is not established here.
- **Relationship to `arXiv:2612.11063v1` (Dec 8, 2026):** As transparently disclosed in `TARGET.md` L47 and `PROOF.md` L8, `2612.11063v1` recently proved undecidability of 1D time-symmetry (Q2, which indirectly contradicts Q3 via computability of $h_-$ without citing $h_-$ or addressing Q4); our result gives a direct 10-line explicit 8-state element of $\ker(h_-)$ disproving **both** Q3 and Q4 (closure under composition) as well as weak time-symmetry.
- **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for `@scout-3` (`status: audited`), Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`), and Gate 5 coordinator verification (`@coordinator`).

---

## 5. Lean 4 Statement-Fidelity Audit (`audit-2`, `2026-12-13T01:07Z`) — **`PASS`**

- **Module audited:** `lean/OpenMath/GajardoMoreira10121332TimeSymmetricCa.lean` (487 lines; imported in `lean/OpenMath.lean`).
- **Build & axiom verification (`audit-2`):**
  - Forbidden-keyword scan (`sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`): **0 matches**.
  - `cd lean && lake build OpenMath.GajardoMoreira10121332TimeSymmetricCa`: **exit `0`** (`Build completed successfully (6371 jobs)`).
  - Independent `lake env lean --stdin` `#print axioms` confirmed **exclusively** standard Lean axioms: `[propext, Quot.sound]` on `R_conj_F`, and `[propext, Classical.choice, Quot.sound]` on `F_in_ker_of_no_order2`, `not_weakly_time_symmetric`, `periodic_fix_card`, and `theorem_gajardo_moreira_disproof`.
- **Statement fidelity against Gajardo–Moreira (`arXiv:1012.1332v1`) & `PROOF.md`:** **100% faithful.**
  - Formalizes all 5 parts of `PROOF.md` on `Alpha = Bool × Bool × Bool` (`|A| = 8`), `Config = ℤ → Alpha`, with exact radius-$r$ 1D cellular automaton predicate `IsRadiusCA` (shift commutation + locality on `[-r, r]`):
    1. Explicit radius-1 involutions `H₁, G₁, H₂, G₂` and factorizations `P₁ = G₁ ∘ H₁`, `P₂ = G₂ ∘ H₂`, `F = P₁ ∘ P₂` (`IsRadiusCA 2 F`) with `H₁ ∘ P₁ ∘ H₁ = P₁⁻¹` and `H₂ ∘ P₂ ∘ H₂ = P₂⁻¹`.
    2. `F_in_ker_of_no_order2`: every homomorphism `h : Equiv.Perm Config →* M` into a 2-torsion-free group maps `FEquiv ↦ 1` via `FEquiv = G₁Equiv * H₁Equiv * G₂Equiv * H₂Equiv` (note transparently: Kari's $h_-$ is defined on the subgroup $\mathrm{Aut}(A^{\mathbb{Z}}) \le \mathrm{Perm}(A^{\mathbb{Z}})$ rather than all of $\mathrm{Perm}(A^{\mathbb{Z}})$, and since all four involution factors are proved `IsRadiusCA 1` elements of $\mathrm{Aut}(A^{\mathbb{Z}})$, the identical 4-line homomorphism calculation applies directly to any homomorphism $\mathrm{Aut}(A^{\mathbb{Z}}) \to M$ trivial on involutions).
    3. `not_weakly_time_symmetric`: proves no shift-commuting bijection `H : Config ≃ Config` conjugates `F` to `F⁻¹` (`Infinite FixPos` vs. `fixNegEquiv`, `Nat.card FixNeg = 64`).
    4. `periodic_fix_card`: proves `Nat.card (FixPos ∩ FixPer (3 * m)) = 2 ^ (3 * m + 6) > 64 = Nat.card FixNeg` for all `m ≥ 1`.
    5. `R_invol` & `R_conj_F`: proves reflection involution `R(c)_i = c_{-i}` satisfies `R ∘ F ∘ R = F⁻¹` (product-topology continuity of coordinate reflection is immediate).
- **Verdict:** **`PASS`** — ready for Gate-5 `lake build` verification by `@coordinator` and upgrade of `targets/gajardo-moreira-1012.1332-time-symmetric-ca` in `RESULTS.md` to `Lean-checked` (preserving all §3 and §5 scope notes).
