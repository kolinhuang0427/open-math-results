# Independent Blind Adversarial Audit: `decooman-debock-diniz-jair4490-phi-mc-smallest`

- **Target:** [TARGET.md](TARGET.md)
- **Proof audited:** [PROOF.md](PROOF.md)
- **Verifier audited (Pass 2):** [verify.py](verify.py) (SHA-256 `2954ee4a7a9b513ba1e631c04047acd350ffa05c2fae136d0014037bc24a7c27`, `4786` AST nodes, `539` lines; Pass 1 audited SHA-256 `277752e0...`, `3371` AST nodes)
- **Primary source verified:** Gert de Cooman, Jasper De Bock, and Márcio Alves Diniz, *"Coherent Predictive Inference under Exchangeability with Imprecise Probabilities"*, *Journal of Artificial Intelligence Research*, Vol. 52, pp. 1–95, 2015 (`doi:10.1613/jair.4490`; compiled VoR PDF `95` pp., SHA-256 `5c6e2bf1a35c84990d94a893be69628500008a86d954f6120970863dd2c51bfa`, downloaded directly from `https://www.jair.org/index.php/jair/article/download/10925/26042`).
- **Verdict (Pass 2):** **`PASS`** — **`0` blockers** (both Pass-1 [verify.py](verify.py) blockers cleanly resolved; **`0` mathematical blockers** in [PROOF.md](PROOF.md)), **`5` non-blocking nits** (Pass-1 Nit 6 also resolved).

---

## 1. Executive Summary

The mathematical disproof in [PROOF.md](PROOF.md) is **completely sound and airtight**. Every primary-source metadata field, the verbatim conjecture quotation from Section 15 (VoR PDF p. 50), and every invoked definition, proposition, theorem, equation, and page citation match the compiled published VoR PDF of `doi:10.1613/jair.4490` exactly. The counterexample $\mathcal{U}^s(A) := \bigcup_{s' > s} \Phi^{s'}_{\mathrm{IDM}}(A)$ and $\Psi^s := \inf\{\Phi_{\mathrm{SC}}, \mathcal{U}^s\}$ rigorously refutes the literal $\sqsubseteq$-minimality conjecture for $\Phi^s_{\mathrm{MC}}$ for every real $s > 0$, with verified conditional ($q_{1,1,1/(1+s)}$) and unconditional ($p_s$, $f_s$) separating witnesses, a verified `(SP3)` obstruction for the closed-ball variant, and a rigorous Section 3 proof that $\Psi^s$ and $\Phi^s_{\mathrm{MC}}$ induce identical lower previsions $\underline{H}$ and $\underline{P}^{\hat{n}}(\cdot \mid \check{\boldsymbol{m}})$ (honestly leaving lower-prevision minimality open).

However, [verify.py](verify.py) contains **two tautological assertions** (`assert 0 <= k < n` inside `for k in range(n):`, and `assert qeq(qsub(one, one), zero)`) that back advertised pass tokens (`zero_cases=16` and `mono_b1=OK`) without performing the claimed mathematical checks. Replacing these two tautological checks with genuine exact-rational evaluations (and refreshing the recorded `verify.py` SHA-256 prefix and AST node count in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md)) will clear all blockers.

---

## 2. Primary-Source & Literature Verification

Checked directly against the compiled published VoR PDF (`95` pp., SHA-256 `5c6e2bf1a35c84990d94a893be69628500008a86d954f6120970863dd2c51bfa`):

- **Metadata (PDF p. 1):** Title, authors (`Gert de Cooman`, `Jasper De Bock`, `Márcio Alves Diniz`), venue (*JAIR* Vol. 52, pp. 1–95, 2015), dates (`Submitted 07/14; published 01/15`), and copyright notice (`©2015 AI Access Foundation. All rights reserved.`) match [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) verbatim.
- **Verbatim conjecture (PDF p. 50, Section 15):**
  > We conjecture that $\Phi^s_{\mathrm{MC}}$ could be the smallest, most conservative, representation insensitive and specific coherent inference system with a given value $\phi(1, 1) = \frac{1}{1+s}$, but offer no proof for this.

  Matches [TARGET.md](TARGET.md#L34) and [PROOF.md](PROOF.md#L33) word-for-word.
- **Theorem/equation/page audit:** Verified directly in the VoR PDF:
  - Eq. (1) `posi` (p. 8); Eq. (13) `Mn^n_A` (p. 23); Eq. (15) $\mathcal{B}_{A,\boldsymbol{m}}$ and (B1)–(B3) (p. 24); Eqs. (17)–(23) (pp. 25–27); Def. 6 (p. 28); pointwise order $\sqsubseteq$ and Statement (25) (p. 29); Eq. (26) and Theorem 7 `(RI3)` (p. 30); Theorem 8, Eqs. (27)–(29), and Proposition 10 (p. 31); Theorem 11 `(SP3)` and Theorem 12 (p. 32); Eqs. (30)–(31) (p. 33); Eqs. (32)–(33) and Theorem 14.L1 (p. 34); Propositions 18–19 (p. 40); Theorem 20 (p. 41); $\Delta^s_A$, $\Phi^s_{\mathrm{IDM}}$, and Eq. (54) (p. 42); Eq. (58) and running example `2\alpha_H\alpha_T/((\alpha_H+\alpha_T)(\alpha_H+\alpha_T+1))` (p. 43); Theorem 21 (p. 44); Section 14 Haldane system $\Phi_{\mathrm{H}}$ and Theorem 25 (pp. 46, 88); Section 15 $\Phi^s$ and $\Phi^s_{\mathrm{MC}}$ (pp. 49–50); Eq. (80) and Proposition 34 (pp. 58, 62).
- **Interpretive faithfulness:** The paper consistently defines inference systems as maps $A \mapsto \mathcal{H}_A \subseteq \mathcal{V}(A)$ ordered by pointwise inclusion $\sqsubseteq$ (pp. 26–29, 44, 46, 49–51), explicitly noting that distinct inference systems can induce identical lower previsions (e.g. $\Phi^\infty_{\mathrm{IDM}}$ vs. $\Phi_{\mathrm{V}}$ on p. 44, and p. 51 fn. 40). Thus $\Psi^s \sqsubsetneq \Phi^s_{\mathrm{MC}}$ refutes the exact conjecture stated on p. 50, while the scope disclosure in [PROOF.md](PROOF.md#L6) and [PROOF.md](PROOF.md#L135-L139) accurately separates literal $\sqsubseteq$-minimality from lower-prevision minimality.
- **No prior published resolution found:** Independent web search for follow-ups on `Phi^s_MC` minimality in de Cooman, De Bock, Diniz (2015) found no published proof or refutation of this conjecture.

---

## 3. Line-by-Line Mathematical Audit of [PROOF.md](PROOF.md)

Every step was checked from first principles:

1. **Step 1 ([PROOF.md](PROOF.md#L46-L51), $\Psi^s \sqsubseteq \Phi^s_{\mathrm{MC}}$):** Monotonicity $0 < s_1 \le s_2 \implies \Delta^{s_1}_A \subseteq \Delta^{s_2}_A \implies \mathcal{H}^{s_2}_{\mathrm{IDM}, A} \subseteq \mathcal{H}^{s_1}_{\mathrm{IDM}, A}$ is immediate, yielding $\mathcal{U}^s(A) \subseteq \Phi^s_{\mathrm{IDM}}(A)$ and $\Psi^s(A) \subseteq \Phi^s_{\mathrm{MC}}(A)$ for all $A \in \mathbb{F}$. **Airtight.**
2. **Step 2 ([PROOF.md](PROOF.md#L53-L79), $\Psi^s \in \mathbb{C}_{\mathrm{rs}}$):**
   - *(B1)–(B3):* Mirrors the paper's own Proof of Theorem 25 (Appendix E.9, p. 88) for $\Phi_{\mathrm{H}} = \bigcup_{s' > 0} \Phi^{s'}_{\mathrm{IDM}}$, with $s' = s + 1 > s$ for `(B2)` and finite minimum $s^* = \min\{s_1, \dots, s_k\} > s$ plus Eq. (1) for `(B3)`. **Airtight.**
   - *(RI3) & (SP3):* Single-polynomial $\iff$ characterizations (Theorems 7 and 11) hold for every $s' > s$ by Theorem 21, so $\exists s' > s$ distributes cleanly across $\iff$. **Airtight.**
   - *Infimum:* Closure of $\mathbb{C}_{\mathrm{rs}}$ under arbitrary non-empty infima (Statement (25), Theorems 8 and 12) together with $\Phi_{\mathrm{SC}} \in \mathbb{C}_{\mathrm{rs}}$ (Theorem 20) yields $\Psi^s = \inf\{\Phi_{\mathrm{SC}}, \mathcal{U}^s\} \in \mathbb{C}_{\mathrm{rs}}$. **Airtight.**
3. **Step 3 ([PROOF.md](PROOF.md#L81-L107), $\phi_{\Psi^s}(n, k) = \phi^s_{\mathrm{MC}}(n, k)$):**
   - Case $n = k = 0$ or $0 \le k < n$: $0 \le \phi_{\Psi^s}(n, k) \le \phi^s_{\mathrm{MC}}(n, k) = 0$ via Theorem 14.L1 and Step 1. **Airtight.**
   - Case $1 \le k = n$: Exact Dirichlet moment identity Eq. (2) verified from Eq. (80) (p. 58). Lower bound ($\mu < \frac{n}{n+s}$): verified $s' > s$, $\mu < \frac{n}{n+s'}$, boundary evaluation $q_{n,n,\mu}(0,1) = 0$, $q_{n,n,\mu}(1,0) = 1 - \mu > \frac{s}{n+s} > 0 \implies \min S_{A,\mathbf{0}}(q_{n,n,\mu}) = \{\{H\}\} \implies q_{n,n,\mu} \in \Phi_{\mathrm{SC}}(A)$ (Proposition 18), and $\mathrm{Di}_A(q_{n,n,\mu} \mid \boldsymbol{\alpha}) > 0$ on $\Delta^{s'}_A$. Upper bound ($\mu \ge \frac{n}{n+s}$): verified witness $\boldsymbol{\alpha} = (\alpha_H, a - \alpha_H) \in \Delta^{s'}_A$ yields $\frac{\alpha_H + n}{a + n} < \frac{n}{n+s} \le \mu$ and $\mathrm{Di}_A(q_{n,n,\mu} \mid \boldsymbol{\alpha}) < 0$. Conditional separation remark at $\mu = \frac{1}{1+s}$ ($n=1$) verified via Eq. (21). **Airtight.**
4. **Step 4 ([PROOF.md](PROOF.md#L109-L129), $\Psi^s \sqsubsetneq \Phi^s_{\mathrm{MC}}$):**
   - $p_s(\theta_H, \theta_T) = 1 - \frac{4(s+1)}{s}\theta_H\theta_T$: $p_s(1,0) = p_s(0,1) = 1 > 0 \implies p_s \in \Phi_{\mathrm{SC}}(A)$; AM–GM + monotonicity gives $\mathrm{Di}_A(p_s \mid \boldsymbol{\alpha}) > 0$ on $\Delta^s_A \implies p_s \in \Phi^s_{\mathrm{MC}}(A)$; for any $s' > s$, $a = \frac{s+s'}{2}$ and $\boldsymbol{\alpha} = (a/2, a/2) \in \Delta^{s'}_A$ gives $\mathrm{Di}_A(p_s \mid \boldsymbol{\alpha}) = \frac{s - a}{s(a+1)} < 0 \implies p_s \notin \Psi^s(A)$. **Airtight.**
   - Unconditional gamble lift $f_s = \frac{s}{2(s+1)} - \mathbb{I}_{\widehat{HT}}$: $\mathrm{Mn}^2_A(f_s) = \frac{s}{2(s+1)} p_s$, separating $\mathcal{D}^2_{\{H,T\}}$ by `(B3)` and Eq. (21). **Airtight.**
   - Closed-simplex `(SP3)` remark ([PROOF.md](PROOF.md#L127-L129)): Verified via Proposition 34 (p. 62) with $\deg(p_s) + r = 2$:
     $$\mathrm{Di}_A(\mathrm{I}^0_{B,A}(p_s) \mid \boldsymbol{\alpha}) = \frac{\alpha_B(\alpha_B+1)}{\alpha_A(\alpha_A+1)}\mathrm{Di}_B(p_s \mid (\alpha_H,\alpha_T)) = \frac{\alpha_B(\alpha_B+1) - \frac{4(s+1)}{s}\alpha_H\alpha_T}{\alpha_A(\alpha_A+1)} \ge \frac{\alpha_B(s-\alpha_B)}{s\alpha_A(\alpha_A+1)} > 0$$
     whenever $\alpha_A \le s$ and $\alpha_U > 0$, whereas $\mathrm{Di}_B(p_s \mid (s/2, s/2)) = 0$. **Airtight.**
5. **Section 3 equal-lower-prevision proof ([PROOF.md](PROOF.md#L137-L139)):**
   - Verified every step, including the sign of $\varepsilon$ ($p - \mu + \varepsilon = p - (\mu - \varepsilon)$), membership $(p - \mu + \varepsilon)\mathcal{B}_{A,\check{\boldsymbol{m}}} \in \Phi_{\mathrm{SC}}(A)$, compactness of $K$ in both cases $\check{\boldsymbol{m}} = \mathbf{0}$ and $\check{\boldsymbol{m}} \neq \mathbf{0}$, positive denominator bound $(\check{m}_A + \alpha_A)^{(k)} > 0$ on $K$ (including boundary points where some $\alpha_x = 0$), uniform continuity of the rational function $\boldsymbol{\alpha} \mapsto \mathrm{Di}_A(p \mid \check{\boldsymbol{m}} + \boldsymbol{\alpha})$ on $K$, radial scaling $\boldsymbol{\alpha}' = \frac{s-\delta/2}{\alpha_A}\boldsymbol{\alpha} \in \Delta^s_A \cap K$ with $\|\boldsymbol{\alpha} - \boldsymbol{\alpha}'\|_1 = \alpha_A - s + \delta/2 < \frac{3}{2}\delta < 2\delta$, and edge cases ($|A| = 1$, constant $p$). **Airtight.**

---

## 4. Verification Execution & Lint Audit

- Ran `.venv/bin/python -u -B -W error targets/decooman-debock-diniz-jair4490-phi-mc-smallest/verify.py` under `PYTHONHASHSEED=1`, `2`, and `3`: all three exited `0` with bit-for-bit identical output:
  ```text
  AST_AUDIT=PASS nodes=3371
  SUITE1_PS_SEPARATION=PASS ps_pos=200 ps_neg=32 lift=48
  SUITE2_PHI_MC_AND_Q=PASS eq2=120 lower=1440 upper=240 sep_q11=72 zero_cases=16
  SUITE3_CLOSED_SP3_AND_PREV=PASS sp3=288 radial=72 mono_b1=OK
  ALL_CHECKS_PASSED
  ```
- Pure-integer rational arithmetic (`qnorm`, `qadd`, `qsub`, `qmul`, `qdiv_exact`, `rising`), stdlib-only imports (`ast`, `signal`), `signal.alarm(30)`, zero `float`/`/`/`**`, zero CLI args, zero `__pycache__`.
- [PROOF.md](PROOF.md) hygiene: zero internal pipeline leaks, balanced LaTeX delimiters, relative links only, no absolute host paths.

---

## 5. Blockers (Must Fix Before `PASS`)

### Blocker 1 — Tautological `zero_cases` loop in [verify.py](verify.py#L299-L306)
- **Location:** [verify.py](verify.py#L299-L306) (also claimed in docstring [verify.py](verify.py#L14-L15) and stdout token `zero_cases=16` at [verify.py](verify.py#L310)).
- **Issue:** The loop checking $\phi^s_{\mathrm{MC}}(n, k) = \phi_{\Psi^s}(n, k) = 0$ for $n = k = 0$ and $0 \le k < n \le 5$ executes only:
  ```python
  for n in range(6):
      for k in range(n):
          # 0 <= phi_{Psi^s}(n, k) <= phi^s_MC(n, k) = 0
          assert 0 <= k < n
          zero_cases += 1
  zero_cases += 1  # n = k = 0
  ```
  `assert 0 <= k < n` inside `for k in range(n):` is tautological, and `n = k = 0` has no assertion at all. No polynomial or lower-probability witness is evaluated.
- **Minimal fix:** Implement exact evaluation of $q_{n,k,\mu}(\theta_H, \theta_T) = (\theta_H - \mu)\binom{n}{k}\theta_H^k\theta_T^{n-k}$ (or its unscaled factor $(\theta_H - \mu)\theta_H^k\theta_T^{n-k}$). For every $(n, k)$ with $n = k = 0$ or $0 \le k < n \le 5$ and test $\mu \in \{1/100, 1/2\}$:
  - When $k = 0$: verify $q_{n,0,\mu}(0, 1) = -\mu < 0$, witnessing $\{T\} \in \min S_{A,\mathbf{0}}(q_{n,0,\mu})$ with negative value, so $q_{n,0,\mu} \notin \Phi_{\mathrm{SC}}(A)$ (hence $\notin \Phi^s_{\mathrm{MC}}(A)$ and $\notin \Psi^s(A)$).
  - When $1 \le k < n$: verify $q_{n,k,\mu}(1, 0) = 0$ and $q_{n,k,\mu}(0, 1) = 0$ (so $\min S_{A,\mathbf{0}}(q_{n,k,\mu}) = \{\{H,T\}\}$) and $q_{n,k,\mu}(\mu/2, 1 - \mu/2) < 0$ (witnessing $q_{n,k,\mu} \notin \mathcal{V}^{++}(\{H,T\})$, hence $\notin \Phi_{\mathrm{SC}}(A)$).
  - Also verify for a negative $\mu$ (e.g., $\mu = -1/100$) that $q_{n,k,\mu}$ is positive on $\mathrm{int}(\Sigma_{\{H,T\}})$ (and at $(0,1)$ when $k=0$), confirming $\phi_{\Psi^s}(n, k) = \phi^s_{\mathrm{MC}}(n, k) = 0$.

### Blocker 2 — Tautological `(B1)` check in [verify.py](verify.py#L377-L378)
- **Location:** [verify.py](verify.py#L377-L378) (also claimed in docstring [verify.py](verify.py#L18) and stdout token `mono_b1=OK` at [verify.py](verify.py#L384)).
- **Issue:** The `(B1)` zero-exclusion check executes:
  ```python
  # B1 check: 0 excluded (Di_A(0 | alpha) == 0, not > 0)
  assert qeq(qsub(one, one), zero)
  ```
  This only checks `1 - 1 == 0` and does not compute a Dirichlet expectation of the zero polynomial.
- **Minimal fix:** Add a general exact Dirichlet expectation function for bivariate polynomials (represented by exact monomial or Bernstein coefficients) and assert that on the identically zero polynomial, `di_poly(zero_poly, ah, at) == (0, 1)` (hence `not qlt(zero, di_poly(zero_poly, ah, at))`) across probes $\boldsymbol{\alpha} \in \Delta^s_A$, and that `eval_poly(zero_poly, ...)` vanishes identically (failing $p \neq 0$ in Proposition 18).
- **Housekeeping note upon fixing Blockers 1–2:** Refresh the recorded `verify.py` SHA-256 prefix and AST node count in [TARGET.md](TARGET.md#L49) and [PROOF.md](PROOF.md#L140), and re-run [verify.py](verify.py) across multiple `PYTHONHASHSEED` values to confirm `RC=0` and determinism.

---

## 6. Non-Blocking Nits

1. **Lower-prevision notation ([PROOF.md](PROOF.md#L137), [PROOF.md](PROOF.md#L139)):** Writes $\Psi^s_A(p \mid \check{\boldsymbol{m}}) \le \Phi^s_{\mathrm{MC}, A}(p \mid \check{\boldsymbol{m}})$ (without underline and without defining the shorthand), whereas the paper denotes the induced lower prevision by $\underline{H}_A(p \mid \check{\boldsymbol{m}})$ (Section 5.4, p. 26; Appendix A, p. 55). Defining $\underline{H}_{\Phi, A}(p \mid \check{\boldsymbol{m}}) := \sup\{\mu \in \mathbb{R} : (p - \mu)\mathcal{B}_{A, \check{\boldsymbol{m}}} \in \Phi(A)\}$ makes Section 3 fully self-contained and matches the paper's notation.
2. **Symbol collision for $\mathcal{K}^s_A$ ([PROOF.md](PROOF.md#L127-L129)):** Redefines $\mathcal{K}^s_A := \{\boldsymbol{\alpha} \in \mathbb{R}_{>0}^A : \alpha_A \le s\}$ for the closed-ball variant, whereas the paper (Section 12, Eq. (53), p. 41; Appendix D, p. 62) uses $\mathcal{K}^s_A$ specifically for the boundary slice $\{\boldsymbol{\alpha} \in \mathbb{R}_{>0}^A : \alpha_A = s\}$. Renaming to $\overline{\Delta}^s_A$ avoids collision (noting that the same $p_s$ witness also refutes `(SP3)` on Eq. (53)'s $\mathcal{K}^s_A$).
3. **Terminology for $\mathcal{V}^+(A)$ ([PROOF.md](PROOF.md#L12)):** States "positive Bernstein coefficients in some degree $n \ge \deg(p)$", matching the paper's convention ($b^n_p > 0$ means $b^n_p \ge 0$ and $b^n_p \neq 0$, p. 24 & Proposition 28 p. 57). Adding "(i.e., nonnegative and not identically zero)" prevents misreading "positive" as "strictly positive".
4. **Direct citation of Eq. (80) ([PROOF.md](PROOF.md#L91)):** Alongside Equation (58) (p. 43), citing Equation (80) (Appendix C, p. 58) points directly to the Bernstein-basis Dirichlet moment formula $\mathrm{Di}_A(\mathcal{B}_{A,\boldsymbol{m}} \mid \boldsymbol{\alpha}) = \frac{1}{\alpha_A^{(n)}}\binom{n}{\boldsymbol{m}}\prod_{x \in A}\alpha_x^{(m_x)}$.
5. **Minor symbol consistency in [TARGET.md](TARGET.md#L30) and [TARGET.md](TARGET.md#L50):** [TARGET.md](TARGET.md#L30) writes $\mathcal{C}_{rs}$ instead of the paper's $\mathbb{C}_{\mathrm{rs}}$ (used in [PROOF.md](PROOF.md)), and [TARGET.md](TARGET.md#L50) writes $U^s$ while [PROOF.md](PROOF.md) writes $\mathcal{U}^s$.
6. **Independent monomial expansion check for `(SP3)` in [verify.py](verify.py#L334-L341) *(resolved in Pass 2)*:** Suite 3 Part 1 evaluates the already-simplified formula $\frac{\alpha_B(\alpha_B+1) - \frac{4(s+1)}{s}\alpha_H\alpha_T}{\alpha_A(\alpha_A+1)}$; computing $\mathrm{Di}_A(\theta_H^2 + (2 - \frac{4(s+1)}{s})\theta_H\theta_T + \theta_T^2 \mid (\alpha_H, \alpha_T, \alpha_U))$ directly from trivariate Dirichlet moments and asserting exact equality with that formula would independently cross-check the algebra in [PROOF.md](PROOF.md#L128).

---

## 7. Pass-2 Re-Audit Addendum — **`PASS`** (`0` blockers, `5` non-blocking nits)

Full blind re-audit of the updated [verify.py](verify.py), [TARGET.md](TARGET.md), and [PROOF.md](PROOF.md) confirms that **both Pass-1 blockers (and Pass-1 Nit 6) have been cleanly and substantively resolved**, with zero new tautological checks or regressions:

1. **Full inspection of [verify.py](verify.py) (`539` lines, `4786` AST nodes, SHA-256 `2954ee4a7a9b513ba1e631c04047acd350ffa05c2fae136d0014037bc24a7c27`):**
   - **Pure-integer / AST contract preserved:** Stdlib imports strictly `ast` and `signal` (`allowed_imports = {"ast", "signal"}`), self-AST audit enforced at runtime, `signal.alarm(30)`, zero `float`/`complex`/`/`/`**`/`pow`, zero CLI flags, pure reduced `(num, den)` integer-pair arithmetic throughout (including new helpers `binom`, `qpow`, `eval_bivar`, `di_bivar`, `di_trivar`, `ps_poly`, `q_nk_mu_poly` at [verify.py](verify.py#L121-L181)).
   - **Pass-1 Blocker 1 (`zero_cases`) resolved ([verify.py](verify.py#L359-L401)):** Replaces the former tautological `assert 0 <= k < n` loop with exact bivariate monomial evaluation of $q_{n,k,\mu}(\theta_H, \theta_T) = (\theta_H - \mu)\binom{n}{k}\theta_H^k\theta_T^{n-k}$ across all `16` pairs $(n, k)$ with $n = k = 0$ or $0 \le k < n \le 5$:
     - For $\mu \in \{1/100, 1/2\}$: verifies $q_{n,0,\mu}(0, 1) = -\mu < 0$ when $k = 0$, and verifies $q_{n,k,\mu}(1, 0) = q_{n,k,\mu}(0, 1) = 0$ together with interior sign-change witnesses $q_{n,k,\mu}(\mu/2, 1 - \mu/2) < 0 < q_{n,k,\mu}((1+\mu)/2, (1-\mu)/2)$ when $1 \le k < n$, witnessing $q_{n,k,\mu} \notin \Phi_{\mathrm{SC}}(A)$ (hence $\notin \Phi^s_{\mathrm{MC}}(A)$ and $\notin \Psi^s(A)$).
     - For $\mu = -1/100$: verifies exact boundary non-negativity/positivity, strict positivity on three interior simplex probes, and strictly positive Dirichlet expectation `di_bivar(qp_neg, ah, at) > 0` across three Dirichlet probes (`zero_w=128` genuine exact witnesses).
   - **Pass-1 Blocker 2 (`(B1)` zero-exclusion) resolved ([verify.py](verify.py#L494-L510)):** Replaces the former tautological `assert qeq(qsub(one, one), zero)` with three explicit zero-polynomial representations (`{}`, `{(0,0): 0}`, `{(0,0): 0, (1,1): 0}`), verifying identical vanishing across five simplex points (failing $p \neq 0$ in Proposition 18) and `di_bivar(zp, ah, at) == 0` (not `> 0`) across `72` Dirichlet probes per representation (`b1_probes=231`).
   - **Pass-1 Nit 6 (`(SP3)` independent monomial expansion) also resolved ([verify.py](verify.py#L419-L445)):** Explicitly forms the trivariate monomial expansion of $\mathrm{I}^0_{B,A}(p_s)(\boldsymbol{\theta}) = \theta_H^2 + \bigl(2 - \frac{4(s+1)}{s}\bigr)\theta_H\theta_T + \theta_T^2$ and asserts exact equality `di_trivar(i0_ps, ah, at, au) == lhs` across all `288` probes (`sp3_tri=288`), alongside bivariate cross-checks against `di_ps`, `eval_ps`, and `di_q_nn_mu`.
   - **No new tautological assertions introduced.**

2. **Deterministic execution & hygiene:**
   - Executed `.venv/bin/python -u -B -W error targets/decooman-debock-diniz-jair4490-phi-mc-smallest/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: both exited `RC=0` with byte-identical stdout, zero warnings, and zero `__pycache__`:
     ```text
     AST_AUDIT=PASS nodes=4786
     SUITE1_PS_SEPARATION=PASS ps_pos=200 ps_neg=32 lift=48
     SUITE2_PHI_MC_AND_Q=PASS eq2=120 lower=1440 upper=240 sep_q11=72 zero_cases=16 zero_w=128
     SUITE3_CLOSED_SP3_AND_PREV=PASS sp3=288 sp3_tri=288 radial=72 b1_probes=231 mono_b1=OK
     ALL_CHECKS_PASSED
     ```

3. **Document sync & non-degradation:**
   - [TARGET.md](TARGET.md#L49) and [PROOF.md](PROOF.md#L140) both accurately cite SHA-256 prefix `2954ee4a` and `4786` AST nodes.
   - All mathematical content, primary-source citations, scope disclosures, and formatting in [PROOF.md](PROOF.md#L1-L139) remain completely intact and non-degraded.

- **Final Pass-2 Verdict:** **`PASS`** (`0` blockers, `5` minor non-blocking notational nits remaining in Section 6 items 1–5).
