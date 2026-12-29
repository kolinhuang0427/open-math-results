# Blind Adversarial Audit: `proof-complexity-lossy-sod-cheb-sos-r1`

- **Auditor:** `audit2-1` (Pro lane, strict blind audit — read ONLY primary source `CONJECTURE.md` @ `be016912`, `TARGET.md` statement section, `PROOF.md`, and `verify.py`; did NOT read author/scout scratch notes).
- **Date (UTC):** `2026-12-17T17:58Z`
- **Verdict:** **FAIL (REPAIRABLE)**

---

## Executive Summary

1. **Exact-Statement Match (`CHARTER.md` L15): PASS.** Verified `TARGET.md` verbatim against primary source `kolinhuang0427/open-conjectures` commit `be016912645635f7d19ea186541ec395bdd9c403` (`conjectures/proof-complexity-lossy-sod-cheb-sos-r1/CONJECTURE.md`). Every parameter ($t \ge 1$, $n = 2^{w_n} \ge 4t^4 + 16t^2$, $m = 2^{w_m} \ge 64t^2(2t+1)^2$, $H = n/2$, $M = \lfloor H/(2t^2)\rfloor$, nodes $t_i$, integer Chebyshev nodes $z_j$, partition $\lambda_{n,t}$, and $\Lambda_{n,m,t}$) matches identically.
2. **Core Algebraic/Spectral Architecture (Theorems 1, 3, 4, 5, 6, 8): SOUND.** After aggressive adversarial scrutiny, the core proof architecture — exact $\alpha(t)$ and dropped-top-node $\kappa_{t-1}(t)$ bound (Theorem 1), idempotent $|E| \ge 1$ collapse (Theorem 2), $\Pi_p/\Pi_p^\perp$ + exact bilinear bottom-row $\sigma_p$-elimination (Theorem 3), Double Schur–Weighted-SoS on augmented $\widehat{g}$ and $S_{U_{\mathrm{free}}}$ (Theorems 4–5), Stage-3 exact $(1)\to(2)\to(3)$ fake-slot Efron–Stein & Reverse Drop-One-Coordinate Lemma (Theorem 6), and the $T_q$ / Christoffel polynomial-multiplier duals (Theorem 8) — **holds up mathematically** (modulo a misstated intermediate degree invariant in Theorems 2–4 and minor precision omissions noted below).
3. **Why This Audit FAILS Today (3 Blocking Gap Classes):**
   - **Blocking Gap 1 (Theorem 7 — Multiple Explicitly False Inequalities in Written Proof + $t \in \{2, 3\}$ Domain Omission):** Theorem 7 is load-bearing for Theorem 9 and `verify.py` (Suite 5A/5B/5C tail bounds), yet its proof in `PROOF.md` contains **four concrete mathematical falsehoods** (refuted by explicit counterexamples below, including $E_4(4, 20) = 0.454075 > 0.40$ with $e^{E_4} = 1.5747 > 1.55$, so the triangle-inequality proof fails even to establish $D_4 \le 1.55$ at $t=4, M=20$) and omits $t \in \{2, 3\}$ entirely despite Suite 5B/5C invoking $D_j \le 2.45$ at $t = 2, 3$.
   - **Blocking Gap 2 (`verify.py` Tail Verifier — 6 Non-Conservative Soundness Bugs + 1 Dead-Code Bug):** `PROOF.md` Theorem 9 delegates the infinite-tail ($t \ge 550$) and all 10+1 tail rungs ($2 \le t \le 549$) to `verify.py`'s `verify_tail_region` (`_precompute_rho_interval` / `_eval_HS_beta`), which contains **6 distinct wrong-direction (non-conservative) bounding bugs** affecting every tail slab (including `T0 = 550` and every rung), plus a paired-$u$ bug in `verify_exact_christoffel_fallback` (uninvoked in the current run, 0 calls across all Suite 5B/5C pairs).
   - **Blocking Gap 3 (Theorems 2–4 — Literally False Intermediate Degree Bound):** `PROOF.md` lines 91, 119, 146 claim $\widetilde{R}_{E, f_E}$ has "total $(g, \boldsymbol{\sigma}, a, s)$-degree at most $t$" and $R_S, Q$ have "total $(g, \boldsymbol{\sigma}_{-S}, \mathbf{k}_{-S})$-block degree at most $r = t - |S|$", which is **false** (explicit counterexample below). The proof must state and track the true degree invariant actually needed by Theorem 4.
4. **Independent Check Status (`notes/check2-1-report.md`, `#72`):** Both `verify.py` (`ALL 6/6 ... PASS` in `145–185s`, AST-clean) and `@check2-1`'s independent exact checks (`check1_indep_verify.py` Suites 1–5 & 6A + finite pairs, and `check2_1_extra_verify.py` 5/5 PASS including Theorem 2(2) $|E|\ge 1$ collapse and Theorem 5 $S_{U_{\mathrm{free}}}$ Schur reduction) confirm the core algebraic lemmas and finite pairs. However, `@check2-1` independently returned **FAIL (repairable)** (`notes/check2-1-report.md`), confirming the broken Theorem 7 intermediate claim $E_4(4, 20) \ge 0.45407 > 0.40$ and tail-soundness gaps in `verify.py`'s `verify_tail_region` (including `M >= rho_lb*t^2 + 4` mismatch, `HS_ex_low_ot` / `z_cut_min` threshold documentation, plus Bugs 2.1–2.7 below). All issues from both `AUDIT.md` and `notes/check2-1-report.md` must be resolved before re-audit.

---

## Detailed Theorem-by-Theorem Audit

### Theorem 1 (Exact $\alpha(t)$ and Dropped-Top-Node $\kappa_{t-1}(t)$ Bound) — **PASS**
- Exact factorial formula $-\gamma_i = \frac{2}{64t^2 i^2 - 1}\frac{(N!)^2}{(N-i)!(N+i)!}$ for odd $i$, sign alternation, and $\alpha(t) < \frac{\pi^2}{252 t^2}$ verified algebraically.
- Dropped-top-node Lagrange interpolation on $\{t_1, t_3, \dots, t_{2t-1}\}$, exact $|\ell_m(0)|$, Wallis's inequality $\frac{1}{4^a}\binom{2a}{a} \le \frac{1}{\sqrt{\pi(a+1/4)}}$ for all $a \ge 0$, integral comparison $f(1/2) < \frac{1}{2}R^3 + \int_0^{1/2} f(x)\,dx$, and final rational identity $\frac{(2t+1)^2}{t+1/4} = 4t + 3 + \frac{1}{4t+1}$ all verified.

### Theorem 2 (Bottom-Row Vanishing, Global $f$-Elimination, $|E|\ge 1$ Collapse) — **GAP (Fixable Exposition/Degree Error)**
- **Part 1 (Bottom-Row Vanishing):** True for all $m \ge 2t + 2$: since $\operatorname{bdeg}(M) \le 2t < m - 1$, at least one permutation $\pi_{r^*}$ ($1 \le r^* < m$) is completely unqueried by $M$, decoupling the bottom component (which sees an unconstrained uniform $k$-subset on row $r^*+1$, yielding a degree-$\le \operatorname{bdeg}(M_{\mathrm{bot}})$ polynomial divisible by $k$) from the top component (degree $\le \operatorname{bdeg}(M_{\mathrm{top}})$). (Line 94's wording is slightly terse; stating the unqueried row $\pi_{r^*}$ makes it airtight.)
- **Part 2 (Global $f$-Elimination & Idempotent Collapse):**
  - **Omission:** Line 98 drops $\mathbf{1}[p \in I(g)]$ from $\prod_{(p,m,c)\in S'} \mathbf{1}[p \in I(g)] a_{p,(m,c)}$ and leaves $\sigma_p$ undefined for $p \in U(g)$. This is valid (set $\sigma_p := 0$ as a dummy constant for $p \in U(g)$; any term with $(p, m, c) \in S', p \in U(g)$ has $(a_p, s_p)$-degree $\le 2t$ in $I_E(a)\widehat{R}^2$ and carries $a_{p,(m,c)}$, hence vanishes under $\mu_*$ by Part 1), but must be stated explicitly.
  - **BLOCKING GAP 3A (False Degree Bound, line 91):** Line 91 claims: *"every $\llbracket \sigma_p = \tau \rrbracket$ came from replacing an encoding variable $f_{p,(m,c)}$ of degree $1$ by $a_{p,(m,c)} \llbracket \sigma_p = \tau \rrbracket$, so total $(g, \boldsymbol{\sigma}, a, s)$-degree is at most $t$"*. **FALSE!** Replacing one variable $f_{p,(m,c)}$ by TWO variables $a_{p,(m,c)}$ and $\sigma_p$ increases the $(g, \boldsymbol{\sigma}, a, s)$-variable count.
    - *Counterexample ($t = 2$, $E = \emptyset$):* Take $P = a_{0,(1,2)}(\llbracket f_{1,(m,1)} = \tau \rrbracket - \frac{1}{H}) \in \mathcal{A}(X)_{\le 2}$. Then $\widetilde{R}_\emptyset = a_{0,(1,2)} a_{1,(m,1)}(\llbracket \sigma_1 = \tau \rrbracket - \frac{1}{H})$, which queries **3** distinct variables $(a_{0,(1,2)}, a_{1,(m,1)}, \sigma_1)$, exceeding $t = 2$.

### Theorem 3 ($\Pi_p / \Pi_p^\perp$ Decomposition & Bottom-Row $\sigma_p$-Elimination) — **PASS (with Blocking Gap 3B + Minor Precision Note)**
- **Part 1 ($\Pi_p / \Pi_p^\perp$ decoupling):** Orthogonal decoupling under $\mathcal{D}_{k_p}$ and exact Lagrange evaluation at $k_q = 0$ for $q \in U(g)\setminus S$ hold. The row-2 ($k_p = \sum_c a_{p,(2,c)}$) vs bottom-row ($k_p = \sum_c a_{p,(m,c)}$) representation rigorously establishes $\Pi_p^\perp(\mathcal{A}_p^{\mathrm{no}\text{-}m}) \subseteq \mathcal{A}_p^{\mathrm{no}\text{-}m}$ and $\Pi_p^\perp(\mathcal{B}_{p,m}) \subseteq \mathcal{B}_{p,m}$ within $\mathcal{A}(a_p, s_p)_{\le t}$.
  - **BLOCKING GAP 3B (False Degree Bound, lines 119 & 146):** Lines 119 and 146 claim $R_S$ and $Q$ have *"total $(g, \boldsymbol{\sigma}_{-S}, \mathbf{k}_{-S})$-block degree at most $r := t - |S|$"*. **FALSE!** In the $t = 2$ counterexample above with $S = \{0\}$ ($r = 1$), $R_{\{0\}} = (a_{0,(1,2)} - \frac{k_0 - 1}{m - 1})\cdot \frac{k_1}{m}(\llbracket \sigma_1 = \tau \rrbracket - \frac{1}{H})$ has **$(g, \boldsymbol{\sigma}_{-S}, \mathbf{k}_{-S})$-degree $2 > r = 1$** (both $k_1$ and $\sigma_1$).
  - *Required fix:* State the true degree invariant that actually holds: for every monomial in $R_S$ (and $Q$), $\deg_g + \sum_{q \notin S} \deg_{k_q} \le r$, each $q \notin S$ contributes at most one indicator $\llbracket \sigma_q = v_0 \rrbracket$, and every occurrence of $\sigma_q$ is multiplied by a polynomial divisible by $k_q$ (which consumes at least $1$ unit of $\deg_{k_q}$, hence $\deg_{\widehat{g}} \le \deg_g + \#\{q \notin S : \sigma_q \text{ present}\} \le \deg_g + \sum_{q\notin S} \deg_{k_q} \le r$, AND after Theorem 4 averaging, $\deg_{(\mathbf{K}', \mathbf{k}_{-S})}(F_{a,i}) \le r$).
- **Part 2 (Exact Bilinear-Form $\sigma_p$-Elimination):** Mathematically sound and exact! Minor wording fix needed at line 132: $b_i^* \in \mathcal{B}_{p,m}$ is not literally unique in $\mathcal{A}(a_p, s_p)_{\le t}$ (since $\mu^-_*$ has a nontrivial radical on $\mathrm{SoD}_m$ constraints), only unique modulo $\mathcal{B}_{p,m} \cap \ker(\mu^-_*)$; by Theorem 2(1), for every $z \in \mathcal{B}_{p,m}$, $\mu_*[z^2] = 0 \implies (1+\alpha)\mu^+_*[z^2] = \alpha \mu^-_*[z^2]$, so $\mathcal{B}_{p,m} \cap \ker(\mu^-_*) = \mathcal{B}_{p,m} \cap \ker(\mu^+_*)$, ensuring both $N_p^-$ and $N_p^+$ are completely independent of the representative $b_i^*$!
- **Part 3 ($(A, B, C)$ expansion):** Exact.

### Theorem 4 (Stage 1: Multislice Schur–Weighted-SoS & Augmented $\widehat{g}$) — **PASS (subject to Gap 3 fix)**
- Elimination of $\boldsymbol{\sigma}_C$ (line 149), conditioning on $\{g_{\tau_p} = p, K_p = z_{j_p}\}_{p \in C}$ (noting $\llbracket \sigma_q = \tau_p \rrbracket = 0$ identically for $q \notin S, p \in C$), Young's rule $a(\nu) = H_1 - \nu_1 \le r$, $S_{H_1}$ branching rule, Schur's Lemma over $\mathbb{R}$, preservation of the alphabet multiset and $\mathbf{k}_{-S}$-monomials by matrix units $E_{1,i}^{(\nu)} \in \mathbb{R}[S_{H_1}]$, exact cancellation of $\mathbf{1}[K_q > 0]$ via $\llbracket g_v = q \rrbracket = \llbracket \widehat{g}(v) = q \rrbracket + \llbracket \widehat{g}(v) = q^* \rrbracket$, and absorption of $\mathbf{1}[K_q > 0]$ into $k_q$ all check out completely once the true degree invariant of Gap 3 is stated.

### Theorem 5 (Stage 2: Plaintext $S_{U_{\mathrm{free}}}$ Schur Reduction) — **PASS**
- $S_{U_{\mathrm{free}}}$-invariance, branching to $b \le r$ conditioned plaintexts, preservation of total degree $\le r$, Weyl's Fundamental Theorem of Multisymmetric Polynomials (Möbius inversion on $\Pi_\ell$), and elimination of $P_{d_1, 0}(V) = S''_{d_1} - \sum_{p \in A_2} K_p^{d_1}$ all verified.

### Theorem 6 (Stage 3: Exact $(1) \to (2) \to (3)$ Single-Variable Flip Inequality) — **PASS**
- Total fixed removals $\sum m_j^{\mathrm{fixed}} \le |C| + 2r + (s_2 - 1) \le 2r + s - 1 = 2t - s - 1$ verified.
- Exhausted-node feasibility $e \le d_{\mathrm{drop}}$ verified in every case ($S_{K_0}(u)$: $d_{\mathrm{drop}} = s + u = 1$ only at $s=1, u=0$, where $R_{\mathrm{rem}} = 2t - 2 < 2t \implies e \le 1$; for $s + u \ge 2$, $R_{\mathrm{rem}} \le 3t - 3 < 3t \implies e \le 2 \le d_{\mathrm{drop}}$; for $S_w(u)$: $d_{\mathrm{drop}} = s + u + 1 \ge 2 \ge e$).
- Transition $(1) \to (2)$: zero $M$-shift on $P_{0, d_2}$, exact degree $\le r - u$ polynomiality of $H_{J, \boldsymbol{\beta}}(z)$ in $z$, and exact swapping of $\sum_{j, q \in P_j} \sum_{J \not\ni q} = \sum_J \sum_j (N_j - t_j)$ verified.
- Transition $(2)_j \to (3)_j$: exact Efron–Stein expressions for $(2)_j^{(q)}$ and $(3)_j^{(q)}$, exact Reverse Drop-One-Coordinate polynomial $f_{J,\boldsymbol{\beta},\gamma}(w)$ of degree $\le r - u - 1$ satisfying $f(0) = B_{J,\boldsymbol{\beta};\gamma}$ and $f(w_{u'}) = A_{J\cup\{u'\}, (\boldsymbol{\beta},\gamma)}$, multiplicity $|I| \le r$, and quadratic lower bound $(x+y)^2 \ge (1-\eta)x^2 - \frac{1-\eta}{\eta}y^2$ at $\eta = \sqrt{\theta}$ all verified.

### Theorem 7 (Elementary Zero-Cancellation Rounding-Distortion Bound) — **FAIL (BLOCKING GAP 1)**
Although the **numerical conclusion** ($D_0 \le 1.17, D_1 \le 1.18, D_2 \le 1.38, D_3 \le 1.48, D_4 \le 1.55, D_{j \ge 5} \le 2.45$) appears empirically true for $t \ge 4, M \ge t^2 + 4$ (spot-checked up to $t = 550$, worst observed $D_0 \approx 1.072, D_1 \approx 1.081, D_2 \approx 1.247, D_3 \approx 1.240, D_4 \approx 1.277, D_{j\ge 5} \approx 1.298$), the **written proof in `PROOF.md` is broken in five places**:

1. **Refuted claim $E_4 < 0.40$ and $D_4 \le 1.04 e^{0.40} < 1.55$ (line 269):**
   - At $t = 4, M = t^2 + 4 = 20, j = 4$: $y = (1, 3.782486, 10.5, 17.217514, 20)$, $z = (1, 4, 10, 17, 20)$.
   - Exact sum: $E_4 = \frac{20}{2(3.782486)(16)} + \frac{20}{2(10.5)(10)} + \frac{20}{2(17.217514)(3)} = 0.165235 + 0.095238 + 0.193601 = \mathbf{0.454075} > 0.40$.
   - Even with Factor $1 = 1$ (since $z_4 = y_4$), $\exp(E_4) = \mathbf{1.574716} > 1.55$, so the triangle-inequality proof via $\exp(E_4)$ **cannot prove $D_4 \le 1.55$ at $(t, M) = (4, 20)$**!
2. **False intermediate inequalities for $j = 2, 3, 4$ (line 269):**
   - Uses $y_m \ge 1 + 2m^2$ and $|z_j - z_m| \ge 2(j^2 - m^2) - 1$ for $m < j$ without requiring $j \le t/2$ (false at $t = 4, M = 20, m = 3$: $y_3 = 17.22 < 19$ and $|z_4 - z_3| = 3 < 13$).
   - Uses $z_j \le 1 + 2.5 j^2$ in the $m > j$ tail $\frac{1}{2}\sum_{m > j} \frac{1 + 2.5 j^2}{(1+2m^2)(2(m^2-j^2)-1)}$, which is **false whenever $M > t^2 + 4$** (e.g., at $t = 10, M = 200$: $z_2 = 20 > 11$, $z_3 = 42 > 23.5$).
   - Completely omits the $m > t/2$ tail for $j = 1, 2, 3, 4$ (where $y_m \ge 1 + 2m^2$ does not hold).
3. **Two false inequalities for $5 \le j \le t$ (line 270):**
   - Claims $\frac{1}{2}\sum_{m=1}^{\lfloor t/2\rfloor} \frac{1}{1+2m^2} + \frac{1}{2t} < 0.31$: **FALSE for EVERY integer $t \ge 5$!** At $t = 5$ it equals $\frac{29}{90} = \mathbf{0.322222} > 0.31$; at $t = 10$ it is $\mathbf{0.323493} > 0.31$; as $t \to \infty$ it converges to $\frac{\pi}{4\sqrt{2}}\coth(\frac{\pi}{\sqrt{2}}) - \frac{1}{4} = \mathbf{0.318580} > 0.31$.
   - Claims $\frac{1}{|z_j - z_m|} \le \frac{10}{9}\frac{1}{|y_j - y_m|}$ for $5 \le j \le t, m \neq j$: **FALSE!** At $(t, M, j, m) = (20, 404, 20, 19)$, $|y_{20} - y_{19}| = 2.480799$ while $|z_{20} - z_{19}| = 2$, giving ratio $\mathbf{1.240400} > \frac{10}{9} = 1.111111$ (and asymptotically $y_t - y_{t-1} \to \frac{\pi^2}{4} \approx 2.4674$ with $z_t - z_{t-1} = 2$, ratio $\approx 1.2337 > \frac{10}{9}$).
4. **Incomplete Factor 1 bound for large $M$ (line 264):** Uses $M - y \ge M - 4.5$, which fails whenever $M$ is large ($y_1 > 4.5$); the proof must explicitly handle $(y-1)(M-y)$ for large $M$.
5. **Unproved $t \in \{2, 3\}$ domain gap:** Theorem 7 is only stated for $t \ge 4$, yet Theorem 9 and `verify.py` (Suite 5B rung $t \ge 3, \rho \ge 64$ and Suite 5C rung $t = 2, \rho \ge 128$) invoke $D_j \le 2.45$ for $t = 2, 3$ with zero proof in `PROOF.md`.

### Theorem 8 (Polynomial-Multiplier Dual Bound on $S^*$) — **PASS (with Minor Precision Fixes)**
- Parts 1, 2, 4 are mathematically sound.
- **Minor fix 1 (Part 2):** `PROOF.md` states $M_j \le 1$ for $z_j \le M/3$ and $\le 4$ for $z_j > M/3$. In fact, $M_j > 1$ requires $e = 1$ AND $z_j > 2 z_{j^*} > \frac{2}{3} M$ (since for $e = 2$ and $R_{\mathrm{rem}} < 3t$, both $j_1^*, j_2^*$ satisfy $c_{j^*} \le 2t - 1 \implies z_{j^*} > M/2 \implies M_j < 1$ everywhere). State and prove the $\frac{2}{3} M$ threshold explicitly — `verify.py`'s `HS_hi_extra_ot` and `HS_ex_low_ot` actually rely on it (see Gap 2.6 below)!
- **Minor fix 2 (Part 3):** Define `hi-reg` as $m_j \le c_j / 2$ (where $\frac{m_j}{c_j - m_j} \le 1$) and `hi-bad` as $m_j > c_j / 2$ (strict inequality!), so that for integers $c_j, m_j$ we genuinely have $c_j + 1 \le 2 m_j$ even when $c_j$ is even. Also write out the exact closed-form analytic split formulas in `PROOF.md` rather than burying them undocumented inside `verify.py`.

### Theorem 9 & `verify.py` (Global Closure Across All $(t, n, m)$) — **FAIL (BLOCKING GAP 2)**

The finite-pair engine `verify_exact_finite_pair` (using exact Machin-cosine nodes, `fast_S_ub`, `top_drop_S_ub`, and `_eval_tq_S`) is well-engineered and sound. **However, the certified tail engine `verify_tail_region` (`_precompute_rho_interval` and `_eval_HS_beta`, lines 530–662) — which carries the entire infinite tail $t \ge 550$ AND all infinite-$n$ tails for $2 \le t \le 549$ — contains SIX concrete non-conservative soundness bugs**, plus one dead-code bug in `verify_exact_christoffel_fallback`:

1. **Bug 2.1 (`t_eta_lb` uses `rho_ub` instead of `rho_lb`, `verify.py` line 545):**
   ```python
   t_eta_lb = round_down((Fraction(2) / sq_rub_hi) * (1 - Fraction(1, 6 * (rho_ub * t_min * t_min + 3))), bits=64)
   ```
   Since $1 - \frac{1}{6(M-1)}$ is *increasing* in $M$, a valid lower bound on $t\eta$ over $M - 1 \in [\rho_{\mathrm{lb}} t^2 + 3, \rho_{\mathrm{ub}} t^2 + 3]$ must evaluate this factor at $\rho_{\mathrm{lb}}$, **not** $\rho_{\mathrm{ub}}$. Using `rho_ub` strictly overestimates the lower bound on $t\eta$ on **every bounded $\rho$-slab** (affecting Suite 5A `T0 = 550` and Suite 5B rungs 1–6).
2. **Bug 2.2 (`tail_inv_y` undercounts terms $j > t/4$, `verify.py` line 565):**
   ```python
   tail_inv_y = round_up(Fraction(3, 4) / (Fraction(146, 1000) * rho_lb * t_min), bits=64) if t_min >= 16 else Fraction(0)
   ```
   The number of indices $j \in \{\lfloor t/4 \rfloor + 1, \dots, t\}$ is $t - \lfloor t/4 \rfloor = \lceil 3t/4 \rceil$, which equals $\frac{3t + 3}{4}$ whenever $t \equiv 3 \pmod 4$. Dividing by $t$ gives $\frac{3}{4} + \frac{3}{4t} > \frac{3}{4}$. Thus `tail_inv_y` underestimates the upper bound on $\sum_{j > t/4}^t \frac{1}{y_j}$ for all $t \not\equiv 0 \pmod 4$ across **every `t_min >= 16` slab** (including `T0 = 550`, since $t = 551 \equiv 3 \pmod 4$).
3. **Bug 2.3 (`t_min >= 16` used for $j = 5$ in `y_lbs[4]` / `z_rats[4]`, `verify.py` lines 547–558 & 574):**
   Line 547 enables `a_low = 0.9744 * (pi/2) * sqrt(rho_lb)` (valid only for $j \le t/4$) for `t_min >= 16`, then computes `y_lbs[4] = 1 + (5*a_low)^2` and `z_rats[4] = 1 + 1/(2*y_lbs[4])` for $j = 5$. At the certified rung `t_min = 19, rho_lb = 8` ($M = 2892$), $j = 5 > 19/4 = 4.75$:
   - $\frac{\sin(5\pi/38)}{5\pi/38} = 0.971764 < 0.9744$,
   - $y_5 = \mathbf{467.489} < y_{\mathrm{lbs}}[4] = \mathbf{469.537}$,
   - $1 + \frac{1}{2 y_5} = 1.00106954 > z_{\mathrm{rats}}[4] = 1.00106488$ (non-conservative upper bound!).
   (Moreover, changing the branch threshold to `t_min >= 20` causes the `t_min = 19, rho >= 8` rung to FAIL with `max_sx = 0.89844 > 0.88`, so $t = 19$ needs either a valid $y_5$ lower bound or inclusion in finite Suite 5B!)
4. **Bug 2.4 (`z_rats[4]` unsound in `HS_hi_extra_ot` and `HS_ex_hi_reg_ot` for $t_{\min} < 16$, `verify.py` lines 604 & 612):**
   For $t_{\min} \in \{12, 5, 3, 2\}$, `y_lbs[4] = 1 + 25 * rho_lb` exceeds the actual $y_j$ values in the high/cut buckets:
   - $t = 12, \rho = 16$: $z_{\mathrm{cut,min}}(R_{\mathrm{left}} = 3t) = 384 < y_{\mathrm{lbs}}[4] = 401$;
   - $t = 5, \rho = 32$: $z_{\mathrm{cut,min}} = 133.3 < 801$ and $y_2 = 278.4, y_3 = 526.6, y_4 = 727.3 < 801$;
   - $t = 3, \rho = 64$: $y_2 = 435.25 < 1601$;
   - $t = 2, \rho = 128$: $y_1 = 258.5 < 3201$.
   Thus `z_rats[4]` is strictly smaller than $1 + \frac{1}{2 y_j}$ (unsound upper bound on $z_j/y_j$) in lines 604 and 612 for all four small-$t$ rungs!
5. **Bug 2.5 ($\rho$ definition mismatch between `PROOF.md` and `verify.py`):**
   `PROOF.md` Theorem 9 defines $\rho := M / t^2$, whereas `verify.py` lines 535, 544, 1259 assume $M \ge \rho_{\mathrm{lb}} t^2 + 4$ and $M - 1 \le \rho_{\mathrm{ub}} t^2 + 3$ (which holds only for $\tilde{\rho} := (M - 4)/t^2$). Under `PROOF.md`'s definition, $M = \frac{108}{100} t^2 + 1$ falls into slab `[1.08, 1.18]` while violating `M >= 1.08 * t^2 + 4`.
6. **Bug 2.6 (`HS_hi_extra_ot` uses `7/10` fraction for $z_j > M/3$, `verify.py` line 604):**
   `PROOF.md` Theorem 8(2) only proves $M_j \le 1$ for $z_j \le M/3$, yet at $t = 5$ (and $t = 7$), $\mathbf{4/5 = 80\% > 7/10}$ (and $\mathbf{5/7 = 71.4\% > 7/10}$) of nodes have $z_j > M/3$. (The bound is only saved by strengthening Theorem 8(2) to $z_j > \frac{2}{3} M$, where the node fraction is $\le 2/3 < 7/10$ for all $t \ge 2$.)
7. **Bug 2.7 (Dead-code soundness bug in `verify_exact_christoffel_fallback`, `verify.py` lines 1174–1190):**
   Loops over a single index `u` to evaluate `S_K0(u)` and `S_w(u)` together (and sets `gamma_sh = 1` at `u = r`), violating Theorem 6's requirement that $\max_{0 \le u \le r} S_{K_0}(u)$ and $\max_{0 \le u' \le r-1} S_w(u')$ be maximized **independently**. Confirmed **0 invocations** across all Suite 5B/5C pairs for $t = 1..15$, so it did not invalidate any finite-pair check in the current run, but must be fixed to match Theorem 6.
8. **Self-containedness note (Theorem 9(3), $t = 2$):** `PROOF.md` line 299 cites `notes/attack-1-cheb-sos-proof.md` as an alternative $t = 2$ proof; `PROOF.md` should be 100% self-contained once Bugs 1E and 2.4 are repaired.

---

## Summary of Required Fixes for Re-Audit

1. **Theorems 2–4 (`PROOF.md`):** Replace the false degree bound ("total $(g, \boldsymbol{\sigma}, a, s)$-degree $\le t$" / "total $(g, \boldsymbol{\sigma}_{-S}, \mathbf{k}_{-S})$-degree $\le r$") with the true invariant ($\deg_g + \sum_{q \notin S} \deg_{k_q} \le r$, each $\sigma_q$ multiplied by a factor divisible by $k_q$, implying $\deg_{\widehat{g}} \le r$ and $\deg_{(\mathbf{K}', \mathbf{k}_{-S})}(F_{a,i}) \le r$). Add the 1-line justifications for dummy $\sigma_p$ on $p \in U(g)$ (Theorem 2(2)) and $\mathcal{B}_{p,m}\cap\ker(\mu^-_*) = \mathcal{B}_{p,m}\cap\ker(\mu^+_*)$ (Theorem 3(2)).
2. **Theorem 7 (`PROOF.md`):** Replace the broken proof with a 100% rigorous proof valid for all $M \ge t^2 + 4$ (fixing $E_4$ at $t=4$ — or stating Theorem 7 for $t \ge 16$ where `D_fix` is actually used, plus a clean 2-line proof of $D_j \le 2.45$ for $t \ge 2, M \ge 16 t^2 + 4$ — fixing the large-$M$ Factor 1 and $m > t/2$ tails, fixing the false $0.31$ and $10/9$ bounds for $j \ge 5$).
3. **Theorem 8 (`PROOF.md`):** State and prove the exact $z_j > \frac{2}{3} M$ cutoff for $M_j > 1$, fix the strict inequality $m_j > c_j/2$ for `hi-bad`, and write out the closed-form tail-bound formulas matching `verify.py`.
4. **Theorem 9 & `verify.py`:** Fix all 7 bugs (2.1–2.7) in `verify.py` (use $\tilde{\rho} = (M-4)/t^2$ consistently in both `PROOF.md` and `verify.py`; fix `rho_ub -> rho_lb` in `t_eta_lb`; fix `tail_inv_y` to `(3/4 + 3/(4*t_min))`; fix `t_min >= 20` or valid $y_5$ lower bound at $t=19$; fix `z_rats` in `HS_hi_extra_ot` and `HS_ex_hi_reg_ot` using actual lower bounds on $y_j$ in those buckets; fix independent `max_u` / `max_{u'}` in `verify_exact_christoffel_fallback`), re-run `verify.py`, and re-submit for independent check and blind re-audit.


---

# Independent Blind Pro Delta Re-Audit (Round 2): `proof-complexity-lossy-sod-cheb-sos-r1`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, blind w.r.t. `audit-3`'s history; audited `TARGET.md`, `AUDIT.md` R1, `PROOF.md`, `verify.py`, and checked closure of `notes/check2-1-report.md` items independently)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`FAIL` (MINOR SURGICAL REPAIR NEEDED — 2 Tiny Local Defects)**
- **Major Progress:** **All three R1 blocking gap classes** (`AUDIT.md` R1 Gaps 1–3) **and all `notes/check2-1-report.md` findings are genuinely resolved**:
  - **Theorems 2–4 (R1 Gap 3):** Completely closed and airtight (exact degree invariant $d_g + \sum d_p \le t \implies \deg_g + \sum_{q\notin S}\deg_{k_q} \le r$, dummy $\sigma_p := 0$ on $p \in U(g)$, unqueried $\pi_{r^*}$, and $\mathcal{B}_{p,m}\cap\ker(\mu^-_*) = \mathcal{B}_{p,m}\cap\ker(\mu^+_*)$).
  - **Theorem 8 & `verify.py` Tail / Fallback Engine (R1 Gap 2 Bugs 2.1–2.7 & all `check2-1` bugs):** Completely closed and verified 100% conservative (`\rho = (M-4)/t^2` consistent everywhere, `rho_lb` in `t_eta_lb`, `3/4 + 3/(4*t_min)` in `tail_inv_y`, `t_min >= 20` with rung `(8, 20)`, exact $z_j > \frac{2}{3}M$ cutoff with `y_hi_min = (2/3)*rho_lb*t_min^2` and `z_rat_hi`/`z_rat_cut`, `hm` in `HS_ex_low_ot`, `z_cut_min` with `+1/t_min`, strict `hi-bad` $m_j > c_j/2$, independent `max_u`/`max_{u'}` in `verify_exact_christoffel_fallback`, self-contained $t \in \{1, 2\}$, and `0` runtime floats across all `135` dynamically instrumented `ast.Div` operations).
  - **Theorem 7 (R1 Gap 1):** Regime B ($t \ge 2, M \ge 16 t^2 + 4 \implies D_j \le \frac{120}{100}$) and Regime A's exact $M$-monotonicity, 4-range $j \le 4$ proof, and partial-fraction $5 \le j \le t$ proof are completely sound — **modulo one newly introduced false implication in Regime A Factor 1 (`B1`)**, plus three floor-rounded `<=` statements in Theorem 9 (`B2`).

---

## 1. Audited File Digests (SHA-256, Round 2)

| File | SHA-256 |
|---|---|
| `targets/proof-complexity-lossy-sod-cheb-sos-r1/TARGET.md` | `2b19068a5a71bc233cfdd48c355c47385ceac33fdaf926bf2519da16ef9653b9` |
| `targets/proof-complexity-lossy-sod-cheb-sos-r1/PROOF.md` | `50472edb35fb7fcbafa20f1f01a0dce65a51d7f2a00257542310dfeee8ad704c` |
| `targets/proof-complexity-lossy-sod-cheb-sos-r1/verify.py` | `abdd33a3842fbbc6fe736cddb47131abb1cb6acfd7cc5d7830540782a76f8ef4` |

---

## 2. Two Remaining Blocking Local Defects (`B1–B2`)

### `B1` (`PROOF.md:279–281`, `verify.py:267, 275–276`, Theorem 7 Regime A Factor 1): False Implication $M \ge t^2 + 4 \implies M - 1 \ge \frac{403}{400} t^2$

- **False claim (`PROOF.md:279–281`):**
  > *Regime A ($t \ge 20$, $M \ge t^2 + 4 \implies M - 1 \ge \frac{403}{400} t^2$):*
  > - At $j = 1$ (and $j = t - 1$): $y_1 - 1 \ge \frac{403}{400}(20\sin\frac{\pi}{40})^2 > 2.461$, ...
  > - For $2 \le j \le t - 2$: $y_2 - 1 > 9.8$, ...
- **False code (`verify.py:267, 275–276`):**
  ```python
  y1m1_lb = Fraction(403, 400) * (20 * s_p40_lo) ** 2
  assert y1m1_lb > Fraction(2461, 1000)
  ...
  y2m1_lb = Fraction(403, 400) * (20 * rat_sin_bounds(PI_LO / 20, PI_HI / 20)[0]) ** 2
  assert y2m1_lb > Fraction(98, 10)
  ```
- **Counterexample:** For **every** integer $t \ge 21$ at $M = t^2 + 4$, $M - 1 = t^2 + 3 < \frac{403}{400} t^2$:
  - $t = 21, M = 445$: $M - 1 = 444 < \frac{403}{400} \cdot 21^2 = 444.3075$;
  - $t = 100, M = 10004$: $M - 1 = 10003 < \frac{403}{400} \cdot 100^2 = 10075$.
  Removing the invalid `Fraction(403, 400)` multiplier causes `verify.py:276` (`assert y2m1_lb > Fraction(98, 10)`) to **fail** because $(20\sin\frac{\pi}{20})^2 = 9.788696\dots < 9.8$, and `verify.py` also feeds the overstated `y1m1_lb` into lines `269`, `308`, and `311`.
- **2-line surgical fix (independently verified to pass all downstream checks):**
  Replace `$M \ge t^2 + 4 \implies M - 1 \ge \frac{403}{400} t^2$` by the valid bounds `$M - 1 \ge t^2 + 3 > t^2$` (and `$M - 1 \ge 403$` for $t \ge 20$, which validly preserves `$M - y_1 \ge 403 \cos^2\frac{\pi}{40} > 400$` and `$M - y_j \ge \frac{M-1}{2} \ge 201.5$`):
  - Set `y1m1_lb = (20 * s_p40_lo) ** 2` ($= 2.46233\dots > 2.461$ — still satisfies `268`, `270` [$0.17917 < 0.180$], `308` [$1.14441 < 1.15$], and `311` [$1.25480 < 1.26$]), and add explicit `assert 20 * s_p40_lo * c_p40_lo > Fraction(1564, 1000)` ($1.56434 > 1.564$).
  - Set `y2m1_lb = (20 * rat_sin_bounds(PI_LO / 20, PI_HI / 20)[0]) ** 2` ($= 9.78869\dots > 9.78$), change `9.8` to `9.78` in `PROOF.md:281` and `Fraction(98, 10)` to `Fraction(978, 100)` in `verify.py:276` (still yields $0.08316 < 0.084 = \Delta_2 t$ and Factor 1 $< 1.02$).

### `B2` (`PROOF.md:344, 350`, `verify.py:1357, 1395`, Theorem 9): Floor-Truncated Upper Bounds Stated as `<=` Inequalities

`verify.py:1357` prints `th_inf` and `sx_inf` using integer **floor** (`val.numerator * 10000 // val.denominator`), and `PROOF.md` copies those floored integers into `<=` inequalities in Theorem 9, producing **three literally false stated inequalities**:
1. `PROOF.md:344`: states $\theta \le \frac{577}{10000}$, whereas exact `th_inf = 0.05778690... > 577/10000` (true upper bound: $\le \frac{578}{10000}$).
2. `PROOF.md:344`: states $s \cdot \alpha(t)\Gamma_{\mathrm{flip}}(t, n, s) \le \frac{8721}{10000}$, whereas exact `sx_inf = 0.87217026... > 8721/10000` (true upper bound: $\le \frac{8722}{10000} < \frac{88}{100}$).
3. `PROOF.md:350`: states $s \cdot x \le \frac{1789}{10000}$ for $t = 2, \rho \ge 128$, whereas exact `sx_2 = 0.17890499... > 1789/10000` (true upper bound: $\le \frac{1790}{10000}$).

*(Note: `verify.py` internally checks the unrounded `Fraction` values against `< 1` and `< 88/100`, so the underlying Theorem 9 certification `< 88/100 < arsinh(1)` is valid. Fix by switching `verify.py` display rounding to ceiling `-((-val.numerator * 10000) // val.denominator)`, asserting the stated ceiling fractions explicitly, and updating `PROOF.md:344, 350` and `TARGET.md` to `578/10000`, `8722/10000`, and `1790/10000`.)*

---

## 3. Computational Verification Receipts (Round 2)

- **Verbatim `verify.py` run:** `.venv/bin/python -B -W error -u targets/proof-complexity-lossy-sod-cheb-sos-r1/verify.py` exited `0` (`ALL 6/6 COMPLETE ALL-t CONJECTURE #19 ZERO-FLOAT VERIFICATIONS: PASS (24.47s)`, matching `TARGET.md` verbatim).
- **External AST & runtime division check:** `IMPORTS: ['ast', 'fractions.Fraction', 'itertools', 'math', 'pathlib', 'time']`, `FLOATS: []`; dynamically instrumenting all `135` `ast.Div` nodes across Suites 1–4, 5A, 5C, and sample 5B pairs confirmed `FLOAT_DIVS_FOUND: 0`.
- **Independent verification of Theorem 7 Regime A/B & Theorem 8–9 bounds:** Confirmed zero other failures across all ranges/regions of Theorem 7 (Regime A $j \le 4$ Ranges 1–4, Regime A $5 \le j \le t$ Regions 1–3, Regime B $t \ge 2, M \ge 16t^2 + 4$), all 7 pieces and monotonicity of Theorem 8 / `verify_tail_region`, and all 10 + 1 tail rungs + finite coverage. Once `B1` and `B2` are patched in R3, the proof is ready for an immediate delta **PASS**.


---

# Independent Blind Pro Delta Re-Audit (Round 3): `proof-complexity-lossy-sod-cheb-sos-r1`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, blind w.r.t. `notes/` and `audit-3`'s reasoning; audited updated `TARGET.md`, `PROOF.md`, and `verify.py` against Round 2 blocking defects `B1`–`B2`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`**
- **Result Label:** `written proof, internally audited` *(not external peer review; not formalized in Lean 4)*
- **Verification Command:** `.venv/bin/python -B -W error -u targets/proof-complexity-lossy-sod-cheb-sos-r1/verify.py`

---

## 1. Audited File Digests (SHA-256, Round 3)

| File | SHA-256 |
|---|---|
| `targets/proof-complexity-lossy-sod-cheb-sos-r1/TARGET.md` | `fc73a4ff2f5036bb7ad0db7efc9a39678968c75610f2e278d08e9edfd96a6cda` |
| `targets/proof-complexity-lossy-sod-cheb-sos-r1/PROOF.md` | `4ae230efa5b902b447a85cd02a7932fa175784dc9ad173074969f3bc9b6aae51` |
| `targets/proof-complexity-lossy-sod-cheb-sos-r1/verify.py` | `82fe79fff9cd92fa35946d9d289527d71aa7bd29fca1ad75e63829358255573d` |

*(Confirmed `TARGET.md:183–184` checksums match `PROOF.md` and `verify.py` verbatim.)*

---

## 2. Closure of Round 2 Blocking Defects (`B1`–`B2`)

1. **`B1` CLOSED (`PROOF.md:279–281`, `verify.py:313–338, 375–380`):**
   - Dropped the false `$M \ge t^2 + 4 \implies M - 1 \ge \frac{403}{400} t^2$` implication and replaced it with the exact valid bounds `$M - 1 \ge t^2 + 3 > t^2$` and `$M - 1 \ge 403$` for all $t \ge 20$.
   - Verified `y1m1_lb = (20 * s_p40_lo) ** 2 > Fraction(2461, 1000)`, `assert 20 * s_p40_lo * c_p40_lo > Fraction(1564, 1000)`, `assert 403 * c_p40_lo * c_p40_lo > 400`, `y2m1_lb = (20 * rat_sin_bounds(PI_LO / 20, PI_HI / 20)[0]) ** 2 > Fraction(978, 100)`, and verified all downstream Factor 1 (`L324–338`) and Factor 2 (`L376, 380`) assertions pass strictly in pure `Fraction` without any `403/400` factor.
   - `grep` confirmed `0` stale occurrences of `403/400` or `9.8` across `PROOF.md`, `verify.py`, and `TARGET.md`.
2. **`B2` CLOSED (`PROOF.md:344, 350`, `verify.py:1342–1433`, `TARGET.md:145, 165, 171`):**
   - Switched display rounding to exact integer ceiling `ceil_10000(val) = -((-val.numerator * 10000) // val.denominator)` across Suite 5A/5B/5C (`L1342–1433`), with explicit certified assertions `assert th_inf <= Fraction(578, 10000)` (`L1348`), `assert sx_inf <= Fraction(8722, 10000)` (`L1349`), and `assert sx_2 <= Fraction(1790, 10000)` (`L1429`).
   - Updated `PROOF.md:344, 350` and `TARGET.md` consistently to $\frac{578}{10000}$, $\frac{8722}{10000}$, and $\frac{1790}{10000}$; `grep` confirmed `0` stale occurrences of `577/10000`, `8721/10000`, or `1789/10000`.

---

## 3. Verbatim Verification & AST Receipt (Round 3)

- **Command:** `.venv/bin/python -B -W error -u targets/proof-complexity-lossy-sod-cheb-sos-r1/verify.py`
- **Exit code:** `0` (`stderr`: empty; duration `29.46s`)
- **Key verbatim lines:**
  - `PASS Suite 1: alpha(t) exact, kappa_{t-1}(t) bound (t=1..15), & ALL Theorem 7 Regime A/B inequalities certified in Fraction!`
  - `PASS Suite 2` / `PASS Suite 3` / `PASS Suite 4`
  - `PASS 5A (Infinite Tail t >= 550, ALL rho in [1, inf), ALL s/t in [0, 1]): max theta <= 578/10000, max s*x <= 8722/10000 < 8800/10000 < arsinh(1)!`
  - `PASS 5B (Finite 3 <= t <= 549, ALL powers of 2 n = 2^wn): 398 concrete pairs verified exact in Fraction (worst s*x <= 9333/10000 at (9, 15), all certified exact sinh_s < 1)!`
  - `PASS 5C (Base cases t = 1 [alpha(1)=1448/60375], t = 2 [tail rho>=128, max s*x <= 1790/10000]): ALL n = 2^wn >= 4t^4 + 16t^2 exact Fraction PASS!`
  - `PASS Suite 6: AST audit confirms 0 float literals, 0 float() calls, 0 third-party numeric libs!`
  - `ALL 6/6 COMPLETE ALL-t CONJECTURE #19 ZERO-FLOAT VERIFICATIONS: PASS (29.46s)`
- **External AST check:** `imports: ['ast', 'from fractions', 'itertools', 'math', 'pathlib', 'time']`, `floats: []` (0 float constants, stdlib only).

---

## 4. Final Verdict & Caveats

- **Verdict:** **PASS** (`0` blocking defects, `0` nits; all R1 Gaps 1–3 and R2 `B1`–`B2` completely closed).
- **Caveats / Scope:** Proves the exact stated conjecture (`kolinhuang0427/open-conjectures@be016912`, `CONJECTURE.md`) unconditionally for all integers $t \ge 1$, all powers of two $n = 2^{w_n} \ge 4 t^4 + 16 t^2$, all $m = 2^{w_m} \ge 64 t^2 (2t + 1)^2$, and all $P \in \mathcal{A}(X_{n,m})_{\le t}$ (`written proof, internally audited`; not external peer review and not formalized in Lean 4). Ready for Gate 3 independent novelty check.
