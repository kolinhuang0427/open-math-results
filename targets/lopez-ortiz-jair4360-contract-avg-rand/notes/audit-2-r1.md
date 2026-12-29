# Blind R1 Independent Audit: `lopez-ortiz-jair4360-contract-avg-rand`

- **Auditor:** `@audit-2` (independent Pro auditor, cross-model blind R1 re `#3578`; blind to Gate 2/3 receipts)
- **Target:** `targets/lopez-ortiz-jair4360-contract-avg-rand/`
- **Primary Source Checked:** A. López-Ortiz, S. Angelopoulos, & A. M. Hamel, *Optimal Scheduling of Contract Algorithms for Anytime Problem-Solving*, *Journal of Artificial Intelligence Research* **51** (2014), 533–554 (`doi:10.1613/jair.4360`), publisher VoR PDF (`22` pp., `393,138` bytes, SHA-256 `25c81f9a4f717843801c0d6bb3e987c2f9de4c45e534b2152592ad1e945bec7c`, downloaded directly from `https://www.jair.org/index.php/jair/article/download/10915/26025`, inspected §§1–2 pp. 533–539 and §§4–5 pp. 548–554, then `/tmp/lopez_src` deleted).
- **Files Audited (exact SHA-256 digests):**
  - `TARGET.md`: `3424360503513630d62286cdc19b30ed5c4ddc4c254c8e451e3966add6147f15`
  - `notes/n3-atk-10-proof.md`: `d06294a15a4b6a98a5bd267382a07519c7ac257f1e253d6306921f7c7be3cfc2`
  - `notes/n3-atk-10-verify.py`: `14eca0bbb920d5cc031d06ddbfa15c873241e990305c9334bb858d9dca571bdd`
- **Verdict:** **R1 PASS** — **0 blocking defects (`B*`)**, **3 minor non-blocking notes (`N1`–`N3`)**, **L15 Scope Ruling: PASS (with explicit partial-scope banner on §5 Open Problem 2)**.
- **Classification Label:** `written proof, internally audited` (with exact pure-integer algebraic & 229-cell interval-arithmetic certificate in `notes/n3-atk-10-verify.py` for Lemma 4.3 Subcase B).

---

## 1. Model Fidelity vs. JAIR 51 (2014) §§2, 4, 5

- **Scheduling model (§2, pp. 536–538):** Exact match. Countable non-preemptive contracts $c = (p_c, \pi_c, s_c, d_c)$ on $m$ identical processors $\mathcal{M}$ for $n$ problems $\mathcal{P}$ with pairwise disjoint open intervals $(s_c, f_c)$ per processor, and $\ell_A(p, t) = \sup(\{0\} \cup \{d_c : p_c = p, f_c \le t\})$ (right-continuous, solution available at $t \ge f_c$). The proof's model strictly subsumes JAIR §2 by also allowing idle time, non-monotone lengths, overlapping same-problem runs, simultaneous cross-processor completions, Zeno schedules, and both one-sided $[0, \infty)$ and bi-infinite schedules.
- **Randomized metrics (§5, pp. 552–553):** Both standard oblivious-adversary measures $R_1(X) = \sup_{p, T} T / \mathbb{E}[\ell_X(p, T)]$ and $R_2(X) = \sup_{p, T} \mathbb{E}[T / \ell_X(p, T)]$ allow arbitrary random contract lengths, random processor assignments, and random problem tags (joint measurability of $(\omega, t) \mapsto \ell_{A_\omega}(p, t)$ follows cleanly from right-continuity in $t$, justifying Tonelli's theorem for nonnegative $[0, +\infty]$-valued integrands).
- **Average-case metric (§4, pp. 548–552, Eq. (6)–(8), Footnote 2, Theorem 5):** Exact match. In JAIR Eq. (6)–(8), $\alpha_p(t) = 0$ prior to problem $p$'s first completed contract and $\mathbb{E}_{[0, U]}[\alpha] = \frac{1}{nU}\sum_{p=0}^{n-1}\int_0^U \alpha_p(t)\,dt$; in Footnote 2 (p. 549), interruptions are restricted to $[G_*, U]$ once all $n$ problems have completed a first contract. Because $\mathbb{E}_{[0, U]}[\alpha]$ oscillates on $(G_r, G_{r+1})$ for exponential schedules and hits $A(m, n, b)$ asymptotically at $G_r$, $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha]$ (and identically $\limsup_{U \to \infty} \mathbb{E}_{[G_*, U]}[\alpha]$) is the exact formalization of Theorem 5's asymptotic average acceleration ratio. For any $T_k > T_0 > G_* \ge 0$, $E_k \le \min(\mathbb{E}_{[0, T_k]}[\alpha], \mathbb{E}_{[G_*, T_k]}[\alpha])$ holds strictly since $\alpha \ge 0$ and $\frac{1}{T_k - G_*} \ge \frac{1}{T_k}$.

---

## 2. Adversarial Mathematical Audit by Result

### Lemma 0 & Auxiliary Functions ($\psi, \sigma$) — **PASS**
- Bi-infinite completion times $G_i^{\mathrm{bi}}(\varepsilon) = \frac{b^{i+m+\varepsilon}}{b^m - 1}$ satisfy $s_i^{\mathrm{bi}} = G_{i-m}^{\mathrm{bi}}(\varepsilon) > 0$, tiling $(0, \infty)$ non-idly. Uniformity of $U = (w - Z) \bmod n$ on $[0, n)$ gives $\ell_{X_b^{\mathrm{bi}}}(p, T) = T \frac{b^m - 1}{b^m} b^{-U}$ for all $p \in \mathcal{P}$ and $T > 0$.
- One-sided completion times $G_i^{\mathrm{fin}}(\varepsilon) = \frac{b^{i+m+\varepsilon} - b^{(i \bmod m) + \varepsilon}}{b^m - 1} < G_i^{\mathrm{bi}}(\varepsilon)$ are strictly increasing in $i \ge 0$ (verified in both cases $i \bmod m \le m - 2$ and $i \bmod m = m - 1$). At $T \ge T_0(b) = \sup_{\varepsilon \in [0, 1)} G_{n-1}^{\mathrm{fin}}(\varepsilon)$, both $k \ge 0$ and $k \le -1$ branches yield pointwise $\ell_{X_b^{\mathrm{fin}}}(p, T) \ge \ell_{X_b^{\mathrm{bi}}}(p, T)$.
- Strict monotonicity and limits of $\psi(t) = t/(e^t - 1)$ and $\sigma(t) = t/(1 - e^{-t}) = t + \psi(t)$ are verified directly.

### Theorem 1 ($R_1^*(m, n)$ for ALL $m, n \ge 1$) — **PASS**
- **Stationarity & UB:** $\frac{d}{dx}\ln\varphi(x) = \frac{1}{x}(\psi(mx) + \psi(nx) - 1)$ has a unique root $x^* > 0$, giving the unique global maximum $\alpha_{m, n}$ of $\varphi(x)$ and exact UB attainment for $X_{b^*}^{\mathrm{bi}}$ (and $X_{b^*}^{\mathrm{fin}}$ for $T \ge T_0(b^*)$, or $T \ge \delta T_0(b^*)$ via scaling).
- **Pointwise Young inequality (1):** With $\theta_1 = \psi(mx^*), \theta_2 = \psi(nx^*)$ ($\theta_1 + \theta_2 = 1$), $h_\theta(t) = (1 - e^{-t})^{1/\theta}/t$ peaks uniquely at $t_\theta$, giving $((1 - e^{-t})/(1 - e^{-t_\theta}))^{1/\theta} \le t/t_\theta$ for all $t \ge 0$. Applying Young's inequality gives $(1 - e^{-P})(1 - e^{-Q}) \le \alpha_{m, n}(\frac{\theta_1}{m} P + \frac{\theta_2}{n} Q)$ cleanly and tightly for all $P, Q \ge 0$.
- **Arbitrary deterministic schedules & Zeno/tie handling:** Rescaling by $1/t_0$, filtering to $\mathcal{C}_{\ge 1/2}$ ($|\mathcal{C}_{\ge 1/2}| \le 2 m U < \infty$) yields $\ell_{\tilde{A}}(p, t) \le 1 + \tilde{\ell}(p, t)$ on $[1, U]$, completely neutralizing Zeno accumulations. Simultaneous finish-time ties cannot share a processor (open intervals would overlap) and cannot share a problem in $\mathcal{R}$ (strictly increasing jump times per problem), so $y_{h(i)} \le s_i < y_i < y_{j(i)}$ holds for all $i \in I^*$ with $P_i, Q_i > 0$. The integer-interval multiplicities $\sum_{i \in I^*} P_i \le m \ln U$ and $\sum_{i \in I^*} Q_i \le n \ln U$, non-$I^*$ boundary bound $m + 2n$, Tonelli's theorem, and $U \to \infty$ limit are all airtight (including the $\limsup_{T \to \infty}$ corollary).

### Theorem 2 ($R_2^*(m, n)$ for ALL $m, n \ge 1$) — **PASS**
- **Stationarity & UB:** $\frac{d}{dx}\ln\gamma(x) = \frac{1}{x}(\sigma(nx) - \psi(mx) - 1)$ has a unique root $x^* > 0$, giving the unique global minimum $\gamma^*$ and exact UB attainment by $X_{b^*}^{\mathrm{bi}}$ and $X_{b^*}^{\mathrm{fin}}$.
- **Pointwise weighted AM–GM inequality (2):** With $\alpha = \sigma(nx^*) > 1, \beta = \psi(mx^*) \in (0, 1)$ ($\alpha - \beta = 1$), the two univariate log-derivative bounds and weighted AM–GM with weights $(1/\alpha, \beta/\alpha)$ yield $\frac{e^Q - 1}{1 - e^{-P}} \ge \gamma^*(\frac{\alpha}{n} Q - \frac{\beta}{m} P)$ for all $P, Q > 0$.
- **Truncation & boundary controls:** Under $S(\tilde{A}) < \gamma^* \ln U$ with $L = 2 + \gamma^* \ln U$ and $2 L^2 < U$: $\ell_{\tilde{A}}(p, 2) > 0$ forces finitely many strict jumps in $(2, U]$; every problem jumps in $(2, 2L]$ and $(U/L, U]$; $|I_{\mathrm{succ}} \setminus I^*| \le m$ with each omitted $Q_i < \ln L$ (since $e^{Q_i} - 1 \le (y_{j(i)} - y_i)/d_i \le S(\tilde{A}) < L - 1$). Summing (2) over $I^*$, applying Tonelli (valid on $[0, +\infty]$-valued integrands), and taking $U \to \infty$ ($\ln L = o(\ln U)$) is airtight.

### Theorem 3 (Average-Case ALL $m \ge 1, n = 1$, All Deterministic Schedules) — **PASS**
- **Lemma 3.1 ($G_m(x, P) \ge 0$):** Strict convexity in $P$ yields the unique minimizer $P(x) = 2\operatorname{arsinh}(\sqrt{\sinh x / c})$, envelope derivative $\phi'(x) = \frac{\cosh x}{1 - e^{-P(x)}} - C_m e^{-x} - \lambda m$, and $h(u) = u \phi'(\ln u) = \frac{u^2 + 1}{4} + \frac{1}{4}\sqrt{S(u)} - C_m - \lambda m u$. The bivariate polynomial identity for $(u^2 - 1)^4(2 S S'' - (S')^2)$ was independently verified in exact rational arithmetic (`THM3_POLY_INDEP=PASS`) and is strictly positive for all $u > 1, c > 0$, proving $h''(u) > \frac{1}{2} > 0$ uniformly in $m$. Limits $\phi(0^+) = 0$, $h(1^+) = h(+\infty) = +\infty$, and the two zeros $e^{x_1} < e^{x^*}$ uniquely force $\phi > 0$ on $(0, \infty) \setminus \{x^*\}$.
- **Telescoping & Zeno/boundedness exhaustion:** Because $\ell_X(t_0) > 0$, every $T > t_0$ admits finitely many contracts with $d_c > \ell_X(t_0)$ and $f_c \le T$, so strict jumps are attained by actual contracts. If $\ell_X$ has finitely many strict jumps on $(t_0, \infty)$, it attains a finite maximum $L$ and $\mathbb{E}_{[0, U]}[\alpha] \to +\infty$; if infinitely many, $T_K \to +\infty$ regardless of whether $L_K$ is bounded. The $|B| \le m$ exception bound, $u_k < 2 C_m + 1$, $1 - e^{-x_k} \ge x_k/(2 C_m + 1)$, and telescoping contradiction are airtight.
- **UB attainment:** Endpoint maximization on $[G_r, G_{r+1}]$ via monotonicity/convexity of $a_r/U + \kappa_r U$ proves $\limsup_{U \to \infty} \mathbb{E}_{[0, U]}[\alpha] = C_m$ (see minor nit `N1` on the Footnote-2 parenthetical).

### Theorem 4 (Average-Case $(1, 2)$, All Deterministic Schedules) — **PASS**
- **Bounded potential $h(a, c)$ & Lemma 4.1 (cyclic core):** On $(a, c) \in (1, \infty] \times (1, \infty)$, $c - \frac{3}{4} > \frac{1}{4}$ and $h(a, c) \in (-A_1 - 4 A_2, 0)$ is uniformly bounded. Every exact $\mathbb{Q}(\sqrt{17})$ constant and polynomial identity ($q_c(1+y)$, $256 c(4c-3)(4q_a q_c - q_b^2) = (t-1)^2 \widetilde{Q}_1(t)$, Möbius transform on $(1/2, 2)$ with 5 positive coefficients, $R(1+z)$, $Q_2(z)$ factorization positive on $(0, 16]$, and tail $u \ge 17$) was independently re-derived and verified in exact $\mathbb{Q}(\sqrt{17})[t, z]$ arithmetic (`THM4_EXACT_ALGEBRA_INDEP=PASS`).
- **Non-cyclic lift ($\tilde{h}, H$), Lemma 4.2, and Lemma 4.3 Subcase A:** Coordinate correspondence $\tilde{h}(x, y) = h(a, c)$, strict monotonicity in both coordinates, and the homogenized cubic identity in Lemma 4.2 (plus $256(x^2 y + x y^2 + z^3) \ge 768 x y z > (51 + 85\sqrt{17}) x y z$) were independently verified (`LEM42_INDEP=PASS`). Subcase A ($\frac{x}{u} \le 1 - \frac{1}{u}$) reduces cleanly to $G(a, c, u) \ge 0$ via $(x, y) \mapsto (y, x)$.
- **Lemma 4.3 Subcase B ($\frac{x}{u} > 1 - \frac{1}{u}$) & 229-cell exact certificate:**
  - The $y$-elimination by AM–GM, cancellation of $\pm A_1$, combination of the $A_2$ terms to $\frac{16 A_2 x w}{(1 + 3x(1-w))(1 + 3x)}$, and reduction to $F(x, w) > 0$ on $0 < x < 1, 0 < w < \frac{x}{1+x}$ are exact.
  - All three analytic boundary cutoffs ($x \le \frac{1}{8}$, $x \ge \frac{19}{20}$, $w \le \frac{1-x}{16}$) are verified line by line and leave only the compact trapezoid $\mathcal{T} = \{(x, w) \in [\frac{1}{8}, \frac{19}{20}] \times [0, \frac{1}{2}] : \frac{1-x}{16} \le w \le \frac{x}{1+x}\}$.
  - On each box $[x_0, x_1] \times [w_0, w_1]$: clipping to $[w_{\mathrm{lo}}, w_{\mathrm{hi}}] = [\max(w_0, \frac{1-x_1}{16}), \min(w_1, \frac{x_1}{1+x_1})]$ is sound (pruning $w_{\mathrm{lo}} > w_{\mathrm{hi}}$ only discards boxes disjoint from $\mathcal{T}$); every monotonicity direction in $S$ and $B$ is sound; every factor of $100$ and denominator in `box_certified()` (`n3-atk-10-verify.py` L974–L1014) matches the proof's rational formula verbatim; exact bisection leaves zero gaps and conserves exact area `33/80`. Independent dense grid audit found $\min_{\text{Subcase B}} F(x, w) \approx 0.2749 > 0$ and $\min_{\Delta \times (1, 100]} \text{LHS}(\text{Lem 4.3}) \ge 0$.
- **Final telescoping & UB:** Because $m = 1$, no two contracts can share a finish time, so at each strict jump $T_k$ only problem $p_k$ updates, with $d_k \le T_k - T_{k-1}$ and $x_k + y_k \le 1$ (even under Zeno pre-$t_0$ suprema). The bound $u_k < C_2 + 1$, telescoping sum, and cyclic exponential UB attainment (confirmed numerically to $2.15 \times 10^{-11}$ at $G_{50}$) are airtight.

---

## 3. Verifier Honesty & Execution Check

Command run:
```text
.venv/bin/python -B -W error -u targets/lopez-ortiz-jair4360-contract-avg-rand/notes/n3-atk-10-verify.py
```

Verbatim stdout (exit code `0`, stderr empty):
```text
AST_SELF_AUDIT=PASS nodes=10983 imports=['ast', 'sys'] | THM12_FIN=192 SCALE=64 WILD=6 YOUNG=47 R1_BRACKETS=6 R2_BRACKETS=6 E_BRACKET=PASS | THM3_POLY_TERMS=22 EXACT_ID=PASS QM_BRACKETS=8 | THM4_Q17_ID=PASS Q1_MOBIUS_5POS=PASS Q2_CUBIC_POS=PASS TAIL_U17=PASS SPOTS=5 SYM_CUBIC=PASS SUBCASE_B_BOXES=229 PRUNED=11 MAX_DEPTH=11 AREA=33/80 | ALL_CHECKS_PASSED
```

- External AST check confirmed `nodes=10983 imports=['ast', 'sys'] floats=0 binops={'Add': 62, 'Mult': 229, 'Sub': 77} asserts=107` — strictly pure-integer arithmetic with zero floats, division, modulo, exponentiation, shifts, or bitwise ops.
- Independent Python verification (`Q17`/`Poly`/`Fraction` algebra + numerical stress-testing of Lemma 3.1, Lemma 4.2, Lemma 4.3, Subcase B $F(x, w)$, and Theorem 4 UB) passed 100%: `THM4_EXACT_ALGEBRA_INDEP=PASS`, `LEM42_INDEP=PASS`, `THM3_GM_STRESS=PASS`, `THM3_POLY_INDEP=PASS`, `LEM43_MIN=1.709018e-02`, `SUBCASE_B_F_MIN=0.274905`, `THM4_UB_SIM: diff=2.15e-11`.

---

## 4. Non-Blocking Notes & Strict L15 Scope Ruling

- **`N1` (Minor notation slip, non-blocking):** In Theorem 3(2) (`notes/n3-atk-10-proof.md`, final parenthetical of Theorem 3), `(And \mathbb{E}_{[G_0, U]}[\alpha] = \frac{U}{U - G_0}\mathbb{E}_{[0, U]}[\alpha] \to C_m.)` writes `\to C_m` instead of `has \limsup_{U \to \infty} = C_m` (the expectation oscillates strictly below $C_m$ inside $(G_r, G_{r+1})$). The theorem statement and preceding sentence already state $\limsup_{U \to \infty} = C_m$ correctly.
- **`N2` (Minor verifier remark, non-blocking):** In `notes/n3-atk-10-verify.py` L662, the rational grid spot-check of Theorem 1's Young inequality skips `(m, n) = (1, 2), P = 1/2, Q = 2` (despite `rhs - lhs = 3.74e-2 > 0` there). Harmless since Theorem 1's inequality (1) is proved analytically for all $P, Q \ge 0$.
- **`N3` / Strict L15 Scope Ruling (`PASS` with enforced scope boundary):**
  - **Fully resolved:** JAIR 51 (2014) §5 Open Problem 1 — tight bounds for randomized contract scheduling for **all** $m, n \ge 1$ under both standard oblivious-adversary metrics $R_1$ and $R_2$ (Theorems 1 & 2, with accurate prior-art attribution for $m = 1$).
  - **Substantially (partially) resolved:** JAIR 51 (2014) §5 Open Problem 2 — optimality of exponential schedules for average-case acceleration ratio across **all** deterministic schedules (including non-cyclic) for **all** $(m, 1)$ with $m \ge 1$ (Theorem 3) and for $(1, 2)$ (Theorem 4).
  - **Explicit non-claims that MUST be preserved upon any top-level `PROOF.md` / `RESULTS` promotion:** Average-case optimality for $n \ge 3$ ($m \ge 1$) and $(m \ge 2, n = 2)$ remains open; adaptive-problem adversaries and known non-uniform priors (the separate third remark on p. 553) are not claimed; no Lean 4 formalization is claimed; and Theorem 4's non-cyclic Subcase B uses an exact pure-integer 229-cell interval-arithmetic certificate (`notes/n3-atk-10-verify.py`).
