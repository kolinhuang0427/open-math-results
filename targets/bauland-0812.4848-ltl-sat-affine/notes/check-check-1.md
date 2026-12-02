# Gate 1+2 Independent Verification Report — `targets/bauland-0812.4848-ltl-sat-affine/` (`check-1`)

**Pass-2 Verdict: PASS (`0` remaining blocking defects; Pass-1 `B1` and `N1–N2` verified fixed across `PROOF.md` and `verify.py`)**

## 1. Pass-2 Diff Verification (`PROOF.md` & `verify.py`)
Directly verified all Pass-1 fixes (`#2422`):
- **`B1` (`PROOF.md L19, L25` & `verify.py L403–404`, `Suite 2`):** `PROOF.md L19` now defines $v \ge 1$ (padding one dummy proposition if variable-free) and $d := \max(1, \max \X\text{-depth}) \le \max(1, n)$, ensuring every cutoff interval $[\max(0, c_u - d + 1), c_u]$ is non-empty and contains $c_u$ (`L25`). `verify.py L403–404` applies `nvars = max(1, nvars)` and `d = max([1, template_x_depth(root_tmpl)] + ...)`, and directly confirmed `verify_np_certificate_FGX(("F", ("xor", ("var", 0), ("var", 0))), 1, [2], (0, [], 1)) == False` and `[-1] == False` (`d=0 UNSAT F(x0^x0) checks PASS`).
- **`N1` (`PROOF.md L56, L58`):** Tightened Case 3 to `"if both y_i = 1 i.o. and y_i \neq \mathrm{clk} i.o."`, and stated the explicit completeness witness $\mathrm{clk} \equiv 1^\omega$, $y_i \equiv (01)^\omega$ / $0^\omega$, $z_{j, r^*} = \mathbf{1}_{[j, \infty)}$.
- **`N2` (`PROOF.md L27, L32, L83, L89–90`):** Clarified `[a_m, b_m + d]` explicit cluster variable span and $O(\log K) = O(\log S)$-depth binary `AND`-trees evaluating in $O(S)$ size within a single $c_0^+ c_1^+$ plateau.

## 2. Gate 1 & Core Math Summary
- **Primary source (`tools/.arxiv_cache/eprint/0812.4848/`):** Verbatim match to `intro.tex L116–124`, `concl.tex L4–36` Table `tab:results_concl`, and `p.tex L270–295` (`26` of `60` open affine cells settled, `34` remaining cells explicitly scoped).
- **Proofs:** Post-lattice base independence for $\cL$ and $\cL_0$, `Theorem 1.1` ($\mathrm{NP}$ via monotone-$\F$ breakpoints + $\mathbb{F}_2$ affine subspace repeated squaring), `Theorem 1.2` (`L`), `Theorem 1.3` (`L_0` via $\Phi_{\mathrm{order}}$), and `Theorem 2` (`PSPACE` for all 16 $\U$-containing fragments over $\cL$ via 4-phase stutter clock, `(a \U c_2)` `AND`, `LFSR` timeout/reset, and `Phi_master`) are sound.

## 3. Post-Edit Verification Outputs
- **Target `verify.py` (`1,121` lines, AST clean `floats=[] divs=[] float_calls=[] random=[]`, `exit 0`):**
  `2.89s` real, `31,637,504` B max RSS, Suites `0–4` (`ALL VERIFICATION SUITES PASS`, incl. `(+ d=0 UNSAT checks)`).
- **Blind independent script (`notes/indep_check_check-1.py`, `1,119` lines, AST clean `floats=[] divs=[] float_calls=[] random=[]`, `exit 0`):**
  `13.05s` real, `31,686,656` B max RSS, `ALL INDEPENDENT CHECKS PASSED (12679452292 ns)` (`[1/4]` base independence, `[2/4]` `Theorem 1.1` vs brute-force lassos, `[3/4]` `Theorems 1.2–1.3`, `[4/4]` `Theorem 2` stutter clock, `AND` gadget & concrete `L({\U},{\oplus,1})` DTM lasso).
