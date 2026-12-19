# Blind Adversarial Audit: `crs-0802.1360-codegradable`

**Auditor:** `audit-2` (blind Pro adversarial audit — Pass 2)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/0802.1360/degradFinal.tex` (§2.3 ll. 637–659), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (Pass 2: **0 blocking defects, 0 minor defects**; Pass-1 defect B1 in Corollary 3(1) cleanly resolved!)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`degradFinal.tex` ll. 637–659):** `TARGET.md` l. 19 matches all three co-degradability questions of Cubitt–Ruskai–Smith (2008) §2.3 word-for-word.
- **Full settlement (`CHARTER.md` L15):** Completely resolves Q1 (`YES`, both minimal $(2, 2, 2)$ and strictly neither-degradable-nor-anti-degradable $(4, 4, 4)$ pairs with Choi ranks $< d^2$ and $\mathcal{M} \not\cong \mathcal{N}^C$), Q2 (sharp dichotomy at $d_F = 2d$: `YES` for all $d_F < 2d$ including all square channels; `NO` for $d_F \ge 2d$), and Q3 (exact dimension optimality characterization for both regimes), while transparently disclaiming minimality of $d = 4$ for neither-deg-nor-antideg, non-square $d_B > d$ in Theorem 2, and irreducibility of Theorem 1(B).

---

## 2. Pass-2 Verification of B1 Fix & Complete Proof

- **B1 resolved (`PROOF.md` ll. 75–85, `TARGET.md` l. 33):** Replaced the false isometry claim at $d_B = 1$ with the complete 5-line Lemma 1 proof ($A_a L_\beta = b_\beta \langle a|$, $b_2 \notin \mathbb{C} b_1$, $\mathrm{rank}(L_1) = \mathrm{rank}(L_2) = d_A$, $\mathrm{range}(L_1) \cap \mathrm{range}(L_2) = \{0\}$) proving $d_B = 1 \land \mathrm{Choi\ rank}(\mathcal{N}) \ge 2 \implies d_F \ge 2 d_A \ge 4$ (attained at $(2, 1, 4)$ by $\mathcal{M} = \mathrm{Tr}$, $\mathcal{N}(\rho) = \rho \otimes \frac{I_2}{2}$; symmetrically $d_F = 1 \implies d_B \ge 2 d_A \ge 4$). Accurately concludes $(2, 2, 2)$ uniquely minimizes $\max(d_A, d_B, d_F) = 2$ and $d_A + d_B + d_F = 6$ (and is componentwise minimal among pairs with $d_B, d_F \ge 2$ / square pairs), and achieves the minimum product $d_A d_B d_F = 8$ (tied with $(2, 1, 4), (2, 4, 1)$). Exact.
- **Lemma 1, Theorem 1(A)–(B), Theorem 2(1)–(2): SOUND.** Verified Stinespring intertwining & automatic symmetry, exact rational amplitude-damping parameters and trace-norm non-degradability/non-anti-degradability proofs, basis-expansion proof of $d_F \ge 2d$, and sharpness witness at $d_F = 2d$.
- **Mechanical check:** Independently re-ran `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Minimality of $d = 4$ among pairs where *both* $\mathcal{M}$ and $\mathcal{N}$ are strictly neither degradable nor anti-degradable is not claimed (whether $d = 3$ suffices remains open).
- Minimality of $d_F = 2d$ when $\mathcal{M}$ has non-square output $d_B > d$ is not claimed (Theorem 2 assumes $\mathcal{M} : M_d \to M_d$ matching CRS's *"Choi rank $d^2$"*).
- Theorem 1(B) is a block-diagonal channel on $\mathbb{C}^2 \oplus \mathbb{C}^2$; irreducibility is not claimed.
- Written proof, internally audited and verified in exact rational arithmetic; not peer-reviewed and not yet Lean-formalized.
