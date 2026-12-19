# `check-1` Independent Verification Report — `vmge-1307.7171-wigner-monotone-uniqueness`

- **Verifier:** `check-1` (Flash, independent mechanical & statement verification)
- **Date (UTC):** `2026-12-19`
- **Target:** `targets/vmge-1307.7171-wigner-monotone-uniqueness`
- **Primary source:** V. Veitch, S. A. H. Mousavian, D. Gottesman, and J. Emerson, *"The resource theory of stabilizer quantum computation"*, `arXiv:1307.7171` (`stab_resource_theory_021.tex`) / *New J. Phys.* **16**, 013009 (2014), §2 (L562–600) and §4.2 (L1204–1219).
- **Verdict:** **`PASS`** (with 1 tiny justification fix noted in §4 for the continuity helper at `PROOF.md` L35; the inequality itself and all 8 parts of Theorem 1 are 100% sound)

---

## 1. Statement, Primary-Source & `CHARTER.md` L15 Compliance

1. **Direct Check of `tools/.arxiv_cache/eprint/1307.7171.src` (`stab_resource_theory_021.tex`):**
   - Verbatim open problem (L1215–1219): *"It remains an interesting open problem to either prove uniqueness without this assumption or else give a counterexample in the form of a magic monotone that is determined by just the negative entries of the Wigner representation and does depend on their position."*
   - Verbatim magic-monotone definition (L572–600): any function $\mathcal{M}(\rho) \in \mathbb{R}$ non-increasing *on average* under Clifford unitaries, composition with stabilizer states $\rho \mapsto \rho \otimes S$, computational-basis measurement on a qudit, partial trace, and classical randomness/feedforward. Convexity and additivity are **not** required (and $\mathcal{M}_{\mathrm{Lagr}}$ is even convex, faithful, continuous, and strong!).
2. **`CHARTER.md` L15:** Complete, exact, unconditional counterexample — valid for all odd primes $d$ and all $n \ge 1$, with explicit full-rank 2-qutrit separation on the exact same negative multiset $\{-1/1000\}^3$.
3. **Line-by-Line Audit of `PROOF.md`:**
   - **§1 (L5–14):** Verified $D(u)D(u') = \omega^{2^{-1}[u',u]}D(u+u')$, $A(0)|x\rangle = |-x \bmod d\rangle$, Hermiticity/unitarity/involution/trace/orthogonality of $A(u)$, and $\sigma_{\mathcal{L}} = d^{-n} \sum_{a\in L}\omega^{[a,u_0]}D(a) \in \mathrm{STAB}_n$ with $W_{\sigma_{\mathcal{L}}} = d^{-n}\mathbf{1}_{u_0+L}$. Exact.
   - **§2 (L24–35):** LP minimum exists (finite feasible polyhedron, bounded below by $0$). Pointwise monotonicity, positive homogeneity, subadditivity, and stabilizer-convexity bound are exact. *(See §4 for the continuity proof line L35.)*
   - **Theorem 1 (1)–(3):** Dependence only on $W^-_\rho$, faithfulness ($\mathcal{M}_{\mathrm{Lagr}}(\rho) \ge \mathrm{sn}(\rho) \ge 0$, $= 0 \iff W^-_\rho \equiv 0$), and Clifford invariance (Gross 2006 affine symplectomorphism covariance). Exact.
   - **Theorem 1 (4) (Partial trace):** Subadditivity of $\max(0,-t)$ + exact coset-averaging proof of $\mathrm{Tr}_B(\sigma_i) = d^{-(n-t)}\sum_{z\in R}\sigma_{u_{0,A}+z+K} \in \mathrm{conv}(\mathrm{STAB}_n)$ (since $a \in K \setminus L_A$ defines a nontrivial linear functional on $L_A^\perp/K$ as $(L_A^\perp)^\perp = L_A$). Exact.
   - **Theorem 1 (5) ($\otimes \sigma$ invariance):** $W_\sigma \ge 0 \implies \mathcal{M}_{\mathrm{Lagr}}(\rho \otimes \sigma) \le \mathcal{M}_{\mathrm{Lagr}}(\rho)$, and (4) gives the reverse inequality $\mathcal{M}_{\mathrm{Lagr}}(\rho) = \mathcal{M}_{\mathrm{Lagr}}(\mathrm{Tr}_B(\rho\otimes\sigma)) \le \mathcal{M}_{\mathrm{Lagr}}(\rho\otimes\sigma)$. Exact.
   - **Theorem 1 (6) (Strong Pauli measurement monotonicity):** Verified $D(q,p)A(0)D(q,p)^\dagger|x\rangle = \omega^{2p(q-x)}|2q-x\rangle$, $\Pi_k A(q,p;u')\Pi_k = d^{-1}\delta_{q,k}\sum_{p'}A(k,p';u')$, nonnegativity of the linear map, $\Pi_k\sigma_i\Pi_k = p_{k|i}\sigma_{i,k}$ with $\sigma_{i,k} \in \mathrm{STAB}_n$ when $p_{k|i} > 0$ (and $0$ when $p_{k|i} = 0$), and $\sum_{k:p_k>0} p_k \mathcal{M}_{\mathrm{Lagr}}(\rho_k) \le \sum_i \lambda_i \sum_k p_{k|i} = \mathcal{M}_{\mathrm{Lagr}}(\rho)$. Exact.
   - **Theorem 1 (7) (Convexity):** Follows from subadditivity of $t \mapsto \max(0,-t)$, monotonicity, subadditivity, and positive homogeneity. Exact.
   - **Theorem 1 (8) (2-qutrit counterexample):** $\mathrm{Tr}(\rho_j) = 78c - 3e = 1$, Weyl lower bound $\lambda_{\min}(\rho_j) \ge 6c - 3e = 5784/78000 > 0$, identical negative multiset $\{-1/1000\}^3$ ($\mathrm{sn} = 3/1000$), $\mathcal{M}_{\mathrm{Lagr}}(\rho_1) = 9/1000$ (primal $\mathcal{L}_0$, dual $y_{(0,0,0,0)}=9$), and $\mathcal{M}_{\mathrm{Lagr}}(\rho_2) = 27/2000$ (since $[(1,0,0,0),(0,1,0,0)] = 1 \not\equiv 0 \pmod 3 \implies \max_{\mathcal{L}\in\mathfrak{L}_2}|\mathcal{L}\cap S_2| = 2$; primal $\mathcal{L}_{12}, \mathcal{L}_{13}, \mathcal{L}_{23}$ at weight $9e/2$ each). Exact.

---

## 2. Independent Zero-Float Verification

Script written **before** reading `verify.py`, purely from `PROOF.md` definitions:
- **Path:** `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_vmge.py`
- **AST check:** Passed (`self_ast_check()` — zero floats, zero complex, zero `/` true division).
- **Results (exit code `0`):**
  - `[1] All 81 phase-point operators & D(u) identities over Z[omega]: PASS`
  - `[2] Exact Z_1 measurement kernel on all 243 (k, u) pairs: PASS`
  - `[3] ALL 360 affine Lagrangians: pure STAB_2, Wigner, Tr_B in conv(STAB_1), 1080 Z_1 updates in STAB_2: PASS` (checked **all 360** projectors, not just 80 representatives, plus all `3 × 360 = 1080` post-measurement states in `STAB_2`!)
  - `[4] rho_1, rho_2 (exact LDL^H > 0, identical {-e}^3, M_Lagr = 9/1000 != 27/2000): PASS` (exact Hermitian `LDL^H` over `Q[ω]` verifying all 9 pivots strictly positive rationals, plus exact primal & dual LP feasibility over all 360 affine Lagrangians!)
  - `[5] Single-qutrit strange state |S> (unique neg entry, M_Lagr=3*sn=1): PASS`

---

## 3. Author `verify.py` Audit & Run

- **Command:** `.venv/bin/python -B -W error -u targets/vmge-1307.7171-wigner-monotone-uniqueness/verify.py`
- **Result:** **Exit code `0`**:
  ```
  [OK] AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls
  [OK] All 81 two-qutrit A(u) verified in Z[omega] (Hermitian, A^2=I, Tr=1, Tr(AA)=9*delta, sum=9I, Tr(AD)=w^[a,u], 243 Z_1-meas checks)
  [OK] Enumerated all 40 linear and 360 affine Lagrangians in F_3^4
  [OK] Verified 80 pure 2-qutrit stabilizer projectors (incl. all 40 linear Lagrangians and 40 shifted cosets)
  [OK] Partial trace of all 80 stabilizer projectors verified in conv(STAB_1)
  [OK] rho_1: Hermitian, Tr=1, exact W^- multiset = {-1/1000}*3, sn=3/1000, Weyl lambda_min >= 5784/78000 > 0
  [OK] rho_2: Hermitian, Tr=1, exact W^- multiset = {-1/1000}*3, sn=3/1000, Weyl lambda_min >= 5784/78000 > 0
  [OK] M_Lagr(rho_1): L_0 = {(q1,0,q2,0)} in L_2 contains all of S_1 => exact M_Lagr(rho_1) = 9/1000
  [OK] M_Lagr(rho_2): max_{L in L_2} |L cap S_2| = 2 => >= 27/2000; explicit {L12,L13,L23} covers each of S_2 twice => exact 27/2000
  [OK] Strict separation: M_Lagr(rho_1) = 9/1000 < 27/2000 = M_Lagr(rho_2) with identical W^- multiset!
  ALL CHECKS PASSED (ZERO FLOATS)
  ```

---

## 4. Minor Non-Blocking Justification Fix

1. **`PROOF.md` L35 (Continuity helper justification):** Says *"Since $d^n W_{I/d^n}(u) = d^{-n}$ and $I/d^n \in \mathrm{conv}(\mathrm{STAB}_n)$, $\mathcal{M}_{\mathrm{Lagr}}(\delta) \le d^n \sum_u \delta(u)$ for any $\delta \ge 0$."* Note that covering $\delta$ via $I/d^n$ gives weight $d^{2n} \sum_u \delta(u)$ (since $W_{I/d^n}(u) = d^{-2n}$), whereas the stated bound $\mathcal{M}_{\mathrm{Lagr}}(\delta) \le d^n \sum_u \delta(u)$ (and $|\mathcal{M}_{\mathrm{Lagr}}(w) - \mathcal{M}_{\mathrm{Lagr}}(w')| \le d^n \|w - w'\|_1$) **is 100% true** by picking for each $u \in \mathbb{F}_d^{2n}$ any single affine Lagrangian $\mathcal{L}_u \ni u$ (so $W_{\sigma_{\mathcal{L}_u}}(u) = d^{-n}$) and setting $\lambda_{\mathcal{L}_u} := d^n \delta(u)$ (summing over $u$ by subadditivity).
