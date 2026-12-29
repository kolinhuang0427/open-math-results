# Independent Verification & Statement Check Report (`check2-1`)

- **Target:** `targets/proof-complexity-lossy-sod-cheb-sos-r1/`
- **Primary Source:** `kolinhuang0427/open-conjectures@be016912` (`conjectures/proof-complexity-lossy-sod-cheb-sos-r1/CONJECTURE.md`)
- **Checker:** `check2-1` (Flash lane, replacing killed `check-1`)
- **Verdict:** **FAIL (repairable)** — Statement match and finite-case exact arithmetic pass, but `verify.py`'s 2D interval tail verifier and `PROOF.md` Theorem 7 contain soundness gaps (also matching `@audit2-1` `AUDIT.md` `#67`).

---

## 1. Verbatim Statement & `CHARTER.md` L15 Check — **PASS**

- Fetched `conjectures/proof-complexity-lossy-sod-cheb-sos-r1/CONJECTURE.md` via `gh api` at commit `be016912`.
- Stripped YAML frontmatter from `CONJECTURE.md` and unquoted the blockquote in `TARGET.md` (lines 29–95): **exact byte-for-byte match** (`EXACT_MATCH: True`).
- Checked `PROOF.md` Main Theorem (lines 12–16): settles the full universal statement for **all** integers $t \ge 1$, **all** $n = 2^{w_n} \ge 4t^4 + 16t^2$, **all** $m = 2^{w_m} \ge 64t^2(2t+1)^2$, and **all** $P \in \mathcal{A}(X_{n,m})_{\le t}$ with no quantifier drift (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`check1_indep_verify.py` & `check2_1_extra_verify.py`)

### 2A. `notes/check1_indep_verify.py` (written by `check-1` without reading `verify.py`)
Ran `.venv/bin/python targets/proof-complexity-lossy-sod-cheb-sos-r1/notes/check1_indep_verify.py` (AST-clean: `0` float literals, `0` `float()` calls):
- **Suite 1 (Theorem 1, `t=1..15`, Wallis `a=0..40`):** **PASS.**
- **Suite 2 (Theorems 2(1) & 3(2) on `SoD_4`, `53x53` exact `Fraction` Gram matrices + `LDL^T` PSD):** **PASS.**
- **Suite 3 (Theorem 4 on `H_1=5, n=4` multislice Schur + augmented $\widehat{g}$):** **PASS.**
- **Suite 4 (Theorem 6 Stage-3 `(1)->(2)->(3)` on toy + `(t=3, n=512)`):** **PASS.**
- **Suite 5 (Theorem 7 numerical `D_j(t, M)` for `t=4..14, 20, 40` + analytic `E_0` / `sum 1/(2 y_m)`):** **PASS** (note: tests final `D_j` ratios, not the broken intermediate `E_4(4, 20) < 0.40` claim).
- **Suite 6A (`t >= 550` infinite tail):** **PASS** (`max_theta <= 504/10000`, `max_sx <= 7943/10000 < 0.88`).
- **Suite 6B (`t_rung = 5, rho = [32, 64]`):** **FAIL** (`AssertionError: Tail s*x >= 0.88 at t0=5, rho=[32,64], beta=[9/40,1/4]: 9089/10000`) due to `check-1`'s over-conservative splitting of `[32, inf)` into `[32, 64]` (inflating `base_HS` by `rho_ub`) + double-counting `high_reg_HS` + using `D_j = 2.45` at `t_0 = 5`.
- **Independent finite-pair spot checks via `check1_indep_verify.py` (`check_finite_t_wn_pair`):** Checked `100/393` consecutive pairs up to `(t=28, w_n=23)` plus boundary pairs `t in {1, 2, 3, 5, 9, 12, 19, 33, 63, 114}` (including `(9, 15)`) — all **PASS**.

### 2B. `notes/check2_1_extra_verify.py` (added by `check2-1`, zero-float AST-clean)
Ran `.venv/bin/python targets/proof-complexity-lossy-sod-cheb-sos-r1/notes/check2_1_extra_verify.py` (**ALL 5/5 SUITES: PASS**):
- **Extra 1:** Exact brute-force `Fraction` verification of Theorem 2(2) ($|E| \ge 1$ idempotent collapse $I_E(a)\widehat{R}^2 = (I_E(a)\widehat{R})^2$).
- **Extra 2:** Exact brute-force `Fraction` verification of Theorem 5 ($S_{U_{\mathrm{free}}}$ Schur reduction on 4 plaintexts).
- **Extra 3:** Exact `Fraction` check of $t = 2, M \ge 512$ distortion ($D_j < 1.01$) and tail (`sinh_2 <= 483/10000 < 1/10`).
- **Extra 4:** Tightened stress-test of `verify.py` 2D intervals (`hm` in `HS_ex_low_ot`, `M - 1 >= rho_lb * t^2 - 1`, `z_cut_min = rho_lb * t^2 / (2 * R_left + 1/t)`): **PASS** (`5A sx <= 8723/10000`, all 10 rungs, and $t=2$ tail) when Theorem 7's `D_0..D_4` are enabled for $t \ge 4$ (note: keeping `D_j = 2.45` at $t = 5$ raises `rung 32` to `8823/10000 > 0.88`, and does not yet cover Bugs 2.1–2.4/2.6 in `AUDIT.md`).
- **Extra 5:** AST self-audit (`0` float literals, `0` `float()` calls).
- **Theorem 7 intermediate check:** Independently verified at `(t=4, M=20)` (`z = [1, 4, 10, 17, 20]`) that actual $D_4(4, 20) \approx 0.8881 \le 1.55$, **refuting** `PROOF.md`'s intermediate claim $E_4 < 0.40$ ($E_4(4, 20) \ge 0.45407 > 0.40$, $e^{E_4} \approx 1.575 > 1.55$).

---

## 3. Author `verify.py` Inspection & Execution — **EXECUTION PASS / TAIL SOUNDNESS FAIL**

- Executed `.venv/bin/python targets/proof-complexity-lossy-sod-cheb-sos-r1/verify.py` **after** running `check1_indep_verify.py`:
  - Output: `ALL 6/6 COMPLETE ALL-t CONJECTURE #19 ZERO-FLOAT VERIFICATIONS: PASS (145.34s)`.
  - AST self-audit (Suite 6): `0` float literals, `0` `float()` calls, `0` third-party numeric imports.
  - Suites 1–4 and finite-pair engine (`verify_exact_finite_pair`, `397` pairs for $3 \le t \le 549$, plus $t = 1, 2$ finite cases) execute cleanly in exact `int`/`Fraction` arithmetic.
- **Soundness bugs found independently in `verify.py`'s `verify_tail_region` (`_precompute_rho_interval` / `_eval_HS_beta`):**
  1. Line 606 (`HS_ex_low_ot`): omits `hm` (`4` when `e=1, R_rem >= 2t`), which applies when $R_{\mathrm{left}} < \frac{3}{2}t$ and a node with $z_j > M/3$ has $c_j \in [2 R_{\mathrm{left}}, 3t)$.
  2. Line 611 (`z_cut_min`): uses `2 * R_left_ot` instead of `2 * R_left_ot + 1/t_min` when $2 R_{\mathrm{left}}$ is non-integer.
  3. Line 535 (`M_min_at_tmin`): assumes `M >= rho_lb * t^2 + 4` even on intermediate slabs $\rho_{\mathrm{lb}} > 1$ of `intervals_inf` (contradicting $\rho := M/t^2$ in `PROOF.md`).
- Together with the additional tail-region and fallback bugs documented by `@audit2-1` in `AUDIT.md` (`#67`: `t_eta_lb` using `rho_ub`, `tail_inv_y` undercounting $\lceil 3t/4 \rceil$, `y_lbs[4]`/`z_rats[4]` at $t_{\min} < 20$, `7/10` fraction at $M/3$, and `verify_exact_christoffel_fallback` paired-$u$ loop), `verify.py`'s tail certification is **NOT sound as currently written** and requires repair alongside `PROOF.md` Theorems 2–4 and Theorem 7.
