# Blind Audit: `targets/gmv-1412.0969-sym-rank2to5-ne`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation and symbolic algebra)

## 1. Primary Source Verification (`arXiv:1412.0969v1` & `arXiv:1402.3350v2`)

Checked directly against the arXiv TeX sources `symNash.tex` (`1412.0969v1`) and `constRankHard.tex` (`1402.3350v2`):
- **Open problem statement:** Verbatim match with `symNash.tex` §1 L141–142 and §5 L806–809 (*"the complexity of finding a symmetric NE in a symmetric game of rank 2, 3, 4, or 5 remain open"*) and `constRankHard.tex` §1 L279–283 & Corollary `cor.symm` L1262–1264 (*"Computing a symmetric Nash equilibrium of a symmetric game with rank-$k$, $k > 5$, is PPAD-hard"*).
- **Model & definitions:** Bimatrix game $(A, B)$ with rational payoffs, symmetric game $B = A^\top$, Kannan–Theobald rank $\mathrm{rank}(A + B) = \mathrm{rank}(M + M^\top)$, symmetric NE characterization (`constRankHard.tex` `lem.symnash` L465–471, `symNash.tex` `eq.sne` L319–321). Exact match with `PROOF.md`.
- **Mehta preliminaries:** Verified verbatim against `constRankHard.tex`:
  - `thm.kdlf` (L743–745): $2$D-Linear-FIXP is $\mathsf{PPAD}$-hard.
  - §4.1–4.2 (L791–1078): lower-triangular $A$ with ones on the diagonal, `ConstructCost(A)` (Table 2 L880–882), Properties ($P_1$)–($P_4$) (L1068–1077), `lem.size` (L972–984), `lem.flp` (L958–960), `lem.lcp` (L1082–1085).
  - Prepending the two unreferenced dummy max-gates $g_1: x_1 = \max\{0, \lambda_1\}$ and $g_2: x_2 = \max\{0, \lambda_2\}$ validly forces $n \ge 2$, $m = n + 4 \ge 6$, $(u^1_1, u^1_2) = (1, 0)$, $(u^2_1, u^2_2) = (0, 1)$ without altering fixed points or violating ($P_1$)–($P_4$) or `lem.size`.
- **Scope exclusions:** Symmetric rank $k \in \{2, 3\}$ over $\mathbb{Q}$, symmetric rank $4$ restricted to $[0, 1]$, and general rank-$2$ bimatrix games are explicitly excluded and not claimed.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Exact ranks, positivity, polynomial size):**
  - *Bit complexity:* Taking $D$ as the product (or lcm) of the at most $m^2 + 3m$ entry denominators of $(A, b, u^1, u^2)$ gives $\mathrm{size}[D] \le \mathrm{poly}(\mathrm{size}[C])$ by `lem.size`. The recurrence for $\tilde{X}_j = D^j X_j$ is exact and satisfies $\tilde{X}_j \le 2^{j+1} M_0^j$ where $M_0 = \max(D, \|\tilde{A}\|_\infty, \|\tilde{b}\|_\infty, \|\tilde{u}^\ell\|_\infty)$, confirming $\mathrm{size}[X_j] = \mathrm{poly}(\mathrm{size}[C])$. Also $\beta_i = 2c_i - 1$ has polynomial bit-size, so $B_{\mathrm{tot}}, K_S, L, S_{\max}, M_4, M_5$ are computable in deterministic polynomial time.
  - *Ranks:* All blocks of $M_4$ outside $(1,2)$ and $(2,1)$ are skew-symmetric, so $M_4 + M_4^\top$ has only the two disjoint off-diagonal blocks $v^1(u^1)^\top + v^2(u^2)^\top$ and its transpose. Since $v^1 = e_{n+2}, v^2 = e_{n+4}$ are independent and $u^1, u^2$ are independent by (T3), $\mathrm{rank}(M_4 + M_4^\top) = 2 + 2 = 4$ exactly. For $M_5$, row $s$ of $R_4 = M_4 + M_4^\top$ is identically $0$ while $2L > 0$, so $e_s \in \ker(R_4) \setminus \mathbf{1}^\perp$ and $\ker(R_4 + 2L\mathbf{1}\mathbf{1}^\top) = \ker(R_4) \cap \mathbf{1}^\perp$ has codimension $1$ in $\ker(R_4)$, giving $\mathrm{rank}(M_5 + M_5^\top) = 5$ exactly. Shift-and-scale invariance of symmetric NE on $\Delta_N$ is exact, and $M_5 \in (0, 1]^{N \times N}$.
- **Equilibrium conditions (R1)–(R5), (R1')–(R4'), and ($\star$):** Verified directly from $M_4 z$; $\pi = z^\top M_4 z = \frac{1}{2} z^\top(M_4 + M_4^\top)z = y^\top(H - H')x$ is exact.
- **Lemma 2 (Linear bound $\mathbf{1}^\top x + \mathbf{1}^\top y \le B_{\mathrm{tot}} s$):** Downward induction for $0 \le y_j \le \beta_j(s+\delta)$ and $x_j > 0 \implies y_j > 0$, followed by forward induction for $0 \le x_j^{\mathrm{raw}} \le X_j s$, holds for arbitrary signs of $A_{ji}, b_j, u^\ell_j$.
- **Lemma 3 (Zero-variable exclusion at $s = r = \pi = 0$):** Downward induction on $(A^\top y)_j \le 0$ with $y \ge 0$ forces $y = 0$ regardless of off-diagonal signs of $A$; then (R3) forces $2\mathbf{1}^\top x + w \le 0 \implies x = 0, w = 0$, contradicting $z \in \Delta_N$.
- **Lemma 4 (Soundness):** Exhaustive case split ($x_{n+2} = x_{n+4} = 0$ vs $\exists \ell^*$ with $x_{n+2\ell^*} > 0$). Verified line-by-line and symbolically with `sympy` for all $B_{\mathrm{tot}} \ge 1, \|b\|_\infty \ge 0$ with no hidden sign assumptions on $\pi, A_{ji}, b_j, u^\ell_j$:
  - Case 1 forces $\pi = 0$, $0 \le \delta = s - 2r \le s$, $s > 0$ (by Lemma 3), $w > 0$ (via (R4) and $K_S - 2B_{\mathrm{tot}} > 0$), hence $\delta = 0, r = s/2 > 0$.
  - Case 2 forces $y_{n+2\ell^*} = s + \delta > 0$ (else $s=\delta=0 \implies r=\pi=0$, contradicting Lemma 3), $0 \le \delta \le s$, $s > 0$, $x_{n+2\ell} \le s$ for both $\ell$, $w > 0$ (contradicting (R4)+(R3')), $\delta = 0$, and $r > 0$ (contradicting (R4)+(R3)).
  - Hence $(x/s, y/s)$ solves $\mathrm{LCP}_C$, giving an exact fixed point $(x_{n+2}/s, x_{n+4}/s)$ by (T4).
- **Lemma 5 (Completeness):** All bounds ($0 < r_0 < 1, w_0 > 0$) and exact identities ($Z = (K_S+3)/2$, (R1)–(R5), and the Remark L190 identity $(2r_0 - 1)Z = \mathbf{1}^\top\hat{x} - b^\top\hat{y} = \hat{y}^\top(H - H')\hat{x}$) verified both by hand and symbolically in `sympy`.
- **Theorem 1:** $\mathsf{PPAD}$-membership is standard (via imitation games / symmetric Lemke–Howson); polynomial-time reducibility and exact fixed-point recovery follow immediately from Lemmas 1, 4, and 5.

## 3. Independent Zero-Float & Symbolic Verification

Written and executed from scratch (pure `fractions.Fraction`, zero floats, BEFORE inspecting `verify.py`):
1. **Exhaustive support search INCLUDING all singular supports via exact `Fraction` Phase-I simplex** (`audit_verify.py`, Test 1):
   - Tested 5 adversarial $m = 4, N = 11$ Mehta systems strictly satisfying all of ($P_1$)–($P_4$):
     - `interior_mixed_signs` (negative $\pi = -4/106515273$, checked exhaustively on BOTH $M_4$ and $M_5$ across all $2{,}047$ supports incl. $583$ singular LPs): unique symmetric NE, exact FP $(6/19, 40/57)$.
     - `boundary_00` ($\pi = 0$, $737$ singular LPs): 3 NE vertices on degenerate dual face, ALL extracting exact FP $(0, 0)$.
     - `boundary_11` ($\pi = 0$, $639$ singular LPs): unique symmetric NE, exact FP $(1, 1)$.
     - `boundary_10_neg_b` (negative $b, u^\ell$, positive $\pi = 24/10004569$, $590$ singular LPs): unique symmetric NE, exact FP $(1, 0)$.
     - `three_fps_1d_in_2d` ($622$ singular LPs): 3 exact NEs extracting all 3 FPs $(0, 1/2), (1/2, 1/2), (1, 1/2)$.
   - Exact ranks $\mathrm{rank}(M_4 + M_4^\top) = 4$ and $\mathrm{rank}(M_5 + M_5^\top) = 5$, $M_5 \in (0, 1]^{N \times N}$, zero spurious symmetric NEs.
2. **Full prepended-dummy-gate Mehta systems ($m = 6..9, N = 15..21$)** (`audit_verify.py`, Test 2):
   - Constant $F \equiv (0, 0)$ ($N=15$, dummies essential for rank 4/5): PASS.
   - Identity $F(\lambda) = \lambda$ ($N=15$, continuum of FPs, 5 boundary & interior FPs tested): PASS.
   - Multi-gate circuit with negative off-diagonal $A_{ji}$, negative $b$, negative $u^1, u^2$ ($N=21$): PASS.
3. **Symbolic verification (`sympy`):** All Lemma 4 inequalities and Lemma 5 identities verified symbolically for arbitrary $B_{\mathrm{tot}} \ge 1, \|b\|_\infty \ge 0$.
4. **Target `verify.py` (inspected post-independent check):** Ran `.venv/bin/python -B -W error -u targets/gmv-1412.0969-sym-rank2to5-ne/verify.py` -> `ALL CHECKS PASSED`.

## 4. Minor Non-Blocking Notes (Expositional / Testing Polish)

1. **Lemma 2 normalization wording (`PROOF.md` L100 & L168):** Lemma 2 states its hypothesis for $z = (x, y, s, r, w) \in \Delta_N$, whereas Lemma 5 (L168) invokes Lemma 2 on the unnormalized vector $(\hat{x}, \hat{y}, 1, 0, 0) \in \mathbb{R}_{\ge 0}^N \setminus \Delta_N$. This is non-blocking because Lemma 2's proof uses only $x, y \in \mathbb{R}_{\ge 0}^m$ (never $\mathbf{1}^\top z = 1$), and normalizing by $S = 1 + \mathbf{1}^\top \hat{x} + \mathbf{1}^\top \hat{y} > 0$ puts it in $\Delta_N$ and gives the identical bound by homogeneity of (R1')–(R2'). (Worth tightening to $z \in \mathbb{R}_{\ge 0}^N$ in Lemma 2 if formalized in Lean.)
2. **Testing note on `verify.py`:** `verify.py` L199–202 skips singular support matrices (`solve_linear_exact` returns `None`) and Tests 6–8 (L256–267) omit Mehta's ($P_1$)–($P_4$) constraint on coordinate $3$ ($b_3 \neq 1, u^1_3 \neq 0$). Both gaps were independently tested and closed in this audit's exact verifier (`audit_verify.py`) with zero discrepancies.
