# Blind Adversarial Audit — `targets/arvind-vijayaraghavan-tr08-052-orbit-gapl`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/2507.23563/tcv_LSBCC_FINAL.tex`; did not read `notes/scout-*`, `notes/orbit-lit-*`, `notes/triage-*`, `notes/attack-*`, or `notes/verify_orbit_reductions.py`).
- **Verdict:** **`PASS`** (Round 2 verified; all 5 Round 1 technical/hygiene repairs cleanly applied and verified alongside exact zero-float `verify.py` + 26 additional adversarial corner checks).

---

## Round 1 Audit Summary (Core Proof & Computation Verified)

1. **Primary-source & `CHARTER.md` L15 match:** **PASS.** Matches `ECCC TR08-052` rev. 1 §4 (*"reduce the $\mathsf{AC}^0(\mathsf{GapL})$ upper bound shown above"*) and Vijayaraghavan's 2026 monograph (`arXiv:2507.23563`, `tcv_LSBCC_FINAL.tex` L459–464, L1166–1181, L1991–2050, L2826–2871, L3491–3508). Complete settlement of the full rational $\mathsf{Orbit}$ problem ($i \in \mathbb{Z}_{\ge 0}$) with single-layer upper-bound collapse, ternary sparse-vector hardness upgrades, and exact completeness/barrier equivalences.
2. **Core algebraic & reduction proofs:** **SOUND.**
   - **Lemma 2.1:** Binary-doubling DAG $B(q)$ ($5b' - 3 = 5b + 2$ vertices, depth $2b' - 1$), implicit denominators $Q_A, Q_x, Q_y$, Krylov–Gram–Cramer exactness, and Mahajan–Vinay clow-sequence macro-edge substitution all exact.
   - **Lemma 2.2:** Zero-eigenvalue stripping ($s = k$ and $s < k$) and $\varphi(j)^2 \ge j / 2 \implies j \le 2n^2$ exact.
   - **Lemma 2.3:** Palindromic cyclotomic identity ($j \ge 2$), mod-$t^j$ truncation, reversal formula for $\beta_{j, \ell, c}$, and falling-factorial formulas for $P^{(m)}, Q^{(m)}, T'$ all exact.
   - **Lemma 2.4:** Height bounds $H_v, H_0, L_0, H_f$, Landau–Mignotte, Cauchy root bound, $\log_2(n H_0 (2 H_f)^{n-1}) \le n L_0 + 2n^2 + n - 2 \le n L_0 + 3n^2$, Blanksby–Montgomery (1971, Thm 1: $M(f) > 1 + \frac{1}{52 e \ln(6e)}$), and $B(n, b)$ all exact.
   - **§2.5 & Remark:** Cases 1, 2, 3 (including $i' = 0$, $m > i'$, negative $\delta/\alpha$, $(\dagger) \iff (\star)$, and the no-repeated-cyclotomic-root $\mathrm{U_L}\text{-}\mathsf{TC}^0(\mathsf{C_=L}) \subseteq \mathsf{PL}$ remark) all sound.
   - **Lemma 3.1 & Theorems 2–3:** Cycle-gadget trace ($A \in \{-1,0,1\}^{N\times N}$, $\|x\|_1 = 2$, $\|y\|_1 = 1$, $v^{(kL)}_z = k g - f$), `PosDivGapL`/`DivGapL`/`PL`/`C_=L`/`co-ModL`/`co-Mod_m L`/`Mod_p L` reductions, Rosser–Schoenfeld (1962: $\pi(X) > X / \ln X$ for $X \ge 17$, $X = \max(17, 4R^2)$), and barrier equivalences (`Ogihara 1998`, `ABO99` $\mathrm{U_L}\text{-}\mathsf{AC}^0(\mathsf{C_=L}) = \mathsf{L}^{\mathsf{C_=L}}$, `BDHM92`) all sound.
3. **Computational verification:** `.venv/bin/python -B -W error -u targets/arvind-vijayaraghavan-tr08-052-orbit-gapl/verify.py` exited `0`, passing all 4 suites (`ALL SUITES PASSED (EXACT ZERO-FLOAT ARITHMETIC)`); external AST check confirmed `[] [] []` (`0` float/complex literals, `0` `/` operators, `0` `float()`/`complex()` calls); 26 additional adversarial corner checks ($n = 1$ nilpotent/Case 1/Case 2, negative $\delta/\alpha$, `c_0 = 1`, `C_2^2` parity trap, $t^3 C_2^3$ with $m > i'$) passed `26/26`.

---

## Round 2 Re-Audit Verification (All 5 Repairs Verified)

1. **Theorem 3(2) uniformity & definition (`PROOF.md` L59, L304–306):** Explicitly defines $\mathrm{U_L}\text{-}\mathsf{TC}^0^{\|\mathcal{O}} := \mathrm{U_L}\text{-}\mathsf{TC}^0(\mathcal{O}, 1)$ in §1 (noting equality also holds for arbitrary $\mathsf{FL}$-prepared queries); proves ($\subseteq$) via $\mathrm{U_L}\text{-}\mathsf{TC}^0 \subseteq \mathsf{FL}$ + `AO96`, and proves ($\supseteq$) cleanly via $\mathrm{U_L}$-uniform $\mathsf{AC}^0$ configuration-graph projection (each edge of $G_{F(z, q)}$ depends on at most one bit of $z$, while all remaining gadgets depend solely on $(1^{|z|}, q, r, a)$). **Verified.**
2. **Lemma 2.4 $p$-adic Newton polygon slope signs (`PROOF.md` L192 & L196):** Both signs corrected under the standard lower convex hull convention ($v_p(\beta) = -\lambda$): rightmost slope $\lambda \ge \frac{v_p(c_e)}{e - r_0} \ge \frac{1}{e} \implies v_p(\beta) \le -1/e$ (Subcase (i)), and leftmost slope $\lambda \le -\frac{v_p(c_0)}{e} \le -\frac{1}{e} \implies v_p(\beta) \ge 1/e$ (Subcase (ii), also with direct monic root-valuation sum check). **Verified.**
3. **Theorem 2(3) sign typo & fixed/unary $p$ (`PROOF.md` L35 & L293):** Fixed to *"plus a $-1$-weighted parallel path"* and explicitly specifies **fixed (or unary)** prime $p$ at both L35 and L293. **Verified.**
4. **Lemma 1.1(3)–(4) & §2.5 uniform $N$-grid (`PROOF.md` L71–72, L212, L251):** Fixed $\chi_{L_C} \in \mathsf{\#L} \subseteq \mathsf{GapL}$ (with $1$ accepting + $1$ rejecting leaf on NO giving gap $0$, plus optional `0#`/`1#` unified tagging); packed $f_+, f_-$ into single $\mathsf{\#L}$ oracle $g$ with deterministic logspace ripple-borrow subtraction; explicitly specified the uniform $N$-grid, Layer-1 output of $n, b, \mathbf{1}[x=0], \mathbf{1}[y=0]$, `TC^0` masking by $n$ and $s + B(n, b)$, and signed `HAB02` arithmetic via magnitude/sign-bit parity. **Verified.**
5. **Minor hygiene cleanups (`PROOF.md` L151–154, L251, L263, L294):** Skipped divisors ($\mu(j/d_i) = 0$) carry identity edges $(i-1, a) \xrightarrow{+1} (i, a)$; `$(2n^2)^{O(n)}$` simplified; $\ell := \max(1, \ell_f, \ell_g)$ explicitly covers depth-$0$ DAGs. **Verified.**

**Final Verdict: `PASS`** — Ready for Gate 3 independent pre-publication novelty check (watcher other than `watch-3`, which performed Gate 2).
