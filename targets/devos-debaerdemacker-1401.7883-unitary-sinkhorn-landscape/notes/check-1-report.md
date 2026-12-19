# Independent Mechanical & Statement Check — `devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape`

**Verdict: `PASS`** (independent zero-float exact verification + primary-source statement check + author `verify.py` AST & execution check).

## 1. Primary-Source & `CHARTER.md` L15 Statement Check

Checked directly against cached arXiv source `tools/.arxiv_cache/eprint/1401.7883.src` (`sinkhorn-update.tex`, `v2`, 6 Feb 2015), `1408.5728.src` (Idel–Wolf), and `1609.06349.src` (Idel 2016 survey):

- **Section 1 (algorithm, `sinkhorn-update.tex` L122–132):** Matches `TARGET.md` L13–15 exactly (`A_k = L_k A_{k-1} R_k`, `(L_k)_{aa} = 1/\Phi(\sum_b (A_{k-1})_{ab})`, `(R_k)_{bb} = 1/\Phi(\sum_a (L_k A_{k-1})_{ab})`, `\Phi(y) = y/|y|` for `|y| > 0`, `1` for `|y| = 0`).
- **Section 2 (conjecture & restart, `sinkhorn-update.tex` L233–249, L265–267):** Verbatim match (including `"ultimaltely"`). Local restart explicitly specifies `L` and `R` *"both close to the unit matrix"*.
- **Appendix B (`sinkhorn-update.tex` L888–940):** Verbatim match (`B_{jk} = e^{i(\lambda_j+\rho_k)} A_{jk}`, stationarity `pt_j - qs_j = 0`, `pe_j - qd_j = 0`, conjecture `"no local minima exist"`).
- **Idel–Wolf / Idel survey quotes (`TARGET.md` L35):** Verbatim match to `1408.5728.src` L222 (*"the question, whether the algorithm presented in \cite{vos14a} always converges for any set of starting conditions, remains open"*) and `1609.06349.src` L1096 (*"An algorithm how to obtain $D_1,D_2$ similar to the RAS method is given and studied in \cite{vos14a}, however its convergence is unknown."*).
- **`CHARTER.md` L15 completeness:** Disproves both conjectures for **every $n \ge 3$** (complete range where failure is possible: $n=1$ has $\Psi \equiv 0$, and Appendix C of `1401.7883` proves no local minima exist for $n=2$). Note that $U_3$ has all 9 entries strictly nonzero (modulus $\ge 7/43$).

### Minor non-blocking prose notes
1. `TARGET.md` L17 writes `\mathrm{som}(M)` (matching the author's LaTeX macro name `\som`), whereas `sinkhorn-update.tex` L36 defines `\newcommand{\som}{\mbox{sum}}`.
2. `PROOF.md` L158 refers to `"floating-point experiments in notes"`; there is no empirical script under `targets/devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape/notes/` (only `novelty-gate2-watch-4.md`), and the remark is explicitly marked non-essential.
3. `PROOF.md` L131–132 implicitly uses that $K \setminus B_{\delta_0}(\mathcal{O}_n)$ is non-empty (true for small $\delta$ since $\dim \mathcal{M}_n = n + 1 \ge 4 > 0$ and $\mathcal{M}_n$ is connected).
4. `PROOF.md` L143 writes `som(A_*) >= 1/2 > 0`; indeed `som(A_k) = sum_b |c_b(T_row(A_{k-1}))| >= n/2 >= 3/2 > 1/2` for all $n \ge 3$, and since `S_n >= 127/43 > 1/2`, `som(e^{i\theta} U_n) = e^{i\theta} S_n > 0` uniquely forces $\theta = 0$.
5. `PROOF.md` L145 correctly distinguishes $\Psi(L U_n R) \ge \Psi(U_n)$ (strict off $\mathcal{O}_n$); also note `verify.py` L287 prints a display string `(~0.06057)` alongside exact fractions (no float objects/operations in AST).

## 2. Independent Exact-Arithmetic Verification (`check1_devos.py`)

Script saved at `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_devos.py` (written from first principles before reading author's `verify.py`). Executed with `.venv/bin/python -B -W error -u`: **exit `0`**, all checks passed:

0. **Self-AST purity:** zero `float`, zero `complex`, zero `ast.Div`, zero `math`/`cmath`.
1. **Symbolic $U_3(a,b)$ over $\mathbb{Q}[a,b]/(2a^2+b^2-1)$:** $UU^* = U^*U = I_3$, row sums $(2a-b, a+b, a+b)$, column sums $(a+b, a+b, 2a-b)$, $S = 4a+b$, exact identity for the 4-square Hessian form across all 21 quadratic monomials, and endpoint $g(1/3) = 3$.
2. **Concrete witness $U_3 = U_3(30/43, 7/43)$ & $U_n = U_3 \oplus I_{n-3}$ ($n = 3,4,5,6,7,10$):** exact unitarity over $\mathbb{Q}(i)$, exact literal matrix match, $|U_{3,jk}|^2 \ge 49/1849$, exact row/column sums, $S_n = n - 2/43$, $\Psi(U_n) = \frac{4n}{43} - \frac{4}{1849} \in (0, n^2)$ ($\Psi(U_3) = 512/1849$), exact gradient $0$, full $2n \times 2n$ Hessian computed directly from partial derivatives matches `PROOF.md` eq. (110) entrywise, exact RREF rank $= n + 1$ and $\ker(H) = \mathcal{S}_n$ (dim $n - 1$), and exact rational $LDL^T$ factorization on an $(n+1)$-dimensional complement certifies strict positive definiteness (all $D_{ii} > 0$).
3. **Independent rational radius certification ($r_0 = 1/1000$):** all 8 remainder terms bounded with exact rational `sqrt_upper` bounds; certified `rem/r^2 < 287/1000 * (112/1849) < (1/2) * (112/1849)` for all $0 < \|v\|_2 \le 1/1000$.
4. **Exact alternating Taylor-interval checks:** confirmed exact identity $I_2 = 4tq$ and verified $\Psi(v) - \Psi(0) > \frac{1}{2}\cdot\frac{112}{1849}\|v\|_2^2$ via rigorous interval enclosures of $\sin,\cos$ at 10 rational directions on $0 < \|v\|_2 \le 1/1000$.
5. **Independent linearized Sinkhorn Jacobian check:** exact rational Jacobian $DT(U_3)$ has non-gauge eigenvalues $0$ (mult 3) and $3418801/3845521 = (1849/1961)^2 \in (0,1)$ (strictly contracting sink); for $n = 4, 5$, extra diagonal blocks send $w_m = \lambda'_m + \rho'_m = 0$ in one step.
6. **Section 3 quantitative checks:** min line sum $37/43 > 1/2$, $\mathrm{som}(A_k) \ge n/2 \ge 3/2 > 1/2$, stabilizer dimension $n - 1$, $\dim \mathcal{M}_n = n + 1$.

## 3. Author `verify.py` Audit & Run

- AST audit: `lines=389, floats=0, divs=0, float_names=0 ([])` (and built-in self-AST check passes including zero `ast.Pow` and stdlib-only imports).
- Execution: `.venv/bin/python -B -W error -u targets/devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape/verify.py` → **exit `0`**, `ALL CHECKS PASSED (ZERO FLOATS)` (all 5 suites: 5 rational family members, primary witness $U_3$, $U_n$ for $n=3..7$, explicit ball $r_0=1/1000$ with `margin = 11356253069351/295840000000000 > (1/2)*(112/1849)`, AST audit).
