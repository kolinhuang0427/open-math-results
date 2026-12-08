# Gate 4 Blind Adversarial Audit: `targets/karchmer-1993-span-program-lower-bound`

**Auditor:** `audit-89` (blind Pro audit)  
**Date:** 2026-12-08 (UTC)  
**Files inspected (strictly blind):** `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py` (no `notes/` or prior transcripts read in either Pass 1 or Pass 2).  
**Final Verdict (Pass 2):** **`PASS`** — **0 blockers, 0 remaining minors.** All 3 surgical blockers and all 4 minors from Pass 1 are cleanly resolved and independently verified; `.venv/bin/python -W error -u targets/karchmer-1993-span-program-lower-bound/verify.py` exits `0` with all 8 suites `[PASS]` and clean pure-stdlib AST purity.

---

## Pass-2 Verification Summary (`PASS`)

Re-read the complete revised `PROOF.md` (lines 1–417) and `verify.py` (header + full independent AST audit), checked every newly edited equation and boundary case, and re-ran `.venv/bin/python -W error -u targets/karchmer-1993-span-program-lower-bound/verify.py`:

| Pass-1 Finding | Location | Pass-2 Resolution Check | Status |
|---|---|---|---|
| **Blocker 1:** Inverted rescaling `A -> sqrt(W_-) A` in Thm 3(3) | `PROOF.md` L383 | Replaced by $A \mapsto A/\sqrt{W_-}$, scaling $w \mapsto \sqrt{W_-}\, w$, $E_P \mapsto W_- E_P$, and $W_- \mapsto 1$. Verified algebraically. | **RESOLVED** |
| **Blocker 2:** False exact equality `(272/100)^5 = 148,882,797,568/1,000,000,000` in Lem 3.5 | `PROOF.md` L197–198 | Replaced by $e < 272/100 < 3 \implies e^{2(1+4/e)} < e^5 < 3^5 = 243 < 256 = 2^8$. Completely exact. | **RESOLVED** |
| **Blocker 3:** Unhandled $q_x = 0$ precondition violation for Remark 3.3 in Thm 3(1) | `PROOF.md` L375 | Explicitly handles $K_\rho = 0$, omits $q_x = 0$ inputs (where $M_x$ is empty and $f(x) = 0$ identically), proves $X_\rho^+ := \{x : q_x \ge 1\}$ is nonempty for $K_\rho \ge 1$, and invokes Remark 3.3 strictly on $q_x \in \{1, \dots, s\}$ and $q_x + 1 \in \{2, \dots, s+1\}$. | **RESOLVED** |
| **Minor 1:** `[Jef22, Theorem 1.2]` citation number | `PROOF.md` L52 | Updated to `[Jef22, Theorem 1.3] / Theorem 4.2`, matching `Theory of Computing 18(11)` (2022), p. 4. | **RESOLVED** |
| **Minor 2:** Quantifier order in Thm 3 & trivial $0$-cases | `PROOF.md` L243, L363–398 | Clarified fixed $\varepsilon \in (0,1)$ as $n \to \infty$ (and $\varepsilon \gg 2^{-n/2}(\log n)/\sqrt{n}$) for Parts (1) & (3), sharpened additive term to $O(2^{n/2}(\log n)/\sqrt{n})$, handled $M_{r,P}=0, K_\rho=0, K=0, s=0, d=0$, and verified the new non-asymptotic Part (2) bound: whenever $d \ge 1$, $(1-\varepsilon)^2 2^n \ge 2n^2 \ge 128 \implies 2 + 2^{(1-\varepsilon)^2 2^n} < 2^{(1-\varepsilon)^2 2^n + 1}$, so failure fraction $\le 2^{-\varepsilon 2^n + 1} \le 2^{-\frac{1}{2}\varepsilon 2^n}$ whenever $\varepsilon 2^n \ge 2$. | **RESOLVED** |
| **Minor 3:** Lemma 5.4 $W_-^{\mathbb{R}} > 0$, constant-$f$, & inner-product convention | `PROOF.md` L299 | Handles $f \equiv 0$ ($0 = 0$) and $f \equiv 1$ ($1 \le 2$) directly, states physics convention ($\langle v, u \rangle_{\mathbb{C}}$ $\mathbb{C}$-linear in $u$), and proves $w_-(y, P_{\mathbb{R}}) \ge 1/\|w\|_{\mathbb{R}}^2 > 0$, hence $0 < W_-^{\mathbb{R}} \le W_- < \infty$ and $\kappa/W_- \le \kappa/W_-^{\mathbb{R}}$. | **RESOLVED** |
| **Minor 4:** `verify.py` L10 docstring `"Q and GF(5)"` | `verify.py` L10 | Updated docstring to `"over Q"`, matching `verify_lemma34_rbg_proof()`. | **RESOLVED** |

### Pass-2 Verification Run & Independent AST Check
- Command: `.venv/bin/python -W error -u targets/karchmer-1993-span-program-lower-bound/verify.py`
  - Exit code: `0`
  - Output: `[PASS]` on suites `0` through `7` (`ALL PURE-STDLIB EXACT VERIFICATION CHECKS PASSED.`).
- Independent AST purity audit on revised `verify.py`:
  - Imports: `ast`, `fractions`, `itertools`, `math`, `pathlib`, `random` (pure Python stdlib).
  - `math.*` attributes used: `comb`, `factorial` only.
  - `float`/`complex` constants: `0`; `ast.Div`: `0`; negative `ast.Pow`: `0`; `float`/`complex`/`round`/`eval`/`exec` calls: `0`.

---

## Comprehensive Mathematical Audit Log (Verified Across Pass 1 & Pass 2)

### 1. Theorem 1 & Corollaries 1A–1B (Arbitrary-Field Exact General Span Programs)
- **Lemma 2.3 (L86–91):** Quotient by $T = A(H_{\mathrm{true}})$ ($\tau \notin T$ since $f \not\equiv 1$), finite-dimensional $V' = \sum_{j,b} X_{j,b}$, exact equivalence $\tau \in A(H(y)) \iff \tau' \in A'(H'(y))$, and $\dim H'_{j,b} \le \dim H_{j,b}$, $\dim V' \le \min(\dim V, s(P'))$. Valid even for $\dim V = \infty$, without Axiom of Choice.
- **Step 1 (L214):** Tensoring $V'$ with $\mathbb{K} = \mathbb{F}(t)$ preserves $\dim X_{j,b}$ and matrix rank, hence preserves $f$ and $c_i(f)$ over every finite field (including $\mathbb{F}_2$).
- **Step 2 (L216–222):** $W_i = \mathrm{span}(\{\tau\} \cup \bigcup_{j \in B_i}(X_{j,0} \cup X_{j,1}))$ has $1 \le D \le s_i + 1$. Exact equivalence $f_z(x) = 1 \iff \tau \in V_i(x) + V_{\mathrm{out}}(z) \iff \tau \in V_i(x) + U(z)$ where $U(z) = W_i \cap V_{\mathrm{out}}(z)$, holding even when $\tau \in V_{\mathrm{out}}(z)$, $r = 0$, or $r = D$.
- **Step 3 (L224–238):** Standard nondegenerate bilinear pairing $(u, v) \mapsto u^T v$ yields $(S^\perp)^\perp = S$ and $(V_i(x)+U)^\perp = V_i(x)^\perp \cap U^\perp$ over every field $\mathbb{K}$, including characteristic $2$ (never assumes $S \cap S^\perp = \{0\}$). Confirmed basis construction $c_x^{(0)}, \dots, c_x^{(q_x-1)}$ and exact chain $\tau \notin V_i(x) + U \iff \mathrm{rank}_{\mathbb{K}}(A_U C_x) = \mathrm{rank}_{\mathbb{K}}(A_U \tilde{C}_x)$ across $r=0, r=D, q_x=1$, and isotropic characteristic-$2$ subspaces (independently stress-tested in Python over $\mathbb{F}_2$).
- **Step 4 & Lemmas 3.1–3.2, 3.4–3.5 (L158–201, L240–257):**
  - Lemma 3.2: product $G(L, R) = \prod_{\ell, k} g_{\ell, k}(L, R)$ is nonzero in the integral domain $\mathbb{K}[L, R]$, so non-root $(L^*, R^*)$ exists over infinite $\mathbb{K}$ by Lemma 3.1.
  - Non-circularity verified: $M_{r,P}$ representatives $u^{(1)}, \dots, u^{(M_{r,P})} \in \mathbb{K}^N$ are fixed first, giving fixed $(L^*, R^*)$ and fixed polynomials $p_{x,k}, \tilde{p}_{x,k}$ of degree $\le k$ with $\Sigma \le 2^b r(r+1)$; Lemma 3.4 (verified verbatim against [RBG01, Theorem 1.1], with upper-triangular evaluation matrix $(g_a(u^{(b)}))$) yields $M_{r,P} \le \binom{r(D-r) + 2^b r(r+1)}{r(D-r)}$.
  - Edge case $s_i = 0$ ($D = 1$) gives $F(1, b) = 2$, matching $c_i(f) \le 2$.
  - Lemma 3.5: monotonicity in $D$ and $F(D, b) \le 2^{\frac{D^2}{4}(b+4)+D} \le 2^{\frac{D^2}{4}(b+8)}$ verified analytically and by exact integer computation for $1 \le D \le 15, 1 \le b \le 10$.
- **Lemmas 2.7, 2.9 & Corollaries 1A, 1B (L121–150, L259–270):**
  - $\mathrm{ISA}_n$: $h(1)=5, h(4)=164, h(5)=517$; $c_i(\mathrm{ISA}_n) = 2^{2^b}$ exact; all Lemma 2.7 inequalities verified; Cor 1A ($n \ge 164 \implies k \ge 4, b \ge 6, 2^b/(b+8) \ge 64/14 > 4, \log_2 n > 7 \implies b+8 < 4\log_2 n$, $96\sqrt{3} = \sqrt{27648} < \sqrt{27889} = 167$) exact.
  - $\mathrm{ED}_n$: $g(1)=4, g(2)=16, g(4)=128, g(5)=320$; $c_i(\mathrm{ED}_n) = \binom{m^2}{m-1} + 1 > m^{m-1} = 2^{t(m-1)}$ exact for $t \ge 2$; Cor 1B ($n \ge 128 \implies t \ge 4, m \ge 16, b \ge 8, t(2^t-1)/(2t+8) \ge 15/4 > 1, \log_2 n \ge 7 \implies b+8 < 4\log_2 n$, $12 \cdot 8 = 96$) exact.

### 2. Theorem 2 & Corollaries 2A–2B ($\kappa$-Approximate Real & Complex Span Programs)
- **Definition 2.4 & Lemma 2.5 (L95–115):** Verified verbatim against Jeffery (`Theory of Computing 18(11)`, 2022, Definition 3.6 & p. 13). Cauchy–Schwarz gives $E_P(y) \ge 1/W_-$ ($f(y)=0$) and $E_P(y) \le \kappa/W_-$ ($f(y)=1$).
- **Step 1 (L308–322):** Orthogonal split $H = H_i \oplus H_{\mathrm{out}}$, fixed subspaces $W_i, U_1 = W_i \cap \mathrm{im}(A_{\mathrm{out}})$ ($D_1 \le s_i + 1$). Quotient map $\pi_z : V \to V/K(z)$ and restriction of $T_z = \pi_z \circ (A_{\mathrm{out}}|_{H_{\mathrm{out}}(z)^\perp})$ to $(\ker T_z)^\perp \xrightarrow{\sim} \mathrm{im}(T_z)$ handles all singular/rank-deficient/zero $A_{\mathrm{out}}$ and $T_z$ exactly, producing linear $L_z(v)$ and exact PSD Gram matrix $Q(z) \in \mathbb{R}^{D_1 \times D_1}$ (independently stress-tested in Python with zero columns, duplicate columns, $H_{\mathrm{true}} \neq 0$, $H_{\mathrm{false}} \neq 0$, and singular $M_x(Q(z))$).
- **Step 2 & Lemmas 5.1–5.2 (L278–291, L324–334):**
  - Algebraic signs in $M_x(Q)$ verified term-by-term; Lemma 5.1 holds for singular $H_0 \succeq 0$.
  - Lemma 5.2 verified: for real symmetric $M$ with real eigenvalues $\lambda_1, \dots, \lambda_d$, assuming $e_k(M) \ge 0$ for all $k$ and $\lambda_j < 0$ yields $0 = \prod_r (-\lambda_j + \lambda_r) = (-\lambda_j)^d + \sum_{k=1}^d e_k(M)(-\lambda_j)^{d-k} \ge (-\lambda_j)^d > 0$, contradiction—immune to arbitrary zero-eigenvalue multiplicities.
  - $+\varepsilon$ shift ($\varepsilon = \delta/2 > 0$, $\delta = \min\{-e_k(M_x(Q(z))) : e_k < 0\}$): shifts every $0$ into $+\varepsilon > 0$ while keeping every negative value $\le -\delta/2 < 0$, so $\prod p_{x,k}(Q(z)) \neq 0$ at every $Q(z)$ and Fact 5.3 ([War68, Theorem 3] / [RBG01, Theorem 2.2], verified against both primary papers) applies validly to strict sign-patterns $\{-1, +1\}^m$.
- **Step 3, Lemma 5.4 & Corollaries 2A–2B (L296–299, L336–357):** Both $m < N$ and $m \ge N$ cases verified; monotonicity of $(A/t)^t$ on $[1, N_{\max}]$ verified ($A/e \ge 8(s_i+1)^2 > N_{\max}$); $8e < 21.76 < 32 = 2^5$; Lemma 5.4 verified for all $f$ and $\kappa \in (0,1)$; Cor 2A (`2*216^2 = 93,312 > 82,944 = 288^2`, $n \ge 517 = h(5)$) and Cor 2B (`48^2 * 6 = 13,824 < 14,400 = 120^2`, $n \ge 320 = g(5)$) exact, uniform over all $\kappa \in (0, 1)$.

### 3. Theorem 3 (Sharp Nonconstructive Lower Bounds)
- **Theorem 3(1) (L364–366, L375–377):** Exact padding, $K_\rho = 0$ and $q_x = 0$ handled cleanly, Remark 3.3 on $X_\rho^+$, Lemma 3.4 bound $(3e \cdot 2^n)^{s^2}$, no floor off-by-one error (integer $> \lfloor X \rfloor \implies \ge \lfloor X \rfloor + 1 > X$).
- **Theorem 3(2) (L367–369, L379–381):** $M_x \in \mathbb{K}^{nd \times d}$ ($nd \ge 8 \ge 1$), Remark 3.3 leading-minor compression removes the $(nd)^d$ minor-count blowup of BGW99 / RBG01, yielding $N_{\mathrm{sdim}}(\mathbb{F}, n, d) \le 2 + (2e \cdot 2^n/n)^{2nd^2}$ and $\mathrm{sdim}_{\mathbb{F}}(f) \ge (1-\varepsilon) 2^{n/2}/(\sqrt{2}\, n)$ non-asymptotically whenever $\varepsilon 2^n \ge 2$ (consistent with finite-field Shannon counting $2^{n/2}/\sqrt{2n}$).
- **Theorem 3(3) (L370–372, L383–398):** Padding, $A \mapsto A/\sqrt{W_-}$ rescaling to $W_- = 1$, global penalty $\alpha^*$, exact inner-product identity, degree-$\le 2$ homogeneous PSD matrix $M_x(A, \theta)$ in $N = s^2 + 1$ variables (yielding simultaneous uniformity over all $\kappa \in (0, 1)$), $+\varepsilon_0$ shift, and Warren Theorem 3 with $(s+1)^2 \le 2(s^2+1)$ all verified cleanly.
