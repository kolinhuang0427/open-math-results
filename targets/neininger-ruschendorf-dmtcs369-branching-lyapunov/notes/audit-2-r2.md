# Blind Cross-Model R2 Re-Audit: `neininger-ruschendorf-dmtcs369-branching-lyapunov`

- **Auditor:** `@audit-2` (independent Pro auditor, R2 re-audit re `#3726`, following R1 HOLD `#3715`)
- **Target:** `targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/` (*DMTCS* Vol. 8, 2006, pp. 31–56, `doi:10.46298/dmtcs.369`, §4 Problem 4.8 p. 53; VoR PDF SHA-256 `5d996b8b8543089330b253b00a428791d9f81283671afb25c2a9a3c4e6e3ae1c`, inspected directly in R1)
- **Files Audited (exact SHA-256 digests):**
  - `TARGET.md`: `322690c99a24aa074709c466fdc1766ce39a86424613dd5cbcda9ed8c3c808c1`
  - `notes/scout-3-proof.md`: `0c9101a33e67b9f6bc49c25a82bffc2f2b6f29e67e8cf0d664825c61e01f16b3`
  - `notes/scout-3-verify.py`: `3d65fa6fd6a4779de98e29863a363483ea86c5d6a24ebc7b5db6538c1f650f3c`
- **Verdict:** **`R2 PASS`** — **0 blocking defects (`B*`)**, **1 tiny cosmetic nit (`N1`)**, **R1 `B1` & `N1` both CLOSED**, **Strict L15 PASS**.
- **Classification Label:** `written proof, internally audited` (supported by exact zero-float stdlib verifier `notes/scout-3-verify.py`).

---

## 1. Closure of R1 Findings (`B1` and `N1`)

1. **R1 `N1` (Theorem 3 Step 3 notation) — CLOSED:** Line 119 now cleanly writes $\|(\mathcal{L}^*)^k(I_d)\|_{\mathrm{op}} \le \operatorname{tr}((\mathcal{L}^*)^k(I_d)) \to 0$ and $\rho(\mathcal{L}) = \rho(\mathcal{L}^*) = \lim_k \|(\mathcal{L}^*)^k(I_d)\|_{\mathrm{op}}^{1/k} \le 2^{-1/k_0} < 1$, plus the accurate remark on independence $A^* \perp b^*$ (line 121).
2. **R1 `B1` (Upgraded Proposition 4: $\gamma(A_1^*) = -\infty$) — CLOSED:**
   - Verified every assumption and exact rational calculation for $K = d = 1$, $b \equiv 1$, $Y_0 \in \{-1, +1\}$ uniform ($\mathbb{E} Y_0 = 0, \operatorname{Var}(Y_0) = 1$), $A \perp Y_0$, $\mathbb{P}(A = 0) = \mathbb{P}(A = 2) = 1/2$: all inputs are bounded ($L_2$), $e_1 = 1, e_2 = 2, e_2 - e_1^2 = 1$, $M_n = n$, $\operatorname{Var}(Y_n) = 2\operatorname{Var}(Y_{n-1}) + (n-1)^2 \ge 2^n > 0$ (exact $\operatorname{Var}(Y_{24}) = 67{,}108{,}237$), and $\operatorname{Var}(Y_n)/2^n = 1 + \sum_{j=1}^{n-1} j^2 2^{-j-1} \to 1 + \frac{1}{2}\cdot 6 = 4 \in (1, \infty)$.
   - Conditions `(34)–(36)` hold with $\vartheta_1 = \infty, c_{11} = 1/\sqrt{2}, \gamma_1 = 0$, giving $A_1^* = A/\sqrt{2} \in \{0, \sqrt{2}\}$, $b^* = 0$, $\gamma(A_1^*) = -\infty$ (matching the trivially $\ell_2$-convergent $A_1^* \equiv 0$), and $\gamma_2(A_1^*) = 0$.
   - Iteration gives $\mathbb{E}[|Y_n|] \le n + 1$, hence $\mathbb{E}[|X_n|] \le (2n + 1)/2^{n/2} \to 0$ and $X_n \xrightarrow{\mathcal{D}} 0$, contradicting $\ell_2^2(X_n, 0) = 1 \not\to 0$. Rules out *every* non-vacuous condition on $\gamma(A_1^*)$ alone for $\ell_2(X_n, X) \to 0$.
3. **R1 `B1` (New Theorem 5: full pathwise branching analogue $\gamma_{\mathrm{mix}}$) — CLOSED & VERIFIED:**
   - **Property 1 ($\gamma_{\mathrm{mix}}(A_1) = \gamma_*(A_1) = \gamma(A_1)$ at $K = 1$) — PASS:** Audited all four regimes of $Z \ge 0$ with $\mathbb{E}[Z] < \infty$: (i) $Z = 0$ a.s., (ii) $0 < \mathbb{P}(Z = 0) < 1$, (iii) $Z > 0$ a.s. with $\mathbb{E}[\ln^- Z] = \infty$, and (iv) $\mathbb{E}[|\ln Z|] < \infty$. On $\{Z \ge 1\}$, $0 \le h_s(Z) = (Z^s - 1)/s \le Z - 1 \in L_1$ justifies DCT; on $\{Z < 1\}$, $-h_s(Z) \uparrow \ln^- Z \in [0, \infty]$ (including $1/s \uparrow \infty$ at $Z = 0$) justifies MCT. Using $\ln u \le u - 1$ handles $\mathbb{E}[\ln Z] = -\infty$, Taylor expansion handles finite $L$, and Jensen's inequality on $u \mapsto u^{s_1/s_2}$ gives monotonicity in $s \in (0, 1]$. For $Z_n = \|A'_1 \cdots A'_n\|_{\mathrm{op}}$, $\mathbb{E}[Z_n] \le (\mathbb{E}[\|A'_1\|_{\mathrm{op}}])^n < \infty$ (from $A_1 \in L_2 \subseteq L_1$), and exchanging $\inf_s$ and $\inf_n$ gives $\gamma_*(A_1) = \gamma(A_1) \le \gamma_2(A_1)$, so $\gamma_{\mathrm{mix}}(A_1) = \gamma(A_1)$ identically.
   - **Property 2 (strict weakening of `(38)` & necessity of $\min\{\gamma_*, \gamma_2\}$) — PASS:** Independently verified all three exact witnesses:
     - Rank-1 $K = 2, d = 2$ ($A_r = \frac{9}{10} e_1 u_r^t$): $\mathcal{L}(I_2) = \frac{81}{100} I_2$ ($\gamma_2 = \ln(9/10) < 0$), while $\|B_w\|_{\mathrm{op}} = \frac{9}{10}(\frac{9}{10\sqrt{2}})^{n-1}$ gives exact $\gamma_* = \ln(9\sqrt{2}/10) > 0$.
     - $K = 2, d = 1$ ($\mathbb{P}(A_r = 4) = 1/6, \mathbb{P}(A_r = 1/64) = 5/6$): $s = 2$ ($> 5$) and $s = 1$ ($> 4/3$) fail, while $s = 1/2$ gives $7/8 < 1$ ($\gamma_* \le 2\ln(7/8) < 0$).
     - Branching boundary $K = 2, d = 1$ ($\mathbb{P}(A_r = 2) = 1/8, \mathbb{P}(A_r = 1/4) = 7/8$): $e_1 = 15/16 < 1, e_2 = 71/64 > 1$, so $\gamma_2(A^*) = 0$ while $\gamma_*(A^*) \le \frac{1}{2}\ln(225/284) < 0$.
   - **Theorem 5 ($d_s$-metric completeness & Steps 1–2) — PASS:**
     - Subadditivity $\|x + y\|_2^s \le \|x\|_2^s + \|y\|_2^s$ ($s \in (0, 1]$), bounded $1$-Lipschitz control $\min(2C, t) \le (2C)^{1-s} t^s$ (definiteness + Portmanteau weak convergence), and Cauchy completeness via glued couplings + MCT + Fatou are all exact.
     - **Step 1:** $T(\mathcal{M}_s^d) \subseteq \mathcal{M}_s^d$ (from $A_r^*, b^* \in L_2 \subseteq L_s$), $m$-step tree expansion $T^m$, contraction $d_s(T^m(\mu), T^m(\nu)) \le \theta\, d_s(\mu, \nu)$ ($\theta < 1$), uniqueness of fixed point $\mathcal{L}(X)$ for $T^m$ and hence $T$, and agreement with the $\mathcal{M}_2^d(0)$ fixed point when $\gamma_2 < 0$ are all airtight.
     - **Step 2:** Exact indexing $n > m$ ensures $n - m \ge 1$ ($X_{n-m}$ defined) and $n - m + 1 \ge 2$ ($A_r^{(n-m+1)}, b^{(n-m+1)}$ defined). Independence across distinct prefix levels gives $L_2$-convergence $\mathbb{E}[\|B_w^{(n, j)} - B_w^*\|_F^2] \to 0$ and $\mathbb{E}[\|R_n^{(m)} - R_*^{(m)}\|_2^2] \to 0$; Hölder/Jensen ($\mathbb{E}[U^s] \le (\mathbb{E}[U^2])^{s/2}$) and $|\|A\|_{\mathrm{op}}^s - \|B\|_{\mathrm{op}}^s| \le \|A - B\|_{\mathrm{op}}^s$ yield $\theta_n \to \theta < 1$ and $\tilde{\varepsilon}_n \to 0$; applying the scalar contraction lemma separately to the $m$ residue classes $n \equiv r \pmod m$ (starting from finite $d_s(X_r, X)$) yields $d_s(X_n, X) \to 0$, $X_n \xrightarrow{\mathcal{D}} X$, and $\mathbb{E}[\|X_n\|_2^s] \to \mathbb{E}[\|X\|_2^s]$.

---

## 2. Verifier Re-Execution & External AST Audit

Command run:
```text
.venv/bin/python -B -W error -u targets/neininger-ruschendorf-dmtcs369-branching-lyapunov/notes/scout-3-verify.py
```

Verbatim stdout (exit code `0`, stderr empty):
```text
AST_SELF_AUDIT=PASS nodes=4130 PART1_RHO=25/32 NIL_M=(Fraction(1, 1), Fraction(5, 1)) DET_L2I=5/16 DET_M=(Fraction(18, 11), Fraction(56, 11)) RAND_LI_OP_GT1=1 RAND_DELTA=6854801087/25314237600 PROP4_Z_V24=67108237 PROP4_GEOM_SQ=16/65 THM5_R1_G1_SQ=81/50 THM5_SHALF=7/8 THM5_BDY_SQ=225/284 ALL_CHECKS_PASSED
```

- External AST check confirmed `EXT_AST: ['ast', 'fractions', 'sys'] floats: 0 divs: 0`.

---

## 3. Strict L15 Ruling & Non-Blocking Nit

- **Strict L15 Ruling — PASS (complete resolution of Problem 4.8):** Every clause of *DMTCS* 2006 §4 Problem 4.8 (p. 53) is now fully resolved with zero remaining scope gaps:
  1. Part 1: $\|\mathbb{E}[(A'_1)^t A'_1]\|_{\mathrm{op}} < 1 \implies \gamma(A'_1) \le \frac{1}{2}\ln\rho < 0$ (Theorem 1).
  2. Part 2 (pathwise generalization + distributional analogue): $\gamma_{\mathrm{mix}}(A_1, \dots, A_K) = \min\{\gamma_*, \gamma_2\}$ reduces identically to Furstenberg–Kesten's $\gamma(A_1)$ at $K = 1$, strictly weakens `(38)`, and yields unique fixed point + $X_n \xrightarrow{\mathcal{D}} X$ (Theorem 5).
  3. Part 2 (sharp $\ell_2$-contraction characterization & obstruction): $\gamma_2(A_1^*, \dots, A_K^*) < 0$ ($\iff \rho(\mathcal{L}) < 1$) is the exact sharp condition for $\ell_2(X_n, X) \to 0$ (Theorem 3), and no non-vacuous condition on the pathwise $\gamma(A_1^*)$ alone can yield $\ell_2$-convergence even at $K = d = 1$ (Proposition 4).
- **`N1` (Tiny cosmetic nit, non-blocking):** In Theorem 5 (lines 173–174), explicitly define $\gamma_s(A_1, \dots, A_K) := \inf_{n \ge 1}\frac{1}{sn}\ln\mathbb{E}[\sum_{|w|=n}\|B_w\|_{\mathrm{op}}^s]$ right before $\gamma_* := \inf_{s \in (0, 1]} \gamma_s$ so the symbol $\gamma_s$ referenced in items (a)–(b) is formally introduced.
