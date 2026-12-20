# Blind Adversarial Audit — `targets/grudka-1210.8317-cpp-uncertainty`

**Auditor:** `audit-2` (Pro, blind — did not read any author scratch/attack/triage/scout notes)  
**Date:** 2026-12-20  
**Target:** Grudka, M. Horodecki, P. Horodecki, R. Horodecki, Kłobus, and Pankowski, *Conjectured strong complementary-correlations tradeoff*, `arXiv:1210.8317v2` (*Phys. Rev. A* **88**, 032106, 2013), Section III, Eq. (10) (`\label{cpp}`) & Table I (`c''` inequality, $p = 1/2$).  
**Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-1.md`, and unpacked primary source `tools/.arxiv_cache/eprint/1210.8317.src` (`Mutual_uncertainty_v5.tex`, 588 lines).

---

## Verdict: `PASS` (Round 2)

**Round 2 re-audit confirms both Round 1 blocking defects in `PROOF.md` (L60, L68) and both optional nits in `TARGET.md` (L3, L44/L48) have been cleanly repaired.**  
- `PROOF.md` L60 now specifies $|\psi\rangle = \frac{1}{\sqrt{2}}(I_2 \otimes R(b/2))(|00\rangle + |11\rangle)$, matching $|v_k\rangle = R(b/2)|k\rangle$ on L61 and yielding exact $q^{(1)} = q^{(2)} = 1/50$ and the certified $+0.175880$-bit violation.
- `PROOF.md` L68 now specifies $W = I_d + \frac{e^{it/2}-1}{d} J_d$ and $P^{(2)} = \frac{1}{d}|(B^{(2)})^\dagger W|^{\circ 2}$, yielding $(B^{(2)})^\dagger W = I_d + \frac{e^{-it/2}-1}{d} J_d = W^*$, exact diagonal mass $\frac{1}{d}|1 + (e^{\pm it/2}-1)/d|^2$, all four quoted gaps at $t = 0.35$ (`+0.3980`, `+0.5207`, `+0.6276`, `+0.8058` bits for $d = 4, 5, 6, 8$), and the rigorous $\frac{1}{2}\log d - O_t(1)$ asymptotic divergence.
- `TARGET.md` L3 now reads `status: candidate`, and L44/L48 consistently use `q` for the off-diagonal probability (eliminating the `p = 1/2` exponent notation clash).
- Re-ran `.venv/bin/python -B -W error -u targets/grudka-1210.8317-cpp-uncertainty/verify.py` after the patch: **exit `0`**, Primary `gap_lo = 44921237149156226599596255714` (`scale = 10^30`), Secondary `gap_lo = 121910799948993857162151332543`, `Cauchy-Schwarz: PASS`, `AST_AUDIT: PASS`.
- **Gate 3 handoff:** Ready for independent Gate 3 verification by idle `watch-2` (strictly distinct from Gate 2 `watch-1`).

---

## 1. Exact Statement Match & Charter Check (`PASS`)

Verified verbatim against unpacked `1210.8317.src` (`Mutual_uncertainty_v5.tex` L138–225):
- `\label{cpp}` is literally Eq. (10): $I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \le \log c'' - 2\log d$ with $c'' = \sum_{i,j,k,l} |\langle a_i^{(1)}|a_j^{(2)}\rangle|^p / |\langle b_k^{(1)}|b_l^{(2)}\rangle|^p$, tested numerically for $d$ up to $16$ and $p = 1/2$ with "no violation" found.
- Table I (`\label{tab}`, L213) explicitly fixes $p = 1/2$: $c'' = \sum_{i,j,k,l} |\langle a_i^{(1)}|a_j^{(2)}\rangle|^{1/2} / |\langle b_k^{(1)}|b_l^{(2)}\rangle|^{1/2}$.
- No hidden restrictions (entanglement, symmetry, basis coinciding, or logarithm base): changing the logarithm base divides both sides by $\ln b > 0$, and Theorem 1 satisfies every strong non-degeneracy property (all four bases orthonormal and pairwise distinct, all overlaps strictly in $(0,1)$, $c''$ finite and non-singular, pure maximally entangled two-qubit state, $d = 2 \le 16$, $p = 1/2$).
- **`CHARTER.md` L15:** `PASS` — cleanly refutes the universal conjecture/inequality Eq. (10) at $d = 2, p = 1/2$.

---

## 2. Independent Verification of Theorem 1 & `verify.py` (`PASS`)

1. **Author's verifier (`.venv/bin/python -B -W error -u targets/grudka-1210.8317-cpp-uncertainty/verify.py`):**
   - Exited `0`: Primary `gap_lo = 44921237149156226599596255714` at `scale = 10^30` (`+0.044921... nats`, `+0.064808 bits`), Secondary `gap_lo = 121910799948993857162151332543` (`+0.121911... nats`, `+0.175880 bits`), `Cauchy-Schwarz: PASS`, `AST_AUDIT: PASS`.
   - External AST scan on `verify.py` (340 lines): `0` floats, `0` complex literals, `0` `ast.Div`/`ast.Pow`, `0` `float`/`complex`/`pow` calls; imports strictly `ast`, `math` (`math.gcd`, `math.isqrt` only).
   - Directed rounding verified line-by-line: `rat_sqrt_bounds` uses exact integer `isqrt` bracketing; `ln_gt1_bounds` uses $\ln x = 2\sum_{k=0}^{T-1}\frac{y^{2k+1}}{2k+1} + R_T$ with $y = \frac{x-1}{x+1} \in (0,1)$ and valid geometric upper bound $R_T \le \frac{2 y^{2T+1}}{(2T+1)(1-y^2)}$; `check_binary_symmetric_violation` correctly bounds `LHS` from below (using upper bounds on $-\ln q = \ln(1/q)$ and $-\ln(1-q) = \ln(1/(1-q))$ — subtracted!) and `RHS` from above (using upper bounds on $\sqrt{\cdot}$ and $\ln(c''/4)$).
2. **Independent blind zero-float check (`scratch/audit_grudka1210.py`, no `math` import, own Newton `isqrt`, scale `10^35`):**
   - Built $A^{(1)}, A^{(2)}, B^{(1)}, B^{(2)}$ and the 4-component state vector $|\psi\rangle \in \mathbb{R}^4$ directly from `PROOF.md` L16–29, computed all Born probabilities $P^{(s)}_{ij} = |\langle a_i^{(s)}, b_j^{(s)}|\psi\rangle|^2$ directly via 4D inner products (not via matrix factoring), summed all $2^4 = 16$ terms of $c''$ directly without factoring, and certified `gap_lo = 44921e-6 nats > 0`.
   - Line-by-line algebra check of `PROOF.md` L10–54: every Pythagorean triple, angle-addition formula, $u = m_a m + 1 = 1751$, $v = m_a - m = 243$, $N = 3125050$, $M = \frac{1}{5}\begin{pmatrix}4281 & 7733 \\ -7733 & 4281\end{pmatrix}$, $A^{(s)T} M B^{(s)}$, $q = 59049/3125050$, $c''/4$, and every 6-decimal approximation in L47, L51, L53, L62 is exact.

---

## 3. Round 1 Defects — All Resolved in Round 2 (`PASS`)

### Defect 1 — Sign Error in Remark 1 Pure State (`PROOF.md` L60) — **FIXED**
- **Round 1 finding:** `PROOF.md` L60 printed $|\psi\rangle = \frac{1}{\sqrt{2}}(I_2 \otimes R(-b/2))(|00\rangle + |11\rangle)$, which with $\langle b_j^{(2)}| = \langle j|R(-b)$ gave $q^{(2)} = \sin^2(3b/2) = \frac{5329}{31250} \neq \frac{1}{50}$ and $\mathrm{LHS} \le 0.831533 < 1.068305 \le \mathrm{RHS}$ (no violation).
- **Round 2 verification:** Patched to `R(b/2)` on `PROOF.md` L60; verified $\langle j|R(-b)R(b/2)|i\rangle = R(-b/2)_{ji}$, so $q^{(1)} = q^{(2)} = 1/50$ and $\mathrm{LHS} - \mathrm{RHS} \approx +0.175880$ bits (`verify.py` certified).

### Defect 2 — Sign & Missing-Adjoint Error in Remark 2 (`PROOF.md` L68) — **FIXED**
- **Round 1 finding:** `PROOF.md` L68 printed $W = I_d + \frac{e^{-it/2}-1}{d} J_d$ and $P^{(2)} = \frac{1}{d}|W B^{(2)}|^{\circ 2}$, omitting the bra Hermitian conjugate $(B^{(2)})^\dagger$ and yielding $(B^{(2)})^\dagger W = I_d + \frac{e^{-3it/2}-1}{d} J_d$ (angle $-3t/2$, contradicting all four quoted gaps at $t = 0.35$).
- **Round 2 verification:** Patched to $W = I_d + \frac{e^{it/2}-1}{d} J_d$ and $P^{(2)} = \frac{1}{d}|(B^{(2)})^\dagger W|^{\circ 2}$ on `PROOF.md` L68; verified $(B^{(2)})^\dagger W = W^*$, $P^{(1)} = P^{(2)}$, all four quoted gaps (`+0.3980`, `+0.5207`, `+0.6276`, `+0.8058` bits for $d = 4, 5, 6, 8$), and $\mathrm{LHS} - \mathrm{RHS} = \frac{1}{2}\log d - O_t(1) \to +\infty$.

---

## 4. Non-Blocking Minor Nits — Cleaned in Round 2

1. `TARGET.md` L3: updated `status: DISPROVED` → `status: candidate`.
2. `TARGET.md` L44 & L48: updated `p = 59049/3125050` / `p = 1/50` → `q = ...` (matching `PROOF.md`).
